# MoonRiver Chinese Chess Hub

Free data for **xiangqi (Chinese chess)**: game databases and opening books for
MoonRiver, Banksia, OOBS, OCGDB and any program that reads them.
Everything is published as **GitHub releases** of this repository (see the *Releases* page); the
repository itself holds only this description.

| release (tag) | file | what | size | download (`.7z`) |
|---|---|---|---:|---:|
| `moonrivermasters-db` | `moonrivermasters.ocgdb.db3` | game database, OCGDB (SQLite) | 31.3 MB | 14.8 MB |
| `moonrivermasters-mrbk` | `moonrivermasters.mrbk` | opening book, MoonRiver `.mrbk` | 880 KB | 415 KB |
| `moonrivermasters-obs` | `moonrivermasters.obs.db3` | opening book, OOBS (SQLite, with win/draw/loss) | 9.8 MB | 1.1 MB |
| `felicity-xq-1-0` | `felicity-xq-1-0.zip` | Felicity endgame tablebases, one attacker (§4) | 55.9 MB | (zip) |
| `felicity-xq-1-1` | `felicity-xq-1-1-part01.zip` … `part13.zip` | Felicity endgame tablebases, one attacker on each side (§4.1) | 20.50 GB | (13 zips) |
| `felicity-xq-2-0` | `felicity-xq-2-0-part01.zip` … `part14.zip` | Felicity endgame tablebases, two attackers on one side (§4.2) | 25.25 GB | (14 zips) |

The database and the books are compressed with 7-Zip (LZMA2). Unpack them with 7-Zip, `7z x <file>.7z`, or the
Windows 11 Explorer. **MoonRiver** downloads, unpacks and adds all of them from *Tools › Download*
(Game databases, Opening books, Felicity).

---

## 1. MoonRiver Masters database: `moonrivermasters.ocgdb.db3`

**135,030 xiangqi games between human players**, 1905–2026, duplicates removed.

### 1.1 Which games

- **Rated online games** (the games that carry Elo ratings): kept when **both players are rated
  2500 or more** — 2,496 games.
- **All other games** (over-the-board championships, leagues, opens, team events…): kept when
  **both players are humans**. Games of engines (computer tournaments, engine matches, test runs),
  players named after a program, placeholder names (empty, `NA`, `Red`, `Black`…) and opening
  lines stored as games (a "player" named after an opening) are left out. A player shown only by
  his team or region (`SiChuan`, `ZheJiang`) is kept: those are league games whose player name was
  lost.

### 1.2 Contents

| | count |
|---|---:|
| games | 135,030 |
| players | 16,272 |
| events / sites | 3,402 / 90 |
| comments | 1,051 |
| average length | 81.6 plies |
| games of ≥ 40 plies | 127,554 |
| results: red wins / draws / black wins / none | 50,876 / 46,125 / 38,017 / 12 |
| games from a set-up position (`FEN`) | 57 |

Player names are as the games wrote them: Chinese characters, pinyin (often with the province or
club first, `GuangDong Xu YinChuan`), nicknames of online players. The same player may appear
under several spellings.

### 1.3 Using it

It is a normal OCGDB file (SQLite): MoonRiver opens it in its database viewer, `ocgdb` and `oobs`
read it, and any SQLite tool can query it (tables `Games`, `Players`, `Events`, `Sites`,
`Comments`, `Info`; `Info.Variant` = `xiangqi`). Moves are stored in `Games.Moves2`, encoded; to get
the games as PGN, export them from MoonRiver's database viewer.

```bash
sqlite3 moonrivermasters.ocgdb.db3 "SELECT p.Name, count(*) n FROM Games g JOIN Players p
  ON p.ID IN (g.WhiteID, g.BlackID) GROUP BY p.ID ORDER BY n DESC LIMIT 10"
```

SHA-256 `e3cd923efff1a4fd6fe92d1076cb8e713077465c43200d740ed87b88b331f512`.

