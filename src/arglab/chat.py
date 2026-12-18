"""Разбор экспортов чата Telegram.

Два экспорта — файлы ``result.json`` Telegram Desktop. Парсер сохраняет исходный
порядок сообщений и пишет по одному JSON-объекту на строку, чтобы позднейшие
исследования могли фильтровать их обычными инструментами (jq, pandas, grep).

Он намеренно не пытается идентифицировать реальных людей. Имена авторов
сохраняются только для хронологии расследования.
"""

from __future__ import annotations

import csv
import json
import re
from collections import Counter
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Iterable

from . import paths

URL_RE = re.compile(r"https?://[^\s<>\"')\]]+", re.IGNORECASE)
YOUTUBE_RE = re.compile(
    r"(?:youtube\.com/watch\?v=|youtu\.be/)([A-Za-z0-9_-]{11})", re.IGNORECASE
)


def entity_text(value: Any) -> str:
    """Сплющить поле ``text`` Telegram вида строка-или-список-сущностей."""
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        parts: list[str] = []
        for item in value:
            if isinstance(item, str):
                parts.append(item)
            elif isinstance(item, dict):
                parts.append(str(item.get("text", "")))
        return "".join(parts)
    return "" if value is None else str(value)


def message_links(text: str) -> list[str]:
    return [match.group(0).rstrip(".,;:!?") for match in URL_RE.finditer(text)]


def youtube_ids(text: str) -> list[str]:
    return [match.group(1) for match in YOUTUBE_RE.finditer(text)]


@dataclass
class Message:
    export: str
    id: int
    type: str
    date: str
    date_unixtime: str
    author: str
    from_id: str
    text: str
    links: list[str] = field(default_factory=list)
    youtube_ids: list[str] = field(default_factory=list)
    reply_to_message_id: int | None = None
    media_type: str | None = None
    file: str | None = None
    file_name: str | None = None
    file_size: int | None = None
    photo: str | None = None
    forwarded_from: str | None = None
    edited: str | None = None


def parse_export(result_json: Path) -> list[Message]:
    data = json.loads(result_json.read_text(encoding="utf-8"))
    export_name = result_json.parent.name
    messages: list[Message] = []
    for raw in data.get("messages", []):
        text = entity_text(raw.get("text"))
        messages.append(
            Message(
                export=export_name,
                id=int(raw.get("id", 0)),
                type=str(raw.get("type", "")),
                date=str(raw.get("date", "")),
                date_unixtime=str(raw.get("date_unixtime", "")),
                author=str(raw.get("from", raw.get("actor", ""))),
                from_id=str(raw.get("from_id", raw.get("actor_id", ""))),
                text=text,
                links=message_links(text),
                youtube_ids=youtube_ids(text),
                reply_to_message_id=raw.get("reply_to_message_id"),
                media_type=raw.get("media_type"),
                file=raw.get("file"),
                file_name=raw.get("file_name"),
                file_size=raw.get("file_size"),
                photo=raw.get("photo"),
                forwarded_from=raw.get("forwarded_from"),
                edited=raw.get("edited"),
            )
        )
    return messages


def discover_exports(root: Path | None = None) -> list[Path]:
    root = root or (paths.EXTRACTED / "chat_exports")
    if not root.exists():
        return []
    return sorted(root.glob("*/result.json"))


def write_jsonl(messages: Iterable[Message], destination: Path) -> Path:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8", newline="\n") as handle:
        for message in messages:
            handle.write(json.dumps(asdict(message), ensure_ascii=False) + "\n")
    return destination


def write_links_csv(messages: Iterable[Message], destination: Path) -> Path:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            ["export", "message_id", "date", "author", "url", "youtube_id", "context"]
        )
        for message in messages:
            for url in message.links:
                ids = youtube_ids(url)
                writer.writerow(
                    [
                        message.export,
                        message.id,
                        message.date,
                        message.author,
                        url,
                        ids[0] if ids else "",
                        message.text[:200].replace("\n", " "),
                    ]
                )
    return destination


def write_authors_csv(messages: Iterable[Message], destination: Path) -> Path:
    counts = Counter()
    first: dict[str, str] = {}
    last: dict[str, str] = {}
    for message in messages:
        if not message.author:
            continue
        counts[message.author] += 1
        first.setdefault(message.author, message.date)
        last[message.author] = message.date
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["author", "messages", "first_seen", "last_seen"])
        for author, count in counts.most_common():
            writer.writerow([author, count, first[author], last[author]])
    return destination


def parse_all(destination: Path | None = None) -> dict[str, object]:
    """Разобрать каждый экспорт в data/extracted/chat_exports."""
    destination = destination or (paths.PROCESSED / "text")
    destination.mkdir(parents=True, exist_ok=True)
    exports = discover_exports()
    summaries: dict[str, object] = {}
    for result_json in exports:
        messages = parse_export(result_json)
        name = result_json.parent.name
        write_jsonl(messages, destination / f"messages_{name}.jsonl")
        write_links_csv(messages, destination / f"links_{name}.csv")
        write_authors_csv(messages, destination / f"authors_{name}.csv")
        summaries[name] = {
            "messages": len(messages),
            "first": messages[0].date if messages else "",
            "last": messages[-1].date if messages else "",
            "with_text": sum(1 for m in messages if m.text.strip()),
            "links": sum(len(m.links) for m in messages),
            "unique_youtube_ids": len({i for m in messages for i in m.youtube_ids}),
            "attachments": sum(1 for m in messages if m.file or m.photo),
            "top_authors": Counter(m.author for m in messages if m.author).most_common(10),
        }
    (destination / "chat_summary.json").write_text(
        json.dumps(summaries, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return summaries


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    with path.open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def search(
    query: str,
    *,
    regex: bool = False,
    export: str | None = None,
    limit: int = 50,
) -> list[dict[str, Any]]:
    """Искать в разобранных сообщениях подстроку или регулярное выражение."""
    pattern = re.compile(query, re.IGNORECASE) if regex else None
    results: list[dict[str, Any]] = []
    for path in sorted((paths.PROCESSED / "text").glob("messages_*.jsonl")):
        if export and export not in path.name:
            continue
        for message in load_jsonl(path):
            haystack = message.get("text", "")
            matched = bool(pattern.search(haystack)) if pattern else query.lower() in haystack.lower()
            if matched:
                results.append(message)
                if len(results) >= limit:
                    return results
    return results


def first_occurrences(needles: Iterable[str]) -> list[dict[str, Any]]:
    """Найти первое сообщение с каждой искомой строкой в порядке экспорта."""
    messages: list[dict[str, Any]] = []
    for path in sorted((paths.PROCESSED / "text").glob("messages_*.jsonl")):
        messages.extend(load_jsonl(path))
    messages.sort(key=lambda m: (m.get("date", ""), m.get("id", 0)))
    found: list[dict[str, Any]] = []
    for needle in needles:
        for message in messages:
            if needle.lower() in message.get("text", "").lower():
                found.append(
                    {
                        "needle": needle,
                        "export": message.get("export"),
                        "id": message.get("id"),
                        "date": message.get("date"),
                        "author": message.get("author"),
                        "context": message.get("text", "")[:300].replace("\n", " "),
                    }
                )
                break
    return found
