# Реестр гипотез

Сгенерировано `scripts/build_catalog.py` из [`registry.json`](registry.json).
Компактная таблица также доступна в [`catalog/KNOWN_HYPOTHESES.md`](../catalog/KNOWN_HYPOTHESES.md).

Легенда статусов: **CONFIRMED** — подтверждено (воспроизведено по первичным данным);
**STRONGLY_SUPPORTED** — сильно подтверждается (несколько независимых подтверждений);
**PROBABLE** — вероятно; **HYPOTHESIS** — гипотеза (предложено, не проверено);
**UNVERIFIED** — не проверено (утверждается в чате или внешнем источнике, но не проверено
или не имеет доказательств); **DISPROVEN** — опровергнуто (проверено и противоречит данным
в указанных границах); **INCONCLUSIVE** — неоднозначный результат; **NOT_TESTED** — не тестировалось.

Всего записей: **39**. Счётчики: CONFIRMED 8, STRONGLY_SUPPORTED 5, PROBABLE 2, HYPOTHESIS 4, UNVERIFIED 9, DISPROVEN 10, INCONCLUSIVE 1, NOT_TESTED 0.

| ID | Статус | Гипотеза |
|---|---|---|
| H-01 | **CONFIRMED** | Шесть непубличных видео одного канала образуют подтверждённую цепочку |
| H-02 | **STRONGLY_SUPPORTED** | Каждый следующий скрытый ID закодирован в предыдущем видео |
| H-03 | **CONFIRMED** | Первый скрытый адрес — nZTLI2PK0fE |
| H-04 | **STRONGLY_SUPPORTED** | Двенадцать цифр на спектрограмме указывают буквы в тесте и дают первый ID |
| H-05 | **CONFIRMED** | Флаги стран в кадрах 3-й серии кодируют fE8t0TVPiq0 |
| H-06 | **STRONGLY_SUPPORTED** | Двухчастотная азбука Морзе в 666-й серии кодирует aZF9-KtOEZM |
| H-07 | **STRONGLY_SUPPORTED** | Накопление точек в часовом видео выявляет EB-1yVMK5l8 |
| H-08 | **CONFIRMED** | Удаление каждого четвёртого символа справа в EpqVLMZRup2VRE даёт EpVLMRupVRE |
| H-09 | **CONFIRMED** | Позиции прописных букв, отмеченные смайликами на картинке домика, кодируют mPEs-TdmdQk |
| H-10 | **CONFIRMED** | «конец» показывает подлинные открытые данные RSA-1024 и 128-байтный шифротекст |
| H-11 | **STRONGLY_SUPPORTED** | Шифротекст — RSAES-OAEP(SHA-256, MGF1-SHA-256, пустая метка) под показанным ключом |
| H-12 | **HYPOTHESIS** | Открытый текст RSA — YouTube-URL, ID видео или короткое сообщение |
| H-13 | **UNVERIFIED** | Закрытый ключ, множитель или открытый текст присутствует в проинвентаризованных файлах |
| H-14 | **DISPROVEN** | Файл public.pem из фанатского архива — второй корректный ключ RSA |
| H-15 | **DISPROVEN** | n уязвимо для семейств малых множителей, близких простых, Винера, ROCA или совершенных степеней |
| H-16 | **DISPROVEN** | В FactorDB есть известный нетривиальный множитель n |
| H-17 | **DISPROVEN** | Ограниченные атаки перебором, ECM и rho в этом репозитории восстанавливают ключ или открытый текст |
| H-18 | **HYPOTHESIS** | ASCII-полезная нагрузка SEI 10940707075372865514 — временная метка Unix |
| H-19 | **DISPROVEN** | Полезная нагрузка SEI или UUID декодируется в кандидатные ID l9UzHmMz1-o или 6tczYx4z1Zc |
| H-20 | **UNVERIFIED** | UUID/полезная нагрузка SEI — подложенная автором подсказка ARG |
| H-21 | **DISPROVEN** | 12 пикселей с переходом яркости в финальной фразе несут скрытое сообщение |
| H-22 | **INCONCLUSIVE** | Саундтрек «конец» скрывает разборчивый голос, сообщение Морзе или новый текст |
| H-23 | **CONFIRMED** | Фрагменты голоса в «0 0» образуют два кластера, совпадающих с группами вопросов теста |
| H-24 | **PROBABLE** | 204 печатных символа во вступлении «конец» — намеренная подпись «Цикада 204» |
| H-25 | **DISPROVEN** | Сопоставление пробелов двоичного домика с 11 строками данных или 176 байтами даёт рабочий следующий ID |
| H-26 | **UNVERIFIED** | «Полное решение» с 2ch / рикролл QDia3e12czc — истинное продолжение |
| H-27 | **UNVERIFIED** | Сайт Framer, «Лгунья» и @filipelopes91 относятся к продолжению, которым управляет автор Kriper |
| H-28 | **DISPROVEN** | QR-код в «Лгунье» и скрытое зацикленное видео xDwHtXP4nV0 — прямые подсказки продолжения Kriper |
| H-29 | **UNVERIFIED** | Геохеш 5464TGDCKK от Larper и наводка «Лезь внутрь» декодируются в следующую ссылку |
| H-30 | **CONFIRMED** | o0o.wav содержит текст на спектрограмме K24 L24 K26 |
| H-31 | **HYPOTHESIS** | K24 / L24 / K26 означают Kriper2004 / Larper2004 / Krutoi2006 и ведут к RSA |
| H-32 | **UNVERIFIED** | WAV-файлы Krutoi2006 и отчёт о «втором значении» 11930 дают финальный ответ |
| H-33 | **DISPROVEN** | Регистр шести ID / чтение столбцов Base64url дают рабочую следующую ссылку |
| H-34 | **DISPROVEN** | 67 кандидатных адресов из чтений пробелов/длин/длин слов открывают следующее видео |
| H-35 | **UNVERIFIED** | Существует доступная седьмая ссылка или продолжение после «конец» без открытого текста RSA |
| H-36 | **HYPOTHESIS** | Фраза о двоичном домике, два нуля и 100000 лет кодируют подсказку о пробеле (байт 32) |
| H-37 | **PROBABLE** | Мотив двух красных полумесяцев / «СЧИТАЙ» указывает на цифру 2 в первом ID |
| H-38 | **UNVERIFIED** | nothing.shop / OVERCHESS — продолжение ARG Kriper |
| H-39 | **UNVERIFIED** | 294-часовые видео @shinywr и аномалии длительности скрывают контент ARG |

