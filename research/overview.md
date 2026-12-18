# Углублённые исследовательские заметки

Эти заметки сохраняют более длинные RSA- и аудиоанализы, лежащие в основе
страниц расследования. Они — часть существующего архива; новые гипотезы здесь не
вводятся.

- [`rsa/key_inventory.md`](rsa/key_inventory.md) — публичные данные RSA с экрана,
  авторитетный `n_hex`, структура SPKI и повреждённый фанатский `public.pem`.
- [`rsa/ciphertext_analysis.md`](rsa/ciphertext_analysis.md) — значения
  Base64/hex, статистические проверки, параметры OAEP и ограниченные переборы
  кандидатов.
- [`rsa/attacks.md`](rsa/attacks.md) — точные границы и результаты набора атак на
  факторизацию/открытый текст.
- [`rsa/generation_hypotheses.md`](rsa/generation_hypotheses.md) — размеченные
  гипотезы о том, как был сгенерирован ключ и что изменило бы оценку.
- [`audio/README.md`](audio/README.md) — цифры спектрограммы аудио исходника,
  наблюдение `K24 L24 K26` и аудиовложения чата.

## Связанные материалы

- Публичный обзор — [`../docs/investigation-status.md`](../docs/investigation-status.md).
- Итоговый отчёт из девяти разделов —
  [`../reports/FINAL_REPORT.md`](../reports/FINAL_REPORT.md).
- Статусы утверждений зарегистрированы в
  [`../hypotheses/registry.json`](../hypotheses/registry.json).
- Гипотеза о временной метке SEI (H-18) использует загруженные в чат MP4
  размером 1280×720; см.
  [`../data/generated/video/video_metadata.json`](../data/generated/video/video_metadata.json)
  и [`../investigation/video/README.md`](../investigation/video/README.md).
