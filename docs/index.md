# Индекс документации

Начните здесь, если впервые читаете архив. Этот файл показывает карту всех
слоёв документации и не повторяет само расследование.

## Порядок чтения

| Шаг | Документ | Зачем читать |
|---:|---|---|
| 1 | [`../README.md`](../README.md) | Точка входа: название, назначение, статус, состав архива, происхождение |
| 2 | [`project-overview.md`](project-overview.md) | Чем репозиторий является и чем не является |
| 3 | [`video-chain.md`](video-chain.md) | Маршрут из шести видео и финальный блок RSA в одной таблице |
| 4 | [`investigation-status.md`](investigation-status.md) | Что подтверждено, что не решено и что не проверялось |
| 5 | [`methodology.md`](methodology.md) | Правила работы с доказательствами, метки статуса, приватность и публикация |
| 6 | [`../reports/FINAL_REPORT.md`](../reports/FINAL_REPORT.md) | Финальный отчёт из девяти разделов |
| 7 | [`../catalog/INVESTIGATION_STATUS.md`](../catalog/INVESTIGATION_STATUS.md) | Сгенерированная панель состояния по реестрам |

## Структура документации

```mermaid
flowchart TB
    README["README.md"]
    DOCS["docs/<br/>обзор, история, статус, хронология,<br/>цепочка видео, глоссарий, источники,<br/>индекс файлов, методология"]
    INV["investigation/<br/>обзор, страницы по видео,<br/>тематические разделы, досье RSA"]
    CAT["catalog/<br/>манифест, контрольные суммы, архивы,<br/>вложения, источники, статус,<br/>попытки, гипотезы"]
    REF["references/<br/>YouTube, сайты, GitHub,<br/>Reddit, другие источники"]
    ARCH["archive/<br/>адаптеры к оригиналам, извлечённым<br/>файлам, прежним отчётам и скриптам"]
    REP["reports/<br/>FINAL_REPORT.md, последняя сводка,<br/>индекс исторических отчётов"]
    RES["research/<br/>подробные заметки по RSA и аудио"]
    EVID["evidence/<br/>спектрограммы и таблицы"]
    HYP["hypotheses/<br/>registry.json + README"]
    README --> DOCS
    README --> INV
    README --> CAT
    DOCS --> INV
    DOCS --> REF
    DOCS --> REP
    INV --> RES
    INV --> EVID
    INV --> CAT
    INV --> HYP
    ARCH --> CAT
    REP --> HYP
    REP --> CAT
```

## Файлы

### `docs/`

| Файл | Содержание |
|---|---|
| [`index.md`](index.md) | Эта карта |
| [`project-overview.md`](project-overview.md) | Область охвата, слои, границы, структура репозитория |
| [`investigation-history.md`](investigation-history.md) | Как собирался и проверялся материал (6–18 декабря 2026 г.) |
| [`investigation-status.md`](investigation-status.md) | Статус по областям на одной странице с метками |
| [`timeline.md`](timeline.md) | Датированные публикации, первые упоминания в чате и этапы архивации |
| [`video-chain.md`](video-chain.md) | Шесть непубличных видео, пять переходов и экран RSA |
| [`glossary.md`](glossary.md) | Термины, сокращения и форматы |
| [`sources.md`](sources.md) | Иерархия источников и реестры |
| [`file-index.md`](file-index.md) | Как пользоваться манифестом, контрольными суммами и реестром доказательств |
| [`methodology.md`](methodology.md) | Правила работы с доказательствами, метки, приватность, публикация и воспроизведение |

### `investigation/`

- [`../investigation/overview/summary.md`](../investigation/overview/summary.md) —
  краткий синтез; [`confirmed-findings.md`](../investigation/overview/confirmed-findings.md)
  и [`unresolved-parts.md`](../investigation/overview/unresolved-parts.md).
- [`../investigation/video-chain/README.md`](../investigation/video-chain/README.md) —
  семь страниц, по одной на каждое видео, от `00-original-video.md` до `06-final.md`.
- Тематические разделы: `puzzles/`, `ciphers/`, `rsa/` (пять страниц), `audio/`,
  `video/`, `images/`, `steganography/`, `websites/`, `comments/`, `radio/`,
  `multilingual/`, `external-references/`.

### Остальные разделы

- [`../archive/README.md`](../archive/README.md) — адаптеры для экспортов чата,
  оригинальных файлов, извлечённых файлов, прежних отчётов, прежних скриптов и
  промежуточных результатов. Крупные двоичные файлы туда не копируются; каждый
  адаптер указывает на неизменяемые локальные файлы и их строки манифеста.
- [`../media/README.md`](../media/README.md) — изображения-доказательства и
  извлечённые кадры видео.
- [`../tools/README.md`](../tools/README.md) — справочник по `arglab` и скриптам.
- [`../references/youtube.md`](../references/youtube.md), [`websites.md`](../references/websites.md),
  [`github.md`](../references/github.md), [`reddit.md`](../references/reddit.md),
  [`other-sources.md`](../references/other-sources.md) и сгенерированный
  [`chat-links.md`](../references/chat-links.md) — отобранные реестры источников.
- [`../reports/README.md`](../reports/README.md) — индекс отчётов.
- Сгенерированный каталог: [`../catalog/CONTENT_INDEX.md`](../catalog/CONTENT_INDEX.md)
  перечисляет каждый человекочитаемый документ с заголовком и упоминаниями меток.

## Метки статуса в этой документации

`CONFIRMED`, `STRONGLY_SUPPORTED`, `PROBABLE`, `HYPOTHESIS`, `UNVERIFIED`,
`DISPROVEN`, `INCONCLUSIVE`, `NOT_TESTED`. Метка относится к конкретному
утверждению, которое она помечает, а не ко всей странице. См.
[`methodology.md`](methodology.md#2-метки-статуса) и авторитетный реестр
[`../hypotheses/registry.json`](../hypotheses/registry.json).
