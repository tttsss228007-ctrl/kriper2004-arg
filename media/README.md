# Адаптер медиа — изображения-доказательства, аудио и кадры видео

Этот каталог — **указатель, а не свалка медиа**. Крупные двоичные файлы и
производные кадры остаются в локальных архивных папках, исключённых из Git
(`incoming/`, `data/raw/`, `data/extracted/`, `data/processed/`). Небольшой
отобранный набор доказательств в `evidence/` отслеживается и захеширован в
[`../evidence/registry.json`](../evidence/registry.json).

## 1. Отобранные доказательства (`evidence/`, отслеживается)

**12 файлов, 13 500 297 байт** — 11 PNG-изображений в `evidence/media/` и одна
CSV-таблица `evidence/tables/video_metadata.csv`. Полные значения SHA-256 и
описания — в [`../evidence/REGISTRY.md`](../evidence/REGISTRY.md).

| Группа | Файлов | Что показывают |
|---|---|---|
| Спектрограммы аудио исходного видео | 9 PNG (`source_audio_spectrogram_*.png`) | Обзор 0–142 с в низкой полосе с 12 цифрами, первые 12 с с морзе-всплесками на 1 кГц, полношумовые виды 126–142 с и 134–142 с финальной гигантской `6`, сравнение каналов |
| Спектрограммы аудио чата | 2 PNG (`o0o_wav_spectrogram_text_42-68s.png`, `chat_audio_spectrograms_0-8k.png`) | Текст `K24 L24 K26` в `o0o.wav`; сводная таблица 0–8 кГц для WAV из чата |
| Таблица метаданных видео | 1 CSV (`video_metadata.csv`) | Проверенные видео, разрешения, длительности и число срабатываний SEI |

Ограничитель реестра в `scripts/build_catalog.py` завершается ошибкой, если у
какого-либо файла в `evidence/` нет метаданных или если метаданные называют
несуществующий файл.

## 2. Производные кадры видео (`data/processed/video/frames/`, исключены из Git)

62 PNG-файла, 10 676 458 байт: `00_contact.png`, `end_001.png`–`end_060.png`,
`end_contact.png`. Они были извлечены из локального MP4 «конец» для измерения
кадров. Опорный кадр RSA — `end_023.png` (246 332 Б; SHA-256
`c3613dcfeca31be3a968350c3e96e0a5b100d8880774a3f48a0ad128f47e22ac`).

## 3. Локальные оригиналы и вложения (не публикуются)

| Материал | Локальное расположение | Статус |
|---|---|---|
| Девять полученных оригиналов (шесть MP4, два RAR, один Markdown) | `incoming/` | Неизменяемые; хеши в [`../archive/original-files/README.md`](../archive/original-files/README.md) |
| Побайтно идентичные рабочие копии | `data/raw/` | Неизменяемые копии |
| Фанатские изображения, скриншоты и контактные листы | `data/extracted/archives/` | Извлечены; хеши в манифесте |
| Фотографии чата, видеосообщения, стикеры и файлы участников | `data/extracted/chat_exports/` | **Исключены из Git**; сводные счётчики в [`../catalog/ATTACHMENTS.md`](../catalog/ATTACHMENTS.md) |

Итоги по изображениям после дедупликации по SHA-256: **1 708** файлов
изображений (JPEG 1 520, PNG 96, WebP 91, GIF 1) плюс 6 анимированных
стикеров TGS, учитываемых отдельно. См. [`../docs/file-index.md`](../docs/file-index.md).

## 4. Граница приватности

Кадр веб-камеры участника (`video20_frame_2s.png`) был удалён из отобранного
набора доказательств до консолидации. Медиа веб-камер или чата участников не
публикуются, не связываются и не пересоздаются из публичной документации. Три
загруженных в чат видео с SEI описываются только метаданными и хешами; экспорты
чата остаются локальными и исключёнными из Git.

## 5. Пересоздание локальных доказательств

```powershell
cd D:\2004arg
python scripts\audio_spectrograms.py   # перезаписывает evidence/media/*.png (требуется локальное аудио)
python scripts\video_metadata.py       # перезаписывает data/generated/video/video_metadata.json + CSV
```

Трактовки и ограничения находятся в [`../research/audio/README.md`](../research/audio/README.md),
[`../investigation/video/README.md`](../investigation/video/README.md),
[`../investigation/images/README.md`](../investigation/images/README.md) и
[`../investigation/steganography/README.md`](../investigation/steganography/README.md).
