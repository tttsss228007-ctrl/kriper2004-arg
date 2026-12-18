# Страницы цепочки видео

Семь страниц описывают исходное видео, пять промежуточных видео и финальный экран
RSA. Цепочка — **CONFIRMED**; точные прочтения переходов размечены на каждой
странице. Краткая таблица маршрута также в
[`../../docs/video-chain.md`](../../docs/video-chain.md), а реестр статусов —
[`../../hypotheses/registry.json`](../../hypotheses/registry.json).

| Шаг | Страница | ID видео | Заголовок на странице | Длительность | Вывод |
|---:|---|---|---|---:|---|
| 0 | [`00-original-video.md`](00-original-video.md) | `LXYMa45krME` | `0` LF `0` | 2:22,06 | `nZTLI2PK0fE` |
| 1 | [`01-first-video.md`](01-first-video.md) | `nZTLI2PK0fE` | майнкрафт летс плей серия 3 | 10:00 | `fE8t0TVPiq0` |
| 2 | [`02-second-video.md`](02-second-video.md) | `fE8t0TVPiq0` | майнкрафт летс плей серия 666 | 5:00 | `aZF9-KtOEZM` |
| 3 | [`03-third-video.md`](03-third-video.md) | `aZF9-KtOEZM` | `0` | 1:00:00 | `EB-1yVMK5l8` |
| 4 | [`04-fourth-video.md`](04-fourth-video.md) | `EB-1yVMK5l8` | `ointofnoretur` | 0:10 | `EpVLMRupVRE` |
| 5 | [`05-pozdravlyaem.md`](05-pozdravlyaem.md) | `EpVLMRupVRE` | поздравляем | 0:30 | `mPEs-TdmdQk` |
| 6 | [`06-final.md`](06-final.md) | `mPEs-TdmdQk` | конец | 1:00 | Блок RSA-1024; открытый текст неизвестен |

```mermaid
flowchart LR
    V0["0 0 — LXYMa45krME<br/>2:22.06"] --> V1["серия 3 — nZTLI2PK0fE<br/>10:00"]
    V1 --> V2["серия 666 — fE8t0TVPiq0<br/>5:00"]
    V2 --> V3["0 (час) — aZF9-KtOEZM<br/>1:00:00"]
    V3 --> V4["ointofnoretur — EB-1yVMK5l8<br/>0:10"]
    V4 --> V5["поздравляем — EpVLMRupVRE<br/>0:30"]
    V5 --> V6["конец — mPEs-TdmdQk<br/>1:00"]
    V6 --> RSA["RSA-1024 / OAEP / SHA-256<br/>открытый текст UNRESOLVED"]
```

## Общая оговорка

Все шесть страниц были открыты на канале `UC8BeEVy41Y6cqxLw7Ov26Cw` и помечены
как unlisted. Сырые потоки пяти промежуточных видео в прежней работе вернули
HTTP 403, поэтому несколько правил чтения опираются на прежний лог
(`ARG_LXYMa45krME_log.md`) и вторичный разбор Nyeki (`BDzUZXJ6s90`). Сама
страница декодированного вывода **CONFIRMED** для каждой ссылки. Правила
доказательств см. в
[`../../docs/methodology.md`](../../docs/methodology.md#3-иерархия-доказательств).
