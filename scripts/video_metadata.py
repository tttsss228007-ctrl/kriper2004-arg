"""Инвентаризовать локальные видеофайлы и разобрать тег H.264 SEI.

Читает только файлы в ``incoming/`` и ``data/extracted/``. Записывает:

  * ``data/generated/video/video_metadata.json``
  * ``evidence/tables/video_metadata.csv``

Запуск::

    python scripts/video_metadata.py

Полезная нагрузка SEI — NAL H.264 ``user_data_unregistered`` (тип полезной
нагрузки 5):

    06 05 25 <16-байтный UUID> <20 ASCII-цифр> 00 80

где UUID — ``a4dcf53f-130a-291c-9bd6-1ac002e6bdab``, а ASCII-нагрузка —
``10940707075372865514`` (с завершающим NUL). Скрипт читает NAL с префиксом
длины напрямую, а не угадывает по байтам UUID.
"""

from __future__ import annotations

import csv
import datetime as dt
import hashlib
import json
import re
import struct
import subprocess
from pathlib import Path

import imageio_ffmpeg

ROOT = Path(__file__).resolve().parents[1]
OUT_JSON = ROOT / "data" / "generated" / "video" / "video_metadata.json"
OUT_CSV = ROOT / "evidence" / "tables" / "video_metadata.csv"

SEI_UUID = "a4dcf53f-130a-291c-9bd6-1ac002e6bdab"
SEI_UUID_BYTES = bytes.fromhex(SEI_UUID.replace("-", ""))
SEI_ASCII = b"10940707075372865514"