## H-01

**Шесть непубличных видео одного канала образуют подтверждённую цепочку** — **CONFIRMED**

Все шесть страниц открываются на канале kriper2004 live (UC8BeEVy41Y6cqxLw7Ov26Cw), помечены как непубличные (unlisted), имеют конечную длительность, а даты в метаданных — 6–8 декабря 2026 года.

Доказательства и связанные файлы:

- docs/video-chain.md
- investigation/video-chain/
- data/generated/video/video_metadata.json

Источники:

- https://www.youtube.com/watch?v=LXYMa45krME
- https://www.youtube.com/watch?v=nZTLI2PK0fE
- https://www.youtube.com/watch?v=fE8t0TVPiq0
- https://www.youtube.com/watch?v=aZF9-KtOEZM
- https://www.youtube.com/watch?v=EB-1yVMK5l8
- https://www.youtube.com/watch?v=EpVLMRupVRE
- https://www.youtube.com/watch?v=mPEs-TdmdQk
- data/extracted/chat_exports/ChatExport_2026-12-17/files/ARG_LXYMa45krME_log.md

## H-02

**Каждый следующий скрытый ID закодирован в предыдущем видео** — **STRONGLY_SUPPORTED**

Во всех пяти переходах декодированная строка открывает следующую страницу. Большинство шагов воспроизведено по кадрам и аудио; отдельные этапы опираются на разбор Nyeki, поскольку прямые медиапотоки были недоступны.

Доказательства и связанные файлы:

- docs/video-chain.md
- investigation/video-chain/README.md
- data/extracted/archives/Archive/kriper2004-0-0.md

Источники:

- https://www.youtube.com/watch?v=BDzUZXJ6s90
- https://youtu.be/LXYMa45krME

Примечания: Выходные строки подтверждены; для этапов 2–5 точное авторское прочтение выведено из совпадения результата и стороннего разбора кадров. Исходные потоки пяти промежуточных видео не получены.

## H-03

**Первый скрытый адрес — nZTLI2PK0fE** — **CONFIRMED**

Все 11 символов проверены открытием страницы; позиция 6 — цифра 2 (не 8), позиция 9 — ноль, позиция 10 — строчная f. Все варианты прежней маски ?????8?K??E (проверено 126) вернули 404.

Доказательства и связанные файлы:

- data/extracted/archives/Archive/checked-ids.txt
- data/extracted/chat_exports/ChatExport_2026-12-17/files/ARG_LXYMa45krME_log.md

Источники:

- https://www.youtube.com/watch?v=nZTLI2PK0fE

## H-04

**Двенадцать цифр на спектрограмме указывают буквы в тесте и дают первый ID** — **STRONGLY_SUPPORTED**

