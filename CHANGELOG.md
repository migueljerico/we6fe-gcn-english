# Changelog

## 1.0 (unreleased - glyph pass pending)

### 2026-12-13 — qa154 (select prompt + memory card strings)
- Translated the last Japanese strings found in `select.rel` and
  `memorycard.rel`, in both the AFS and FST copies:
  - `選択する` + A-button icon -> `SELECT` + icon (the select prompt).
  - `マスターリーグデータ１/２/…` -> `MASTER LEAGUE DATA 1/2/… WILL BE LOADED
    FROM MEMORY CARD SLOT A/B`.
  - `メモリーカードを確認してください` -> `CHECK THE MEMORY CARD`.
- Slot-aligned (10 ranges, no size changes). Included for completeness; their
  on-screen display has not been verified.
- ISO: `game.en.qa154_2026-12-13.iso`
  (`c2c99b359372b977b46d8d965aa292ea`), PPF
  `WinningEleven6FE_GCN_english_v1.0_qa154_2026-12-13.ppf`
  (`7df79560eb760592cd3fd535a755ae90`, 33,841 entries, `MATCH`).

### 2026-12-01 - Fiorentina commentary names
- Restored the original game behaviour for the aliased Fiorentina players:
  their commentary-name field is empty, exactly as in the Japanese original.
  The real players keep their own commentary names.

### 2026-11-29 — qa152 (Fiorentina aliases + stats difficulty documented)
- **Fiorentina (1839-1861):** reverted to Konami's original aliases in both
  roster copies, full-width Shift-JIS. Their stats, nationality and audio are
  still the fake ones, so real names were inconsistent. Team stays
  `FIORENTINA`.
- **Stats:** documented that the code applying the 25 abilities has not been
  located; only age, height, foot, special FK, OFFENCE and DEFENCE are mapped.
- **ISO:** `game.en.qa152_2026-11-29.iso`
  (`eda0dda9fa1a41e010cfe7613b0c28a1`).

### 2026-11-29 — qa150 checkpoint (COMM NAME mapping)
- **COMM NAME:** solved the player -> pool mapping: `player i -> sound T[i+1]`
  -> index in the sound table -> **pool entry = index - 23** (verified with
  Given, Staunton, Breen, Harte and Carr). 92 pool entries corrected to the
  real roster name, slot-aligned.
- The option file stores the per-player **sound id**, not the text; editing the
  COMM name in-game changes that u16 (seen: Given 0x34FA -> 0x34EE).
- **ISO:** `game.en.qa150_2026-11-29.iso`
  (`7c3d84ce7e72a0274b244c4083c381e4`), verified on screen.

### 2026-11-27 — qa148 checkpoint (original Konami bug fixed)
- **Original game bug fixed — starter/substitute name colour.** In Cup
  formation a substitute promoted into the XI kept the blue name (only
  Master League turned it white). Root cause: `formation.rel +0x4B5C`
  chose the colour from the player's roster slot instead of his lineup row
  whenever the mode flag was 0 (all modes except Master League). The same
  instruction is present in the untouched Japanese ISO, so this was a
  Konami bug, not a translation bug. One `nop` per copy (AFS 16253 and
  FST) fixes it; verified on screen.
- **ISO:** `game.en.qa148_2026-11-27.iso`
  (`e0f032ed03aeecfee987de30b599a8d7`), cumulative PPF
  `WinningEleven6FE_GCN_english_v1.0_qa148_2026-11-27.ppf`.

### 2026-11-27 — qa147 checkpoint
- **ISO:** `game.en.qa147_2026-11-27.iso`
  (`30345201c1c07629c9c6db5aee3ae638`), cumulative PPF
  `WinningEleven6FE_GCN_english_v1.0_qa147_2026-11-27.ppf`
  (33,839 entries, verified `MATCH` against the clean JP ISO).
