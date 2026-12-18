"""Построить спектрограммы аудио, используемые как доказательства в репозитории.

Входные данные (всё локальное, уже извлечённое):
  * data/extracted/archives/this_serves_no_purpose/this serves no purpose/для спектограммы.mp3
    — 142,06 с стереозвука исходного видео «0 0» (предоставлено фанатами,
      совпадает с длительностью видео)
  * data/extracted/chat_exports/ChatExport_2026-12-17/files/0 0.wav
  * data/extracted/chat_exports/ChatExport_2026-12-17/files/2 0 0 6 ... wav
  * data/extracted/chat_exports/ChatExport_2026-12-17/files/o0o.wav

Результаты пишутся в evidence/media/. Скрипт только отрисовывает изображения;
интерпретация находится в research/audio/README.md.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import soundfile as sf
from scipy import signal

ROOT = Path(__file__).resolve().parents[1]
FAN = ROOT / "data/extracted/archives/this_serves_no_purpose/this serves no purpose"
CHAT = ROOT / "data/extracted/chat_exports/ChatExport_2026-12-17/files"
OUT = ROOT / "evidence/media"
OUT.mkdir(parents=True, exist_ok=True)


def _load(path: Path, mono: bool = True) -> tuple[np.ndarray, int]:
    y, sr = sf.read(str(path), dtype="float32")
    if mono and y.ndim > 1:
        y = y.mean(axis=1)
    return y, sr


def render(
    y: np.ndarray,
    sr: int,
    name: str,
    title: str,
    lo: float = 0.0,
    hi: float | None = None,
    fmax: float = 0.0,
    nperseg: int = 2048,
    figsize: tuple[float, float] = (22, 6),
) -> Path:
    start = int(lo * sr)
    end = len(y) if hi is None else min(len(y), int(hi * sr))
    seg = y[start:end]
    f, t, s = signal.spectrogram(
        seg, sr, nperseg=nperseg, noverlap=nperseg - max(1, nperseg // 8), mode="magnitude"
    )
    db = 20 * np.log10(s + 1e-9)
    mask = f <= (fmax or sr / 2)
    fig, ax = plt.subplots(figsize=figsize, dpi=110)
    ax.pcolormesh(
        t + lo,
        f[mask],
        db[mask],
        shading="auto",
        cmap="magma",
        vmin=np.percentile(db[mask], 20),
        vmax=np.percentile(db[mask], 99.7),
    )
    ax.set_xlabel("секунды")
    ax.set_ylabel("Гц")
    ax.set_title(title)
    fig.tight_layout()
    destination = OUT / name
    fig.savefig(destination)
    plt.close(fig)
    return destination


def main() -> int:
    source, sr = _load(FAN / "для спектограммы.mp3")
    written = [
        render(source, sr, "source_audio_spectrogram_0-4k.png",
               "Спектрограмма звука исходника (0–4 кГц), для спектограммы.mp3", fmax=4000),
        render(source, sr, "source_audio_spectrogram_start_0-12s.png",
               "Первые 12 с (0–4 кГц): посылки Морзе на 1 кГц, ~3–9 с", hi=12, fmax=4000, nperseg=1024),
        render(source, sr, "source_audio_spectrogram_126-142s_16k.png",
               "126–142 с, полная полоса 0–16 кГц: финальная гигантская «6» на ~139,4–141,8 с",
               lo=126, fmax=16000, nperseg=1024, figsize=(20, 10)),
        render(source, sr, "source_audio_spectrogram_end_126-142s.png",
               "126–142 с (0–1200 Гц): вторая «10» заканчивается на ~130 с", lo=126, fmax=1200, nperseg=4096),
        render(source, sr, "source_audio_spectrogram_128-135s_fullband.png",
               "128–135 с (0–6 кГц): область после второй «10»", lo=128, hi=135, fmax=6000),
    ]
    o0o, sr2 = _load(CHAT / "o0o.wav")
    written.append(
        render(o0o, sr2, "o0o_wav_spectrogram_text_42-68s.png",
               "o0o.wav, 42–68 с, 0,5–6 кГц: текст спектрограммы K24 L24 K26",
               lo=42, hi=68, fmax=6000, nperseg=4096, figsize=(18, 7))
    )
    for item in written:
        print("записано", item.relative_to(ROOT), item.stat().st_size)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
