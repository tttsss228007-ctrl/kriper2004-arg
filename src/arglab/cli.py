"""Интерфейс командной строки для набора инструментов KRIPER2004 ARG LAB.

Использование::

    arglab inventory                 # хешировать исходные файлы, записать MANIFEST.csv
    arglab chat parse                # result.json -> JSONL/CSV
    arglab chat search "RSA"         # полнотекстовый поиск по разобранным сообщениям
    arglab rsa info                  # вывести факты открытого ключа и шифротекста
    arglab rsa audit --fermat 100000 # выполнить ограниченные атаки, записать JSON-отчёт
    arglab status                    # сводка состояния репозитория
    arglab report                    # собрать reports/latest/summary.md
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__, paths

# Канонические значения, установленные по кадру видео и PEM-файлам.
N_HEX = (
    "a202adab54b18f3db7ee00deaa4c88a5629e39ad6ce84595c0f581bd8644a539"
    "6b1bc0ba3df054280fb44b3512c4390b44b32a387442ca70cbb1c98a435049c0"
    "6a1247b20efa0e68406fa4a02273bddf62c55a0c6e954f4e5ec69a15d554f9d9"
    "6fafebdae0d217aa58f2ac8e8b4443657402bb3048374a3b1844d65d9df3f07f"
)
E = 65537
C_B64 = (
    "CiDCtRTjlqBj7ambkFrznmadXloFrzeCJxffEM7F5/TEzIFOkaMbM1Wazc6Hp46cOv3a"
    "ZNzV/R4T0QNzGjlSlqD+n4q2Yvl9CGJ1/jOk+w83pNpLjRjVu+byRM7m9kb5L9g2wx5a"
    "QxCQyNHSoFX9mxHWGJC1dkKTyh5AqiqG+ek="
)


def _print(value: object) -> None:
    print(json.dumps(value, ensure_ascii=False, indent=2))


def cmd_inventory(args: argparse.Namespace) -> int:
    from .inventory import build_manifest

    roots = tuple(args.root) if args.root else ("incoming", "data/raw", "data/extracted")
    result = build_manifest(roots)
    _print(result)
    return 0


def cmd_chat_parse(args: argparse.Namespace) -> int:
    from .chat import parse_all

    _print(parse_all())
    return 0


def cmd_chat_search(args: argparse.Namespace) -> int:
    from .chat import search

    results = search(args.query, regex=args.regex, limit=args.limit)
    for message in results:
        print(
            f"[{message['export']}:{message['id']}] {message['date']} "
            f"<{message['author']}> {message['text'][:400]}"
        )
    print(f"\nсовпадений: {len(results)}", file=sys.stderr)
    return 0


def cmd_rsa_info(args: argparse.Namespace) -> int:
    import base64
    import hashlib

    from .rsa import ssh_fingerprint, verify

    n = int(N_HEX, 16)
    c = int.from_bytes(base64.b64decode(C_B64), "big")
    info = verify(n, E, c)
    info["n_hex"] = N_HEX
    info["n_dec"] = str(n)
    info["ciphertext_b64"] = C_B64
    info["ciphertext_sha256"] = hashlib.sha256(base64.b64decode(C_B64)).hexdigest()
    info["ssh_fingerprint"] = ssh_fingerprint(n, E)
    _print(info)
    return 0


def cmd_rsa_audit(args: argparse.Namespace) -> int:
    from .rsa import audit, write_report

    n = int(N_HEX, 16)
    import base64

    c = int.from_bytes(base64.b64decode(C_B64), "big")
    report = audit(
        n,
        E,
        c,
        fermat_limit=args.fermat,
        pm1_b1=args.pm1,
        ecm_curves=args.ecm,
        network=args.network,
    )
    destination = (
        Path(args.output)
        if args.output
        else paths.GENERATED / "rsa" / "audit.json"
    )
    write_report(report, destination)
    print(f"записано {paths.rel(destination)}")
    _print(report["conclusion"])
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    from .status import collect

    _print(collect())
    return 0


def cmd_report(args: argparse.Namespace) -> int:
    from .report import build_summary

    destination = build_summary()
    print(f"записано {paths.rel(destination)}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="arglab",
        description="KRIPER2004 ARG LAB — набор инструментов для воспроизводимого исследования",
    )
    parser.add_argument("--version", action="version", version=f"arglab {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    inventory = sub.add_parser("inventory", help="хешировать исходные файлы и собрать манифест")
    inventory.add_argument(
        "--root",
        action="append",
        help="корень относительно репозитория для включения (можно повторять)",
    )
    inventory.set_defaults(func=cmd_inventory)

    chat = sub.add_parser("chat", help="инструменты для экспортов чата")
    chat_sub = chat.add_subparsers(dest="chat_command", required=True)

    parse = chat_sub.add_parser("parse", help="разобрать экспорты result.json")
    parse.set_defaults(func=cmd_chat_parse)

    search = chat_sub.add_parser("search", help="искать в разобранных сообщениях")
    search.add_argument("query")
    search.add_argument("--regex", action="store_true")
    search.add_argument("--limit", type=int, default=50)
    search.set_defaults(func=cmd_chat_search)

    rsa = sub.add_parser("rsa", help="инструменты открытого ключа RSA")
    rsa_sub = rsa.add_subparsers(dest="rsa_command", required=True)

    info = rsa_sub.add_parser("info", help="вывести проверенные факты открытого ключа")
    info.set_defaults(func=cmd_rsa_info)

    audit = rsa_sub.add_parser("audit", help="выполнить ограниченные проверки факторизации")
    audit.add_argument("--fermat", type=int, default=100_000)
    audit.add_argument("--pm1", type=int, default=100_000)
    audit.add_argument("--ecm", type=int, default=0)
    audit.add_argument("--network", action="store_true", help="запросить FactorDB")
    audit.add_argument("--output")
    audit.set_defaults(func=cmd_rsa_audit)

    status = sub.add_parser("status", help="сводка состояния репозитория")
    status.set_defaults(func=cmd_status)

    report = sub.add_parser("report", help="собрать reports/latest/summary.md")
    report.set_defaults(func=cmd_report)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    paths.ensure_dirs()
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
