"""Обработка путей относительно корня репозитория.

Проект должен работать в Windows и Linux и никогда не зависеть от абсолютного
пути, зашитого в скрипт. Корень репозитория определяется по этому файлу или по
переменной окружения ``ARGLAB_ROOT``, когда пакет установлен вне репозитория.
"""

from __future__ import annotations

import os
from pathlib import Path

_ROOT_MARKERS = ("pyproject.toml", "data", "README.md")


def repo_root(start: Path | None = None) -> Path:
    """Вернуть корень репозитория.

    Приоритет:
    1. Переменная окружения ``ARGLAB_ROOT``.
    2. Ближайший родитель *start* (или этого файла), содержащий pyproject.toml.
    """
    env = os.environ.get("ARGLAB_ROOT")
    if env:
        return Path(env).expanduser().resolve()

    here = (start or Path(__file__)).resolve()
    for candidate in (here, *here.parents):
        if (candidate / "pyproject.toml").is_file() and (candidate / "data").is_dir():
            return candidate
    # Устанавливаемая копия: src/arglab/paths.py -> корень репозитория на два уровня выше.
    return here.parents[2]


ROOT = repo_root()

DATA = ROOT / "data"
RAW = DATA / "raw"
EXTRACTED = DATA / "extracted"
PROCESSED = DATA / "processed"
MANIFESTS = DATA / "manifests"
GENERATED = DATA / "generated"
EVIDENCE = ROOT / "evidence"
HYPOTHESES = ROOT / "hypotheses"
RESEARCH = ROOT / "research"
REPORTS = ROOT / "reports"
INCOMING = ROOT / "incoming"


def ensure_dirs() -> None:
    """Создать каталоги, в которые пишут инструменты набора."""
    for path in (PROCESSED, MANIFESTS, GENERATED, REPORTS / "latest"):
        path.mkdir(parents=True, exist_ok=True)


def rel(path: Path | str) -> str:
    """Вернуть путь в стиле POSIX относительно корня репозитория, когда возможно."""
    p = Path(path)
    try:
        return p.resolve().relative_to(ROOT).as_posix()
    except (ValueError, OSError):
        return p.as_posix()
