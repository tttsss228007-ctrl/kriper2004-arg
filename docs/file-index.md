# Индекс файлов и работа с контрольными суммами

Архив учитывает каждый проинвентаризованный файл один раз в каноническом
манифесте и выводит из него переносимые файлы контрольных сумм и индексы.

## 1. Канонические реестры

| Файл | Строк / содержание | Назначение |
|---|---|---|
| [`../data/MANIFEST.csv`](../data/MANIFEST.csv) | 2 091 строка | Источник истины для каждого файла в `incoming/`, `data/raw/` и `data/extracted/` |
| [`../catalog/FILE_MANIFEST.csv`](../catalog/FILE_MANIFEST.csv) | 2 091 строка | Нормализованный манифест архива в запрошенном формате |
| [`../catalog/SHA256SUMS.txt`](../catalog/SHA256SUMS.txt) | 2 091 строка контрольных сумм | Побайтная копия `data/manifests/SHA256SUMS.txt` |
| [`../catalog/ARCHIVES.md`](../catalog/ARCHIVES.md) | 7 отдельных архивов | Хеши контейнеров, число извлечённых строк и байты |
| [`../catalog/ATTACHMENTS.md`](../catalog/ATTACHMENTS.md) | 2 экспорта | Сводные счётчики вложений по экспортам и расширениям/MIME |
| [`../catalog/SOURCES.md`](../catalog/SOURCES.md) | сгенерирован | Реестр корневых каталогов и источников манифеста |
| [`../catalog/CONTENT_INDEX.md`](../catalog/CONTENT_INDEX.md) | сгенерирован | Каждый Markdown-документ с первым заголовком и упоминаниями меток статуса |
| [`../catalog/INVESTIGATION_STATUS.md`](../catalog/INVESTIGATION_STATUS.md) | сгенерирован | Панель статуса по реестрам и сгенерированному JSON |
| [`../catalog/PREVIOUS_ATTEMPTS.md`](../catalog/PREVIOUS_ATTEMPTS.md) | сгенерирован | Итоги гипотез и ограниченные результаты RSA |
| [`../catalog/KNOWN_HYPOTHESES.md`](../catalog/KNOWN_HYPOTHESES.md) | сгенерирован | Компактный реестр утверждений |
| [`../hypotheses/registry.json`](../hypotheses/registry.json) | 39 записей | Авторитетный ручной реестр утверждений |
| [`../evidence/registry.json`](../evidence/registry.json) | 12 файлов | Хеши и описания каждого файла в `evidence/` |

## 2. Схема `data/MANIFEST.csv`

Столбцы:

`id, original_filename, source_archive, original_path, working_path, file_type,
size_bytes, sha256, modified_at, extraction_method, duplicate_group, notes`

- `id` — стабильный идентификатор строки (`F-xxxxx`).
- `original_filename` — имя файла в том виде, в каком он упакован или получен.
- `source_archive` — архив или место, откуда пришёл файл; пусто для восьми
  оригиналов/рабочих копий, не распакованных из архива.
- `original_path`, `working_path` — пути относительно корня репозитория;
  оригиналы в `incoming/`, рабочие копии — в `data/raw/` или `data/extracted/`.
- `file_type` — определённый тип (`jpeg`, `mp4`, `json`, `markdown`, `zip`, ...).
- `size_bytes`, `sha256` — точный размер в байтах и SHA-256.
- `duplicate_group` — отмечает строки, разделяющие SHA-256 с другой строкой.
- `notes` — нейтральные примечания об извлечении или происхождении.

## 3. Схема `catalog/FILE_MANIFEST.csv`

Нормализованное представление каталога содержит запрошенные столбцы:

`id, filename, source_archive, path, type, size_bytes, sha256, description,
related_documents`

Оно генерируется `scripts/build_catalog.py` из `data/MANIFEST.csv`. Поле
`description` содержит примечание манифеста и любой маркер группы дубликатов;
`related_documents` заполняет известное сопоставление первичных файлов с
документами.

## 4. Проверенные итоги

Итоги на 18 декабря 2026 года (**CONFIRMED** по `data/MANIFEST.csv`):

| Показатель | Значение |
|---|---:|
| Строк манифеста | 2 091 |
| Всего байт по строкам | 1 583 100 416 |
| Уникальных значений SHA-256 | 1 918 |
| Групп дубликатов / дополнительных строк | 153 / 173 |
| Полученных оригиналов (`incoming/`) | 8 файлов, 493 637 169 байт |
| Рабочих raw-копий (`data/raw/`) | 8 файлов, 493 637 169 байт |
| Извлечённых файлов (`data/extracted/`) | 2 075 файлов, 595 826 078 байт |

Поправка от 18.12.2026: личный Markdown-документ, ранее входивший в
`incoming/` и `data/raw/`, удалён по запросу владельца (ранее: 2 093 строки,
1 583 203 652 байта, 1 919 уникальных SHA-256, 154 группы / 174 дополнительные
строки, 9 оригиналов и 9 копий по 493 688 787 байт); производные материалы
сохранены.

Счётчики типов после дедупликации по типу содержимого (таблица в README
использует уникальный материал, а не сырые строки дубликатов):

| Категория | Уникальных файлов | Разбивка |
|---|---:|---|
| Изображения (JPEG/PNG/WebP/GIF) | 1 708 | JPEG 1 520; PNG 96; WebP 91; GIF 1 |
| Анимированные стикеры (TGS) | 6 | учитываются отдельно от изображений |
| Видео | 80 | MP4 61; Matroska/WebM 19 |
| Аудио | 37 | OGG 26; MP3 5; WAV 3; M4A 3 |
| Документы | 71 | HTML/XML 37; текст 13; JSON 8; Markdown 5; CSV 5; TSV 2; SRT 1 |
| PEM-файлы | 2 | перепечатки открытого ключа |
| Скрипты / веб-ресурсы | 7 | Python 5; CSS 1; JS 1 |
| Архивы | 7 отдельных | RAR 2; ZIP 5 (один вложенный) |

Вложения чата: 1 053 сообщения с вложениями в двух экспортах — 809 фотографий
и 244 сообщения с файлами (215 конкретных файлов, 29 заполнителей; 168
уникальных путей к файлам).

## 5. Работа с манифестом

Поиск файла по имени:

```powershell
Select-String -Path data\MANIFEST.csv -Pattern 'конец'
```

Проверка локального файла по строке манифеста:

```powershell
python -c "import csv,hashlib; r=next(x for x in csv.DictReader(open('data/MANIFEST.csv',encoding='utf-8')) if x['original_filename'].startswith('конец')); print(r['working_path'], hashlib.sha256(open(r['working_path'],'rb').read()).hexdigest()==r['sha256'])"
```

Перегенерация нормализованного каталога и панелей без изменения канонического
манифеста:

```powershell
python scripts\build_catalog.py
```

## 6. Чего нет в Git

`incoming/`, `data/raw/`, `data/extracted/` и `data/processed/` содержат
крупные двоичные файлы, экспорты чата, вложения участников и производные медиа.
Они исключены через `.gitignore`; отслеживаемые манифесты и страницы каталога
сохраняют их хеши и описания. В инвентаре нет материала закрытого ключа.