CANDIDATES = [
    ("source_0_0_incoming", "incoming/0 0 [get-save.com].mp4", "основное видео «0 ⏎ 0» (копия сервиса загрузки)"),
    ("source_0_0_chat_export", "data/extracted/chat_exports/ChatExport_2026-12-17/video_files/0_0.mp4",
     "основное видео «0 ⏎ 0» (загрузка в чат, 1280×720, содержит SEI)"),
    ("source_0_0_fan_copy", "data/extracted/archives/this_serves_no_purpose/this serves no purpose/0 0.mp4",
     "основное видео «0 ⏎ 0» (внутри фанатского архива)"),
    ("hour_0_incoming", "incoming/0 [get-save.com].mp4", "скрытая цепочка 3: часовое «0»"),
    ("end_incoming", "incoming/конец [get-save.com] (1).mp4", "скрытая цепочка 6: «конец» (копия сервиса загрузки 640×360)"),
    ("end_chat_export", "data/extracted/chat_exports/ChatExport_2026-12-18/files/конец.mp4",
     "скрытая цепочка 6: «конец» (загрузка в чат, 854×480, содержит SEI)"),
    ("episode3_incoming", "incoming/майнкрафт летс плей серия 3 [get-save.com] (1).mp4",
     "скрытая цепочка 1: «серия 3»"),
    ("episode666_incoming", "incoming/майнкрафт летс плей серия 666 [get-save.com].mp4",
     "скрытая цепочка 2: «серия 666»"),
    ("congrats_incoming", "incoming/поздравляем [get-save.com].mp4", "скрытая цепочка 5: «поздравляем»"),
    ("webcam_clip_video20", "data/extracted/chat_exports/ChatExport_2026-12-17/video_files/video_20@17-12-2026_20-53-28.mp4",
     "клип с веб-камеры 5,3 с, отправлен участником чата; содержит тот же SEI один раз"),
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def ffmpeg_info(path: Path) -> dict:
    exe = imageio_ffmpeg.get_ffmpeg_exe()
    proc = subprocess.run(
        [exe, "-hide_banner", "-i", str(path)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    text = proc.stderr
    info: dict = {"ffmpeg_lines": [line.strip() for line in text.splitlines()
                                   if "Duration" in line or "Stream #" in line]}
    duration = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", text)
    if duration:
        h, m, s = duration.groups()
        info["duration_seconds"] = int(h) * 3600 + int(m) * 60 + float(s)
    video_stream = re.search(
        r"Stream #\d+:\d+[^:]*: Video: (\w+)[^\n]*?(\d{2,5})x(\d{2,5})[^\n]*?([\d.]+) fps",
        text,
    )
    if video_stream:
        codec, width, height, fps = video_stream.groups()
        info.update({"video_codec": codec, "width": int(width), "height": int(height),
                     "fps": float(fps)})
    return info


def sei_hits(data: bytes) -> list[dict]:
    """Найти H.264 SEI NAL с префиксом длины, содержащие наш UUID и ASCII-нагрузку."""
    hits: list[dict] = []
    pos = 0
    while True:
        i = data.find(SEI_UUID_BYTES, pos)
        if i < 0:
            break
        # Канонический вид: 4-байтная длина NAL, 06 05 25, UUID(16), ASCII(20), 00 80
        prefix = data[i - 7 : i]
        if (
            prefix[:4] == struct.pack(">I", 41)
            and prefix[4:7] == b"\x06\x05\x25"
            and data[i + 16 : i + 36] == SEI_ASCII
            and data[i + 37 : i + 39] == b"\x80\x21"  # rbsp trailing + следующий срез (IDR)
        ):
            hits.append({"offset": i - 7, "uuid": SEI_UUID,
                         "payload_ascii": data[i + 16 : i + 36].decode("ascii"),
                         "payload_hex": data[i + 16 : i + 37].hex(),
                         "nal_length": 41})
        else:
            hits.append({"offset": i, "uuid": SEI_UUID, "layout": "non-canonical"})
        pos = i + 16
    return hits


def main() -> int:
    rows: list[dict] = []
    all_hits: list[dict] = []
    for key, relative, note in CANDIDATES:
        path = ROOT / relative
        if not path.exists():
            rows.append({"key": key, "path": relative, "present": False, "note": note})
            continue
        data = path.read_bytes()
        info = ffmpeg_info(path)
        hits = sei_hits(data)
        row = {
            "key": key,
            "path": relative,
            "present": True,
            "note": note,
            "size_bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "duration_seconds": info.get("duration_seconds"),
            "width": info.get("width"),
            "height": info.get("height"),
            "fps": info.get("fps"),
            "video_codec": info.get("video_codec"),
            "ffmpeg_lines": info["ffmpeg_lines"],
            "sei_uuid": SEI_UUID,
            "sei_uuid_count_in_file": data.count(SEI_UUID_BYTES),
            "sei_ascii_count_in_file": data.count(SEI_ASCII),
            "sei_canonical_nal_count": len(hits),
            "ffmpeg_encoder_tag": next(
                (line.split(":", 1)[1].strip() for line in info["ffmpeg_lines"]
                 if "Video:" in line), None),
        }
        rows.append(row)
        for h in hits:
            all_hits.append({"file": relative, **h})

    value = int(SEI_ASCII.decode("ascii"))
    seconds, frac = divmod(value, 10**10)
    # frac содержит 10 цифр: 0.5372865514 с -> 537286 микросекунд (усечение).
    stamp = dt.datetime.fromtimestamp(seconds, tz=dt.timezone.utc).replace(microsecond=frac // 10_000)
    moscow = stamp.astimezone(dt.timezone(dt.timedelta(hours=3)))
    summary = {
        "generated_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "sei": {
            "uuid": SEI_UUID,
            "payload_ascii_nul_terminated": "10940707075372865514\\x00",
            "payload_hex": (SEI_ASCII + b"\x00").hex(),
            "payload_decimal": value,
            "interpretation_as_seconds_with_10_decimal_places": f"{seconds}.{frac:010d}",
            "utc": stamp.isoformat(),
            "utc_plus_3": moscow.isoformat(),
            "status": "байты CONFIRMED; чтение как временной метки — интерпретация; назначение UNVERIFIED",
        },
        "files": rows,
        "sei_hits": all_hits,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    fields = ["key", "path", "present", "size_bytes", "sha256", "duration_seconds",
              "width", "height", "fps", "video_codec", "sei_uuid_count_in_file",
              "sei_canonical_nal_count", "note"]
    with OUT_CSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow(row)
    print(f"записано {OUT_JSON.relative_to(ROOT)} и {OUT_CSV.relative_to(ROOT)}")
    for row in rows:
        if row.get("present"):
            print(f"{row['key']:22s} {row['size_bytes']:>10} {row['width']}x{row['height']} "
                  f"{row['fps']} SEI={row['sei_canonical_nal_count']} "
                  f"uuid_count={row['sei_uuid_count_in_file']}")
        else:
            print(f"{row['key']:22s} отсутствует {row['path']}")
    print("чтение SEI как временной метки:", summary["sei"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
