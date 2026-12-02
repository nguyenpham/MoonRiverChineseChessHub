Felicity endgame tablebases for xiangqi, **one attacker on each side**: every endgame with one Rook, Cannon, Horse or Pawn on each side and any advisors and elephants, **666 endgames**, distance to mate (DTM) with the perpetual-check and perpetual-chase rules. 20.50 GB in 13 zips.

**One side to move kept:** only the Red-to-move file of each endgame is in the set (`NAME.w.fexq`), 20.6 % of the full set of both sides (99.5 GB). The prober answers a Black-to-move position with a one-ply search over its Red-to-move children. Where one ply cannot give the exact value (positions in or toward a perpetual check or chase cycle), the true value is stored in a **rebuild-exception table** at the end of the file: 28,407,126 positions in all.

| file | what | size |
|---|---|---:|
| `felicity-xq-1-1-part01.zip` … `part13.zip` | folder `felicity-xq/1-1`, 666 files in all (each zip ≤ 1.9 GB) | 20.50 GB |
| `SHA256SUMS.txt` | every zip, and every file in them | |

- Download all 13 zips and unpack them into the same folder; point the program at `felicity-xq` (the prober searches the sub-folders). The zips are **not compressed** (stored): the files are LZMA-compressed already.
- **Needs the 1-0 set too** (release `felicity-xq-1-0`, unpacks into `felicity-xq/1-0`): a capture of one attacker leads into a 1-0 endgame.
- **MoonRiver:** *Tools › Download › Felicity* downloads, unpacks and adds them (Settings › Books & EGTBs).
- Format: signature 556683, LZMA, 4 KB blocks, the piece order in the header, the exception table after the data. Exact answers need a prober with exception-table support (MoonRiver and Banksia built from 2026-11-30 on). Older 556683 probers read the files but not the table: right results, but some Black-to-move positions in perpetual cycles get a different value. The public `nguyenpham/FelicityEgtb` refuses these files.
- Each file carries its own checksum in the header (bytes 112-127, covering the whole file, table included), so a file can be checked on its own.

Checked before publishing, against the full set of both sides: the value of both sides to move at every 97th index (4,486,569,440 positions) and, at every 997th index, every move's score as well (436,503,124 positions, 5,975,301,671 move scores): **0 mismatches**; 500 random positions per endgame, both sides: 0 mismatches. The zips were unpacked with Windows' `tar`, all 666 checksums good.

Code and data are freeware / MIT.
