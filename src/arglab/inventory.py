"""Инвентаризация файлов, хеширование, определение типов и группировка дубликатов.

Инвентаризация намеренно не зависит от остальной части набора: она только
читает байты и пишет CSV. Поэтому её безопасно запускать до любого разбора или
извлечения.
"""

from __future__ import annotations

import csv
import hashlib
import os
import subprocess
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable

from . import paths

CHUNK = 1024 * 1024

# Корни с первичным материалом. ``processed`` и ``generated`` — это выходные
# данные; они намеренно исключены, чтобы манифест не ссылался сам на себя.
DEFAULT_ROOTS = ("incoming", "data/raw", "data/extracted")

ARCHIVE_ROOTS = {
    "data/extracted/chat_exports/ChatExport_2026-12-17": "ChatExport_2026-12-17.rar",
    "data/extracted/chat_exports/ChatExport_2026-12-18": "ChatExport_2026-12-18.rar",
    "data/extracted/archives/Archive": "Archive.zip",
    "data/extracted/archives/kriper-report": "kriper-report.zip",
    "data/extracted/archives/ПО_САЙТУ": "ПО САЙТУ.zip",
    "data/extracted/archives/this_serves_no_purpose": "this serves no purpose.zip",
    "data/extracted/archives/kriper2004-0-0": "kriper2004-0-0.zip (nested in Archive.zip)",
}


