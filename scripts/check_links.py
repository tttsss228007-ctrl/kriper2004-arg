#!/usr/bin/env python3
"""Проверить каждую относительную Markdown-ссылку в репозитории.

Запуск из корня репозитория::

    python scripts/check_links.py

Проверщик сканирует всю отслеживаемую Markdown-разметку (``docs/``,
``investigation/``, ``archive/``, ``catalog/``, ``research/``, ``references/``,
``reports/``, ``hypotheses/`` и корневые файлы), игнорирует ссылки в блоках
кода и внутри строкового кода, пропускает внешние URL и убеждается, что:

* относительные цели-файлы существуют (файлы или каталоги);
* якоря ``#fragment`` указывают на заголовок целевого Markdown-файла;
* ни один Markdown-файл не ссылается на абсолютный локальный путь.

Код выхода 0 означает, что все проверенные ссылки разрешились. Код выхода 1
перечисляет ошибки.
"""

from __future__ import annotations

import re
import sys
import unicodedata
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

EXCLUDED_DIRS = {
    ".git",
    ".pytest_cache",
    "__pycache__",
    "node_modules",
    "incoming",
    "data",
    "src",
    "tests",
    "scripts",
    "notebooks",
}

SKIP_SCHEMES = (
    "http://",
    "https://",
    "mailto:",
    "ftp://",
    "ftps://",
    "tel:",
    "data:",
    "javascript:",
)

INLINE_LINK = re.compile(
    r"!?\[(?P<text>[^\[\]]*(?:\[[^\]]*\][^\[\]]*)*)\]"
    r"\(\s*(?P<target><[^>]+>|[^)\s]+)(?:\s+[\"'(][^\"')]*[\"')])?\s*\)"
)
REFERENCE_DEF = re.compile(r"^\s{0,3}\[(?P<label>[^\]]+)\]:\s*(?P<target><[^>]+>|\S+)")
REFERENCE_USE = re.compile(r"!?\[(?P<text>[^\]]+)\]\[(?P<label>[^\]]*)\]")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")


def _strip_code(text: str) -> list[tuple[int, str]]:
    """Вернуть пары (номер_строки, строка) вне блоков кода, удалив строковый код."""
    result: list[tuple[int, str]] = []
    in_fence = False
    fence_char = ""
    for number, line in enumerate(text.splitlines(), 1):
        stripped = line.lstrip()
        if not in_fence and (stripped.startswith("```") or stripped.startswith("~~~")):
            in_fence = True
            fence_char = stripped[:3]
            continue
        if in_fence:
            if stripped.startswith(fence_char):
                in_fence = False
            continue
        # удалить фрагменты строкового кода (включая обрамлённые двойными апострофами)
        cleaned = re.sub(r"(`+)(.+?)\1", "", line)
        result.append((number, cleaned))
    return result


def github_slug(heading: str) -> str:
    """Приблизить алгоритм якорей заголовков GitHub (работает и для кириллицы)."""
    text = heading.strip().lower()
    chars: list[str] = []
    for ch in text:
        category = unicodedata.category(ch)
        if ch in (" ", "\t"):
            chars.append("-")
        elif ch in ("-", "_"):
            chars.append(ch)
        elif category[0] in ("L", "N") or category in ("Mn", "Mc"):
            chars.append(ch)
        # пунктуация и символы отбрасываются
    slug = "".join(chars).strip("-")
    return slug


def anchors_for(path: Path) -> set[str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    counts: dict[str, int] = {}
    anchors: set[str] = set()
    for _, line in _strip_code(text):
        match = HEADING.match(line.strip())
        if not match:
            continue
        slug = github_slug(match.group(2))
        if not slug:
            continue
        index = counts.get(slug, 0)
        counts[slug] = index + 1
        anchors.add(slug if index == 0 else f"{slug}-{index}")
    return anchors


def markdown_files() -> list[Path]:
    files: list[Path] = []
    for path in sorted(ROOT.rglob("*.md")):
        relative = path.relative_to(ROOT)
        if any(part in EXCLUDED_DIRS for part in relative.parts[:-1]):
            continue
        files.append(path)
    return files


def iter_links(path: Path) -> list[tuple[int, str]]:
    lines = _strip_code(path.read_text(encoding="utf-8", errors="replace"))
    found: list[tuple[int, str]] = []
    reference_labels: set[str] = set()
    for number, line in lines:
        definition = REFERENCE_DEF.match(line)
        if definition:
            reference_labels.add(definition.group("label").strip().lower())
            target = definition.group("target").strip()
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            found.append((number, target))
            continue
        for match in INLINE_LINK.finditer(line):
            target = match.group("target").strip()
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            found.append((number, target))
    return found


def check_target(source: Path, target: str) -> str | None:
    if not target:
        return "пустая цель ссылки"
    if target.startswith(SKIP_SCHEMES):
        return None
    if target.startswith("//"):
        return None
    if target.startswith("#"):
        anchor = urllib.parse.unquote(target[1:])
        if anchor and anchor not in anchors_for(source):
            return f"якорь #{anchor} не найден в {source.name}"
        return None
    path_part, _, fragment = target.partition("#")
    path_part = urllib.parse.unquote(path_part)
    if not path_part:
        return None
    if re.match(r"^[A-Za-z]:[\\/]", path_part) or path_part.startswith("\\\\"):
        return f"абсолютный локальный путь непортируем: {target}"
    if path_part.startswith("/"):
        resolved = (ROOT / path_part.lstrip("/")).resolve()
    else:
        resolved = (source.parent / path_part).resolve()
    try:
        resolved.relative_to(ROOT)
    except ValueError:
        return f"цель выходит за пределы репозитория: {target}"
    if not resolved.exists():
        return f"цель отсутствует: {target}"
    if fragment and resolved.is_file() and resolved.suffix.lower() == ".md":
        anchor = urllib.parse.unquote(fragment)
        if anchor and anchor not in anchors_for(resolved):
            return f"якорь #{anchor} не найден в {resolved.relative_to(ROOT).as_posix()}"
    return None


def main() -> int:
    files = markdown_files()
    checked = 0
    external = 0
    errors: list[str] = []
    for path in files:
        for number, target in iter_links(path):
            if target.startswith(SKIP_SCHEMES):
                external += 1
                continue
            checked += 1
            problem = check_target(path, target)
            if problem:
                errors.append(f"{path.relative_to(ROOT).as_posix()}:{number}: {problem}")

    # Использования ссылочного стиля вида [текст][метка] этот проверщик не
    # разрешает; в сгенерированных документах используются только встроенные
    # ссылки и явные определения.
    uses = 0
    for path in files:
        for _, line in _strip_code(path.read_text(encoding="utf-8", errors="replace")):
            for match in REFERENCE_USE.finditer(line):
                uses += 1

    print(f"файлов Markdown: {len(files)}")
    print(f"проверено относительных ссылок: {checked}")
    print(f"пропущено внешних ссылок: {external}")
    if uses:
        print(f"использований ссылочного стиля (не разрешаются проверщиком): {uses}")
    if errors:
        print(f"\nОШИБКА: нарушено ссылок: {len(errors)}")
        for error in errors:
            print(f"  - {error}")
        return 1
    print("OK: все относительные Markdown-ссылки разрешаются")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