Аудио исходного видео содержит двенадцать цифр в порядке появления (0:17→9, 0:27→2, 0:37→1, 0:47→10, 0:57→3, 1:06→4, 1:16→5, 1:26→8, 1:36→7, 1:55→11, 2:05→10, 2:10→6; два значения 10 различаются); задокументированное чтение по тесту и буквам даёт nZTLI2PK0fE.

Доказательства и связанные файлы:

- research/audio/README.md
- evidence/media/source_audio_spectrogram_0-4k.png
- data/extracted/chat_exports/ChatExport_2026-12-17/files/ARG_LXYMa45krME_log.md

Источники:

- https://www.youtube.com/watch?v=LXYMa45krME

Примечания: Спектрограмма цифр объективно воспроизводится. Правила сопоставления включают выбор (какое из двух 10, часы F→f), записанный в прежнем логе; итоговая страница проверена.

## H-05

**Флаги стран в кадрах 3-й серии кодируют fE8t0TVPiq0** — **CONFIRMED**

Три ряда инициалов флагов/иконок с регистром, закодированным высотой, читаются как fE8t / 0TVP / iq0, образуя fE8t0TVPiq0; страница открывается, а источник — разбор на 11:30.

Доказательства и связанные файлы:

- investigation/video-chain/01-first-video.md
- data/extracted/archives/Archive/kriper2004-0-0.md

Источники:

- https://www.youtube.com/watch?v=nZTLI2PK0fE
- https://www.youtube.com/watch?v=BDzUZXJ6s90&t=690s
- https://www.youtube.com/watch?v=fE8t0TVPiq0

Примечания: Прочтение кадров взято из разбора Nyeki; прежний лог сообщает о совпадающем комментарии зрителя и странице. Исходный поток 3-й серии не получен.

## H-06

**Двухчастотная азбука Морзе в 666-й серии кодирует aZF9-KtOEZM** — **STRONGLY_SUPPORTED**

35 сигналов в полосах 127 Гц (строчные) и 197 Гц (прописные) образуют 11 групп Морзе .- --.. ..-. ----. -....- -.- - - --- . --.. --, складывающихся в aZF9-KtOEZM; страница открывается.

Доказательства и связанные файлы:

- investigation/video-chain/02-second-video.md
- research/audio/README.md
- data/extracted/archives/Archive/kriper2004-0-0.md

Источники:

- https://www.youtube.com/watch?v=fE8t0TVPiq0
- https://www.youtube.com/watch?v=BDzUZXJ6s90&t=780s
- https://www.youtube.com/watch?v=aZF9-KtOEZM

Примечания: Таблица прочитана по разбору Nyeki и независимо перепроверена по полосам строк в прежнем логе; прямое аудио 666-й серии было недоступно (HTTP 403).

## H-07

**Накопление точек в часовом видео выявляет EB-1yVMK5l8** — **STRONGLY_SUPPORTED**

Более чем на 108 000 кадрах (30 кадров/с) накопление отмеченных ярких точек восстанавливает лицо и текст EB-1yVMK5l8; 25 ярких точек перепроверены на трёх полноразмерных миниатюрах, а прочтение строчной l подтверждено открытием страницы.

Доказательства и связанные файлы:

- investigation/video-chain/03-third-video.md
- data/extracted/chat_exports/ChatExport_2026-12-17/files/ARG_LXYMa45krME_log.md

Источники:

- https://www.youtube.com/watch?v=aZF9-KtOEZM
- https://www.youtube.com/watch?v=BDzUZXJ6s90&t=830s
- https://www.youtube.com/watch?v=EB-1yVMK5l8

Примечания: Накопление по всем 108 000 кадров взято из анализа Nyeki; в этом репозитории оно не перезапускалось.

## H-08

**Удаление каждого четвёртого символа справа в EpqVLMZRup2VRE даёт EpVLMRupVRE** — **CONFIRMED**

Удаление позиций 3, 7 и 11 (q, Z, 2) оставляет EpVLMRupVRE; правило считает справа, и все C(14,3)=364 подпоследовательности были сгенерированы, причём рабочий ID оказался только один.

Доказательства и связанные файлы:

- investigation/video-chain/04-fourth-video.md
- data/extracted/chat_exports/ChatExport_2026-12-17/files/ARG_LXYMa45krME_log.md

Источники:

- https://www.youtube.com/watch?v=EB-1yVMK5l8
- https://www.youtube.com/watch?v=EpVLMRupVRE

Примечания: Правило счёта справа воспроизводит удалённые позиции; было ли оно задумано автором, независимо не установлено.

## H-09

**Позиции прописных букв, отмеченные смайликами на картинке домика, кодируют mPEs-TdmdQk** — **CONFIRMED**