def sha256_file(path: Path) -> str:
    """Вернуть SHA-256 файла *path*, не загружая его целиком в память."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(CHUNK), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _head(path: Path, size: int = 32) -> bytes:
    try:
        with path.open("rb") as handle:
            return handle.read(size)
    except OSError:
        return b""


def detect_type(path: Path) -> str:
    """Определить тип медиа/контейнера по сигнатуре, затем по расширению."""
    head = _head(path, 64)
    ext = path.suffix.lower()

    if head.startswith(b"PK\x03\x04"):
        return "zip"
    if head.startswith(b"Rar!\x1a\x07"):
        return "rar"
    if head.startswith(b"7z\xbc\xaf\x27\x1c"):
        return "7z"
    if head.startswith(b"\x89PNG\r\n\x1a\n"):
        return "png"
    if head.startswith(b"\xff\xd8\xff"):
        return "jpeg"
    if head.startswith((b"GIF87a", b"GIF89a")):
        return "gif"
    if head.startswith(b"RIFF") and head[8:12] == b"WAVE":
        return "wav"
    if head.startswith(b"RIFF") and head[8:12] == b"WEBP":
        return "webp"
    if head.startswith(b"OggS"):
        return "ogg"
    if head.startswith(b"%PDF"):
        return "pdf"
    if head.startswith(b"ID3"):
        return "mp3"
    if head.startswith(b"\x1aE\xdf\xa3"):
        return "matroska/webm"
    if len(head) >= 12 and head[4:8] == b"ftyp":
        brand = head[8:12]
        if brand in (b"M4A ", b"M4B ", b"M4P "):
            return "m4a"
        return "mp4"
    if head.lstrip().startswith(b"-----BEGIN"):
        return "pem"
    if head.lstrip().startswith(b"<"):
        return "html/xml"
    if head.lstrip().startswith((b"{", b"[")):
        return "json"
    if head.startswith(b"\x00\x00\x01\xba"):
        return "mpeg-ps"

    return {
        ".md": "markdown",
        ".txt": "text",
        ".csv": "csv",
        ".tsv": "tsv",
        ".json": "json",
        ".html": "html",
        ".htm": "html",
        ".py": "python",
        ".pem": "pem",
        ".mp4": "mp4",
        ".m4a": "m4a",
        ".mp3": "mp3",
        ".wav": "wav",
        ".ogg": "ogg",
        ".jpg": "jpeg",
        ".jpeg": "jpeg",
        ".png": "png",
        ".webp": "webp",
        ".gif": "gif",
        ".pdf": "pdf",
        ".zip": "zip",
        ".rar": "rar",
        ".7z": "7z",
    }.get(ext, ext.lstrip(".") or "unknown")


def archive_entries(path: Path, file_type: str) -> int | None:
    """Вернуть число записей в архиве ZIP/RAR, если это дёшево получить."""
    if file_type == "zip":
        import zipfile

        try:
            with zipfile.ZipFile(path) as zf:
                return len(zf.infolist())
        except (zipfile.BadZipFile, OSError):
            return None
    if file_type == "rar":
        unrar = Path(r"C:\Program Files\WinRAR\UnRAR.exe")
        if not unrar.is_file():
            return None
        try:
            proc = subprocess.run(
                [str(unrar), "lb", str(path)],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=120,
            )
            if proc.returncode == 0:
                return sum(1 for line in proc.stdout.splitlines() if line.strip())
        except (OSError, subprocess.SubprocessError):
            return None
    return None


def infer_source_archive(path: Path) -> str:
    """Сопоставить извлечённому пути архив, из которого он получен."""
    try:
        relative = path.resolve().relative_to(paths.ROOT).as_posix()
    except ValueError:
        return ""
    for prefix, archive in ARCHIVE_ROOTS.items():
        if relative.startswith(prefix + "/") or relative == prefix:
            return archive
    return ""


def infer_method(path: Path) -> str:
    relative = paths.rel(path)
    if relative.startswith("incoming/"):
        return "original"
    if relative.startswith("data/raw/"):
        return "copy"
    if relative.startswith("data/extracted/chat_exports/"):
        return "unrar"
    if relative.startswith("data/extracted/archives/kriper2004-0-0/"):
        return "zipfile (nested)"
    if relative.startswith("data/extracted/archives/"):
        return "zipfile"
    return "unknown"


@dataclass
class FileRecord:
    id: str
    original_filename: str
    source_archive: str
    original_path: str
    working_path: str
    file_type: str
    size_bytes: int
    sha256: str
    modified_at: str
    extraction_method: str
    duplicate_group: str = ""
    notes: str = ""
    entries: int | None = field(default=None, repr=False)


def iter_files(roots: Iterable[str] = DEFAULT_ROOTS) -> Iterable[Path]:
    seen: set[Path] = set()
    for root_name in roots:
        root = paths.ROOT / root_name
        if not root.exists():
            continue
        for dirpath, _dirnames, filenames in os.walk(root):
            for filename in filenames:
                path = Path(dirpath) / filename
                resolved = path.resolve()
                if resolved in seen:
                    continue
                seen.add(resolved)
                yield path


def build_records(roots: Iterable[str] = DEFAULT_ROOTS) -> list[FileRecord]:
    files = sorted(iter_files(roots), key=lambda p: paths.rel(p).lower())
    records: list[FileRecord] = []
    by_hash: dict[str, list[int]] = defaultdict(list)

    for index, path in enumerate(files, start=1):
        try:
            stat = path.stat()
            digest = sha256_file(path)
            file_type = detect_type(path)
            notes = ""
            entries = archive_entries(path, file_type)
            if entries is not None:
                notes = f"записей в архиве: {entries}"
        except OSError as exc:
            digest = ""
            file_type = "unreadable"
            entries = None
            notes = f"ОШИБКА: {exc}"
            stat = None

        record = FileRecord(
            id=f"F-{index:05d}",
            original_filename=path.name,
            source_archive=infer_source_archive(path),
            original_path=paths.rel(path),
            working_path=paths.rel(path),
            file_type=file_type,
            size_bytes=stat.st_size if stat else 0,
            sha256=digest,
            modified_at=(
                datetime.fromtimestamp(stat.st_mtime, timezone.utc).isoformat()
                if stat
                else ""
            ),
            extraction_method=infer_method(path),
            notes=notes,
            entries=entries,
        )
        records.append(record)
        if digest:
            by_hash[digest].append(len(records) - 1)

    group_number = 0
    for digest, indexes in by_hash.items():
        if len(indexes) < 2:
            continue
        group_number += 1
        group = f"D-{group_number:04d}"
        for idx in indexes:
            records[idx].duplicate_group = group
            records[idx].notes = (
                records[idx].notes + "; " if records[idx].notes else ""
            ) + f"дубликат ×{len(indexes)}"

    return records


MANIFEST_FIELDS = [
    "id",
    "original_filename",
    "source_archive",
    "original_path",
    "working_path",
    "file_type",
    "size_bytes",
    "sha256",
    "modified_at",
    "extraction_method",
    "duplicate_group",
    "notes",
]


def write_manifest(records: list[FileRecord], destination: Path | None = None) -> Path:
    destination = destination or (paths.DATA / "MANIFEST.csv")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=MANIFEST_FIELDS, lineterminator="\n")
        writer.writeheader()
        for record in records:
            writer.writerow({key: getattr(record, key) for key in MANIFEST_FIELDS})
    return destination


def write_sha256sums(records: list[FileRecord], destination: Path | None = None) -> Path:
    destination = destination or (paths.MANIFESTS / "SHA256SUMS.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8", newline="\n") as handle:
        for record in sorted(records, key=lambda r: r.working_path):
            if record.sha256:
                handle.write(f"{record.sha256}  {record.working_path}\n")
    return destination


def summary(records: list[FileRecord]) -> dict[str, object]:
    types: dict[str, int] = defaultdict(int)
    total_bytes = 0
    duplicates = 0
    for record in records:
        types[record.file_type] += 1
        total_bytes += record.size_bytes
        if record.duplicate_group:
            duplicates += 1
    return {
        "files": len(records),
        "bytes": total_bytes,
        "types": dict(sorted(types.items(), key=lambda item: -item[1])),
        "duplicate_files": duplicates,
        "duplicate_groups": len({r.duplicate_group for r in records if r.duplicate_group}),
        "unreadable": sum(1 for r in records if r.file_type == "unreadable"),
    }


def build_manifest(roots: Iterable[str] = DEFAULT_ROOTS) -> dict[str, object]:
    paths.ensure_dirs()
    records = build_records(roots)
    manifest = write_manifest(records)
    sums = write_sha256sums(records)
    result = summary(records)
    result["manifest"] = paths.rel(manifest)
    result["sha256sums"] = paths.rel(sums)
    return result
