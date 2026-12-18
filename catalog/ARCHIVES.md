# Инвентарь архивов

Статус: только инвентарные факты (**CONFIRMED** по `data/MANIFEST.csv`, SHA-256 можно пересчитать).

Сами архивы остаются там, где были получены или распакованы; ничего не перепаковывалось.
`data/MANIFEST.csv` — канонический полный манифест (2 093 строки); `catalog/FILE_MANIFEST.csv` —
нормализованная копия в требуемом для архива формате.

## 1. Основные архивы

| Архив | Контейнер | Байт | SHA-256 | Строк манифеста с этим `source_archive` | Распаковано, байт | Примечание |
|---|---|---:|---|---:|---:|---|
| `ChatExport_2026-12-17.rar` | RAR (экспорт чата Telegram) | 340,637,844 | `2e54458591e8a4d2e57134d8e422ca067227ecd7dd08caa74c57dd5bb5e2f576` | 1451 | 382,765,989 | `incoming/ChatExport_2026-12-17.rar` |
| `ChatExport_2026-12-18.rar` | RAR (экспорт чата Telegram) | 27,098,698 | `a0a31c0cc59dff03ec6753b1986f7c8297a9d6fe4c78951991fd46328c28eef8` | 501 | 32,883,196 | `incoming/ChatExport_2026-12-18.rar` |
| `Archive.zip` | ZIP (фанатский архив, передан в чате; также распакован) | 151,074,211 | `cde99c3f826da01b0e981d376d495fa52c8b0ba9ce0b458b93af8e36c32f9f40` | 31 | 151,817,652 | `data/extracted/chat_exports/ChatExport_2026-12-17/files/Archive.zip` |
| `kriper2004-0-0.zip` | ZIP, вложенный в Archive.zip | 6,477,223 | `d2f8db9277f5b8adc68d819270ccaec36e3be3e3466330f20042c40abfa00cc6` | 0 | 0 | `data/extracted/archives/Archive/kriper2004-0-0.zip` |
| `kriper-report.zip` | ZIP (фанатский отчёт, 16 дек. 2026) | 3,547,210 | `624538fe3febe44311b18b9676322afd9ae8d810eff4f768dd90225316e63a6c` | 7 | 4,883,122 | `data/extracted/chat_exports/ChatExport_2026-12-17/files/kriper-report.zip` |
| `this serves no purpose.zip` | ZIP (фанатский архив со скринами RSA, аудио и обзором) | 11,901,345 | `84c15e9f1bb574a8942d64e6046c84dd943e1d87d39b9a6759ae7614960536f3` | 9 | 12,872,484 | `data/extracted/chat_exports/ChatExport_2026-12-17/files/this serves no purpose.zip` |
| `ПО САЙТУ.zip` | ZIP (снимки сайта Framer, 17 дек. 2026) | 1,962,675 | `a0006d69d35b9b87b4eb8d6a421ab789ec5f22ede58209bebdb3b37b4dd4d9c9` | 49 | 3,936,104 | `data/extracted/chat_exports/ChatExport_2026-12-17/files/ПО САЙТУ.zip` |

Примечания:

- `ChatExport_2026-12-17.rar` и `ChatExport_2026-12-18.rar` существуют дважды (в `incoming/` и копиями
  в `data/raw/archives/`); обе копии перечислены в `data/MANIFEST.csv` с одинаковым SHA-256.
- `Archive.zip`, `kriper-report.zip`, `this serves no purpose.zip` и `ПО САЙТУ.zip` получены как
  вложения Telegram в `ChatExport_2026-12-17` и распакованы в `data/extracted/archives/`.
- `kriper2004-0-0.zip` найден внутри `Archive.zip` и распакован в
  `data/extracted/archives/kriper2004-0-0/` (27 файлов).
- Все архивоподобные файлы манифеста (`file_type` zip/rar): см. таблицу ниже.

## 2. Все строки zip/rar, записанные в манифесте

| ID | Файл | Тип | Байт | SHA-256 | Расположение |
|---|---|---|---:|---|---|
| F-00012 | `kriper2004-0-0.zip` | zip | 6,477,223 | `d2f8db9277f5b8adc68d819270ccaec36e3be3e3466330f20042c40abfa00cc6` | `data/extracted/archives/Archive/kriper2004-0-0.zip` |
| F-00139 | `Archive.zip` | zip | 151,074,211 | `cde99c3f826da01b0e981d376d495fa52c8b0ba9ce0b458b93af8e36c32f9f40` | `data/extracted/chat_exports/ChatExport_2026-12-17/files/Archive.zip` |
| F-00154 | `kriper-report.zip` | zip | 3,547,210 | `624538fe3febe44311b18b9676322afd9ae8d810eff4f768dd90225316e63a6c` | `data/extracted/chat_exports/ChatExport_2026-12-17/files/kriper-report.zip` |
| F-00169 | `this serves no purpose.zip` | zip | 11,901,345 | `84c15e9f1bb574a8942d64e6046c84dd943e1d87d39b9a6759ae7614960536f3` | `data/extracted/chat_exports/ChatExport_2026-12-17/files/this serves no purpose.zip` |
| F-00171 | `ПО САЙТУ.zip` | zip | 1,962,675 | `a0006d69d35b9b87b4eb8d6a421ab789ec5f22ede58209bebdb3b37b4dd4d9c9` | `data/extracted/chat_exports/ChatExport_2026-12-17/files/ПО САЙТУ.zip` |
| F-02076 | `ChatExport_2026-12-17.rar` | rar | 340,637,844 | `2e54458591e8a4d2e57134d8e422ca067227ecd7dd08caa74c57dd5bb5e2f576` | `data/raw/archives/ChatExport_2026-12-17.rar` |
| F-02077 | `ChatExport_2026-12-18.rar` | rar | 27,098,698 | `a0a31c0cc59dff03ec6753b1986f7c8297a9d6fe4c78951991fd46328c28eef8` | `data/raw/archives/ChatExport_2026-12-18.rar` |
| F-02087 | `ChatExport_2026-12-17.rar` | rar | 340,637,844 | `2e54458591e8a4d2e57134d8e422ca067227ecd7dd08caa74c57dd5bb5e2f576` | `incoming/ChatExport_2026-12-17.rar` |
| F-02088 | `ChatExport_2026-12-18.rar` | rar | 27,098,698 | `a0a31c0cc59dff03ec6753b1986f7c8297a9d6fe4c78951991fd46328c28eef8` | `incoming/ChatExport_2026-12-18.rar` |