Последний кадр «поздравляем» скрывает 11 похожих на буквы знаков в предметах быта; смайлики отмечают позиции 2, 3, 6 и 10 как прописные, превращая mpes-tdmdqk в mPEs-TdmdQk. Страница открывается.

Доказательства и связанные файлы:

- investigation/video-chain/05-pozdravlyaem.md
- data/extracted/chat_exports/ChatExport_2026-12-17/files/ARG_LXYMa45krME_log.md

Источники:

- https://www.youtube.com/watch?v=EpVLMRupVRE&t=29s
- https://www.youtube.com/watch?v=mPEs-TdmdQk

## H-10

**«конец» показывает подлинные открытые данные RSA-1024 и 128-байтный шифротекст** — **CONFIRMED**

Финальный экран показывает 1024-битный модуль n (256 шестнадцатеричных символов), e=65537, корректный блок SubjectPublicKeyInfo и 128-байтный шифротекст Base64 (SHA-256 309344fc...570e); SPKI, пересобранный из n и e, совпадает с показанным блоком PUBLIC KEY.

Доказательства и связанные файлы:

- research/rsa/key_inventory.md
- research/rsa/ciphertext_analysis.md
- investigation/rsa/public-key.md
- data/generated/rsa/info.json

Источники:

- https://www.youtube.com/watch?v=mPEs-TdmdQk
- data/processed/video/frames/end_023.png

## H-11

**Шифротекст — RSAES-OAEP(SHA-256, MGF1-SHA-256, пустая метка) под показанным ключом** — **STRONGLY_SUPPORTED**

Экран явно объявляет RSA-1024 / OAEP / SHA-256 / MGF1(SHA-256) / пустую метку / открытый текст UTF-8 / шифротекст Base64; блок занимает 128 байт, c<n, gcd(c,n)=1, символ Якоби равен −1, что соответствует заявленной схеме. Максимальная длина открытого текста — 62 байта.

Доказательства и связанные файлы:

- research/rsa/ciphertext_analysis.md
- research/rsa/generation_hypotheses.md
- data/generated/rsa/info.json

Источники:

- https://www.rfc-editor.org/rfc/rfc8017#section-7.1
- https://www.youtube.com/watch?v=mPEs-TdmdQk

Примечания: Соответствие формату не доказывает, что автор действительно зашифровал сообщение этим ключом; расшифровать его не удалось.

## H-12

**Открытый текст RSA — YouTube-URL, ID видео или короткое сообщение** — **HYPOTHESIS**

62-байтная полезная нагрузка OAEP может вместить 11-символьный ID, короткий URL или 51-байтное русское прощание; одна длина шифротекста не позволяет выбрать между ними.

Доказательства и связанные файлы:

- research/rsa/generation_hypotheses.md
- research/rsa/ciphertext_analysis.md

Источники:

- data/extracted/chat_exports/ChatExport_2026-12-17/files/ARG_LXYMa45krME_log.md

Примечания: Кандидатный открытый текст не найден; 2 070 кодирований OAEP с известным seed и 19 догадок для «сырого» RSA не дали совпадения.

## H-13

**Закрытый ключ, множитель или открытый текст присутствует в проинвентаризованных файлах** — **UNVERIFIED**

Поиск по инвентарю из 2 093 файлов, обоим экспортам чата и заметкам не обнаружил ни закрытого ключа, ни множителя, ни открытого текста; это не доказывает, что их нет в непроверенных или внешних материалах.

Доказательства и связанные файлы:

- research/rsa/key_inventory.md
- research/rsa/generation_hypotheses.md
- catalog/FILE_MANIFEST.csv

Источники:

- data/MANIFEST.csv

## H-14

**Файл public.pem из фанатского архива — второй корректный ключ RSA** — **DISPROVEN**

public.pem (270 Б) — повреждённая перепечатка того же ключа: строгий разбор ASN.1 не проходит, ошибка в полубайте меняет два байта (02 03 -> 09 43) и 10 байт модуля, gcd(n_hex, n_pem)=1, а n_pem делится на 7^2 * 2531. Авторитетный ключ — n_hex+e / пересобранный SPKI.

Доказательства и связанные файлы:

- research/rsa/key_inventory.md
- investigation/rsa/public-key.md
- tests/test_arglab.py

Источники:

- data/extracted/archives/this_serves_no_purpose/this serves no purpose/public.pem
- data/extracted/archives/this_serves_no_purpose/this serves no purpose/make_key.py

## H-15

**n уязвимо для семейств малых множителей, близких простых, Винера, ROCA или совершенных степеней** — **DISPROVEN**

