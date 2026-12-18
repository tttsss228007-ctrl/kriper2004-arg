"""Собрать механический каталог и файлы реестров архива.

Скрипт **не проводит расследование**. Он только переформатирует факты,
уже присутствующие в репозитории:

* ``catalog/FILE_MANIFEST.csv`` — нормализованный манифест в формате, принятом
  для архива (``id,filename,source_archive,path,type,size_bytes,sha256,
  description,related_documents``);
* ``catalog/SHA256SUMS.txt`` — побайтовая копия ``data/manifests/SHA256SUMS.txt``;
* ``catalog/ARCHIVES.md`` — инвентарь архивов по ``data/MANIFEST.csv``;
* ``catalog/ATTACHMENTS.md`` — статистика вложений двух экспортов Telegram
  ``result.json``;
* ``references/chat-links.md`` — все URL из разобранных экспортов чата,
  сгруппированные по хосту (имена авторов в реестр не копируются);
* ``evidence/registry.json`` и ``evidence/REGISTRY.md`` — реестр SHA-256 каждого
  файла в ``evidence/``;
* ``hypotheses/README.md`` и ``catalog/KNOWN_HYPOTHESES.md`` — отрендерены из
  ``hypotheses/registry.json`` (рукописного источника истины);
* ``catalog/CONTENT_INDEX.md`` — каждый документ с заголовком и метками статуса;
* ``catalog/INVESTIGATION_STATUS.md`` — панель состояния из реестров;
* ``catalog/PREVIOUS_ATTEMPTS.md`` — отрицательные, неоднозначные и непроверенные
  попытки.

Запуск из корня репозитория::

    python scripts/build_catalog.py
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
import shutil
import urllib.parse
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "data" / "MANIFEST.csv"
SHA_SUMS = ROOT / "data" / "manifests" / "SHA256SUMS.txt"
CATALOG = ROOT / "catalog"
REFERENCES = ROOT / "references"
EVIDENCE = ROOT / "evidence"
HYPOTHESES = ROOT / "hypotheses"

ALLOWED_STATUSES = (
    "CONFIRMED",
    "STRONGLY_SUPPORTED",
    "PROBABLE",
    "HYPOTHESIS",
    "UNVERIFIED",
    "DISPROVEN",
    "INCONCLUSIVE",
    "NOT_TESTED",
)

# Фрагменты имён файлов -> связанная документация. Сопоставляются только
# ключевые первичные файлы; у остальных строк поле ``related_documents`` пустое.
RELATED: list[tuple[str, str]] = [
    ("ARG_LXYMa45krME_log.md", "archive/previous-reports/README.md; docs/investigation-history.md"),
    ("kriper2004-0-0.md", "archive/previous-reports/README.md"),
    ("framer-report.md", "investigation/websites/README.md"),
    ("00-READ-ME.txt", "investigation/websites/README.md"),
    ("arg-framer-map.json", "investigation/websites/README.md"),
    ("arg-framer-index.json", "investigation/websites/README.md"),
    ("arg-framer-players.json", "investigation/websites/README.md"),
    ("arg-framer-videos.json", "investigation/websites/README.md"),
    ("arg-tracks-wQc1eIktU5Q.json", "investigation/multilingual/README.md"),
    ("result.json", "archive/chat-exports/README.md"),
    ("public_from_n.pem", "investigation/rsa/public-key.md"),
    ("public.pem", "investigation/rsa/public-key.md"),
    ("make_key.py", "investigation/rsa/public-key.md"),
    ("check.py", "investigation/rsa/public-key.md; archive/previous-scripts/README.md"),
    ("factor_test.py", "investigation/rsa/previous-attempts.md; archive/previous-scripts/README.md"),
    ("spectrum.txt", "investigation/rsa/public-key.md"),
    ("verify.py", "archive/previous-scripts/README.md"),
    ("compare_audio.py", "archive/previous-scripts/README.md"),
    ("kriper.html", "archive/previous-reports/README.md"),
    ("frames.csv", "investigation/video/README.md"),
    ("flashes.csv", "investigation/video/README.md"),
    ("0 0.wav", "research/audio/README.md"),
    ("o0o.wav", "research/audio/README.md"),
    ("0 0 [get-save.com].mp4", "docs/video-chain.md"),
    ("конец [get-save.com] (1).mp4", "docs/video-chain.md"),
    ("0_0.mp4", "investigation/video/README.md"),
    ("конец.mp4", "investigation/video/README.md"),
    ("video_20@17-12-2026_20-53-28.mp4", "investigation/video/README.md"),
    ("для спектограммы.mp3", "research/audio/README.md"),
]

# Метаданные реестра доказательств. Каждый файл в evidence/ должен быть указан
# здесь (скрипт падает, если у файла нет метаданных или у записи нет файла).
EVIDENCE_META: dict[str, dict[str, str]] = {
    "evidence/media/source_audio_spectrogram_0-4k.png": {
        "kind": "image/png",
        "source": "data/extracted/archives/this_serves_no_purpose/this serves no purpose/для спектограммы.mp3",
        "producer": "scripts/audio_spectrograms.py",
        "description": "Полная спектрограмма 0–142 с (0–4 кГц) звука исходного видео; видны 12 числовых меток в порядке появления, включая две «10».",
    },
    "evidence/media/source_audio_spectrogram_start_0-12s.png": {
        "kind": "image/png",
        "source": "data/extracted/archives/this_serves_no_purpose/this serves no purpose/для спектограммы.mp3",
        "producer": "scripts/audio_spectrograms.py",
        "description": "Первые 12 с (0–4 кГц): всплески морзе-кода на 1 кГц примерно на 3–9 с (YOUTUBE.COM/WATCH?V=).",
    },
    "evidence/media/source_audio_spectrogram_126-142s_16k.png": {
        "kind": "image/png",
        "source": "data/extracted/archives/this_serves_no_purpose/this serves no purpose/для спектограммы.mp3",
        "producer": "scripts/audio_spectrograms.py",
        "description": "126–142 с, полоса 0–16 кГц: гигантская финальная «6» примерно на 139,4–141,8 с.",
    },
    "evidence/media/source_audio_spectrogram_end_126-142s.png": {
        "kind": "image/png",
        "source": "data/extracted/archives/this_serves_no_purpose/this serves no purpose/для спектограммы.mp3",
        "producer": "scripts/audio_spectrograms.py",
        "description": "126–142 с (0–1200 Гц): вторая «10» заканчивается примерно на 130 с.",
    },
    "evidence/media/source_audio_spectrogram_128-135s_fullband.png": {
        "kind": "image/png",
        "source": "data/extracted/archives/this_serves_no_purpose/this serves no purpose/для спектограммы.mp3",
        "producer": "scripts/audio_spectrograms.py",
        "description": "128–135 с (0–6 кГц): область после второй «10»; новых цифр не появляется.",
    },
    "evidence/media/source_audio_spectrogram_0-4s_fullband.png": {
        "kind": "image/png",
        "source": "data/extracted/archives/this_serves_no_purpose/this serves no purpose/для спектограммы.mp3",
        "producer": "scripts/audio_spectrograms.py (более ранний рендер, сохранён в evidence/)",
        "description": "Первые 4 с звука исходного видео в полной полосе (сохранено из раннего рендера).",
    },
    "evidence/media/source_audio_spectrogram_9_18-28s.png": {
        "kind": "image/png",
        "source": "data/extracted/archives/this_serves_no_purpose/this serves no purpose/для спектограммы.mp3",
        "producer": "ручная диагностическая отрисовка (сохранена в evidence/)",
        "description": "Диагностический вид 18–28 с возле метки «9» и позиций первых букв.",
    },
    "evidence/media/source_audio_spectrogram_134-142s_fullband.png": {
        "kind": "image/png",
        "source": "data/extracted/archives/this_serves_no_purpose/this serves no purpose/для спектограммы.mp3",
        "producer": "ручная диагностическая отрисовка (сохранена в evidence/)",
        "description": "Вид 134–142 с в полной полосе: финальная гигантская «6».",
    },
    "evidence/media/source_audio_spectrogram_end_channels_125-142s.png": {
        "kind": "image/png",
        "source": "data/extracted/archives/this_serves_no_purpose/this serves no purpose/для спектограммы.mp3",
        "producer": "ручная диагностическая отрисовка (сохранена в evidence/)",
        "description": "Сравнение левого и правого каналов на участке 125–142 с.",
    },
    "evidence/media/o0o_wav_spectrogram_text_42-68s.png": {
        "kind": "image/png",
        "source": "data/extracted/chat_exports/ChatExport_2026-12-17/files/o0o.wav",
        "producer": "scripts/audio_spectrograms.py",
        "description": "Спектрограмма 42–68 с (0,5–6 кГц) файла o0o.wav с текстом на спектрограмме «K24 L24 K26».",
    },
    "evidence/media/chat_audio_spectrograms_0-8k.png": {
        "kind": "image/png",
        "source": "data/extracted/chat_exports/ChatExport_2026-12-17/files/ (аудиовложения чата 0 0.wav, 2 0 0 6 ...wav, o0o.wav)",
        "producer": "ручная диагностическая отрисовка (сохранена в evidence/)",
        "description": "Сводная диагностическая спектрограмма 0–8 кГц для WAV-вложений из чата.",
    },
    "evidence/tables/video_metadata.csv": {
        "kind": "table/csv",
        "source": "data/generated/video/video_metadata.json",
        "producer": "scripts/video_metadata.py",
        "description": "Табличный экспорт проверенных видеофайлов: размеры, длительность, число срабатываний SEI UUID/полезной нагрузки.",
    },
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_manifest() -> list[dict[str, str]]:
    with MANIFEST.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def related_documents(filename: str) -> str:
    for fragment, docs in RELATED:
        if fragment.lower() in filename.lower():
            return docs
    return ""


def build_file_manifest(rows: list[dict[str, str]]) -> None:
    CATALOG.mkdir(parents=True, exist_ok=True)
    destination = CATALOG / "FILE_MANIFEST.csv"
    columns = [
        "id",
        "filename",
        "source_archive",
        "path",
        "type",
        "size_bytes",
        "sha256",
        "description",
        "related_documents",
    ]
    with destination.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        for row in rows:
            description = row.get("notes", "")
            if row.get("duplicate_group"):
                description = (description + "; " if description else "") + row["duplicate_group"]
            writer.writerow(
                {
                    "id": row["id"],
                    "filename": row["original_filename"],
                    "source_archive": row["source_archive"],
                    "path": row["working_path"],
                    "type": row["file_type"],
                    "size_bytes": row["size_bytes"],
                    "sha256": row["sha256"],
                    "description": description,
                    "related_documents": related_documents(row["original_filename"]),
                }
            )
    shutil.copyfile(SHA_SUMS, CATALOG / "SHA256SUMS.txt")


def _human_bytes(value: int) -> str:
    return f"{value:,}"


def _spaced_int(value: int) -> str:
    return f"{value:,}".replace(",", " ")


def build_archives_md(rows: list[dict[str, str]]) -> None:
    by_path = {row["working_path"]: row for row in rows}

    def extracted_stats(source_archive: str) -> tuple[int, int]:
        subset = [r for r in rows if r["source_archive"] == source_archive]
        return len(subset), sum(int(r["size_bytes"]) for r in subset)

    raw_specs = [
        ("ChatExport_2026-12-17.rar", "incoming/ChatExport_2026-12-17.rar", "ChatExport_2026-12-17.rar", "RAR (экспорт чата Telegram)"),
        ("ChatExport_2026-12-18.rar", "incoming/ChatExport_2026-12-18.rar", "ChatExport_2026-12-18.rar", "RAR (экспорт чата Telegram)"),
        ("Archive.zip", "data/extracted/chat_exports/ChatExport_2026-12-17/files/Archive.zip", "Archive.zip", "ZIP (фанатский архив, передан в чате; также распакован)"),
        ("kriper2004-0-0.zip", "data/extracted/archives/Archive/kriper2004-0-0.zip", "kriper2004-0-0.zip (вложен в Archive.zip)", "ZIP, вложенный в Archive.zip"),
        ("kriper-report.zip", "data/extracted/chat_exports/ChatExport_2026-12-17/files/kriper-report.zip", "kriper-report.zip", "ZIP (фанатский отчёт, 16 дек. 2026)"),
        ("this serves no purpose.zip", "data/extracted/chat_exports/ChatExport_2026-12-17/files/this serves no purpose.zip", "this serves no purpose.zip", "ZIP (фанатский архив со скринами RSA, аудио и обзором)"),
        ("ПО САЙТУ.zip", "data/extracted/chat_exports/ChatExport_2026-12-17/files/ПО САЙТУ.zip", "ПО САЙТУ.zip", "ZIP (снимки сайта Framer, 17 дек. 2026)"),
    ]
    lines = [
        "# Инвентарь архивов",
        "",
        "Статус: только инвентарные факты (**CONFIRMED** по `data/MANIFEST.csv`, SHA-256 можно пересчитать).",
        "",
        "Сами архивы остаются там, где были получены или распакованы; ничего не перепаковывалось.",
        f"`data/MANIFEST.csv` — канонический полный манифест (строк: {_spaced_int(len(rows))}); `catalog/FILE_MANIFEST.csv` —",
        "нормализованная копия в требуемом для архива формате.",
        "",
        "## 1. Основные архивы",
        "",
        "| Архив | Контейнер | Байт | SHA-256 | Строк манифеста с этим `source_archive` | Распаковано, байт | Примечание |",
        "|---|---|---:|---|---:|---:|---|",
    ]
    for label, rel_path, source_key, note in raw_specs:
        row = by_path.get(rel_path)
        if row is None:
            row = next(
                (r for r in rows if r["original_filename"] == label and r["file_type"] in ("zip", "rar")),
                None,
            )
        if row is None:
            continue
        count, total = extracted_stats(source_key)
        lines.append(
            f"| `{label}` | {note} | {_human_bytes(int(row['size_bytes']))} | `{row['sha256']}` | "
            f"{count} | {_human_bytes(total)} | `{rel_path}` |"
        )

    lines += [
        "",
        "Примечания:",
        "",
        "- `ChatExport_2026-12-17.rar` и `ChatExport_2026-12-18.rar` существуют дважды (в `incoming/` и копиями",
        "  в `data/raw/archives/`); обе копии перечислены в `data/MANIFEST.csv` с одинаковым SHA-256.",
        "- `Archive.zip`, `kriper-report.zip`, `this serves no purpose.zip` и `ПО САЙТУ.zip` получены как",
        "  вложения Telegram в `ChatExport_2026-12-17` и распакованы в `data/extracted/archives/`.",
        "- `kriper2004-0-0.zip` найден внутри `Archive.zip` и распакован в",
        "  `data/extracted/archives/kriper2004-0-0/` (27 файлов).",
        "- Все архивоподобные файлы манифеста (`file_type` zip/rar): см. таблицу ниже.",
        "",
        "## 2. Все строки zip/rar, записанные в манифесте",
        "",
        "| ID | Файл | Тип | Байт | SHA-256 | Расположение |",
        "|---|---|---|---:|---|---|",
    ]
    for row in rows:
        if row["file_type"] in ("zip", "rar"):
            lines.append(
                f"| {row['id']} | `{row['original_filename']}` | {row['file_type']} | "
                f"{_human_bytes(int(row['size_bytes']))} | `{row['sha256']}` | `{row['working_path']}` |"
            )
    lines.append("")
    (CATALOG / "ARCHIVES.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")


def build_attachments_md() -> None:
    lines = [
        "# Вложения чата",
        "",
        "Механическая статистика по двум экспортам Telegram Desktop",
        "(`data/extracted/chat_exports/*/result.json`). Имена авторов здесь не воспроизводятся.",
        "",
    ]
    for export in ("ChatExport_2026-12-17", "ChatExport_2026-12-18"):
        data = json.loads((ROOT / "data/extracted/chat_exports" / export / "result.json").read_text(encoding="utf-8"))
        messages = data.get("messages", [])
        photos = [m for m in messages if m.get("photo")]
        files = [m for m in messages if m.get("file")]
        with_attachment = [m for m in messages if m.get("photo") or m.get("file")]
        media_types = Counter(m.get("media_type") for m in messages if m.get("media_type"))
        missing = [m for m in files if "File not included" in str(m.get("file", ""))]
        concrete_files = [m for m in files if "File not included" not in str(m.get("file", ""))]
        mimes = Counter(m.get("mime_type") for m in concrete_files if m.get("mime_type"))
        exts = Counter(Path(str(m.get("file_name") or m.get("file") or "")).suffix.lower() for m in concrete_files)
        lines += [
            f"## {export}",
            "",
            "| Показатель | Значение |",
            "|---|---:|",
            f"| Сообщений | {len(messages):,} |",
            f"| Сообщений с фото или файлом | {len(with_attachment):,} |",
            f"| Сообщений с фото | {len(photos):,} |",
            f"| Сообщений с файлами | {len(files):,} |",
            f"| Файлов присутствует | {len(concrete_files):,} |",
            f"| Заполнителей файлов (литерал «File not included») | {len(missing):,} |",
            "",
            "Типы медиа (сообщения): " + (", ".join(f"`{k}` {v}" for k, v in media_types.most_common()) or "нет"),
            "",
            "Расширения конкретных файлов: " + (", ".join(f"`{k or '(нет)'}` {v}" for k, v in exts.most_common()) or "нет"),
            "",
            "MIME-типы (конкретные файлы): " + (", ".join(f"`{k}` {v}" for k, v in mimes.most_common()) or "нет"),
            "",
        ]
    lines += [
        "## Примечание о приватности",
        "",
        "Здесь воспроизводятся только сводные счётчики и распределения по расширениям/MIME. ID",
        "отдельных сообщений, имена файлов, подписи и авторы остаются в локальных экспортах чата в",
        "`data/extracted/chat_exports/` и исключены из Git; см. `docs/methodology.md`",
        "и `.gitignore`.",
        "",
    ]
    (CATALOG / "ATTACHMENTS.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")


TRACKING_PARAMS = {"si", "is", "pp"}


def strip_tracking(url: str) -> str:
    """Удалить из URL параметры совместного доступа/отслеживания, сохранив остальное.

    Ссылки YouTube с общим доступом (`?si=...`, вариант с опечаткой `?is=...`)
    несут токены конкретного пользователя, которые не нужны для определения
    ресурса и могут указывать на того, кто им поделился. Архивный реестр хранит
    только публичный адрес.
    """
    try:
        parts = urllib.parse.urlsplit(url)
    except ValueError:
        return url
    if not parts.query:
        return url
    query = [
        (key, value)
        for key, value in urllib.parse.parse_qsl(parts.query, keep_blank_values=True)
        if key.lower() not in TRACKING_PARAMS
    ]
    return urllib.parse.urlunsplit(
        (parts.scheme, parts.netloc, parts.path, urllib.parse.urlencode(query), parts.fragment)
    )


def build_chat_links_md() -> None:
    REFERENCES.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, str]] = []
    for export in ("ChatExport_2026-12-17", "ChatExport_2026-12-18"):
        with (ROOT / "data/processed/text" / f"links_{export}.csv").open(encoding="utf-8", newline="") as handle:
            rows.extend(csv.DictReader(handle))
    for row in rows:
        row["url"] = strip_tracking(row["url"])
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        try:
            host = urllib.parse.urlparse(row["url"]).netloc.lower() or "(no host)"
        except ValueError:
            host = "(invalid)"
        grouped[host].append(row)

    lines = [
        "# Все внешние ссылки, найденные в разобранных экспортах чата",
        "",
        "Сгенерировано `scripts/build_catalog.py` из `data/processed/text/links_ChatExport_*.csv`.",
        "Это архивный реестр, а не одобрение: большинство ссылок — предложения посмотреть видео,",
        "мемы или не относящийся к делу материал. Имена авторов намеренно опущены, а параметры",
        "отслеживания YouTube (`si`, `is`, `pp`) удаляются перед дедупликацией.",
        "",
        f"Всего вхождений ссылок: **{len(rows)}**; уникальных URL: **{len({r['url'] for r in rows})}**; хостов: **{len(grouped)}**.",
        "",
        "См. также: [`../references/youtube.md`](../references/youtube.md), [`../references/websites.md`](../references/websites.md),",
        "[`../references/github.md`](../references/github.md), [`../references/reddit.md`](../references/reddit.md),",
        "[`../references/other-sources.md`](../references/other-sources.md).",
        "",
    ]
    for host in sorted(grouped, key=lambda h: (-len(grouped[h]), h)):
        entries = grouped[host]
        unique = sorted({e["url"] for e in entries})
        lines += [f"## {host} ({len(entries)} вхождений, {len(unique)} уникальных URL)", ""]
        for url in unique:
            refs = sorted({f"{e['export'].replace('ChatExport_', '')}:{e['message_id']}" for e in entries if e["url"] == url})
            lines.append(f"- <{url}> — чат {', '.join(refs[:8])}" + (" …" if len(refs) > 8 else ""))
        lines.append("")
    (REFERENCES / "chat-links.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")


def build_evidence_registry() -> None:
    actual = {
        p.relative_to(ROOT).as_posix()
        for p in EVIDENCE.rglob("*")
        if p.is_file() and p.name not in {"REGISTRY.md", "registry.json"}
    }
    missing_meta = sorted(actual - set(EVIDENCE_META))
    missing_files = sorted(set(EVIDENCE_META) - actual)
    if missing_meta or missing_files:
        raise SystemExit(f"несоответствие метаданных evidence: missing_meta={missing_meta} missing_files={missing_files}")

    entries: list[dict[str, Any]] = []
    for rel in sorted(actual):
        path = ROOT / rel
        meta = EVIDENCE_META[rel]
        entries.append(
            {
                "path": rel,
                "bytes": path.stat().st_size,
                "sha256": sha256_file(path),
                "kind": meta["kind"],
                "source": meta["source"],
                "producer": meta["producer"],
                "description": meta["description"],
            }
        )
    registry = {
        "description": "Реестр SHA-256 всех файлов в evidence/. Сгенерирован механически скриптом scripts/build_catalog.py.",
        "file_count": len(entries),
        "total_bytes": sum(e["bytes"] for e in entries),
        "files": entries,
    }
    (EVIDENCE / "registry.json").write_text(
        json.dumps(registry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n"
    )

    lines = [
        "# Реестр доказательств",
        "",
        "Сгенерировано механически скриптом `scripts/build_catalog.py`. Каждый файл в `evidence/` указан",
        "с размером и SHA-256. Описания фиксируют, что показывает артефакт; интерпретации находятся в",
        "`research/` и `investigation/`.",
        "",
        f"Файлов: **{len(entries)}**; общий размер: **{sum(e['bytes'] for e in entries):,} байт**.",
        "",
        "| Файл доказательства | Байт | SHA-256 | Источник / производитель | Что фиксирует |",
        "|---|---:|---|---|---|",
    ]
    for e in entries:
        rel = e["path"].replace("evidence/", "", 1)
        lines.append(
            f"| [`{rel}`](../{e['path']}) | {e['bytes']:,} | `{e['sha256']}` | "
            f"`{e['source']}` via `{e['producer']}` | {e['description']} |"
        )
    lines += [
        "",
        "Машиночитаемая копия: [`registry.json`](registry.json).",
        "",
    ]
    (EVIDENCE / "REGISTRY.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")


def load_hypotheses() -> list[dict[str, Any]]:
    data = json.loads((HYPOTHESES / "registry.json").read_text(encoding="utf-8"))
    items = data["hypotheses"] if isinstance(data, dict) else data
    seen: set[str] = set()
    for item in items:
        for key in ("id", "title", "status", "summary", "evidence", "sources"):
            if key not in item:
                raise SystemExit(f"у гипотезы {item.get('id')} нет поля {key!r}")
        if item["status"] not in ALLOWED_STATUSES:
            raise SystemExit(f"у гипотезы {item['id']} недопустимый статус {item['status']!r}")
        if item["id"] in seen:
            raise SystemExit(f"повторяющийся id гипотезы {item['id']}")
        seen.add(item["id"])
    return items


def render_hypotheses() -> None:
    items = load_hypotheses()
    CATALOG.mkdir(parents=True, exist_ok=True)
    counts = Counter(item["status"] for item in items)

    legend = [
        "Легенда статусов: **CONFIRMED** — подтверждено (воспроизведено по первичным данным);",
        "**STRONGLY_SUPPORTED** — сильно подтверждается (несколько независимых подтверждений);",
        "**PROBABLE** — вероятно; **HYPOTHESIS** — гипотеза (предложено, не проверено);",
        "**UNVERIFIED** — не проверено (утверждается в чате или внешнем источнике, но не проверено",
        "или не имеет доказательств); **DISPROVEN** — опровергнуто (проверено и противоречит данным",
        "в указанных границах); **INCONCLUSIVE** — неоднозначный результат; **NOT_TESTED** — не тестировалось.",
        "",
        f"Всего записей: **{len(items)}**. Счётчики: "
        + ", ".join(f"{status} {counts.get(status, 0)}" for status in ALLOWED_STATUSES)
        + ".",
        "",
    ]

    table = ["| ID | Статус | Гипотеза | Краткое содержание |", "|---|---|---|---|"]
    for item in items:
        table.append(
            f"| {item['id']} | **{item['status']}** | {item['title']} | {item['summary']} |"
        )
    table.append("")

    catalog_lines = [
        "# Известные гипотезы и их статусы",
        "",
        "Сгенерировано `scripts/build_catalog.py` из [`hypotheses/registry.json`](../hypotheses/registry.json).",
        "Эта страница — компактный реестр; аннотированная версия со ссылками на доказательства и",
        "источники находится в [`hypotheses/README.md`](../hypotheses/README.md).",
        "",
        *legend,
        *table,
    ]
    (CATALOG / "KNOWN_HYPOTHESES.md").write_text(
        "\n".join(catalog_lines).rstrip() + "\n", encoding="utf-8", newline="\n"
    )

    detail = [
        "# Реестр гипотез",
        "",
        "Сгенерировано `scripts/build_catalog.py` из [`registry.json`](registry.json).",
        "Компактная таблица также доступна в [`catalog/KNOWN_HYPOTHESES.md`](../catalog/KNOWN_HYPOTHESES.md).",
        "",
        *legend,
        "| ID | Статус | Гипотеза |",
        "|---|---|---|",
    ]
    for item in items:
        detail.append(f"| {item['id']} | **{item['status']}** | {item['title']} |")
    detail.append("")
    for item in items:
        detail.append(f"## {item['id']}")
        detail.append("")
        detail.append(f"**{item['title']}** — **{item['status']}**")
        detail.append("")
        detail.append(item["summary"])
        detail.append("")
        if item.get("evidence"):
            detail.append("Доказательства и связанные файлы:")
            detail.append("")
            for ev in item["evidence"]:
                detail.append(f"- {ev}")
            detail.append("")
        if item.get("sources"):
            detail.append("Источники:")
            detail.append("")
            for src in item["sources"]:
                detail.append(f"- {src}")
            detail.append("")
        if item.get("notes"):
            detail.append(f"Примечания: {item['notes']}")
            detail.append("")
    (HYPOTHESES / "README.md").write_text(
        "\n".join(detail).rstrip() + "\n", encoding="utf-8", newline="\n"
    )


def _load_json(path: Path) -> dict[str, Any]:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}


def _first_heading(path: Path) -> str:
    try:
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("# "):
                return line[2:].strip()
    except OSError:
        pass
    return ""


def _status_mentions(text: str) -> str:
    counts = Counter(re.findall(r"\*\*(" + "|".join(ALLOWED_STATUSES) + r")\*\*", text))
    if not counts:
        return "—"
    return ", ".join(f"{status} {counts[status]}" for status in ALLOWED_STATUSES if counts[status])


def build_content_index() -> None:
    """Перечислить каждый человекочитаемый документ с заголовком и метками статуса."""
    groups: dict[str, list[Path]] = {
        "Корень": [ROOT / "README.md", ROOT / "AGENTS.md", ROOT / "CONTRIBUTING.md", ROOT / "CHANGELOG.md"],
        "docs": sorted((ROOT / "docs").glob("*.md")) if (ROOT / "docs").is_dir() else [],
        "investigation": sorted((ROOT / "investigation").rglob("*.md")) if (ROOT / "investigation").is_dir() else [],
        "archive": sorted((ROOT / "archive").rglob("*.md")) if (ROOT / "archive").is_dir() else [],
        "media": sorted((ROOT / "media").rglob("*.md")) if (ROOT / "media").is_dir() else [],
        "tools": sorted((ROOT / "tools").rglob("*.md")) if (ROOT / "tools").is_dir() else [],
        "references": sorted((ROOT / "references").rglob("*.md")) if (ROOT / "references").is_dir() else [],
        "reports": sorted((ROOT / "reports").rglob("*.md")) if (ROOT / "reports").is_dir() else [],
        "research": sorted((ROOT / "research").rglob("*.md")) if (ROOT / "research").is_dir() else [],
        "evidence": [ROOT / "evidence" / "REGISTRY.md"],
        "catalog": sorted((ROOT / "catalog").glob("*.md")) if (ROOT / "catalog").is_dir() else [],
        "hypotheses": [ROOT / "hypotheses" / "README.md"],
    }

    sections: list[tuple[str, list[Path]]] = []
    for group, paths in groups.items():
        existing = [p for p in paths if p.is_file() and p.name != "CONTENT_INDEX.md"]
        if existing:
            sections.append((group, existing))
    total = sum(len(paths) for _, paths in sections)

    lines = [
        "# Индекс документов",
        "",
        "Сгенерировано `scripts/build_catalog.py`. Каждый человекочитаемый документ архива указан",
        "со своим первым заголовком и числом явных меток `**STATUS**` в тексте.",
        "Счётчики меток — это упоминания меток, а не число утверждений; авторитетный реестр",
        "утверждений — [`hypotheses/registry.json`](../hypotheses/registry.json).",
        "",
        "Машиночитаемые реестры: [`FILE_MANIFEST.csv`](FILE_MANIFEST.csv),",
        "[`SHA256SUMS.txt`](SHA256SUMS.txt), [`ARCHIVES.md`](ARCHIVES.md),",
        "[`ATTACHMENTS.md`](ATTACHMENTS.md), [`SOURCES.md`](SOURCES.md),",
        "[`INVESTIGATION_STATUS.md`](INVESTIGATION_STATUS.md),",
        "[`PREVIOUS_ATTEMPTS.md`](PREVIOUS_ATTEMPTS.md),",
        "[`KNOWN_HYPOTHESES.md`](KNOWN_HYPOTHESES.md).",
        "",
        f"Проиндексировано документов: **{total}**.",
        "",
    ]
    for group, existing in sections:
        lines += [
            f"## {group}",
            "",
            "| Документ | Заголовок | Метки статуса | Байт |",
            "|---|---|---|---:|",
        ]
        for path in existing:
            rel = path.relative_to(ROOT).as_posix()
            text = path.read_text(encoding="utf-8", errors="replace")
            lines.append(
                f"| [`{rel}`](../{rel}) | {_first_heading(path)} | {_status_mentions(text)} | "
                f"{path.stat().st_size:,} |"
            )
        lines.append("")
    (CATALOG / "CONTENT_INDEX.md").write_text(
        "\n".join(lines).rstrip() + "\n", encoding="utf-8", newline="\n"
    )


def build_sources_md() -> None:
    """Реестр источников, собранный из манифеста и реестра гипотез."""
    rows = load_manifest()
    by_source: Counter[str] = Counter(row.get("source_archive", "") or "(none)" for row in rows)
    bytes_by_source: Counter[str] = Counter()
    for row in rows:
        bytes_by_source[row.get("source_archive", "") or "(none)"] += int(row["size_bytes"])

    items = load_hypotheses()
    urls: set[str] = set()
    for item in items:
        for src in item.get("sources", []):
            if src.startswith(("http://", "https://")):
                urls.add(src)

    lines = [
        "# Реестр источников",
        "",
        "Сгенерировано `scripts/build_catalog.py` из `data/MANIFEST.csv` и",
        "`hypotheses/registry.json`. Он перечисляет, откуда взялись архивные байты и на какие",
        "внешние URL ссылаются зарегистрированные утверждения. Метки статуса относятся к отдельным",
        "утверждениям, а не к этой странице; см. [`KNOWN_HYPOTHESES.md`](KNOWN_HYPOTHESES.md).",
        "",
        "## Локальные каталоги",
        "",
        "| Корень | Файлов на диске | Роль |",
        "|---|---:|---|",
    ]
    roles = {
        "incoming/": "Полученные оригиналы (неизменяемые; исключены из Git из-за размера и приватности).",
        "data/raw/": "Побайтно идентичные рабочие копии оригиналов.",
        "data/extracted/": "Распакованные экспорты чата и фанатские архивы (рабочие копии; исключены из Git).",
        "data/processed/": "Производные текстовые и видеоизвлечения, созданные инструментами (исключены из Git).",
        "data/generated/": "Небольшие сгенерированные JSON-факты, включённые в Git.",
        "evidence/": "Отобранные доказательные изображения и таблицы с хешами в `evidence/registry.json`.",
        "hypotheses/": "Реестр утверждений (`registry.json`) и отрендеренный `README.md`.",
        "research/": "Подробные исследовательские заметки по RSA и аудио.",
        "reports/": "Финальный отчёт, сгенерированная сводка этого реестра и индекс исторических отчётов.",
      }
    for root_name, role in roles.items():
        base = ROOT / root_name.rstrip("/")
        count = sum(1 for p in base.rglob("*") if p.is_file()) if base.is_dir() else 0
        lines.append(f"| `{root_name}` | {count:,} | {role} |")

    lines += [
        "",
        "## Строки манифеста по `source_archive`",
        "",
        "| Исходный архив / происхождение | Строк | Байт |",
        "|---|---:|---:|",
    ]
    for source, count in sorted(by_source.items(), key=lambda kv: (-kv[1], kv[0])):
        lines.append(f"| `{source}` | {count:,} | {bytes_by_source[source]:,} |")

    lines += [
        "",
        "## Внешние URL, цитируемые в `hypotheses/registry.json`",
        "",
        f"Различных URL: **{len(urls)}**. Первичные источники — шесть страниц цепочки и",
        "`LXYMa45krME`; ссылки сообщества и вторичные источники служат доказательством только там,",
        "где связанное утверждение помечено **STRONGLY_SUPPORTED** или **UNVERIFIED**. Отобранные",
        "заметки находятся в [`references/`](../references/youtube.md).",
        "",
    ]
    for url in sorted(urls):
        lines.append(f"- <{url}>")

    lines += [
        "",
        "## Опорные точки воспроизведения",
        "",
        "- SHA-256 модуля RSA `n`: `9d6a12b5fa8c4f60261096d24deb26bf29191e36905795cf251327aacea8f9b5`",
        "- SHA-256 SPKI DER RSA: `7c51d196ffd32b4dd3501e371c626cbb217816b6607aa4b368dcebeb85ecc9aa`",
        "- SHA-256 шифртекста RSA: `309344fc892691654e453e48250a45163d44a100138e6c47669dd9b9fea3570e`",
        "- RFC 8017 (RSAES-OAEP): <https://www.rfc-editor.org/rfc/rfc8017>",
        "- Запись FactorDB: <http://factordb.com/index.php?id=1100000016314075127>",
        "",
        "Отобранные реестры источников: [`references/youtube.md`](../references/youtube.md),",
        "[`references/websites.md`](../references/websites.md), [`references/github.md`](../references/github.md),",
        "[`references/reddit.md`](../references/reddit.md), [`references/other-sources.md`](../references/other-sources.md),",
        "[`references/chat-links.md`](../references/chat-links.md).",
        "",
    ]
    (CATALOG / "SOURCES.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")


def build_investigation_status() -> None:
    """Одностраничная панель состояния из реестров и сгенерированных данных."""
    items = load_hypotheses()
    counts = Counter(item["status"] for item in items)
    info = _load_json(ROOT / "data/generated/rsa/info.json")
    bounded = _load_json(ROOT / "data/generated/rsa/bounded_attacks.json")
    audit = _load_json(ROOT / "data/generated/rsa/audit.json")
    video = _load_json(ROOT / "data/generated/video/video_metadata.json")
    chat = _load_json(ROOT / "data/processed/text/chat_summary.json")

    files = video.get("files", []) if isinstance(video, dict) else []
    sei_hits = video.get("sei_hits", []) if isinstance(video, dict) else []
    hit_files = Counter(hit.get("file", "") for hit in sei_hits if isinstance(hit, dict))
    conclusion = bounded.get("conclusion", {}) if isinstance(bounded, dict) else {}
    rsa_conclusion = audit.get("conclusion", {}) if isinstance(audit, dict) else {}

    lines = [
        "# Статус расследования",
        "",
        "Сгенерировано `scripts/build_catalog.py` по реестру гипотез и сгенерированным данным",
        "RSA/видео/чата. Это панель состояния, а не новый анализ.",
        "",
        "## Общий статус",
        "",
        "**Цепочка из шести видео — CONFIRMED. Финальный блок RSA-1024 — UNRESOLVED: ни множитель,",
        "ни закрытый ключ, ни открытый текст не восстановлены.** Архив фиксирует проверенный маршрут",
        "и открытую финальную головоломку, а не решённый шифр.",
        "",
        "## Матрица статусов",
        "",
        "| Область | Статус | Основание |",
        "|---|---|---|",
        "| Цепочка из шести видео и пять переходов | **CONFIRMED** | Все шесть страниц открываются, один канал, unlisted; выводы воспроизводят следующую страницу. |",
        "| Механика головоломок исходных видео | **STRONGLY_SUPPORTED** | Аудио- и визуальные элементы воспроизведены; часть правил сопоставления зависит от предыдущего лога и разбора Nyeki. |",
        "| Открытый ключ и шифртекст RSA | **CONFIRMED** | 1024-битный `n`, `e=65537`, 128-байтный шифртекст; хеши зафиксированы. |",
        "| Открытый текст / закрытый ключ RSA | **UNRESOLVED** | Множитель, закрытый ключ, seed или открытый текст не найдены; ограниченные атаки отрицательны. |",
        "| Стеганография в медиа (финальная фраза, аудио) | **INCONCLUSIVE** | Проверенные признаки объясняются сжатием или музыкой; устойчивого скрытого сообщения нет. |",
        "| UUID SEI / десятичная полезная нагрузка | **UNVERIFIED** | Байты подтверждены; назначение и трактовка метки времени — интерпретации. |",
        "| Наводки Framer / Larper / 11930 | **UNVERIFIED** | Внешний, самореферентный или сообщённый сообществом материал; доказанной связи с открытым текстом RSA нет. |",
        "",
        "## Счётчики гипотез",
        "",
        "| Статус | Количество |",
        "|---|---:|",
    ]
    for status in ALLOWED_STATUSES:
        lines.append(f"| {status} | {counts.get(status, 0)} |")
    lines += [
        f"| **Всего** | **{len(items)}** |",
        "",
        "Полный реестр: [`hypotheses/README.md`](../hypotheses/README.md) и",
        "[`catalog/KNOWN_HYPOTHESES.md`](KNOWN_HYPOTHESES.md).",
        "",
        "## Снимок RSA",
        "",
        f"- Биты `n`: **{info.get('n_bits', 'unknown')}**; `e`: **{info.get('e', 'unknown')}**.",
        f"- Байт шифртекста: **{info.get('c_bytes', 'unknown')}**; SHA-256 шифртекста: `{info.get('c_sha256', 'unknown')}`.",
        f"- Ограниченный набор: найдено множителей **{conclusion.get('factors_found')}**, закрытый ключ **{conclusion.get('private_key_recovered')}**, открытый текст **{conclusion.get('plaintext_recovered')}**.",
        f"- Быстрый аудит CLI: найдено множителей **{rsa_conclusion.get('factors_found')}**, закрытый ключ **{rsa_conclusion.get('private_key_recovered')}**, открытый текст **{rsa_conclusion.get('plaintext_recovered')}**.",
        "- Досье: [`investigation/rsa/README.md`](../investigation/rsa/README.md); попытки: [`catalog/PREVIOUS_ATTEMPTS.md`](PREVIOUS_ATTEMPTS.md).",
        "",
        "## Снимок видео / SEI",
        "",
        f"- Проверено видеофайлов: **{len(files)}**; записей о срабатываниях SEI: **{len(sei_hits)}**.",
        "- Файлы со срабатываниями SEI:",
        "",
        "| Файл | Срабатываний |",
        "|---|---:|",
    ]
    for path, count in hit_files.most_common():
        lines.append(f"| `{path}` | {count} |")
    lines += [
        "",
        f"- UUID SEI: `{video.get('sei', {}).get('uuid', 'unknown')}`.",
        f"- Полезная нагрузка SEI: `{video.get('sei', {}).get('payload_ascii_nul_terminated', 'unknown')}`.",
        f"- Статус интерпретации: {video.get('sei', {}).get('status', 'unknown')}.",
        "- Метаданные: [`data/generated/video/video_metadata.json`](../data/generated/video/video_metadata.json).",
        "",
        "## Экспорты чата",
        "",
        "| Экспорт | Сообщений | С текстом | Ссылок | Вложений |",
        "|---|---:|---:|---:|---:|",
    ]
    for name, value in chat.items():
        lines.append(
            f"| `{name}` | {value.get('messages')} | {value.get('with_text')} | "
            f"{value.get('links')} | {value.get('attachments')} |"
        )
    lines += [
        "",
        "Вложения чата не публикуются; зарегистрированы только сводные счётчики и хеши.",
        "",
        "## Открытые вопросы",
        "",
        "- Открытый текст RSA-1024 и закрытый ключ.",
        "- Какая-либо подтверждённая седьмая ссылка или продолжение после «конец».",
        "- Принадлежность и связь сайта Framer, «Лгунья», Larper и наводки 11930.",
        "- Исчерпывающая проверка стеганографии во всех полосах аудио/видео и во всех 213 аудиодорожках Framer.",
        "",
        "См. [`docs/investigation-status.md`](../docs/investigation-status.md) и",
        "[`investigation/overview/unresolved-parts.md`](../investigation/overview/unresolved-parts.md).",
        "",
    ]
    (CATALOG / "INVESTIGATION_STATUS.md").write_text(
        "\n".join(lines), encoding="utf-8", newline="\n"
    )


def build_previous_attempts() -> None:
    """Реестр отрицательных, неоднозначных и непроверенных попыток."""
    items = load_hypotheses()
    rows = load_manifest()
    bounded = _load_json(ROOT / "data/generated/rsa/bounded_attacks.json")
    attacks = bounded.get("attacks", {}) if isinstance(bounded, dict) else {}

    lines = [
        "# Предыдущие попытки и отрицательные результаты",
        "",
        "Сгенерировано `scripts/build_catalog.py` из [`hypotheses/registry.json`](../hypotheses/registry.json)",
        "и [`data/generated/rsa/bounded_attacks.json`](../data/generated/rsa/bounded_attacks.json).",
        "Отрицательный результат означает **только** то, что названный метод ничего не нашёл в",
        "зафиксированных границах. Это не доказательство отсутствия решения.",
        "",
        "## Итоги гипотез",
        "",
        "| ID | Статус | Попытка / утверждение | Результат |",
        "|---|---|---|---|",
    ]
    for item in items:
        lines.append(
            f"| {item['id']} | **{item['status']}** | {item['title']} | {item['summary']} |"
        )
    lines += [
        "",
        "## Ограниченный набор атак на RSA (18.12.2026)",
        "",
        "| Атака | Граница | Результат |",
        "|---|---|---|",
    ]
    trial = attacks.get("trial_division", {})
    if trial:
        lines.append(
            f"| Пробное деление | все целые ≤ {trial.get('limit'):,} | множитель не найден |"
        )
    fermat = attacks.get("fermat_10m", {})
    if fermat:
        lines.append(
            f"| Ферма | {fermat.get('limit'):,} итераций | множитель не найден |"
        )
    if attacks.get("wiener"):
        lines.append("| Винер | полная цепная дробь | малого d нет |")
    for entry in attacks.get("brent_rho", []):
        lines.append(
            f"| Брент–Поллард rho (seed {entry.get('seed')}) | {entry.get('iterations'):,} итераций | множитель не найден |"
        )
    ecm_small = attacks.get("ecm_small", {})
    if ecm_small:
        lines.append(
            f"| ECM малый | кривых: {ecm_small.get('curves_done')}, B1={ecm_small.get('b1'):,}, B2={ecm_small.get('b2'):,} | множитель не найден |"
        )
    ecm_medium = attacks.get("ecm_medium", {})
    if ecm_medium:
        lines.append(
            f"| ECM средний | кривых: {ecm_medium.get('curves_done')}, B1={ecm_medium.get('b1'):,}, B2={ecm_medium.get('b2'):,} | множитель не найден |"
        )
    roca = attacks.get("roca", {})
    if roca:
        lines.append(
            f"| Быстрый отпечаток ROCA | простых: {roca.get('primes_checked')} | не уязвим к ROCA (не прошёл на {len(roca.get('failed_primes', []))} простых) |"
        )
    if attacks.get("perfect_power"):
        lines.append(
            f"| Совершенная степень | `gmpy2.is_power(n)` | {attacks['perfect_power'].get('is_power')} |"
        )
    lines += [
        "",
        "Также отрицательны в указанных границах: 2 070 кодирований OAEP с известными seed/сообщениями,",
        "19 догадок для «сырого» RSA, проверки НОД по корпусу и сотни кандидатных YouTube ID. См.",
        "[`research/rsa/attacks.md`](../research/rsa/attacks.md) для точных границ и предыдущий лог",
        "для списков кандидатов.",
        "",
        "## Не тестировалось",
        "",
        "- NFS/GNFS или любая общая факторизация 1024-битного числа в большом объёме.",
        "- Неограниченные p−1 / p+1, ECM за пределами записанных кривых или неизвестные слабости RNG.",
        "- Все звуковые полосы каждого файла всеми стеганографическими методами.",
        f"- Внешний или приватный материал, отсутствующий в инвентаре (файлов: {_spaced_int(len(rows))}).",
        "",
        "## Воспроизведение",
        "",
        "```powershell",
        "python scripts\\rsa_bounded_attacks.py    # ~13 мин; перезаписывает bounded_attacks.json",
        "python -m arglab rsa audit --fermat 1000000 --pm1 100000 --network",
        "```",
        "",
        "Набор никогда не записывает закрытый ключ и не заявляет о расшифровке.",
        "",
    ]
    (CATALOG / "PREVIOUS_ATTEMPTS.md").write_text(
        "\n".join(lines), encoding="utf-8", newline="\n"
    )


def main() -> int:
    rows = load_manifest()
    build_file_manifest(rows)
    build_archives_md(rows)
    build_attachments_md()
    build_chat_links_md()
    build_evidence_registry()
    render_hypotheses()
    build_previous_attempts()
    build_sources_md()
    build_investigation_status()
    build_content_index()
    print(f"строк манифеста: {len(rows)}")
    print("записаны catalog/FILE_MANIFEST.csv, catalog/SHA256SUMS.txt, catalog/ARCHIVES.md, catalog/ATTACHMENTS.md")
    print("записаны references/chat-links.md, evidence/REGISTRY.md, evidence/registry.json")
    print("записаны hypotheses/README.md, catalog/KNOWN_HYPOTHESES.md")
    print("записаны catalog/CONTENT_INDEX.md, catalog/INVESTIGATION_STATUS.md, catalog/PREVIOUS_ATTEMPTS.md, catalog/SOURCES.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
