# KRIPER2004 ARG ARCHIVE

**kriper2004-arg** — воспроизводимый архив и репозиторий знаний для
YouTube-ARG «0 / 0» канала `kriper2004` (декабрь 2026). Локальная рабочая
копия — `D:\2004arg`.

## 1. Название и описание

Этот репозиторий собирает первичный материал, проверенный маршрут и
отрицательные результаты исследования шести непубличных (unlisted) видео,
опубликованных каналом **kriper2004 live** (`UC8BeEVy41Y6cqxLw7Ov26Cw`),
а затем финального экрана RSA-1024.

Архив намеренно разделён на три слоя:

- **Первичный материал** — полученные файлы и извлечённые экспорты чата,
  сохранённые побайтно в `incoming/`, `data/raw/` и `data/extracted/`.
- **Исследование** — что было декодировано, что проверено и что осталось
  открытым, с явным статусом у каждого утверждения.
- **Инструментарий** — Python-пакет `arglab`, воспроизводимые скрипты и
  тесты, которые заново создают манифесты и отчёты.

Репозиторий **не** утверждает, что блок RSA-1024 был расшифрован.
Цепочка из шести видео подтверждена; финальный открытый текст и закрытый
ключ неизвестны.

## 2. Статус

| Область | Статус | Краткое основание |
|---|---|---|
| Цепочка из шести видео и пять переходов | **CONFIRMED** | Все шесть страниц открываются, один и тот же канал, unlisted; каждый декодированный вывод открывает следующую страницу. |
| Механика головоломок в исходных видео | **STRONGLY_SUPPORTED** | Аудио- и визуальные элементы воспроизведены локально; некоторые правила чтения зависят от предыдущего лога и разбора Nyeki. |
| Открытый ключ и шифртекст RSA | **CONFIRMED** | 1024-битный `n`, `e=65537`, шифртекст 128 байт; зафиксированы точные значения SHA-256. |
| Открытый текст / закрытый ключ RSA | **UNRESOLVED** | Множитель, закрытый ключ, seed OAEP или открытый текст не найдены; все атаки с ограниченным перебором дали отрицательный результат. |
| Стеганография в медиа | **INCONCLUSIVE** | Проверенные признаки объясняются сжатием или музыкой; устойчивое скрытое сообщение не получено. |
| Наводки Framer / Larper / 11930 | **UNVERIFIED** | Интересный внешний материал, но доказанной связи с открытым текстом RSA нет. |

Полная панель статуса — [`catalog/INVESTIGATION_STATUS.md`](catalog/INVESTIGATION_STATUS.md);
реестр по каждому утверждению — [`hypotheses/registry.json`](hypotheses/registry.json).
В реестре **39 записей**: CONFIRMED 8, STRONGLY_SUPPORTED 5, PROBABLE 2,
HYPOTHESIS 4, UNVERIFIED 9, DISPROVEN 10, INCONCLUSIVE 1, NOT_TESTED 0.

## 3. Навигация

| Начните здесь | Что содержит |
|---|---|
| [`docs/index.md`](docs/index.md) | Карта документации и порядок чтения. |
| [`docs/project-overview.md`](docs/project-overview.md) | Область охвата, метод и чем архив не является. |
| [`docs/investigation-history.md`](docs/investigation-history.md) | Как собирался и проверялся материал 6–18 декабря 2026 г. |
| [`docs/investigation-status.md`](docs/investigation-status.md) | Статус по областям на одной странице. |
| [`docs/video-chain.md`](docs/video-chain.md) | Шесть видео, пять переходов и экран RSA. |
| [`investigation/overview/summary.md`](investigation/overview/summary.md) | Сводка исследования со ссылками на каждую тематическую страницу. |
| [`catalog/FILE_MANIFEST.csv`](catalog/FILE_MANIFEST.csv) | Каждый учтённый файл: путь, тип, размер, SHA-256. |
| [`catalog/CONTENT_INDEX.md`](catalog/CONTENT_INDEX.md) | Каждый документ с его заголовком и метками статуса. |
| [`reports/FINAL_REPORT.md`](reports/FINAL_REPORT.md) | Финальный отчёт из девяти разделов. |
| [`reports/RUSSIAN_LOCALIZATION_REPORT.md`](reports/RUSSIAN_LOCALIZATION_REPORT.md) | Отчёт о полной русской локализации архива. |