---

## 2. MoonRiver Masters opening books

Two books from the database above, made the same way, only the format differs.

### 2.1 How they were made

With **OOBS 4** (https://github.com/nguyenpham/oobs, the xiangqi binary `oobs-xq`), from the games
of the database exported to PGN:

```
oobs-xq -create -in moonrivermasters.pgn -out moonrivermasters.mrbk    -plytake 15 -plycount 40 -hit 3
oobs-xq -create -in moonrivermasters.pgn -out moonrivermasters.obs.db3 -plytake 15 -plycount 40 -hit 3
```

| option | meaning |
|---|---|
| `-plycount 40` | only games of **40 plies or more** |
| `-plytake 15` | each game is read for its **first 15 plies** (lines can reach the position after ply 15) |
| `-hit 3` | a move is kept only if it was played in **at least 3 games** from that position |
| (default) | games without a result, and games from a set-up position, are skipped |

127,551 games passed the filters. OOBS is deterministic: the same games and options give the same
books, byte for byte.

### 2.2 `moonrivermasters.mrbk` — MoonRiver book

The book format of MoonRiver, Banksia and Banksia GUI (xiangqi): a 128-byte header (with the
description), then 16-byte records sorted by key (64-bit key, move, 32-bit weight).

- 55,015 entries.
- Weight of a move = 2 × wins + draws for the side that plays it (OOBS default
  `win=2,draw=1,loss=0`), not scaled. A move with weight 0 (only losses) is not written, which is
  why it has fewer entries than the OOBS book.
- SHA-256 `b207d7a561d78e5c885909ba1d0cc7639e6ef5502fe299586c7a4c27dd8d03ae`.

### 2.3 `moonrivermasters.obs.db3` — OOBS book

An SQLite database that keeps the full statistics, so other books can be made from it later.

- Table `Book(ID, EPD, Move, Active, Win, Draw, Loss, Comment)`, index on `EPD`; `Win/Draw/Loss`
  are for the side that plays the move. Table `Info` holds the description, `Variant` = xiangqi,
  `ItemCount`.
- 56,581 rows (moves) in 38,174 positions; every row has at least 3 games.
- SHA-256 `715adf3ba19ceccd546fde01044ae664598a379a7ca38650a011930b456f6c0e`.

The first moves of red, from the book:

| move | games | red wins | draws | black wins |
|---|---:|---:|---:|---:|
| h2e2 (central cannon, 炮二平五) | 61,752 | 22,663 | 19,346 | 19,743 |
| c3c4 (pawn opening, 兵七进一) | 27,036 | 11,677 | 9,181 | 6,178 |
| g0e2 (elephant opening, 相三进五) | 14,864 | 5,057 | 6,327 | 3,480 |
| b0c2 (horse opening, 马八进七) | 5,473 | 1,967 | 2,010 | 1,496 |
| h2d2 (cannon to the palace corner, 炮二平六) | 4,478 | 1,721 | 1,508 | 1,249 |
| g3g4 (pawn opening, 兵三进一) | 4,239 | 1,835 | 1,158 | 1,246 |

### 2.4 Using them

In MoonRiver or Banksia GUI, add the file as an opening book. From the command line:

```bash
# look the start position up in both books
oobs-xq -in moonrivermasters.obs.db3 -in moonrivermasters.mrbk \
        -fen "rnbakabnr/9/1c5c1/p1p1p1p1p/9/9/P1P1P1P1P/1C5C1/9/RNBAKABNR w - - 0 1" -o printall

# plain SQL on the OOBS book
sqlite3 moonrivermasters.obs.db3 "SELECT Move, Win, Draw, Loss FROM Book
  WHERE EPD = 'rnbakabnr/9/1c5c1/p1p1p1p1p/9/9/P1P1P1P1P/1C5C1/9/RNBAKABNR w - -' ORDER BY 2*Win+Draw DESC"

# make other books from the OOBS one (same depth: 15 plies)
oobs-xq -export -in moonrivermasters.obs.db3 -out mm-hit10.mrbk -hit 10
oobs-xq -export -in moonrivermasters.obs.db3 -out mm-start.epd -plytake 12 -plydelta 0 -hit 100
```

### 2.5 Limits

- The books end after ply 16 (`-plytake 15` + 1): from a later position they have no moves.
- `-hit 3` counts games per move, so a rare but sound move with only 1–2 games is missing.
- Players are told apart by name only; an engine game recorded under human names could not be
  recognised.

---

## 3. SHA-256 of the downloads

| file | SHA-256 |
|---|---|
| `moonrivermasters.ocgdb.db3.7z` | `38c39bcec6c553eca4cade5a6f4445c54e1d244263815f780c8c50c7fbaa138d` |
| `moonrivermasters.mrbk.7z` | `9c35e4fb585fcf0dd24957f3a25211db4c15355912a40a6c85958939fccb5302` |
| `moonrivermasters.obs.db3.7z` | `f0d892d6f2a20f734961dfe92c62e7c8563e053fc21925b93451bee2ca7b3206` |
| `felicity-xq-1-0.zip` | `4ceae3d0da662e8eed477a23742b297ff352218fa2a8a412d46e6673b4db0a0a` |
| `felicity-xq-1-1-part01.zip` | `59e756e864d9b3eeb237822f5da075642073794b1ff65bd01d9105904d9f1a89` |
| `felicity-xq-1-1-part02.zip` | `86597e4ff39e091d1644e78d977da609ce53cc96a9cd3d39eabe4ccc5913188d` |
| `felicity-xq-1-1-part03.zip` | `83bf86722ef0ccfdf982d5616050778527eb95e1112dee313f24b3d40a77812d` |
| `felicity-xq-1-1-part04.zip` | `ef205d930fafa1efa82d21d749b2badc4f14c4a4343178fded6a1ec5b9bf39a7` |
| `felicity-xq-1-1-part05.zip` | `9bf43da8a06fc91e9b09dd7057671892fd4476cd3803bea82f22b8561f42933b` |
| `felicity-xq-1-1-part06.zip` | `9fad794d70717ed7c51f8536a461878d88bc2f81152e35cc5455174b0733a537` |
| `felicity-xq-1-1-part07.zip` | `e0ab7050eafb952fdaac91826c3519fd79d9405066104c003b4f806ac31ebc14` |
| `felicity-xq-1-1-part08.zip` | `f4cd38a6a8a86aa79ce591e85039528e00008f5b450cc5e96ac75c114da6ee75` |
| `felicity-xq-1-1-part09.zip` | `046f043c9ddc277ccc83ad13e8dfb4c4b939b4edfd84c44db2efcb615537b820` |
| `felicity-xq-1-1-part10.zip` | `b5987439e4d19d27e6fec6c19567a7a93a0289a4020dcff933cf52bec64b1004` |
| `felicity-xq-1-1-part11.zip` | `4577d4ed34054ce281ef69d0067407c058fd18e386c37b7a75259f0421165585` |
| `felicity-xq-1-1-part12.zip` | `f60a4965c66d28e9983d50c8238301d482ce6a8e9c68e66054e73a44ccc34991` |
| `felicity-xq-1-1-part13.zip` | `dcf0304f3f0c4d2bd896a9de4cbb5be80cb9f2d091d50794bc3bf74a79ef9a64` |
| `felicity-xq-2-0-part01.zip` | `8a737361dd7ac797531f7374caa91d5cadc175e57a2564327f7ec498dc21b0c5` |
| `felicity-xq-2-0-part02.zip` | `3564f298aefdfb2ebc1cd6adfb6e2a33f138c4a5cba2047e6129dfc11722f5e5` |
| `felicity-xq-2-0-part03.zip` | `8a7b7ae09e6ddadc543f4798b7e41bc2747420532421cb51da061d85ea704978` |
| `felicity-xq-2-0-part04.zip` | `09106f3febcb321e1d9c8d88ed5a9effcb6e6e04e5195ce416d141b948ba9688` |
| `felicity-xq-2-0-part05.zip` | `ed55ecd42e1fc4acc1b413dbddd672d296c9b8a6149d78fedc5122b0f9283daf` |
| `felicity-xq-2-0-part06.zip` | `d1170c2b54eebb170be1b5e39559cf8e99ef269b57c65048bfe63d9cb27ce30e` |
| `felicity-xq-2-0-part07.zip` | `b4b282321145ebc67e2d33b670a74879581f1805ff0ce5cb51c2c5034c39c7ed` |
| `felicity-xq-2-0-part08.zip` | `90775b0c7e0c6c9c02e79045481c5b04711a0d5085311d8ab4486720c8c3d420` |
| `felicity-xq-2-0-part09.zip` | `06b17681aa845cad41a3c33c3ecd39c4b43276e4c2d07d06df1ec05a6f917b3c` |
| `felicity-xq-2-0-part10.zip` | `35cd9ed5431ab383dca2d196a01e26cc0ab209acc127be74241c9b6ddf4c57cf` |
| `felicity-xq-2-0-part11.zip` | `985aaf4920cc027168ff7b4bf670be1a0b54f2355941f96530e640faf484a5f4` |
| `felicity-xq-2-0-part12.zip` | `b8eb7b09817232db5867314e8db235c6e5687dd6230ec859e005789d5a924c87` |
| `felicity-xq-2-0-part13.zip` | `29147f1d47d989122cfa5b9aeb1ed9776f231f3bca8a45fcf3ba9951034da7a3` |
| `felicity-xq-2-0-part14.zip` | `6122a16af81bff7daa013ead765ae2cc9071b79a704ff8b810ee31a1edb8950e` |

## 4. Felicity endgame tablebases, one attacker: `felicity-xq-1-0.zip`

Felicity tablebases for xiangqi: **every endgame with one attacker** (one Rook, Cannon, Horse or Pawn) on one
side, with any advisors and elephants on both sides: **324 endgames**, distance to mate (DTM), with the
perpetual-check and perpetual-chase rules. 55,894,303 bytes of tables, one zip of 55.9 MB.

- **One side to move kept**: only the Red-to-move (White-to-move) file of each endgame is in the set
  (`NAME.w.fexq`). The prober answers a Black-to-move position exactly with a one-ply search over its Red-to-move
  children, so the set answers every probe the full set of both sides answers.
- **Smaller files**: the order of the pieces in each file's index was chosen per endgame (the one that
  compresses best, often the defending king group first), with LZMA settings tuned for these tables. With the
  one side, the set is 0.14 of the full set of both sides (412 MB).
