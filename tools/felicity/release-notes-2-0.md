Felicity endgame tablebases for xiangqi, **two attackers against none**: every endgame where Red has two attackers (Rooks, Cannons, Horses or Pawns, of the same kind or not) and Black has none, with any advisors and elephants on both sides, **810 endgames**, distance to mate (DTM). 25.25 GB in 14 zips.

**One side to move kept:** only the Red-to-move file of each endgame is in the set (`NAME.w.fexq`), 18.8 % of the full set of both sides (134.2 GB). The prober answers a Black-to-move position with a one-ply search over its Red-to-move children. Black has no attacker, so there are no perpetual checks or chases: one ply always gives the exact value and the files carry no exception tables.

| file | what | size |
|---|---|---:|
| `felicity-xq-2-0-part01.zip` … `part14.zip` | folder `felicity-xq/2-0`, 810 files in all (each zip ≤ 1.9 GB) | 25.25 GB |
| `SHA256SUMS.txt` | every zip, and every file in them | |

- Download all 14 zips and unpack them into the same folder; point the program at `felicity-xq` (the prober searches the sub-folders). The zips are **not compressed** (stored): the files are LZMA-compressed already.
- **Needs the 1-0 set too** (release `felicity-xq-1-0`, unpacks into `felicity-xq/1-0`): when an advisor, elephant or the king captures one of the two attackers, the game goes into a 1-0 endgame.
- **MoonRiver:** *Tools › Download › Felicity* downloads, unpacks and adds them (Settings › Books & EGTBs).
- Format: signature 556683, LZMA, 4 KB blocks, the piece order in the header (as `felicity-xq-1-0`). The public `nguyenpham/FelicityEgtb` refuses these files.
- Each file carries its own checksum in the header (bytes 112-127, covering the whole file), so a file can be checked on its own.

Checked before publishing, against the full set of both sides: the value of both sides to move at every 97th index (4,127,668,957 positions) and, at every 997th index, every move's score as well (401,574,691 positions, 5,439,688,483 move scores): **0 mismatches**; 500 random positions per endgame, both sides: 0 mismatches. The zips were unpacked with Windows' `tar`, all 810 checksums good.

Code and data are freeware / MIT.
