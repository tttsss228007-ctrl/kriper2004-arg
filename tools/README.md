# Инструменты и воспроизведение

Воспроизводимый инструментарий состоит из Python-пакета `arglab` для Python
3.11+ (`src/arglab/`), детерминированных скриптов в `scripts/`, тестов в
`tests/` и `pyproject.toml`. Ничто здесь не скачивает медиа, не записывает
закрытый ключ и не заявляет о расшифровке. Единственный сетевой вызов —
необязательный явный запрос к FactorDB в `arglab rsa audit --network` и в
скрипте ограниченного набора.

## 1. Окружение и быстрые проверки

```powershell
cd D:\2004arg
$env:PYTHONPATH = "D:\2004arg\src"
python -m pytest tests -q
python -m arglab status
python -m arglab report
```

`scripts\arglab.cmd` задаёт `PYTHONPATH=src` и передаёт аргументы, поэтому
`scripts\arglab.cmd rsa info` работает без экспорта переменной. Пакет также
можно установить командой `pip install -e .` из корня репозитория.

## 2. Команды `arglab`

| Команда | Что делает | Читает / пишет |
|---|---|---|
| `python -m arglab inventory` | Хеширует все файлы в `incoming/`, `data/raw/` и `data/extracted/` и записывает манифест | читает локальные файлы; перезаписывает `data/MANIFEST.csv` и `data/manifests/SHA256SUMS.txt` |
| `python -m arglab chat parse` | Разбирает оба экспорта `result.json` в JSONL, CSV ссылок и авторов и `chat_summary.json` | читает `data/extracted/chat_exports/`; пишет `data/processed/text/` (локально, исключено из Git) |
| `python -m arglab chat search "RSA" --limit 20 [--regex]` | Полнотекстовый поиск по разобранным сообщениям | читает `data/processed/text/messages_*.jsonl` |
| `python -m arglab rsa info` | Печатает проверенные факты открытого ключа и шифротекста (битовые длины, хеши, ёмкость OAEP) | только канонические константы; без сети |
| `python -m arglab rsa audit --fermat 1000000 --pm1 100000 --network` | Быстрые ограниченные проверки (пробное деление, Ферма, Винер, p−1, необязательный FactorDB); записывает JSON-отчёт | сеть только с `--network`; выход по умолчанию — `data/generated/rsa/audit.json` |
| `python -m arglab status` | Печатает JSON-снимок каталогов репозитория, манифеста и счётчиков | только чтение |
| `python -m arglab report` | Перегенерирует механическую сводку | пишет `reports/latest/summary.md` |

Полезные параметры: `rsa audit --ecm N` добавляет ограниченные кривые ECM;
`--output PATH` выбирает другой путь отчёта. Канонические `n`, `e` и шифротекст
зашиты в `src/arglab/cli.py` и заново выводятся в `src/arglab/rsa.py`; они не
берутся из утверждений чата или повреждённого фанатского PEM.

## 3. Скрипты репозитория

| Скрипт | Назначение | Выход | Время / сеть |
|---|---|---|---|
| `scripts/arglab.cmd` | Портативный запускатель `python -m arglab` с локальным `PYTHONPATH` | — | мгновенно |
| `scripts/audio_spectrograms.py` | Перестраивает изображения-спектрограммы по локальному аудио | `evidence/media/*.png` | минуты; без сети; нужны numpy, scipy, matplotlib, soundfile |
| `scripts/video_metadata.py` | Проверяет локальные MP4 и разбирает NAL SEI `user_data_unregistered` в H.264 | `data/generated/video/video_metadata.json`, `evidence/tables/video_metadata.csv` | секунды; без сети; нужен `imageio-ffmpeg` |
| `scripts/rsa_bounded_attacks.py` | Полный ограниченный набор атак на RSA: пробное деление ≤ 10^6, Ферма 10^7, Винер, Брент rho с seed 2/3/5, малый/средний ECM, быстрый отпечаток ROCA, совершенная степень, запрос FactorDB | `data/generated/rsa/bounded_attacks.json` | около 790 с (13 мин); обращается к FactorDB; нужны gmpy2/sympy/primefac |
| `scripts/build_catalog.py` | Пересобирает манифесты каталога, контрольные суммы, страницы архивов/вложений/источников/статуса/попыток, реестр доказательств, отрендеренные гипотезы и `references/chat-links.md` | `catalog/`, `evidence/registry.json` + `REGISTRY.md`, `hypotheses/README.md`, `references/chat-links.md` | секунды; без сети |
| `scripts/check_links.py` | Проверяет каждую относительную ссылку и якорь Markdown в отслеживаемой документации и отклоняет абсолютные локальные пути | код возврата 0/1 | секунды; без сети |

`scripts/build_catalog.py` не проводит investigación: он только форматирует факты,
уже имеющиеся в `data/MANIFEST.csv`, `hypotheses/registry.json`, экспортах чата
`result.json` и сгенерированном JSON. Ограниченный набор записывает только факты
открытого ключа и отрицательные результаты; он никогда не записывает закрытый
ключ.

## 4. Тесты

`tests/test_arglab.py` покрывает чистые функции и небольшие фикстуры без сети и
без полного корпуса на 494 МБ: текст сущностей и извлечение ссылок, разбор ID
YouTube, канонические факты RSA и помощники аудита, ограничители манифеста и
каталога, проверку статусов реестра, порядок разделов отчёта и проверку
внутренних ссылок Markdown. Запуск:

```powershell
$env:PYTHONPATH = "D:\2004arg\src"
python -m pytest tests -q
```

## 5. Обязательная последовательность перед передачей результатов

```powershell
cd D:\2004arg
$env:PYTHONPATH = "D:\2004arg\src"
python -m pytest tests -q
python -m arglab report
python scripts\build_catalog.py
python scripts\check_links.py
```

Что проверяет каждый шаг, записано в
[`../reports/FINAL_REPORT.md`](../reports/FINAL_REPORT.md), раздел 8.
Зависимости объявлены в [`../pyproject.toml`](../pyproject.toml).