- The zip unpacks into `felicity-xq/1-0/`; point the program at `felicity-xq` (the prober searches the
  sub-folders). It is **stored**, not compressed: the files are LZMA blocks already. The set needs no other
  table (capturing the only attacker leaves a draw).
- **MoonRiver:** *Tools › Download › Felicity* downloads, unpacks and adds it (Settings › Books & EGTBs) in one
  click.
- Format: signature 556683, LZMA, 4 KB blocks, piece order in the header. Read by the Felicity prober of
  2026-10-19 or later: [Felicity EGTB 1.0](https://github.com/nguyenpham/FelicityEgtb) (`src/fegtb`) and the one
  in MoonRiver and Banksia. **Older probers refuse these files**, including the 2024 FelicityEgtb code.
- Each file carries its own checksum in the header (bytes 112-127), so it can be checked on its own;
  `SHA256SUMS.txt` lists the zip and every file inside it.

Checked before publishing: every legal position of every file was read back through the prober and equals
the full set (1,374,503,436 positions, 0 different); probes of both sides to move and every move's score were
compared with the full set (§4 of FelicityEGTBBK `docs/XqCutRepack.md`), 0 mismatches.

Made with `tools/felicity/makezip.py` of this repository.

### 4.1 One attacker on each side: `felicity-xq-1-1-part01.zip` … `part13.zip`

**Every endgame with one attacker on each side** (one Rook, Cannon, Horse or Pawn each) and any advisors and
elephants: **666 endgames**, DTM with the perpetual rules, 20.50 GB of tables in 13 stored zips of at most 1.9 GB.

- **One side to move kept**, as in 1-0: only `NAME.w.fexq`, 20.6 % of the full set of both sides (99.5 GB).
  Black-to-move positions are answered by a one-ply search over the Red-to-move children. Where one ply
  cannot give the exact value (positions in or toward a perpetual check or chase cycle), the true value is
  stored in a **rebuild-exception table** at the end of the file: 28,407,126 positions in all.
- All 13 zips unpack into `felicity-xq/1-1/`, beside `felicity-xq/1-0/`. **The 1-0 set is needed too**: a
  capture of one attacker leads into a 1-0 endgame.
- **MoonRiver:** *Tools › Download › Felicity* has one row per zip.
- Exact answers need a prober with exception-table support: [Felicity EGTB 1.0](https://github.com/nguyenpham/FelicityEgtb)
  (`src/fegtb`), MoonRiver and Banksia built from 2026-11-30 on.
  Older 556683 probers read the files but not the table: right results, but some Black-to-move positions in
  perpetual cycles get a different value. The 2024 FelicityEgtb code refuses these files.
- Each file carries its own checksum (header bytes 112-127, the whole file including the table);
  `SHA256SUMS.txt` lists every zip and every file inside them.

Checked before publishing, against the full set of both sides: both sides to move at every 97th index
(4,486,569,440 positions), and at every 997th index every move's score too (436,503,124 positions,
5,975,301,671 move scores): **0 mismatches**; 500 random positions per endgame: 0 mismatches. All 13 zips
unpacked with Windows' `tar`: 666 checksums good. Details: FelicityEGTBBK `docs/XqCutRepack.md` §7.

Made with `tools/felicity/makezip11.py` of this repository.

### 4.2 Two attackers on one side: `felicity-xq-2-0-part01.zip` … `part14.zip`

**Every endgame with two attackers on one side** (two of Rook, Cannon, Horse, Pawn) against a side with no attacker,
and any advisors and elephants on both sides: **810 endgames**, DTM, 25.25 GB of tables in 14 stored zips of at most
1.9 GB.

- **One side to move kept**, as in 1-0: only `NAME.w.fexq`, 18.8 % of the full set of both sides (134.2 GB).
  Black-to-move positions are answered by a one-ply search over the Red-to-move children. That is always exact here:
  the side without an attacker can never give a perpetual check or chase, so there is no exception table.
- All 14 zips unpack into `felicity-xq/2-0/`, beside `felicity-xq/1-0/`. **The 1-0 set is needed too**: a capture
  of one attacker leads into a 1-0 endgame.
- **MoonRiver:** *Tools › Download › Felicity* has one row per zip.
- Each file carries its own checksum (header bytes 112-127); `SHA256SUMS.txt` lists every zip and every file inside
  them.

Checked before publishing, against the full set of both sides: both sides to move at every 97th index
(4,127,668,957 positions), and at every 997th index every move's score too (401,574,691 positions,
5,439,688,483 move scores): **0 mismatches**; 500 random positions per endgame: 0 mismatches. All 14 zips unpacked
with Windows' `tar`: 810 checksums good. Details: FelicityEGTBBK `docs/XqCutRepack.md` §8.

Made with `tools/felicity/makezipparts.py` of this repository.

## 5. Licence

The data is free to use. The repository is under the MIT licence ([LICENSE](LICENSE)).
