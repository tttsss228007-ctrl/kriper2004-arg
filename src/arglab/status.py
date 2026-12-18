"""Сбор состояния репозитория для ``arglab status`` и итогового отчёта."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from . import paths

EXPECTED_DIRS = (
    "incoming",
    "data/raw",
    "data/extracted",
    "data/processed",
    "data/manifests",
    "data/generated",
    "evidence",
    "hypotheses",
    "research",
    "reports",
    "src/arglab",
    "tests",
)


def _count_files(root: Path, pattern: str = "*") -> int:
    if not root.exists():
        return 0
    return sum(1 for p in root.rglob(pattern) if p.is_file())


def collect() -> dict[str, Any]:
    """Вернуть сериализуемый в JSON снимок репозитория."""
    status: dict[str, Any] = {"root": str(paths.ROOT), "directories": {}, "data": {}}

    for relative in EXPECTED_DIRS:
        path = paths.ROOT / relative
        status["directories"][relative] = {
            "exists": path.is_dir(),
            "files": _count_files(path) if path.is_dir() else 0,
        }

    manifest = paths.DATA / "MANIFEST.csv"
    sums = paths.MANIFESTS / "SHA256SUMS.txt"
    status["data"]["manifest"] = {
        "exists": manifest.is_file(),
        "bytes": manifest.stat().st_size if manifest.is_file() else 0,
    }
    status["data"]["sha256sums"] = {
        "exists": sums.is_file(),
        "lines": (
            sum(1 for line in sums.read_text(encoding="utf-8").splitlines() if line.strip())
            if sums.is_file()
            else 0
        ),
    }

    parsed = sorted((paths.PROCESSED / "text").glob("messages_*.jsonl"))
    status["data"]["parsed_exports"] = [
        {"file": p.name, "messages": sum(1 for _ in p.open(encoding="utf-8"))}
        for p in parsed
    ]

    rsa_report = paths.GENERATED / "rsa" / "audit.json"
    if rsa_report.is_file():
        try:
            data = json.loads(rsa_report.read_text(encoding="utf-8"))
            status["data"]["rsa_audit"] = data.get("conclusion", {})
        except json.JSONDecodeError:
            status["data"]["rsa_audit"] = {"error": "некорректный JSON"}
    else:
        status["data"]["rsa_audit"] = {"exists": False}

    return status


def main() -> int:  # pragma: no cover - тонкая обёртка
    print(json.dumps(collect(), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
