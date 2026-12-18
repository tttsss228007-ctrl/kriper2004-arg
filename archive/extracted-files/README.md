# Извлечённые файлы (`data/extracted/`)

Весь распакованный материал находится в `data/extracted/`; ничего в `incoming/`
или `data/raw/` не изменялось. Для распаковки использовались WinRAR `UnRAR.exe`
(RAR) и Python `zipfile` (ZIP). Всего: **2 075 файлов, 595 826 078 байт**.

| Подкаталог | Файлов | Байт | Содержимое |
|---|---:|---:|---|
| `chat_exports/` | 1 952 | 415 649 185 | Два распакованных экспорта Telegram (сообщения, HTML, медиа, вложения) |
| `archives/` | 123 | 180 176 893 | Пять распакованных фанатских ZIP-архивов (включая один вложенный ZIP) |

## 1. Фанатские архивы в `data/extracted/archives/`

| Каталог | Файлов | Байт | Исходный ZIP | Примечания |
|---|---:|---:|---|---|
| `Archive/` | 31 | 151 817 652 | `Archive.zip` (151 074 211 Б) | Фанатский архив: `kriper2004-0-0.md`, изображения, TSV-таблицы, `checked-ids.txt`, `videos/`, вложенный `kriper2004-0-0.zip` |
| `kriper2004-0-0/` | 27 | 6 667 531 | `kriper2004-0-0.zip` (6 477 223 Б, вложен в `Archive.zip`) | Более ранняя копия фанатского набора с разбором |
| `kriper-report/` | 7 | 4 883 122 | `kriper-report.zip` (3 547 210 Б) | Интерактивный отчёт: `kriper.html`, `README.txt`, `frames.csv`, `flashes.csv`, `spectrum.png`, `verify.py`, `compare_audio.py` |
| `this_serves_no_purpose/` | 9 | 12 872 484 | `this serves no purpose.zip` (11 901 345 Б) | `public.pem`, `public_from_n.pem`, `make_key.py`, `check.py`, `factor_test.py`, `spectrum.txt`, `0 0.mp4`, `для спектограммы.mp3`, пустой `Викторина.txt` |
| `ПО_САЙТУ/` | 49 | 3 936 104 | `ПО САЙТУ.zip` (1 962 675 Б) | Снимки сайта Framer (`before/`, `after/`, JSON-карты, изображения) и `framer-report.md`, `00-READ-ME.txt` |

Все семь отдельных архивных файлов (два RAR + пять ZIP) перечислены с SHA-256 и
числом извлечённых файлов в [`../../catalog/ARCHIVES.md`](../../catalog/ARCHIVES.md).
Учтите, что `kriper2004-0-0.zip` — один из пяти ZIP и существует только внутри
`Archive.zip`; вложения чата верхнего уровня включают остальные четыре ZIP.

## 2. Экспорты чата

`data/extracted/chat_exports/ChatExport_2026-12-17/` (1 451 файл,
382 765 989 Б) и `ChatExport_2026-12-18/` (501 файл, 32 883 196 Б). Они
содержат HTML чата, `result.json`, фотографии, видео/голосовые/круговые видео,
стикеры, вложения и документы в `files/`. Медиа участников исключены из Git; не
публикуйте их повторно. Сводка — в
[`../chat-exports/README.md`](../chat-exports/README.md), сводные счётчики
вложений — в [`../../catalog/ATTACHMENTS.md`](../../catalog/ATTACHMENTS.md).

## 3. Дедупликация и дубликаты

Несколько файлов встречаются в разных местах (например, `kriper2004-0-0.md`
есть в `Archive/`, `kriper2004-0-0/` и `chat_exports/.../files/`;
`public.pem`/`public_from_n.pem` встречаются в ZIP-архивах и файлах чата).
Манифест записывает каждую копию и отмечает дубликаты через `duplicate_group`;
счётчики в README используют дедуплицированное содержимое. Всего строк: 2 091;
уникальных значений SHA-256: 1 918; 153 группы дубликатов / 173 дополнительные
строки дубликатов.

## 4. Связанные страницы

- [`../previous-reports/README.md`](../previous-reports/README.md) — прежние
  отчёты и логи, оставленные на месте.
- [`../previous-scripts/README.md`](../previous-scripts/README.md) — фанатские
  скрипты и скрипты репозитория.
- [`../../investigation/rsa/public-key.md`](../../investigation/rsa/public-key.md)
  — сравнение PEM из `this serves no purpose`.
- [`../../docs/file-index.md`](../../docs/file-index.md) — схема манифеста.

Ни один файл в этом каталоге не изменялся во время консолидации; чтобы добавить
новый материал, см. [`../../CONTRIBUTING.md`](../../CONTRIBUTING.md).