- **NAME editor fixed:** roster names stored in full-width Shift-JIS
  (2 bytes/char); ASCII names blocked the editor. Verified on screen
  (letters, spaces, dots).
- **Season / Growth messages:** 4 remaining Japanese event messages
  (PLAYOFF, ML CHAMPIONSHIP, TINY CUP, MASTERS CUP) translated; 23 English
  strings re-wrapped to fit their boxes (MIN 15'/30'/45' centred).
- **Title credit:** `2026 TRANSLATED BY @migueljerico` baked into the title
  texture (both copies), text-aware CMPR encoding to avoid banding;
  `© 2003 KONAMI...` untouched.
- Korea and Wales COMM names aligned in place; 66 COMM entries normalised;
  DOL boot/error textures rebuilt (disc-read and cover-open screens).

### Text and UI
- Completed the English pass over the main menu, match modes, options,
  help text, confirmations and error dialogs.
- League, cup, Master League, season, transfer and contract screens.
- Team select, formation, tactics, match HUD, results and replay screens.
- Memory-card, training and misc. messages.
- Fixed banner/scoreboard overflows for long team names.
- Fixed formation-menu labels in the FST copy of `formation.rel` (`DEFAULT`,
  `TACTIC`, `TEAM TACTIC`, `BACK LINE`, etc.).
- Re-wrapped the formation help text (`TACTIC SEL.`, `TACTIC`, `ATTITUDE`)
  to fit the narrow centre panel (max 15 characters per line).
- Reviewed and corrected stadium names: `La Bombonera`, `Camp Nou`,
  `National Tokyo`, `Seoul Olympic`, `Yokohama Int.`, `Bloemfontein Rugby`,
  `Train`.
- Translated player-stat labels in `game.rel` and training stats in
  `training.rel` (PASS, DRIBBLE, SHOT, PLAY AREA, DIST(m), GOALS/ATT,
  ON TARGET, TACKLE, SAVES/SHOTS, TIME, SUCCESS, TOTAL, etc.). The INFO 3/3
  team-stat headers are texture/custom-glyph and remain for the glyph pass.
- Translated the remaining FORMATION DATA UTILITY dialogs and standardised
  button prompts (`OK`, `CANCEL`, tight slots use `BACK`); utility menu
  options are uppercase.
- 2026-11-10 audit: synchronized 202 remaining FST menu labels with their
  already-English AFS copies and translated additional help/prompts in
  `enter.rel`, `select.rel`, `leagcup.rel`, `main.rel`, `formation.rel`,
  `select1.rel`, `training.rel` and `memorycard.rel`.

### COMM NAME pass (2026-11-12)
- Located the 3,928-entry commentary-name (COMM NAME) table used by the Edit
  menu: halfwidth Shift-JIS katakana in AFS entry 16260, ISO offsets
  `0x19C1C478`–`0x19C242F0`, 4-byte aligned slots.
- Converted every entry to Latin script using a direct katakana → romaji
  phonetic transliterator (dakuten/handakuten, yōon, extended combinations
  such as ウェ/ティ/ヴァ, and long vowels).
- Cross-matched entries against the ASCII player-name roster in AFS 16259
  (2,197 records). 1,530 entries use a confident real English spelling
  (`ギブン → Given`, `ベッカム → Beckham`, `ジダン → Zidane`,
  `ロイ・キーン → Roy Keane`, `オーウェン → Owen`, `トッティ → Totti`, etc.).
- Remaining 2,398 entries keep the direct phonetic romaji; entries that could
  not be identified with certainty were deliberately not guessed and are
  documented as a future-version TODO.
- Injected in place without moving any data; slots shorter than the romaji
  are abbreviated to keep the mandatory null terminator.
- Author of this pass: **DeepSeek V4.1 Flash 1017**.

### COM NAME search grid pass (2026-11-12)
- Located the fixed COM NAME search grid. It is stored **twice** in the ISO:
  the AFS 16261 copy at ISO offsets `0x19D18AD8`–`0x19D18BD4` and a duplicate
  at `0x1C2F12B0`–`0x1C2F13AC`. The duplicate is the copy the game reads.
- Structure: 10 rows × 2 groups × 5 characters with `24 74 08` / `24 6e` row
  markers and `09 16`-separated single kana.
- Replaced every katakana cell in **both copies** with fullwidth Latin
  letters/digits (`Ａ`–`Ｚ` = `82 60`–`82 79`, `０`–`９` = `82 4F`–`82 58`)
  and blanks with ideographic space (`81 40`), keeping the original 2-byte
  cell size and command markers intact.
- Verified: 0 katakana characters remain in either grid region; both copies
  now display `Ａ Ｂ Ｃ Ｄ Ｅ Ｆ Ｇ Ｈ Ｉ Ｊ Ｋ Ｌ Ｍ Ｎ Ｏ...`.
- Also translated both copies of the simple 44-character katakana table
  (`0x19C2807C` and `0x1C200DBC`) to fullwidth `Ａ`–`Ｚ` + `０`–`９`, in case
  the search screen uses that table instead of the marker table.
- Fixed the first COMM NAME entry that the earlier extraction missed:
  `ｱｰｳｨﾝ` (Irwin) at `0x19C1C470` → `IRWIN`.
- Standardised the bottom-bar `Names Scroll` label to `NAMES SCROLL`
  (both copies).
- Fixed the Teams Edit club records (25 teams, both copies): the placeholder
  region names/codes are now the real club names/codes, e.g.
  `NORMANDIE/NMA` → `PARIS SG/PSG`, `MEDOC/MDC` → `BORDEAUX/BOR`,
  `RIJNKANAAL/RNK` → `AJAX/AJA`, `TOSCANA/TSC` → `FIORENTINA/FIO`,
  `WESTFALEN/WES` → `DORTMUND/BVB`, `MARMARA/MRA` → `DYNAMO KIEV/DYN`.
- Author of this pass: **DeepSeek V4.1 Flash 1017**.

### ISO texture patch pass (2026-11-12)
- Located pre-rendered UI textures inside Zlib-compressed AFS blocks and
  patched them in place (no Dolphin custom textures): decode Konami TEX
  (`64-byte header + 512-byte TLUT + swizzled 8x4 tiles`), paint English over
  the Japanese, re-encode, recompress (always smaller than the original
  slot), write back.
- Patched textures: stats headers (AFS 16234 `+0x01C480`), formation screen
  (AFS 2077 `+0x000080`), formation utility (AFS 2077 `+0x0058C0` and
  AFS 16234 `+0x00C280`), INFO 3/3 stats (AFS 2084 `+0x000080`), pad
  selector (AFS 183 `+0x000560` and AFS 16266 `+0x036A60`).
- Author of this pass: **DeepSeek V4.1 Flash 1017**.

### 14 November 2026 — text fixes, COMM NAME ↔ roster, texture alignment
- Text fixes: MAKE OFFER help re-wrapped (≤42 characters per line);
  DATA SAVE button icons restored in both copies; footer `MATCHES` → `MATCH`
  and `CAMERA` → `CAM`; `SKIPPER SEL.` → `CAPTAIN SEL.`;
  `BACK TO MATCH` → `Back to match.`; remaining formation help descriptions
  re-wrapped to ≤16 characters per line; CHART/CONS. VICT. legends restored
  to `●=win, ▲=draw, ×=loss`; LENGTH unit `D` → `mn`; RESULT headers
  `DIST`/`AREA`/`CENT` → `DIS`/`AR.`/`CEN`; TEAM HISTORY rows re-wrapped
  (`BEST WIN\nSTREAK`, `CHAMPIONSHIP\nWIN`).
- COMM NAME ↔ roster: the 1,898 entries whose katakana exactly matches a
  player in the `parameter.rel` roster now use that player's actual roster
  name (uppercase, truncated to the slot) instead of a phonetic spelling.
  1,174 entries changed; `GIVEN`, `ZIDANE` and `BECKHAM` were already
  correct. The 2,029 entries with no exact roster match were left untouched.
- Formation-utility texture alignment: `DEFAULT`, `USER 1`, `USER 2` and
  `USER 3` moved 1 px down to match the Japanese glyph boxes; `USER 3` also
  moved 1 px left so it aligns with `USER 2`. Both copies patched
  (AFS 2077 `+0x0058C0`, AFS 16234 `+0x00C280`); the background and every
  other texture region were left untouched.
- Author: **DeepSeek V4.1 Flash 1017**.

### 15 November 2026 — text/club/stats/INFO fixes
- TEAM HISTORY: `MASTER LEAGUE START` → `SEASON START` (both copies).
- EDIT CLUBS / Master League: all 40 clubs now use the real fullwidth
  romaji name and 3-letter code in both the AFS and FST copies of the two
  club tables (e.g. `ＢＡＲＣＥＬＯＮＡ`/`ＢＡＲ`, `ＲＥＡＬ　ＭＡＤＲＩＤ`/`ＲＭＡ`,
  `ＤＯＲＴＭＵＮＤ`/`ＢＶＢ`). The internal region aliases
  (`ＣＡＴＡＬＵＮＡ`/`ＣＴＬ`, `ＮＡＶＡＲＲＡ`/`ＮＡＶ`, etc.) were replaced.
- TRANSFER IN: the offer help `Advance to confirm.` now starts on a new
  line, so the hard wrapper no longer splits `Advance`.
- TRANSF. HELP (4 pages): pages 2-4 start with a blank line so their first
  line no longer overlaps the `L x/4 R` page indicator.
- INFO 3/3: removed the opaque black band that covered the table and
  centred `POSS(%)`, `C.LINE(m)` and `TIME` on the Japanese boxes (white
  text on transparency).
- STATS headers: `GOALS`, `ASSIST`, `INJ` and `WIN%`/`STREAK` centred on
  the Japanese column positions.
- USER 1/2/3 + DEFAULT: +1 px right in both copies of the formation-utility
  texture.
- TACTIC SEL.: located the 256×256 C4 tactic-name texture in both copies
  (AFS 2077 `abs 66,011,648`, AFS 16234 `abs 423,396,288`) and replaced the
  11 Japanese names with `NO TACTIC`, `NORMAL`, `CENTRE`, `RIGHT ATTACK`,
  `LEFT ATTACK`, `OPPOSITE ATTACK`, `CHANGE SIDE`, `CB OVERLAP`,
  `ZONE PRESS`, `COUNTER ATTACK`, `OFFSIDE TRAP`; quantised to a 16-level
  grayscale palette with transparent background.
- ALL STARS: the four pages of the shared 512×512 atlas (`0x75BF20`) are now
  English (`1/4` APT/HT/AGE/FOOT/NATION, `2/4` 19 attributes, `3/4` 6 rows,
  `4/4` 19 special abilities), each label centred on the Japanese box with a
  transparent background; the font grid and palettes untouched.
- QA ISO `game.en.qa4_2026-11-15.iso`, MD5
  `b431d307ede3482bce1be112bc27a40a`; cumulative PPF
  `WinningEleven6FE_GCN_english_v1.0_qa4_2026-11-15.ppf` (625,239 bytes,
  MD5 `b431d307ede3482bce1be112bc27a40a`, 17,263 diff entries, `MATCH`).
- Remaining texture work: RANKING headers, formation captain marker,
  TACTIC SEL. names, HIGHLIGHTS banner and ALL STARS.
- Author: **DeepSeek V4.1 Flash 1017**.

### Names
- All 40 club teams translated (long names, short names and 3-letter codes)
  in `parameter.rel`, `main.rel` and `select1.rel`.
- Player-name table translated (31-byte `parameter.rel` table).
- Duplicate name tables in `select.rel` and `memorycard.rel` synchronized.
- Club, national, hidden and classic team names translated where a reliable
  mapping exists.
- `TOSCANA` identified as **Fiorentina** from the in-game crest.
- Fiorentina's placeholder player names (IDs `1839-1861`) were kept/reverted
  because the original commentary audio is synchronized with those aliases.
  The real 2001-02 names were tested and reverted to avoid a text/audio
  mismatch. The team name remains FIORENTINA.
- `VASCO DA GAMA` shortened to `VASCO GAMA` / `VASCO` to fit the formation
  banner; `SPARTAK MOSCOW` shortened to `SPARTAK`.

### Release
- Latest QA candidate ISO: `game.en.qa4_2026-11-15.iso`, MD5
  `b431d307ede3482bce1be112bc27a40a`.
- Candidate PPF: `WinningEleven6FE_GCN_english_v1.0_qa4_2026-11-15.ppf`
  (625,239 bytes, MD5 `b431d307ede3482bce1be112bc27a40a`, 17,263 diff
  entries). It is cumulative from the clean Japanese ISO
  (`db339f4d36b698e0c18de99a91c0c165`); applying it reproduces the QA ISO
  byte-for-byte (`MATCH`).
- This is a test candidate, not the public v1.0 release. The glyph/texture
  pass and final hardware smoke test are still pending.
- Classic-team pass applied: England, France, Netherlands, Italy, Germany,
  Brazil and Argentina. Corrected names include B. Wright, B. Moore, Finney,
  D. Dean, T. Francis, Tusseau, C. Lopez, Genghini, Fontaine, Krol, Muhren,
  Maier, Schnellinger, Vogts, Bonhof, Buchwald, Matthaus, Oscar, Junior,
  Leandro, Toninho Cerezo, Careca, L. Pereira, N. Santos, D. Santos, Gerson,
  Pele, Tostao, Brown, Giusti, Burruchaga and Di Stefano.
- Credits: ADONF (0.3 base), Pino (PS2 reference), and AI assistance started
  with GLM Flash 5.3, continued with Deepseek 4.1 Flash, and completed/polished
  with help from GPT-6 Luna, MiMo-V2.6-Pro, and LongCat 2.5. The glyph/texture
  research and reverse engineering were performed jointly by GPT-6 Luna,
  MiMo-V2.6-Pro, and LongCat 2.5. The 12 November COMM NAME, search-grid and
  texture passes and the 14 November COMM NAME↔roster and texture-alignment
  passes were performed by DeepSeek V4.1 Flash 1017.

### Known issues
- Classic national team names are a best-effort reconstruction; some may be
  approximate because the GameCube aliases/rosters differ from the PS2 ones.
- Fiorentina keeps its original placeholder player names to match the
  commentary audio.
- Some hidden/unlicensed teams may still use placeholder names.
- Some labels are texture-only and remain in Japanese. The 10 November
  screenshots' Cup STATS (`GOALS`/`ASSISTS`/`INJURY`), GROUPS standings and
  INFO 3/3 headers still require the glyph/texture pass even though their
  ordinary text-table entries are English.
- The raw scan still finds Japanese player-name records and a secondary
  235-entry team/region/city alias table in `select1.rel`. These name/data
  tables were not modified in the audit; their visibility/mapping needs
  separate confirmation.
- Some classic historical names may use non-standard spellings.
- Original-engine formation colour bug: after swapping a starter/sub, the
  name colours may not refresh. Present in the original Japanese ISO; not
  caused by the translation.

## 0.3 (ADONF base)

- Original English base for the GameCube version.
- Main menus, team names, options and essential text translated.
- Help menus and some deeper screens left in Japanese.
- See the ADONF 0.3 `readme.txt` for the original notes and credits.
