# Сводка расследования

Цепочка из шести видео, опубликованных на непубличном канале **kriper2004 live**
(`UC8BeEVy41Y6cqxLw7Ov26Cw`), — **CONFIRMED**: каждый декодированный адрес
открывает следующую страницу, а шестое видео заканчивается экраном RSA-1024,
открытый текст которого **UNRESOLVED**. Эта страница — точка входа в тематические
страницы расследования; авторитетный реестр утверждений —
[`../../hypotheses/registry.json`](../../hypotheses/registry.json).

Репозиторий — архив, собранный 18 декабря 2026 года. Он фиксирует существующий
материал и не заявляет о расшифровке, подтверждённой седьмой ссылке или новом
расследовании.

## Маршрут кратко

| Шаг | Видео (YouTube ID) | Длительность | Декодированный вывод | Статус |
|---:|---|---:|---|---|
| 0 | `0 0` (`LXYMa45krME`) | 2:22,06 | `nZTLI2PK0fE` | Страница **CONFIRMED**; сопоставление **STRONGLY_SUPPORTED** |
| 1 | `серия 3` (`nZTLI2PK0fE`) | 10:00 | `fE8t0TVPiq0` | Вывод **CONFIRMED**; правило флагов задокументировано по вторичному разбору |
| 2 | `серия 666` (`fE8t0TVPiq0`) | 5:00 | `aZF9-KtOEZM` | **STRONGLY_SUPPORTED**: двухчастотный Морзе |
| 3 | часовое `0` (`aZF9-KtOEZM`) | 1:00:00 | `EB-1yVMK5l8` | **STRONGLY_SUPPORTED**: накопление кадров |
| 4 | `ointofnoretur` (`EB-1yVMK5l8`) | 0:10 | `EpVLMRupVRE` | Вывод **CONFIRMED**; правило удаления — **HYPOTHESIS**/наблюдение |
| 5 | `поздравляем` (`EpVLMRupVRE`) | 0:30 | `mPEs-TdmdQk` | Вывод **CONFIRMED** |
| 6 | `конец` (`mPEs-TdmdQk`) | 1:00 | Блок RSA-1024 | Данные **CONFIRMED**; расшифровка **UNRESOLVED** |

Точные детали этапов и оговорки — на семи страницах, начиная с
[`../video-chain/README.md`](../video-chain/README.md).

## Статус основных направлений

| Направление | Статус | Точка входа |
|---|---|---|
| Цепочка из шести видео и публикации | **CONFIRMED** | [`../../docs/timeline.md`](../../docs/timeline.md) |
| Механика головоломки исходного видео | **STRONGLY_SUPPORTED** | [`../puzzles/README.md`](../puzzles/README.md) |
| Механизмы шифров и кодирования | Вывод **CONFIRMED** / правила чтения **STRONGLY_SUPPORTED** | [`../ciphers/README.md`](../ciphers/README.md) |
| Открытый ключ и шифротекст RSA | **CONFIRMED** | [`../rsa/README.md`](../rsa/README.md) |
| Открытый текст RSA, закрытый ключ, множители | **UNRESOLVED**; ограниченные атаки отрицательны | [`../rsa/previous-attempts.md`](../rsa/previous-attempts.md) |
| Медиастеганография | **INCONCLUSIVE** для проверенных сигналов | [`../steganography/README.md`](../steganography/README.md) |
| Байты UUID/полезной нагрузки SEI | Байты **CONFIRMED**; назначение **UNVERIFIED** | [`../video/README.md`](../video/README.md) |
| Наводки Framer / Larper / 11930 / @shinywr | **UNVERIFIED** | [`../websites/README.md`](../websites/README.md) |
| Прочёсывание комментариев | Отрицательно для ключа/шифротекста/следующего ID в проверенных страницах | [`../comments/README.md`](../comments/README.md) |

## Количество утверждений

На момент консолидации реестр содержит **39** записей: **8 CONFIRMED**,
**5 STRONGLY_SUPPORTED**, **2 PROBABLE**, **4 HYPOTHESIS**, **9 UNVERIFIED**,
**10 DISPROVEN**, **1 INCONCLUSIVE** и **0 NOT_TESTED**. Отрендеренные
представления:
[`../../hypotheses/README.md`](../../hypotheses/README.md) и
[`../../catalog/KNOWN_HYPOTHESES.md`](../../catalog/KNOWN_HYPOTHESES.md).

## Что читать далее

- [`confirmed-findings.md`](confirmed-findings.md) — что установлено.
- [`unresolved-parts.md`](unresolved-parts.md) — что остаётся открытым и что не
  проверялось.
- [`../rsa/README.md`](../rsa/README.md) — итоговое досье RSA.
- [`../../catalog/PREVIOUS_ATTEMPTS.md`](../../catalog/PREVIOUS_ATTEMPTS.md) —
  отрицательные результаты с точными границами.
- [`../../reports/FINAL_REPORT.md`](../../reports/FINAL_REPORT.md) — отчёт из
  девяти разделов.