В проверенных границах: нет множителя <= 10^6, нет множителя Ферма за 10 000 000 итераций, Винер не нашёл малого d, быстрый отпечаток ROCA не прошёл на 12 простых, is_power равен False, а НОД по корпусу и шифротексту множителя не выявил.

Доказательства и связанные файлы:

- research/rsa/attacks.md
- data/generated/rsa/bounded_attacks.json
- data/generated/rsa/audit.json

Источники:

- scripts/rsa_bounded_attacks.py

Примечания: DISPROVEN относится только к указанным границам каждого теста и ничего не говорит о факторизуемости в общем случае.

## H-16

**В FactorDB есть известный нетривиальный множитель n** — **DISPROVEN**

Запись FactorDB 1100000016314075127 на момент запроса 18.12.2026 вернула статус C (составное) и множители [[n,1]]; это наблюдение базы данных, а не доказательство сложности факторизации.

Доказательства и связанные файлы:

- research/rsa/attacks.md
- data/generated/rsa/bounded_attacks.json

Источники:

- http://factordb.com/index.php?id=1100000016314075127

## H-17

**Ограниченные атаки перебором, ECM и rho в этом репозитории восстанавливают ключ или открытый текст** — **DISPROVEN**

Брент–Поллард rho (25 165 950 итераций × seed 2,3,5), ECM (60 кривых B1=2000/B2=20000 и 40 кривых B1=11000/B2=110000), пробное деление, Ферма 10 млн, Винер и быстрый аудит CLI не нашли множитель; закрытый ключ и открытый текст не получены.

Доказательства и связанные файлы:

- research/rsa/attacks.md
- data/generated/rsa/bounded_attacks.json
- data/generated/rsa/audit.json
- scripts/rsa_bounded_attacks.py

Источники:

- scripts/rsa_bounded_attacks.py

Примечания: Не проверялись: NFS/GNFS, ECM за пределами границ, неограниченный p−1/p+1, слабости ГПСЧ или неизвестные слабости.

## H-18

**ASCII-полезная нагрузка SEI 10940707075372865514 — временная метка Unix** — **HYPOTHESIS**

При чтении как секунд с 10 знаками после запятой она равна 1094070707.5372865514 с, то есть 2004-09-01T20:31:47.537286Z (23:31:47.537286 в UTC+3). Байты — CONFIRMED; трактовка как метки времени и любое назначение не проверены.

Доказательства и связанные файлы:

- data/generated/video/video_metadata.json
- research/overview.md
- investigation/video/README.md

Источники:

- data/extracted/chat_exports/ChatExport_2026-12-17/video_files/0_0.mp4
- data/extracted/chat_exports/ChatExport_2026-12-18/files/конец.mp4

## H-19

**Полезная нагрузка SEI или UUID декодируется в кандидатные ID l9UzHmMz1-o или 6tczYx4z1Zc** — **DISPROVEN**

Два возможных 64-битных прочтения полезной нагрузки SEI дали l9UzHmMz1-o и 6tczYx4z1Zc; обе страницы вернули 404 в прежнем логе.

Доказательства и связанные файлы:

- data/generated/video/video_metadata.json
- data/extracted/chat_exports/ChatExport_2026-12-17/files/ARG_LXYMa45krME_log.md

Источники:

- data/extracted/chat_exports/ChatExport_2026-12-17/files/ARG_LXYMa45krME_log.md

## H-20

**UUID/полезная нагрузка SEI — подложенная автором подсказка ARG** — **UNVERIFIED**

UUID a4dcf53f-130a-291c-9bd6-1ac002e6bdab и полезная нагрузка встречаются 27 раз в загруженном в чат 1280x720 файле 0_0.mp4, 10 раз в загруженном в чат файле конец.mp4 и один раз в клипе с веб-камеры, но 0 раз в копиях из сервиса загрузки и у фанатов. Происхождение из транскодирования/платформы как минимум столь же правдоподобно.

Доказательства и связанные файлы:

- data/generated/video/video_metadata.json
- investigation/steganography/README.md
- investigation/video/README.md

Источники:

- scripts/video_metadata.py
- evidence/tables/video_metadata.csv

## H-21

**12 пикселей с переходом яркости в финальной фразе несут скрытое сообщение** — **DISPROVEN**

При пороге 105 по сырому Y ровно 12 пикселей пересекают его один раз, все в одном кадре 1566 (первый кадр группы I-кадров); временной последовательности нет, а наиболее вероятное объяснение — разница перекодирования. Поток Морзе/битов не получен.

Доказательства и связанные файлы:

- data/extracted/chat_exports/ChatExport_2026-12-17/files/ARG_LXYMa45krME_log.md
- investigation/steganography/README.md

Источники:

- https://www.youtube.com/watch?v=mPEs-TdmdQk

Примечания: Опровергнуто как временной/стеганографический сигнал в проверенной фразе; сами переходы пикселей — подтверждённое измерение.

## H-22

**Саундтрек «конец» скрывает разборчивый голос, сообщение Морзе или новый текст** — **INCONCLUSIVE**

В проверенных полосах (127/197/1000 Гц, сумма/разность каналов, низкие частоты) саундтрек содержит музыку с периодичностью 2,40 с; отдельного разборчивого голоса, нового текста или устойчивой последовательности Морзе не найдено. Исчерпывающая стеганографическая проверка всех полос не проводилась.

Доказательства и связанные файлы:

- research/audio/README.md
- evidence/media/
- data/extracted/chat_exports/ChatExport_2026-12-17/files/ARG_LXYMa45krME_log.md

Источники:

- data/extracted/chat_exports/ChatExport_2026-12-18/files/конец.mp4

## H-23

**Фрагменты голоса в «0 0» образуют два кластера, совпадающих с группами вопросов теста** — **CONFIRMED**

Корреляция форм волны 11 фрагментов голоса разделила их на группу 1 (позиции 9,2,1,3,4,8,7,11; r=0,876–0,988) и группу 2 (позиции 10,5,10; r=0,908–0,965), что совпадает с двумя группами «10» в последовательности цифр.

Доказательства и связанные файлы:

- research/audio/README.md
- data/extracted/chat_exports/ChatExport_2026-12-17/files/ARG_LXYMa45krME_log.md

Источники:

- data/extracted/chat_exports/ChatExport_2026-12-17/video_files/0_0.mp4

Примечания: Кластеризация — наблюдение; её связь с RSA не установлена.

## H-24

**204 печатных символа во вступлении «конец» — намеренная подпись «Цикада 204»** — **PROBABLE**

Текст вступления содержит ровно 204 непробельных символа (159 букв + 4 цифры + 41 восклицательный знак; 33 из них после ЧЮВАК; всего 171+33=204), что совпадает с «Цикадой 204» из «поздравляем». Подсчёт воспроизводится; авторский замысел не доказан.

Доказательства и связанные файлы:

- investigation/video-chain/06-final.md
- data/extracted/chat_exports/ChatExport_2026-12-17/files/ARG_LXYMa45krME_log.md

Источники:

- https://www.youtube.com/watch?v=mPEs-TdmdQk
- https://www.youtube.com/watch?v=EpVLMRupVRE

## H-25

**Сопоставление пробелов двоичного домика с 11 строками данных или 176 байтами даёт рабочий следующий ID** — **DISPROVEN**

11 позиций пробелов (40,52,59,78,95,108,111,124,136,141,164), сопоставленные с буквами финального текста, половинами POScongratulation и вариантами строк/байтов/столбцов, дали кандидатные 11-символьные строки, например ab20jQN3O2A, 43d5MjKPKI3, bb1bTa5fAD3, 849fc9iYUlA, 504dqSCAW6E, d54dWphrJdA; все проверенные варианты вернули HTTP 404.

Доказательства и связанные файлы:

- data/extracted/chat_exports/ChatExport_2026-12-17/files/ARG_LXYMa45krME_log.md
- data/extracted/archives/Archive/kriper2004-0-0.md

Источники:

- data/extracted/archives/Archive/checked-ids.txt

Примечания: DISPROVEN для проверенных сопоставлений; другие сопоставления остаются возможными.

## H-26

**«Полное решение» с 2ch / рикролл QDia3e12czc — истинное продолжение** — **UNVERIFIED**

Пост на 2ch.org заявляет полное решение, но заканчивается RSA без открытого текста; QDia3e12czc — 10-секундный рикролл 2021 года с чужого канала, поэтому его наличие объясняет совпадения в поиске, но не доказывает, что это открытый текст RSA.

Доказательства и связанные файлы:

- investigation/external-references/README.md
- investigation/comments/README.md

Источники:

- https://2ch.org/sn/res/894993.html
- https://www.youtube.com/watch?v=QDia3e12czc

## H-27

**Сайт Framer, «Лгунья» и @filipelopes91 относятся к продолжению, которым управляет автор Kriper** — **UNVERIFIED**

Сайт Framer (complex-symptoms-830015.framer.app, зеркало testtetesttestes.framer.website) показывает самореферентные страницы-головоломки, видео «?» от @filipelopes91 и карточку @shinywr; он изменился после публикации адреса «?». Общая принадлежность или запланированная связь с ARG Kriper не доказаны.

Доказательства и связанные файлы:

