# WE6FE (GC) — text and font map (2026-12-13)

Technical notes donated to the WE6FE translation community. All offsets are
absolute ISO offsets of the **clean Japanese ISO** (`GW6JEM`, MD5
`db339f4d36b698e0c18de99a91c0c165`) and also apply to the English patch
(qa153/qa154), which does not move data.

`filedata.afs` table: `0x18E860`, little-endian `[offset][size]` from `+8`.

## 1. Text zones (interface / help / names)

These are the ranges changed by the English patch (PPF qa154). Japanese text
that is still untranslated will be inside these ranges (the patch replaced
Japanese with ASCII in place).

| Module | AFS | Range | Bytes | Content |
|---|---|---|---|---|
| select.rel | 16260 | `0x19C16A68-0x19C18E42` | 9,178 | UI: YES/NO/OK/CUP MODE/GROUP INDEX/PARTICIP. |
| | | `0x19C19070-0x19C19247` | 471 | buttons/help |
| | | `0x19C19658-0x19C1982C` | 468 | cup names |
| | | `0x19C19DBC-0x19C1A532` | 1,910 | MODIFY PL/CREATE PLAYER/DELETE |
| | | `0x19C1C470-0x19C25DE5` | 39,285 | COMM NAME pool + help |
| | | `0x19C39181-0x19C41ACA` | 35,145 | player/kit names |
| parameter.rel | 16259 | `0x19B6B747-0x19B7C13D` | 68,086 | player names (full-width) |
| | | `0x19B7C7B1-0x19B850FA` | 35,145 | kit names |
| | | `0x19BA123C-0x19BA2A4B` | 6,159 | team names |
| select1.rel | 16261 | `0x19D0F3F0-0x19D10474` | 4,228 | team names |
| | | `0x19D114E0-0x19D16DF4` | 22,804 | UI + help |
| leagcup.rel | 16255 | `0x1984CD00-0x19850F28` | 16,936 | RANKING/CHART/STATS/help |
| main.rel | 16256 | `0x19A31A48-0x19A322A8` | 2,144 | pause menu + training options |
| | | `0x19A32514-0x19A327C2` | 686 | stadium names |
| | | `0x19A33F58-0x19A34F3D` | 4,069 | country names |
| | | `0x19A376C0-0x19A37D7D` | 1,725 | help |
| | | `0x19A3830A-0x19A38C37` | 2,349 | sound settings |
| memorycard.rel | 16257 | `0x19B30948-0x19B346D8` | 14,752 | option file / replay |
| | | `0x19B40931-0x19B42110` | 6,111 | UI |
| training.rel | 16263 | `0x19D70A48-0x19D71F44` | 5,372 | training menu |
| formation.rel | 16253 | `0x19557FB0-0x195590A8` | 4,344 | USER 1/2/3/DEFAULT/GK… |

Every module also exists as an **FST copy** inside the ISO (the game may load
either). Patch both copies. The FST copies of the RELs are listed in the FST
table at `0xD8500` (31 entries).

### 1.1 Pause menu (main.rel, AFS 16256, FST base `0x1BD33124`)

Range `0x19A31A48-0x19A322A8` (rel `0x1339E8`), FST `0x1BE66B0C-0x1BE6736C`.
The strings are **ASCII in the original** (not Shift-JIS).

| String | AFS | FST |
|---|---|---|
| UNREG. | `0x19A31A48` | `0x1BE66B0C` |
| PLAY | `0x19A31A64` | `0x1BE66B28` |
| CONTINUE | `0x19A31A70` | `0x1BE66B34` |
| FORMATION | `0x19A31A7C` | `0x1BE66B40` |
| CAM | `0x19A31A88` | `0x1BE66B4C` |
| SCREEN OPT. | `0x19A31A90` | `0x1BE66B54` |
| AUDIO | `0x19A31A9C` | `0x1BE66B60` |
| CONFIG PAD. | `0x19A31AA8` | `0x1BE66B6C` |
| EXIT | `0x19A31AB4` | `0x1BE66B78` |
| PAUSE | `0x19A31C5C` | `0x1BE66D20` |
| RESUME | `0x19A31E68` | `0x1BE66F2C` |
| EXIT | `0x19A31E74` | `0x1BE66F38` |
| FORMATION SET | `0x19A31E80` | `0x1BE66F44` |
| FORMATION DATA-UTIL | `0x19A31E90` | `0x1BE66F54` |
| LOAD/SAVE FORMATION | `0x19A31EA4` | `0x1BE66F68` |
| KICKOFF | `0x19A31F30` | `0x1BE66FF4` |

The same range also contains debug strings (BALL TEST, PAD 2-A, REPLAY TEST)
and training options; not all of them are the in-match pause menu.

## 2. Menu font (AFS 16233) — 531 glyphs, 20×20, 8bpp

- AFS entry 16233: 112,026 B compressed, **always 122,592 B decompressed**
  (`0x1DEE0`). zlib stream at `+0x20`.
- Header 0xA0 B: `02 13` = **531 glyphs**, `14 14` = 20×20.
- `+0x20`: **16 page slots** of 8 B: `(u32 count<<16, u32 offset)`.
  15 used, 1 free (index 15 = 0). Counts sum to 531.
- Each page: table of `count` entries × 16 B at its offset:
  `+0x00` u16 BE Shift-JIS code, `+0x02..+0x0B` metrics,
  `+0x0C` u32 BE offset of the glyph stream.
- Glyphs from `0x21E0`: each one a zlib stream, **8bpp, width × height bytes**
  (400 B for a full 20×20 glyph; width/height come from the glyph entry).
- Compressed glyphs use 108,909 B; ~5 KB free in the 122,592 B budget.

Page slots (count, offset):