## 4. История

Материал охватывает 6–18 декабря 2026 года. Кратко:

- **6–8 декабря 2026** — на канале `kriper2004 live` опубликованы шесть
  непубличных видео; порядок публикации обратен маршруту разгадки.
- **16 декабря 2026** — опубликовано исходное видео «0 0»; в чате появились
  первые фанатские архивы и разборы, а также прежний лог расследования.
- **16–17 декабря 2026** — восстановлена цепочка из шести видео; проверены
  финальный экран RSA и ограниченные атаки.
- **17–18 декабря 2026** — проверены медиа, H.264 SEI, аудио и комментарии;
  кадр с веб-камеры участника исключён из публичного набора.
- **18 декабря 2026** — материал консолидирован в этот архив; 18 декабря
  2026 года с явного разрешения пользователя рабочая копия инициализирована
  в Git и создан локальный коммит локализации (push не выполнялся).

Подробно: [`docs/investigation-history.md`](docs/investigation-history.md),
[`docs/timeline.md`](docs/timeline.md), [`CHANGELOG.md`](CHANGELOG.md).

## 5. Цепочка видео

Все шесть страниц находятся на одном канале и помечены как *unlisted*. Они
опубликованы в порядке, обратном маршруту: сначала «конец» (6 дек. 2026,
17:00 MSK), затем «поздравляем», «ointofnoretur», часовой «0», «серия 666»
и «серия 3» (8 дек., 16:04 MSK). Исходное видео «0 0» опубликовано
16 дек. 2026 в 15:13 MSK.

```mermaid
flowchart LR
    V0["0 0<br/>LXYMa45krME"] --> V1["серия 3<br/>nZTLI2PK0fE"]
    V1 --> V2["серия 666<br/>fE8t0TVPiq0"]
    V2 --> V3["час 0<br/>aZF9-KtOEZM"]
    V3 --> V4["ointofnoretur<br/>EB-1yVMK5l8"]
    V4 --> V5["поздравляем<br/>EpVLMRupVRE"]
    V5 --> V6["конец<br/>mPEs-TdmdQk"]
    V6 --> RSA["RSA-1024 / OAEP-SHA-256<br/>открытый текст неизвестен"]
```