- investigation/websites/README.md
- data/extracted/archives/ПО_САЙТУ/00-READ-ME.txt
- data/extracted/archives/ПО_САЙТУ/framer-report.md

Источники:

- https://complex-symptoms-830015.framer.app/
- https://www.youtube.com/watch?v=DjxAm5Vezuk
- https://www.youtube.com/watch?v=JpeMDfj9VTc
- https://www.youtube.com/@filipelopes91

## H-28

**QR-код в «Лгунье» и скрытое зацикленное видео xDwHtXP4nV0 — прямые подсказки продолжения Kriper** — **DISPROVEN**

QR-код в «Лгунье» на 4:11 ведёт на рикролл от 25.03.2021 (QDia3e12czc); финальный экран на 4:55 указывает на xDwHtXP4nV0 — 464-секундное видео из 48 повторяющихся 290-кадровых петель с чужого канала. Ни то, ни другое не даёт однозначной рабочей ссылки Kriper.

Доказательства и связанные файлы:

- investigation/websites/README.md
- investigation/external-references/README.md

Источники:

- https://www.youtube.com/watch?v=DjxAm5Vezuk
- https://www.youtube.com/watch?v=xDwHtXP4nV0

Примечания: Наблюдения подтверждены; приписывание кластера автору Kriper не проверено (см. H-27).

## H-29

**Геохеш 5464TGDCKK от Larper и наводка «Лезь внутрь» декодируются в следующую ссылку** — **UNVERIFIED**

5464TGDCKK — корректный геохеш (примерно −76.884832, −41.930850; море Уэдделла). 5464 отображается на чтение стихотворения/четверостишия (96 букв / четверостишие 124), а 54/64 — на символы Полибия, но подтверждена только буква Ъ; рабочая ссылка или декодирование TGDCKK не получены.

Доказательства и связанные файлы:

- data/extracted/archives/Archive/kriper2004-0-0.md
- data/extracted/archives/Archive/larper-checks.tsv
- data/extracted/archives/Archive/olezhiki-counts.tsv

Источники:

- https://t.me/larp2004/487

Примечания: Трактовка как темы Антарктиды/Немо и связь с Telegram-каналом kripershifer — гипотезы.

## H-30

**o0o.wav содержит текст на спектрограмме K24 L24 K26** — **CONFIRMED**

Локальный рендер o0o.wav (44,1 кГц, моно, 125,0 с) на 42–68 с показывает текст 'K24 L24 K26'.

Доказательства и связанные файлы:

- evidence/media/o0o_wav_spectrogram_text_42-68s.png
- research/audio/README.md

Источники:

- data/extracted/chat_exports/ChatExport_2026-12-17/files/o0o.wav

## H-31

**K24 / L24 / K26 означают Kriper2004 / Larper2004 / Krutoi2006 и ведут к RSA** — **HYPOTHESIS**

K26 совпадает с публичным ником Krutoi2006; K24/L24 читаются как Kriper2004/Larper2004 (не проверено). Сообщение в чате связывает WAV-файлы Krutoi2006 с наводкой «11930», но связь с открытым текстом RSA не установлена.

Доказательства и связанные файлы:

- research/audio/README.md
- investigation/audio/README.md
- hypotheses/README.md

Источники:

- https://t.me/krutoi2006OMG
- https://data-name-id.github.io/kriper2004-arg-map/

Примечания: Не считать это подтверждённым.

## H-32

**WAV-файлы Krutoi2006 и отчёт о «втором значении» 11930 дают финальный ответ** — **UNVERIFIED**

Сообщение в чате рассказывает о WAV-файлах Krutoi2006, где 0 0.wav трижды говорит 'SOON', а пронумерованный WAV содержит SSTV-изображение Robot-36 с надписью 'SEARCH THE COMMENTS: — 11930 — DISCOVER ITS SECOND MEANING'. WAV-файлов в репозитории нет, утверждение независимо не проверено.

Доказательства и связанные файлы:

- hypotheses/README.md
- data/processed/text/chat_summary.json

Источники:

- https://data-name-id.github.io/kriper2004-arg-map/
- https://github.com/neriusshadow/kriper2004arg

## H-33

**Регистр шести ID / чтение столбцов Base64url дают рабочую следующую ссылку** — **DISPROVEN**

Две таблицы битов регистра 6×11, спаривание по Полибию и выборки из 11 столбцов цифр дали 21 различного кандидата; YouTube oEmbed вернул 10 HTTP 400 и 11 HTTP 404, а контрольные запросы к известным ID — 200.

Доказательства и связанные файлы:

- data/extracted/chat_exports/ChatExport_2026-12-17/files/ARG_LXYMa45krME_log.md
- data/extracted/archives/Archive/larper-checks.tsv

