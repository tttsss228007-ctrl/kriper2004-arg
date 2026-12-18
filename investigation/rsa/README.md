# Досье RSA-1024

Шестое видео, «конец», заканчивается экраном RSA-1024 с объявлением OAEP,
открытым ключом, 128-байтным шифротекстом и финальной фразой. Открытые данные
**CONFIRMED** и внутренне согласованы; открытый текст, закрытый ключ, множители и
seed OAEP — **UNRESOLVED**. Ни одна ограниченная атака их не восстановила.

## Страницы

| Страница | Содержание |
|---|---|
| [`public-key.md`](public-key.md) | Авторитетный `n_hex`, `e=65537`, хеш SPKI DER, сравнение PEM и повреждённый фанатский `public.pem` |
| [`ciphertext.md`](ciphertext.md) | Шифротекст Base64/hex, статистические проверки, параметры OAEP и максимальная длина открытого текста |
| [`previous-attempts.md`](previous-attempts.md) | Ограниченные попытки факторизации/восстановления открытого текста с точными пределами и исходами |
| [`known-results.md`](known-results.md) | Таблица статусов, что можно/нельзя заключить и что изменило бы оценку |

Углублённые заметки: [`../../research/rsa/key_inventory.md`](../../research/rsa/key_inventory.md),
[`../../research/rsa/ciphertext_analysis.md`](../../research/rsa/ciphertext_analysis.md),
[`../../research/rsa/attacks.md`](../../research/rsa/attacks.md) и
[`../../research/rsa/generation_hypotheses.md`](../../research/rsa/generation_hypotheses.md).
Машиночитаемые значения: [`../../data/generated/rsa/info.json`](../../data/generated/rsa/info.json),
[`../../data/generated/rsa/audit.json`](../../data/generated/rsa/audit.json) и
[`../../data/generated/rsa/bounded_attacks.json`](../../data/generated/rsa/bounded_attacks.json).

## Проверенные опорные значения

| Опорное значение | SHA-256 |
|---|---|
| `n` как 128-байтное big-endian | `9d6a12b5fa8c4f60261096d24deb26bf29191e36905795cf251327aacea8f9b5` |
| SPKI DER (162 байта) | `7c51d196ffd32b4dd3501e371c626cbb217816b6607aa4b368dcebeb85ecc9aa` |
| Сырой шифротекст (128 байт) | `309344fc892691654e453e48250a45163d44a100138e6c47669dd9b9fea3570e` |
| Запись FactorDB | `1100000016314075127` — статус `C`, множители `[[n,1]]` на момент запроса |

## Сводка статусов

- Открытый ключ, структура SPKI, шифротекст и объявления на экране:
  **CONFIRMED** (H-10).
- Шифротекст как RSAES-OAEP(SHA-256, MGF1-SHA-256, пустая метка) под показанным
  ключом: **STRONGLY_SUPPORTED** (H-11).
- Открытый текст — URL, ID видео или короткое сообщение: **HYPOTHESIS** (H-12).
- Закрытый ключ/множитель/открытый текст существует в проинвентаризованных
  файлах: **UNVERIFIED** (H-13); такого материала при инвентаризации не найдено.
- `public.pem` — второй ключ: **DISPROVEN** (H-14).
- Ключ слаб для семейств малых множителей/близких простых/Винера/ROCA/совершенных
  степеней: **DISPROVEN в проверенных границах** (H-15).
- У FactorDB есть известный нетривиальный множитель: **DISPROVEN** на момент
  запроса (H-16).
- Ограниченные ECM/rho/перебор восстанавливают ключ или открытый текст:
  **DISPROVEN в записанных границах** (H-17); это не доказательство стойкости.
