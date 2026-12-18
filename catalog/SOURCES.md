# Реестр источников

Сгенерировано `scripts/build_catalog.py` из `data/MANIFEST.csv` и
`hypotheses/registry.json`. Он перечисляет, откуда взялись архивные байты и на какие
внешние URL ссылаются зарегистрированные утверждения. Метки статуса относятся к отдельным
утверждениям, а не к этой странице; см. [`KNOWN_HYPOTHESES.md`](KNOWN_HYPOTHESES.md).

## Локальные каталоги

| Корень | Файлов на диске | Роль |
|---|---:|---|
| `incoming/` | 9 | Девять полученных оригиналов (неизменяемые; исключены из Git из-за размера и приватности). |
| `data/raw/` | 9 | Побайтно идентичные рабочие копии девяти оригиналов. |
| `data/extracted/` | 2,075 | Распакованные экспорты чата и фанатские архивы (рабочие копии; исключены из Git). |
| `data/processed/` | 69 | Производные текстовые и видеоизвлечения, созданные инструментами (исключены из Git). |
| `data/generated/` | 4 | Небольшие сгенерированные JSON-факты, включённые в Git. |
| `evidence/` | 14 | Отобранные доказательные изображения и таблицы с хешами в `evidence/registry.json`. |
| `hypotheses/` | 2 | Реестр утверждений (`registry.json`) и отрендеренный `README.md`. |
| `research/` | 6 | Подробные исследовательские заметки по RSA и аудио. |
| `reports/` | 5 | Финальный отчёт, сгенерированная сводка этого реестра и индекс исторических отчётов. |

## Строки манифеста по `source_archive`

| Исходный архив / происхождение | Строк | Байт |
|---|---:|---:|
| `ChatExport_2026-12-17.rar` | 1,451 | 382,765,989 |
| `ChatExport_2026-12-18.rar` | 501 | 32,883,196 |
| `ПО САЙТУ.zip` | 49 | 3,936,104 |
| `Archive.zip` | 31 | 151,817,652 |
| `kriper2004-0-0.zip (nested in Archive.zip)` | 27 | 6,667,531 |
| `(none)` | 18 | 987,377,574 |
| `this serves no purpose.zip` | 9 | 12,872,484 |
| `kriper-report.zip` | 7 | 4,883,122 |

## Внешние URL, цитируемые в `hypotheses/registry.json`

Различных URL: **30**. Первичные источники — шесть страниц цепочки и
`LXYMa45krME`; ссылки сообщества и вторичные источники служат доказательством только там,
где связанное утверждение помечено **STRONGLY_SUPPORTED** или **UNVERIFIED**. Отобранные
заметки находятся в [`references/`](../references/youtube.md).

- <http://factordb.com/index.php?id=1100000016314075127>
- <https://2ch.org/sn/res/894993.html>
- <https://complex-symptoms-830015.framer.app/>
- <https://data-name-id.github.io/kriper2004-arg-map/>
- <https://github.com/neriusshadow/kriper2004arg>
- <https://t.me/krutoi2006OMG>
- <https://t.me/larp2004/487>
- <https://t.me/overches/501>
- <https://www.rfc-editor.org/rfc/rfc8017#section-7.1>
- <https://www.youtube.com/@filipelopes91>
- <https://www.youtube.com/shorts/a8sxKPMQSCI>
- <https://www.youtube.com/watch?v=BDzUZXJ6s90>
- <https://www.youtube.com/watch?v=BDzUZXJ6s90&t=690s>
- <https://www.youtube.com/watch?v=BDzUZXJ6s90&t=780s>
- <https://www.youtube.com/watch?v=BDzUZXJ6s90&t=830s>
- <https://www.youtube.com/watch?v=DjxAm5Vezuk>
- <https://www.youtube.com/watch?v=EB-1yVMK5l8>
- <https://www.youtube.com/watch?v=EpVLMRupVRE>
- <https://www.youtube.com/watch?v=EpVLMRupVRE&t=29s>
- <https://www.youtube.com/watch?v=JpeMDfj9VTc>
- <https://www.youtube.com/watch?v=LXYMa45krME>
- <https://www.youtube.com/watch?v=QDia3e12czc>
- <https://www.youtube.com/watch?v=aZF9-KtOEZM>
- <https://www.youtube.com/watch?v=fE8t0TVPiq0>
- <https://www.youtube.com/watch?v=fpw1SADjJt8>
- <https://www.youtube.com/watch?v=mPEs-TdmdQk>
- <https://www.youtube.com/watch?v=nZTLI2PK0fE>
- <https://www.youtube.com/watch?v=ny2S_jYomUw>
- <https://www.youtube.com/watch?v=xDwHtXP4nV0>
- <https://youtu.be/LXYMa45krME>

## Опорные точки воспроизведения

- SHA-256 модуля RSA `n`: `9d6a12b5fa8c4f60261096d24deb26bf29191e36905795cf251327aacea8f9b5`
- SHA-256 SPKI DER RSA: `7c51d196ffd32b4dd3501e371c626cbb217816b6607aa4b368dcebeb85ecc9aa`
- SHA-256 шифртекста RSA: `309344fc892691654e453e48250a45163d44a100138e6c47669dd9b9fea3570e`
- RFC 8017 (RSAES-OAEP): <https://www.rfc-editor.org/rfc/rfc8017>
- Запись FactorDB: <http://factordb.com/index.php?id=1100000016314075127>

Отобранные реестры источников: [`references/youtube.md`](../references/youtube.md),
[`references/websites.md`](../references/websites.md), [`references/github.md`](../references/github.md),
[`references/reddit.md`](../references/reddit.md), [`references/other-sources.md`](../references/other-sources.md),
[`references/chat-links.md`](../references/chat-links.md).