Источники:

- data/extracted/chat_exports/ChatExport_2026-12-17/files/ARG_LXYMa45krME_log.md

Примечания: DISPROVEN только для проверенных 21 кандидата; недоступные или удалённые страницы исключать нельзя.

## H-34

**67 кандидатных адресов из чтений пробелов/длин/длин слов открывают следующее видео** — **DISPROVEN**

Восемь наборов правил (длины, длины слов, трассировки, пробелы, headspace, тройки, million, alternate) дали 67 различных 11-символьных кандидатов; oEmbed вернул 27 HTTP 400 и 40 HTTP 404, тогда как все 16 контрольных запросов вернули 200 с ожидаемыми заголовками.

Доказательства и связанные файлы:

- data/extracted/chat_exports/ChatExport_2026-12-17/files/ARG_LXYMa45krME_log.md

Источники:

- data/extracted/chat_exports/ChatExport_2026-12-17/files/ARG_LXYMa45krME_log.md

Примечания: DISPROVEN для проверенных кандидатов и правил; это не доказательство отсутствия седьмого видео.

## H-35

**Существует доступная седьмая ссылка или продолжение после «конец» без открытого текста RSA** — **UNVERIFIED**

Подтверждённая седьмая ссылка не найдена: шесть страниц цепочки — последние проверенные URL; 67+21 и другие проверенные кандидаты не сработали; открытый текст RSA остаётся неизвестным. Дополнительное продолжение нельзя исключить.

Доказательства и связанные файлы:

- investigation/overview/unresolved-parts.md
- research/rsa/generation_hypotheses.md

Источники:

- data/extracted/chat_exports/ChatExport_2026-12-17/files/ARG_LXYMa45krME_log.md

## H-36

**Фраза о двоичном домике, два нуля и 100000 лет кодируют подсказку о пробеле (байт 32)** — **HYPOTHESIS**

Двоичный домик — 176 байт UTF-8 с 11 пробелами; '00' + '100000' -> 00100000 (байт 32 = пробел); 0000 и 100000 выравниваются с финальным текстом. Наблюдения воспроизводимы, но ни один полученный адрес не сработал.

Доказательства и связанные файлы:

- data/extracted/archives/Archive/kriper2004-0-0.md
- data/extracted/chat_exports/ChatExport_2026-12-17/files/ARG_LXYMa45krME_log.md

Источники:

- https://www.youtube.com/watch?v=LXYMa45krME

## H-37

**Мотив двух красных полумесяцев / «СЧИТАЙ» указывает на цифру 2 в первом ID** — **PROBABLE**

Одна и та же пара красных полумесяцев и слово «СЧИТАЙ» появляются над двоичным домиком, в отражении на воде и в начале 666-й серии; прежний лог трактует это как поддержку цифры 2 в первом адресе.

Доказательства и связанные файлы:

- investigation/video-chain/00-original-video.md
- investigation/video-chain/02-second-video.md
- data/extracted/chat_exports/ChatExport_2026-12-17/files/ARG_LXYMa45krME_log.md

Источники:

- https://www.youtube.com/watch?v=LXYMa45krME
- https://www.youtube.com/watch?v=fE8t0TVPiq0

## H-38

**nothing.shop / OVERCHESS — продолжение ARG Kriper** — **UNVERIFIED**

Сайт (ничего.shop, мерч OVERCHESS) проверен 17.12.2026: 20 экранов, промокод обрабатывается на стороне клиента, 60 с музыки, ключа или подсказки нет. Его запуск в 15:13:16 произошёл примерно через 1 ч после публикации «0 0», а посты о мерче Prometheus не упоминают Kriper.

Доказательства и связанные файлы:

- investigation/websites/README.md
- data/extracted/archives/Archive/kriper2004-0-0.md

Источники:

- https://t.me/overches/501

## H-39

**294-часовые видео @shinywr и аномалии длительности скрывают контент ARG** — **UNVERIFIED**

Два видео @shinywr показывают 294:00:00 и в плеере, и в полях microformat; 100 миниатюр и три уровня контактных листов однородны с RGB 1; аудио — Opus около 3,6 кбит/с. Исходная карточка объясняет присутствие @shinywr, но полное воспроизведение и возможный скрытый контент не проверялись.

Доказательства и связанные файлы:

- investigation/websites/README.md
- investigation/video/README.md
- data/extracted/chat_exports/ChatExport_2026-12-17/files/ARG_LXYMa45krME_log.md

Источники:

- https://www.youtube.com/watch?v=fpw1SADjJt8
- https://www.youtube.com/watch?v=ny2S_jYomUw
- https://www.youtube.com/shorts/a8sxKPMQSCI