| Шаг | Видео | Длительность | Публикация (MSK) | Выход |
|---:|---|---:|---|---|
| 0 | [`0 0`](https://youtu.be/LXYMa45krME) | 2:22.06 | 16 дек. 2026 15:13:16 | `nZTLI2PK0fE` |
| 1 | [`серия 3`](https://youtu.be/nZTLI2PK0fE) | 10:00 | 8 дек. 2026 16:04:49 | `fE8t0TVPiq0` |
| 2 | [`серия 666`](https://youtu.be/fE8t0TVPiq0) | 5:00 | 6 дек. 2026 23:06:09 | `aZF9-KtOEZM` |
| 3 | [`0`](https://youtu.be/aZF9-KtOEZM) | 1:00:00 | 6 дек. 2026 21:13:02 | `EB-1yVMK5l8` |
| 4 | [`ointofnoretur`](https://youtu.be/EB-1yVMK5l8) | 0:10 | 6 дек. 2026 20:31:12 | `EpVLMRupVRE` |
| 5 | [`поздравляем`](https://youtu.be/EpVLMRupVRE) | 0:30 | 6 дек. 2026 20:17:24 | `mPEs-TdmdQk` |
| 6 | [`конец`](https://youtu.be/mPEs-TdmdQk) | 1:00 | 6 дек. 2026 17:00:03 | блок RSA; подтверждённой следующей ссылки нет |

Точное декодирование по каждому этапу приведено в [`docs/video-chain.md`](docs/video-chain.md)
и [`investigation/video-chain/`](investigation/video-chain/00-original-video.md).

## 6. Подсказки

Ключевые подсказки маршрута и их статусы (частные выводы относятся к
конкретным утверждениям, а не ко всему этапу):

| Этап | Где | Подсказка | Вывод | Статус |
|---:|---|---|---|---|
| 0 → 1 | «0 0», аудио | 12 цифр на спектрограмме задают позиции ответов восьми экранов; тест «Одна ложь — правда» и подсказка часов «ИНВЕРТИРУЙ РЕГИСТР 10» выбирают ветку | `nZTLI2PK0fE` | **STRONGLY_SUPPORTED** / страница **CONFIRMED** |
| 1 → 2 | «серия 3» | Три ряда инициалов флагов/иконок с регистром, закодированным высотой (`Fiji Egypt ∞ Tunisia` → `fE8t`, `0 Tanzania Vanuatu Palau` → `0TVP`, `Indonesia Qatar 0` → `iq0`) | `fE8t0TVPiq0` | вывод **CONFIRMED**; часть чтения вторична |
| 2 → 3 | «серия 666» | 35 сигналов Морзе в двух тональных полосах: 127 Гц — строчные, 197 Гц — прописные | `aZF9-KtOEZM` | **STRONGLY_SUPPORTED** |
| 3 → 4 | часовое «0» | Накопление отмеченных ярких точек по 108 000 кадрам восстанавливает лицо и текст | `EB-1yVMK5l8` | **STRONGLY_SUPPORTED** |
| 4 → 5 | «ointofnoretur» | Удалить каждый четвёртый символ справа в `EpqVLMZRup2VRE` (позиции 3, 7, 11) | `EpVLMRupVRE` | вывод **CONFIRMED**; правило — **HYPOTHESIS** |
| 5 → 6 | «поздравляем» | Смайлики над четырьмя предметами задают прописные буквы в позициях 2, 3, 6 и 10 слова `mpes-tdmdqk` | `mPEs-TdmdQk` | вывод **CONFIRMED** |
| 6 → ? | «конец» | На 0:22–0:30 — блок RSA-1024 с `Padding: OAEP`, `Hash: SHA-256`, `MGF: MGF1(SHA-256)`, `Label: empty`; в 0:51 — «ДО ВСТРЕЧИ ЧЕРЕЗ 100000 ЛЕТ» | блок RSA; открытый текст неизвестен | данные **CONFIRMED**; расшифровка **UNRESOLVED** |

Отдельная общественная наводка **11930** (SSTV/WAV-файлы и «второе значение»
из сообщения чата) остаётся **UNVERIFIED**; см.
[`investigation/audio/README.md`](investigation/audio/README.md) и
[`investigation/websites/README.md`](investigation/websites/README.md).

## 7. Криптоматериалы и RSA

Публичные значения RSA и шифротекст закреплены по SHA-256 и не зависят от
попыток расшифровки:

| Объект | Значение / SHA-256 | Статус |
|---|---|---|
| Модуль `n` | 1024 бита; SHA-256 `9d6a12b5fa8c4f60261096d24deb26bf29191e36905795cf251327aacea8f9b5` | **CONFIRMED** |
| Экспонента `e` | `65537` | **CONFIRMED** |
| SPKI DER | 162 байта; SHA-256 `7c51d196ffd32b4dd3501e371c626cbb217816b6607aa4b368dcebeb85ecc9aa` | **CONFIRMED** |
| Шифротекст | 128 байт (Base64, 172 символа); SHA-256 `309344fc892691654e453e48250a45163d44a100138e6c47669dd9b9fea3570e` | **CONFIRMED** |
| Схема | RSAES-OAEP(SHA-256, MGF1-SHA-256, пустая метка), открытый текст UTF-8; максимум 62 байта | **STRONGLY_SUPPORTED** (H-11) |
| `public.pem` из фанатского архива | 270 Б; повреждённая перепечатка того же ключа, не второй ключ | **DISPROVEN** (H-14) |
| Запись FactorDB `1100000016314075127` | на момент запроса статус `C`, известного нетривиального множителя нет | наблюдение; не доказательство сложности |
| Закрытый ключ, множитель, seed OAEP, открытый текст | не найдены; ограниченные атаки отрицательны в записанных границах | **UNRESOLVED** |

Досье: [`investigation/rsa/README.md`](investigation/rsa/README.md) и страницы
[`public-key.md`](investigation/rsa/public-key.md),
[`ciphertext.md`](investigation/rsa/ciphertext.md),
[`previous-attempts.md`](investigation/rsa/previous-attempts.md),
[`known-results.md`](investigation/rsa/known-results.md).
Углублённые заметки — [`research/rsa/`](research/rsa/attacks.md);
машиночитаемые данные — `data/generated/rsa/{info,audit,bounded_attacks}.json`.

## 8. Аудио и видео

| Направление | Что найдено | Статус | Страницы |
|---|---|---|---|
| Аудио исходного видео | Цифры `9, 2, 1, 10, 3, 4, 5, 8, 7, 11, 10` и финальная крупная `6` на спектрограмме; посылки Морзе `YOUTUBE.COM/WATCH?V=` | цифры **CONFIRMED**; Морзе **STRONGLY_SUPPORTED** | [`investigation/audio/README.md`](investigation/audio/README.md), [`research/audio/README.md`](research/audio/README.md) |
| WAV-вложения чата | `o0o.wav` содержит на спектрограмме `K24 L24 K26`; `0 0.wav` («SOON» ×3) и номерной WAV с SSTV Robot-36 — утверждения чата | текст **CONFIRMED**; интерпретация и SSTV **UNVERIFIED** | [`investigation/audio/README.md`](investigation/audio/README.md) |
| Видео и кадры | 62 производных кадра «конец»; проверки покадровой яркости и звуковой дорожки | эффекты перехода/музыки; скрытое сообщение не подтверждено | [`investigation/video/README.md`](investigation/video/README.md), [`investigation/steganography/README.md`](investigation/steganography/README.md) |
| H.264 SEI | UUID `a4dcf53f-130a-291c-9bd6-1ac002e6bdab` и ASCII-полезная нагрузка `10940707075372865514` в копиях, загруженных в чат | байты **CONFIRMED**; назначение **UNVERIFIED** | [`investigation/video/README.md`](investigation/video/README.md) |
| Изображения-доказательства | Спектрограммы и таблица метаданных с SHA-256 | реестр сгенерирован | [`evidence/REGISTRY.md`](evidence/REGISTRY.md), [`media/README.md`](media/README.md) |

## 9. Архив переписки

В `incoming/` и `data/extracted/chat_exports/` сохранены два распакованных
экспорта Telegram Desktop; **в Git они не попадают**:

| Экспорт | Исходный RAR | Файлов после распаковки | Сообщений | Вложений |
|---|---|---:|---:|---:|
| `ChatExport_2026-12-17` | `ChatExport_2026-12-17.rar` (340 637 844 Б) | 1 451 | 10 629 | 780 (571 фото + 209 файлов) |
| `ChatExport_2026-12-18` | `ChatExport_2026-12-18.rar` (27 098 698 Б) | 501 | 3 803 | 273 (238 фото + 35 файлов; 29 заполнителей) |
| **Итого** | | | **14 432** | **1 053** = 809 фото + 244 сообщения с файлами |

Экспорты чата и вложения участников **исключены из Git**; они остаются
в локальном архиве и описываются только сводными подсчётами и хешами.
Имена участников не публикуются. См.
[`archive/chat-exports/README.md`](archive/chat-exports/README.md),
[`catalog/ATTACHMENTS.md`](catalog/ATTACHMENTS.md),
[`references/chat-links.md`](references/chat-links.md) (внешние URL без
параметров отслеживания `si`/`is`/`pp` и без авторов),
[`docs/methodology.md`](docs/methodology.md#6-приватность-и-публикация) и
[`.gitignore`](.gitignore).

## 10. Предыдущие исследования

| Материал | Где | Роль |
|---|---|---|
| Прежний лог расследования (850 строк) | `data/extracted/chat_exports/ChatExport_2026-12-17/files/ARG_LXYMa45krME_log.md`; индекс — [`archive/previous-reports/README.md`](archive/previous-reports/README.md) | первичная запись измерений 16–17 декабря 2026 г.; сохранён без изменений |
| Фанатские разборы и отчёт `kriper-report/` | `data/extracted/archives/`; [`reports/historical/README.md`](reports/historical/README.md) | вторичный материал сообщества |
| Прежние скрипты | `data/extracted/`; [`archive/previous-scripts/README.md`](archive/previous-scripts/README.md) | исторические артефакты, не запускаются заново |
| Реестр прежних попыток | [`catalog/PREVIOUS_ATTEMPTS.md`](catalog/PREVIOUS_ATTEMPTS.md) | сгенерированная сводка гипотез и ограниченных атак |
| Извлечённые и промежуточные результаты | [`archive/extracted-files/README.md`](archive/extracted-files/README.md), [`archive/intermediate-results/README.md`](archive/intermediate-results/README.md) | адаптеры и границы сохранности |
| Подробные заметки по RSA и аудио | [`research/rsa/`](research/rsa/attacks.md), [`research/audio/README.md`](research/audio/README.md) | исследовательские страницы |

## 11. Внешние источники

Первичные источники предпочтительнее утверждений из чата и публичных
публикаций:

1. Шесть страниц YouTube и их метаданные.
2. Полученные MP4-файлы и два экспорта Telegram.
3. Фанатские архивы, используемые как материал сообщества и помеченные как таковые.
4. RFC 8017 для RSAES-OAEP; FactorDB для публичной записи факторизации.
5. Вторичные разборы (Nyeki, отчёты сообщества) только там, где первичный
   поток был недоступен, и с соответствующей пометкой.

Отобранные реестры:

- [`references/youtube.md`](references/youtube.md) — видео цепочки и смежные каналы.
- [`references/websites.md`](references/websites.md) — Framer, `nothing.shop`, Larper, сайты сообщества.
- [`references/github.md`](references/github.md) — репозитории сообщества и GitHub Pages.
- [`references/reddit.md`](references/reddit.md) — зафиксированная граница наводок Reddit.
- [`references/other-sources.md`](references/other-sources.md) — 2ch, RFC 8017, FactorDB, Telegram.
- [`references/chat-links.md`](references/chat-links.md) — все URL, найденные в
  разобранных экспортах чата, сгруппированные по хосту.

Иерархия источников и правила цитирования — [`docs/sources.md`](docs/sources.md);
сгенерированный реестр — [`catalog/SOURCES.md`](catalog/SOURCES.md).

## 12. Каталог файлов и происхождение

| Файл / каталог | Содержание |
|---|---|
| [`catalog/FILE_MANIFEST.csv`](catalog/FILE_MANIFEST.csv) | 2 091 строка: путь, тип, размер, SHA-256, происхождение и связанные документы. |
| `data/MANIFEST.csv` | Канонический манифест (2 091 строка; 1 583 100 416 Б; 1 918 уникальных SHA-256; 153 группы дубликатов). |
| [`catalog/SHA256SUMS.txt`](catalog/SHA256SUMS.txt) | 2 091 контрольная сумма. |
| [`catalog/ARCHIVES.md`](catalog/ARCHIVES.md) | Семь отдельных архивов и все строки zip/rar. |
| [`catalog/ATTACHMENTS.md`](catalog/ATTACHMENTS.md) | Сводная статистика вложений чата без имён участников. |
| [`catalog/CONTENT_INDEX.md`](catalog/CONTENT_INDEX.md) | Индекс каждого документа с заголовком и метками статуса. |
| [`catalog/SOURCES.md`](catalog/SOURCES.md) | Реестр источников и локальных каталогов. |
| [`hypotheses/README.md`](hypotheses/README.md) | Отрендеренный реестр 39 утверждений; источник истины — [`hypotheses/registry.json`](hypotheses/registry.json). |
| [`evidence/REGISTRY.md`](evidence/REGISTRY.md) | 12 зарегистрированных файлов доказательств и их SHA-256. |
| [`archive/original-files/README.md`](archive/original-files/README.md) | Восемь неизменяемых полученных оригиналов. |

Оригинальные файлы **не копируются** в `archive/`. Страницы `archive/` —
это адаптеры, которые указывают на неизменяемые оригиналы и на извлечённые
рабочие копии:

- `incoming/` — восемь полученных оригиналов (шесть видео и два RAR-архива чата).
- `data/raw/` — побайтно идентичные копии, используемые инструментами.
- `data/extracted/` — распакованные экспорты чата и фанатские архивы.

Экспорты чата и вложения участников **исключены из Git**; они остаются
в локальном архиве и описываются только сводными подсчётами и хешами.
См. [`docs/methodology.md`](docs/methodology.md#6-приватность-и-публикация) и
[`.gitignore`](.gitignore).

## 13. Документация

| Документ | Назначение |
|---|---|
| [`docs/index.md`](docs/index.md) | Карта всей документации. |
| [`docs/project-overview.md`](docs/project-overview.md) | Чем этот репозиторий является и чем не является. |
| [`docs/investigation-history.md`](docs/investigation-history.md) | Как развивалось исследование, 6–18 дек. 2026. |
| [`docs/investigation-status.md`](docs/investigation-status.md) | Текущий статус по областям. |
| [`docs/timeline.md`](docs/timeline.md) | Датированные события и публикации. |
| [`docs/video-chain.md`](docs/video-chain.md) | Маршрут из шести видео и декодирования. |
| [`docs/glossary.md`](docs/glossary.md) | Термины, сокращения и форматы. |
| [`docs/sources.md`](docs/sources.md) | Иерархия источников и реестры. |
| [`docs/file-index.md`](docs/file-index.md) | Как пользоваться манифестом и контрольными суммами. |
| [`docs/methodology.md`](docs/methodology.md) | Правила работы с доказательствами, метки статуса, приватность, воспроизведение. |
| [`reports/FINAL_REPORT.md`](reports/FINAL_REPORT.md) | Финальный отчёт из девяти разделов. |
| [`reports/latest/summary.md`](reports/latest/summary.md) | Механическая сводка по реестрам. |
| [`reports/RUSSIAN_LOCALIZATION_REPORT.md`](reports/RUSSIAN_LOCALIZATION_REPORT.md) | Отчёт о локализации. |

Исторические отчёты и скрипты проиндексированы в
[`archive/previous-reports/README.md`](archive/previous-reports/README.md) и
[`archive/previous-scripts/README.md`](archive/previous-scripts/README.md).

## 14. Инструменты

Пакет `arglab` — это инструментарий для Python 3.11+. Он никогда не
скачивает медиа и никогда не записывает закрытый ключ.

```powershell
cd D:\2004arg
$env:PYTHONPATH = "D:\2004arg\src"
python -m pytest tests -q
python -m arglab inventory
python -m arglab chat parse
python -m arglab rsa info
python -m arglab rsa audit --fermat 1000000 --pm1 100000 --network
python -m arglab report
```

Дополнительные воспроизводимые скрипты:

- `scripts/audio_spectrograms.py` — строит спектрограммы-доказательства.
- `scripts/video_metadata.py` — исследует видеофайлы и метаданные SEI.
- `scripts/rsa_bounded_attacks.py` — длинный набор ограниченных атак на RSA (~13 мин).
- `scripts/build_catalog.py` — перегенерирует страницы каталога, доказательств и гипотез.
- `scripts/check_links.py` — проверяет внутренние ссылки Markdown.

Полный справочник команд см. в [`tools/README.md`](tools/README.md).
Обязательные проверки перед передачей результатов и текущее состояние Git
описаны в [`docs/methodology.md`](docs/methodology.md#7-git-и-передача-результатов).

## 15. Происхождение и лицензия

- У каждого учтённого файла есть SHA-256 в `data/MANIFEST.csv` и
  `catalog/FILE_MANIFEST.csv`; список контрольных сумм — `catalog/SHA256SUMS.txt`.
- Восемь полученных оригиналов неизменяемы. Извлечение пишет только в
  `data/extracted/`; содержимое оригиналов не редактируется. Личный Markdown-документ,
  ранее входивший в `incoming/` и `data/raw/`, удалён 18.12.2026 по запросу
  владельца; полученные из него производные материалы сохранены.
- Каждое существенное утверждение несёт одну из меток: **CONFIRMED**,
  **STRONGLY_SUPPORTED**, **PROBABLE**, **HYPOTHESIS**, **UNVERIFIED**,
  **DISPROVEN**, **INCONCLUSIVE**, **NOT_TESTED**.
- Отрицательные результаты сохраняются вместе с их границами; они не
  переписываются в доказательства.

Код репозитория распространяется по лицензии MIT. Цитируемые сторонние
материалы остаются собственностью их авторов; см. [`CONTRIBUTING.md`](CONTRIBUTING.md).
