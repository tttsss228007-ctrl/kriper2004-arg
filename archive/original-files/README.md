# Оригинальные файлы (`incoming/`)

Девять файлов были получены напрямую. Они **неизменяемы**: никогда не
редактируйте, не переименовывайте, не перемещайте, не удаляйте и не
перепаковывайте их. `data/raw/` хранит побайтно идентичные рабочие копии.
Таблица сгенерирована из `data/MANIFEST.csv` (проверено по SHA-256).

| ID манифеста | Оригинальный путь | Тип | Байт | SHA-256 |
|---|---|---|---:|---|
| F-02085 | `incoming/0 0 [get-save.com].mp4` | mp4 | 6 520 312 | `758b2e6eaadd197e707c04f1a75256742aca29c29b594099697a5e3f657378ca` |
| F-02086 | `incoming/0 [get-save.com].mp4` | mp4 | 54 697 241 | `0e8f08ffa9cb9c2405069e7cfd927c1991451e944930c88caa9a50a889f08772` |
| F-02087 | `incoming/ChatExport_2026-12-17.rar` | rar | 340 637 844 | `2e54458591e8a4d2e57134d8e422ca067227ecd7dd08caa74c57dd5bb5e2f576` |
| F-02088 | `incoming/ChatExport_2026-12-18.rar` | rar | 27 098 698 | `a0a31c0cc59dff03ec6753b1986f7c8297a9d6fe4c78951991fd46328c28eef8` |
| F-02089 | `incoming/Вставленный Markdown.md` | markdown | 51 618 | `dcc5e09ac75af0634477aaebe8515d2d20cffec9a7f172c22ce482c2ff19423a` |
| F-02090 | `incoming/конец [get-save.com] (1).mp4` | mp4 | 1 346 923 | `ea5accab7735a0e3d58ebee1d29e185deb5b7fe6d6e23a82d48837958bd42fb9` |
| F-02091 | `incoming/майнкрафт летс плей серия 3 [get-save.com] (1).mp4` | mp4 | 44 293 920 | `32ead36b1fd306523ef89cb86ccb254278cfe86464aad79d9abcc374424bb798` |
| F-02092 | `incoming/майнкрафт летс плей серия 666 [get-save.com].mp4` | mp4 | 18 352 581 | `af55b660235d2c933d6733bb60ed84309934c05b363d03b55b1f97d494fd8ddb` |
| F-02093 | `incoming/поздравляем [get-save.com].mp4` | mp4 | 689 650 | `c992f48e69ad12dfc3ffb5d90f9d3a4e41cecb44628270f89420e677776ae85b` |

Всего: **9 файлов, 493 688 787 байт**.

## Рабочие копии в `data/raw/`

| Оригинал | Рабочая копия | ID манифеста |
|---|---|---|
| `0 0 [get-save.com].mp4` | `data/raw/videos/0 0 [get-save.com].mp4` | F-02079 |
| `0 [get-save.com].mp4` | `data/raw/videos/0 [get-save.com].mp4` | F-02080 |
| `конец [get-save.com] (1).mp4` | `data/raw/videos/конец [get-save.com] (1).mp4` | F-02081 |
| `майнкрафт летс плей серия 3 [get-save.com] (1).mp4` | `data/raw/videos/майнкрафт летс плей серия 3 [get-save.com] (1).mp4` | F-02082 |
| `майнкрафт летс плей серия 666 [get-save.com].mp4` | `data/raw/videos/майнкрафт летс плей серия 666 [get-save.com].mp4` | F-02083 |
| `поздравляем [get-save.com].mp4` | `data/raw/videos/поздравляем [get-save.com].mp4` | F-02084 |
| `ChatExport_2026-12-17.rar` | `data/raw/archives/ChatExport_2026-12-17.rar` | F-02076 |
| `ChatExport_2026-12-18.rar` | `data/raw/archives/ChatExport_2026-12-18.rar` | F-02077 |
| `Вставленный Markdown.md` | `data/raw/documents/Вставленный Markdown.md` | F-02078 |

Все девять рабочих копий имеют тот же размер и SHA-256, что и оригиналы.

## Примечания к полученным файлам

- Пять промежуточных MP4 цепочки — копии непубличных видео, полученные через
  сервис загрузки; их измеренные свойства находятся в
  [`../../investigation/video/README.md`](../../investigation/video/README.md) и
  `data/generated/video/video_metadata.json`. Часовое «0» и «конец» в
  `incoming/` имеют разрешение 640×360; более крупные копии 1280×720 пришли как
  вложения чата.
- `Вставленный Markdown.md` — один из девяти оригиналов (полученный
  Markdown-документ); его содержимое и хеш закреплены в манифесте. Не путайте
  его со сгенерированным каталогом или документацией.
- Два RAR-архива распакованы в `data/extracted/chat_exports/`; см.
  [`../chat-exports/README.md`](../chat-exports/README.md).

## Проверка

```powershell
cd D:\2004arg
$env:PYTHONIOENCODING = "utf-8"
python -c "import csv,hashlib,os; rows=[r for r in csv.DictReader(open('data/MANIFEST.csv',encoding='utf-8')) if r['working_path'].startswith('incoming/')]; print(len(rows), all(hashlib.sha256(open(r['working_path'],'rb').read()).hexdigest()==r['sha256'] for r in rows))"
```

Строки манифеста F-02076–F-02093 — каноническая запись происхождения; копия
каталога — [`../../catalog/FILE_MANIFEST.csv`](../../catalog/FILE_MANIFEST.csv).
