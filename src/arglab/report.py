"""Генерирует ``reports/latest/summary.md`` по фактически имеющимся данным.

Сводка намеренно механическая: каждое число берётся из файла репозитория.
Содержательные выводы живут в ``reports/FINAL_REPORT.md`` и написаны вручную
с явными метками уверенности.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

from . import paths
from .status import collect

SECTION_TITLES = (
    "Цель и рамки (Objective and scope)",
    "Состав источников и происхождение (Source inventory and provenance)",
    "Хронология (Timeline)",
    "Подтверждённые находки (Confirmed findings)",
    "Досье RSA-1024 (RSA-1024 dossier)",
    "Медиа и стеганография (Media and steganography)",
    "Открытые вопросы и гипотезы (Open questions and hypotheses)",
    "Воспроизведение (Reproduction)",
    "Уверенность и ограничения (Confidence and limitations)",
)


def _load_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}


def _negative_or_value(entry: dict) -> str:
    """Описывает результат атаки, не выдумывая множитель.

    Найденный множитель показывается дословно; ``None`` или пустой список
    множителей означает лишь, что названный ограниченный прогон не нашёл
    множитель в пределах зафиксированной границы.
    """
    factor = entry.get("factor")
    if factor:
        return f"фактор `{factor}`"
    if "factors" in entry:
        factors = entry.get("factors") or []
        if factors:
            return "множители " + ", ".join(f"`{item}`" for item in factors)
        return "фактор в пределах границы не найден"
    result = entry.get("result")
    if result:
        return f"результат `{result}`"
    return "фактор в пределах границы не найден"


def build_summary(destination: Path | None = None) -> Path:
    destination = destination or (paths.REPORTS / "latest" / "summary.md")
    destination.parent.mkdir(parents=True, exist_ok=True)

    status = collect()
    chat_summary = _load_json(paths.PROCESSED / "text" / "chat_summary.json")
    rsa = _load_json(paths.GENERATED / "rsa" / "audit.json")
    bounded = _load_json(paths.GENERATED / "rsa" / "bounded_attacks.json")
    video = _load_json(paths.GENERATED / "video" / "video_metadata.json")
    hypotheses = _load_json(paths.HYPOTHESES / "registry.json")
    evidence = _load_json(paths.EVIDENCE / "registry.json")

    lines: list[str] = []
    lines.append("# KRIPER2004 ARG LAB — сводка по репозиторию")
    lines.append("")
    lines.append(
        f"Сгенерировано {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')} "
        f"командой `arglab report`."
    )
    lines.append("")
    lines.append("Это механический снимок данных. Он не содержит интерпретаций.")
    lines.append("")

    lines.append("## Файлы")
    lines.append("")
    lines.append("| Корень | Файлов |")
    lines.append("|---|---:|")
    for relative, info in status["directories"].items():
        lines.append(f"| `{relative}` | {info['files']} |")
    lines.append("")

    lines.append("## Экспорты чата")
    lines.append("")
    if chat_summary:
        lines.append("| Экспорт | Сообщений | С текстом | Ссылок | Вложений | Первое | Последнее |")
        lines.append("|---|---:|---:|---:|---:|---|---|")
        for name, info in chat_summary.items():
            lines.append(
                f"| `{name}` | {info['messages']} | {info['with_text']} | "
                f"{info['links']} | {info['attachments']} | {info['first'][:10]} | "
                f"{info['last'][:10]} |"
            )
    else:
        lines.append("_Ещё не разобрано. Запустите `arglab chat parse`._")
    lines.append("")

    lines.append("## RSA-1024")
    lines.append("")
    if rsa:
        conclusion = rsa.get("conclusion", {})
        attacks = rsa.get("attacks", {})
        lines.append(f"- Найдено множителей: **{conclusion.get('factors_found')}**")
        lines.append(f"- Закрытый ключ восстановлен: **{conclusion.get('private_key_recovered')}**")
        lines.append(f"- Открытый текст восстановлен: **{conclusion.get('plaintext_recovered')}**")
        lines.append("")
        lines.append("| Проверка | Конфигурация | Результат |")
        lines.append("|---|---|---|")
        audit_specs = {
            "small_factors_1e6": ("пробное деление", lambda item: f"≤ {item.get('limit', 0):,}"),
            "fermat": ("Ферма", lambda item: f"{item.get('limit', 0):,} итераций"),
            "wiener": ("Винер", lambda item: "цепная дробь e/n"),
            "pollard_pm1": (
                "Поллард p−1",
                lambda item: f"B1 = {item.get('b1', 0):,}",
            ),
        }
        for name, result in attacks.items():
            if not isinstance(result, dict):
                continue
            label, describe = audit_specs.get(
                name, (name.replace("_", " "), lambda item: "ограниченный прогон")
            )
            outcome = _negative_or_value(result)
            lines.append(f"| {label} | {describe(result)} | {outcome} |")
        factordb = rsa.get("factordb") or {}
        if factordb:
            lines.append(
                f"| FactorDB (id {factordb.get('id')}) | время запроса | "
                f"статус `{factordb.get('status')}`, записей о множителях: {len(factordb.get('factors', []))} |"
            )
    else:
        lines.append("_Аудита ещё нет. Запустите `arglab rsa audit`._")
    lines.append("")

    lines.append("## Ограниченный набор атак на RSA")
    lines.append("")
    if bounded:
        attacks = bounded.get("attacks", {})
        conclusion = bounded.get("conclusion", {})
        lines.append(f"- Найдено множителей: **{conclusion.get('factors_found')}**")
        lines.append(f"- Закрытый ключ восстановлен: **{conclusion.get('private_key_recovered')}**")
        lines.append(f"- Открытый текст восстановлен: **{conclusion.get('plaintext_recovered')}**")
        lines.append("")
        lines.append("| Атака | Граница / конфигурация | Результат |")
        lines.append("|---|---|---|")
        trial = attacks.get("trial_division", {})
        if trial:
            lines.append(
                f"| Пробное деление | все целые ≤ {trial.get('limit', 0):,} | "
                f"{_negative_or_value(trial)} |"
            )
        fermat = attacks.get("fermat_10m", {})
        if fermat:
            lines.append(
                f"| Ферма | {fermat.get('limit', 0):,} итераций от ⌈√n⌉ | "
                f"{_negative_or_value(fermat)} |"
            )
        wiener = attacks.get("wiener")
        if isinstance(wiener, dict) and wiener:
            lines.append(
                f"| Винер | полная цепная дробь e/n | "
                f"{_negative_or_value(wiener)} |"
            )
        for entry in attacks.get("brent_rho", []):
            lines.append(
                f"| Брент–Поллард rho (seed {entry.get('seed')}) | "
                f"{entry.get('iterations', 0):,} итераций | {_negative_or_value(entry)} |"
            )
        for key, label in (("ecm_small", "ECM малый"), ("ecm_medium", "ECM средний")):
            entry = attacks.get(key)
            if isinstance(entry, dict):
                lines.append(
                    f"| {label} | кривых: {entry.get('curves_done')}, "
                    f"B1={entry.get('b1')}, B2={entry.get('b2')} | {_negative_or_value(entry)} |"
                )
        roca = attacks.get("roca", {})
        if isinstance(roca, dict) and roca:
            failed = roca.get("failed_primes", [])
            lines.append(
                f"| Быстрый отпечаток ROCA | проверено простых: {roca.get('primes_checked')} | "
                f"отпечаток присутствует: `{roca.get('fingerprint_present')}` "
                f"(не прошёл на {len(failed)} простых) |"
            )
        if isinstance(attacks.get("perfect_power"), dict):
            lines.append(
                "| Совершенная степень | `gmpy2.is_power(n)` | "
                f"is_power: `{attacks['perfect_power'].get('is_power')}` |"
            )
        factordb = bounded.get("factordb") or {}
        if factordb:
            lines.append(
                f"| FactorDB (id {factordb.get('id')}) | время запроса | "
                f"статус `{factordb.get('status')}`, записей о множителях: {len(factordb.get('factors', []))} |"
            )
        lines.append("")
        if conclusion.get("seconds_total") is not None:
            lines.append(
                f"- Зафиксированное время выполнения: **{conclusion.get('seconds_total')} с**"
            )
    else:
        lines.append("_Нет результата ограниченного набора в `data/generated/rsa/bounded_attacks.json`._")
    lines.append("")

    lines.append("## Метаданные видео и SEI")
    lines.append("")
    if video:
        files = video.get("files", [])
        hits = video.get("sei_hits", [])
        per_file: dict[str, int] = {}
        for hit in hits:
            if isinstance(hit, dict):
                name = hit.get("file", "unknown")
                per_file[name] = per_file.get(name, 0) + 1
        sei = video.get("sei", {})
        lines.append(f"- Проверено видеофайлов: **{len(files)}**")
        lines.append(f"- Записей о срабатываниях SEI: **{len(hits)}**")
        lines.append(f"- UUID SEI: `{sei.get('uuid', 'unknown')}`")
        lines.append(f"- ASCII-полезная нагрузка (с завершающим NUL): `{sei.get('payload_ascii_nul_terminated', 'unknown')}`")
        lines.append(f"- Статус: {sei.get('status', 'unknown')}")
        if per_file:
            lines.append("")
            lines.append("| Файл | Срабатываний SEI |")
            lines.append("|---|---:|")
            for name, count in sorted(per_file.items(), key=lambda kv: (-kv[1], kv[0])):
                lines.append(f"| `{name}` | {count} |")
    else:
        lines.append("_Нет метаданных видео в `data/generated/video/video_metadata.json`._")
    lines.append("")

    lines.append("## Реестр гипотез")
    lines.append("")
    items = hypotheses.get("hypotheses", []) if isinstance(hypotheses, dict) else []
    if items:
        counts: dict[str, int] = {}
        for item in items:
            key = str(item.get("status", "?"))
            counts[key] = counts.get(key, 0) + 1
        lines.append(f"Всего записей: **{len(items)}**")
        lines.append("")
        lines.append("| Статус | Записей |")
        lines.append("|---|---:|")
        order = [
            "CONFIRMED",
            "STRONGLY_SUPPORTED",
            "PROBABLE",
            "HYPOTHESIS",
            "UNVERIFIED",
            "DISPROVEN",
            "INCONCLUSIVE",
            "NOT_TESTED",
        ]
        for key in order + sorted(set(counts) - set(order)):
            if counts.get(key):
                lines.append(f"| {key} | {counts[key]} |")
    else:
        lines.append("_Реестр гипотез не найден._")
    lines.append("")

    lines.append("## Реестр доказательств")
    lines.append("")
    if evidence:
        lines.append(f"- Зарегистрировано файлов в `evidence/`: **{evidence.get('file_count', len(evidence.get('files', [])))}**")
        lines.append(f"- Общий размер: **{evidence.get('total_bytes', 0):,} байт**")
    else:
        lines.append("_Реестр доказательств не найден._")
    lines.append("")

    lines.append("## Разделы отчёта")
    lines.append("")
    for index, title in enumerate(SECTION_TITLES, start=1):
        lines.append(f"{index}. {title}")
    lines.append("")
    lines.append("Основной текст отчёта — `reports/FINAL_REPORT.md`.")
    lines.append("")

    destination.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    return destination