```
(0x36,0x0A0) (0x3E,0x400) (0xA9,0x7E0) (0x11,0x1270) (0x3D,0x1380)
(0x44,0x1750) (0x1E,0x1B90) (0x06,0x1D70) (0x1A,0x1DD0) (0x05,0x1F70)
(0x05,0x1FC0) (0x09,0x2010) (0x01,0x20A0) (0x01,0x20B0) (0x11,0x20C0)
(0x00,0x0000)
```

**Limit:** you cannot change the decompressed size (the game loads it as
`0x1DEE0`). You can add ~20-30 glyphs using the free 16th page slot and the
~5 KB slack, or replace existing glyphs.

## 3. Bigger fonts with the same 20×20 cell

| AFS | Name | Glyphs | Cell | Raw size |
|---|---|---|---|---|
| 16213 | `ac_m` | **2331** | 20×20 8bpp | 587,968 |
| 16227 | `se_i` | **3294** | 20×20 8bpp | 484,640 |
| 16231 | `wk_s` | 1079 | 16×16 | 207,296 |
| 16232 | `ws_m` | 940 | 14×12 | 117,440 |

**Correction (2026-12-15):** all these fonts are **8bpp**, not 4bpp/1bpp.
Each glyph stream decompresses to **width × height bytes** (1 byte per
pixel), with the width taken from the glyph entry itself (fields at +4/+6,
height at +5/+7). Examples: menu `Ａ` 12×20 = 240 B, `対` 20×20 = 400 B;
`ac_m` `Ａ` 10×20 = 200 B, `対` 20×20 = 400 B. The earlier "200 B = 4bpp"
reading was wrong: it was a narrower glyph.

`ac_m` covers 521 of the 531 codes of the menu font (missing 0x8161, 0x89AA,
0x89E0, 0x8BEE, 0x8DE3, 0x8EAD, 0x9090, 0x94D6, 0x9679, 0xE056).

The font count is the **u16 BE at `+0x00`**, not a byte (this was a source of
confusion).

### 3.1 Resource list of the menu module (main.rel)

At `main.rel` rel `0x1332A8` (AFS `0x19A31308`, FST `0x1BE663CC`) there is a
21-entry u32 list with the module resources, including **9 fonts**:

```
0x3F52 0x3F54 0x3F55 0x3F57 0x3F60 0x3F63 0x3F66 0x3F68 0x3F69
(16210 16212 16213 16215 16224 16227 16230 16232 16233)
```

The 9th (`0x3F69` = 16233, the menu font) is at `0x1332C8`
(AFS `0x19A31328`, FST `0x1BE663EC`).

**Test (done 2026-12-13 by wolfmanonly):** change `0x3F69` to `0x3F55` (16213
`ac_m`) in both copies. Result: no crash, but the menu shows no letters. The
font is 8bpp (no conversion needed), so the cause is still open.

**Flexibility test:** swap two glyph offsets in the 16233 table (e.g. 対 and
戦). If the menu swaps them, the loader uses the table offsets and moving
glyph data is safe.

## 4. COMM NAME

- Pool: `select.rel` `0x19C1C478` (FST `0x1C1F51B8`), **3,927** NUL strings,
  4-byte aligned. **No pointer table**: the game walks the list, so the
  aligned length must be preserved.
- The search grid is a **texture** in AFS 9 (`+0x2760`), shared with NAMES; it
  is not text and is not to be modified.
- Cell → character: `select1.rel` `0x804FFFCC` (RAM), dispatch by page
  (0 hiragana, 1 kanji, 2/3 katakana, 4 …).
- Calls from `select.rel`: `0x80568884`, `0x8056C6E4`, `0x8057451C`,
  `0x80575148`.
- Mode list (notes, not fully verified): `select.rel` section 5 + `0x7D784`;
  pointer table: section 5 + `0x7DBC0`.
- Player → roster: `parameter.rel` name table at `0x19B6B060 + 0x6E7 +
  idx*31` (name at `+0x14`), 2,197 players.
- Player → sound: `0x19B8555C` (2,198 u16, 1-based; `0x2B51` = no COMM).
- Sound → pool index: `0x19C1A58C`; **pool entry = index - 23**.
- Mapping file: `player_comm_map.csv` in this folder (1,615 players mapped).

## 5. Player stats (blocked)

- Table: `main.rel` `0x19A55114`, 44-byte records, step 44.
- Verified fields: age (`+0`, `(v>>1)+15`), height (`+3`, `v-44`), special FK
  (`+7`), foot (`+0x0C` bit 6), OFFENCE (`+0x0F` bits 0..6), DEFENCE (bits
  21..27 of the stats area).
- The other **23 stats are not mapped**. Checked and ruled out: a 25-entry
  (word, shift, mask) table; a uniform 5..8-bit bitfield in the record; the
  page handlers; the 192 `mulli 0x2C` sites; inline `rlwinm` extraction.
- The working copy `0x8042736C` is zero with the stats screen open: the game
  computes the values on the fly.
- Empirical test: changing 6 stats with deltas +1/+2/+3/+4/+4/+6 moved the
  changes into a 7-byte block (`record +8..+14`) that does not decode with any
  simple 5..9-bit packing.
- The same block hides the Fiorentina aliases' fake stats; locating the reader
  would allow real stats and real names.

## 6. Included scripts

`tools/` in this folder:

| Script | Purpose |
|---|---|
| `font_counts.py` | dump the u16 glyph count and Shift-JIS codes of every font |
| `font_pages.py` | dump the 16 page slots of a font |
| `font_space.py` | measure compressed glyph bytes and free space |
| `ppf_ranges.py` | list the text ranges changed by a PPF (map above) |

All of them assume the AFS table at `0x18E860` and the ISO at the paths in
`ISO`/`SRC` constants; adjust the paths before running.
