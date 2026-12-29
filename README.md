# Spellhjong

**Spellhjong** is a strategy-based 3D Mahjong Solitaire spelling and vocabulary game available as both a **standalone web browser edition (`index.html`)** and a **Python / GTK 3 desktop application (`spellhjong.py`)**. Every board is generated backwards from a guaranteed solution so that every deal can always be completed.

© 2026 Cindy Krieger · Licensed under [Creative Commons Attribution-NoDerivatives 4.0 International (CC BY-ND 4.0)](https://creativecommons.org/licenses/by-nd/4.0/).  
Board layouts inspired by the GNOME Mahjongg developers.

## Screenshots

### Ages 5–8 · English (US) · Easy · Classic Pyramid
![Ages 5-8 English US Easy Classic Pyramid](screenshots/01_ages5-8_en-us_easy_pyramid.png)

### Ages 11–13 · Dual Mode (English US + French) · Easy · Classic Pyramid
![Ages 11-13 Dual Mode English US and French](screenshots/02_ages11-13_dual_en-fr_easy_pyramid.png)

### Ages 14–16 · Spanish · Standard · Fortress (5-Layer 3D Stack)
![Ages 14-16 Spanish Standard Fortress](screenshots/03_ages14-16_spanish_standard_fortress.png)

### Ages 18+ · Japanese · Difficult · Bridge (5-Layer 3D Stack)
![Ages 18+ Japanese Difficult Bridge](screenshots/04_ages18plus_japanese_difficult_bridge.png)

### Ages 18+ · English (UK) · Expert II · Classic Pyramid (7-Layer 3D Stack)
![Ages 18+ English UK Expert II Classic Pyramid](screenshots/05_ages18plus_en-uk_expert2_pyramid.png)

### Subject Areas — Ages 14–16, Ages 17–18, and Ages 18+ (Standard through Expert II)
- **Ages 14–16 · Chemistry · Standard · Classic Pyramid**
  ![Ages 14-16 Chemistry Standard Classic Pyramid](screenshots/06_ages14-16_chemistry_standard_pyramid.png)
- **Ages 14–16 · History & Geography · Difficult · Bridge**
  ![Ages 14-16 History and Geography Difficult Bridge](screenshots/07_ages14-16_history_difficult_bridge.png)
- **Ages 14–16 · Biology · Standard · Fortress**
  ![Ages 14-16 Biology Standard Fortress](screenshots/08_ages14-16_biology_standard_fortress.png)
- **Ages 17–18 · Medicine · Difficult · Classic Pyramid**
  ![Ages 17-18 Medicine Difficult Classic Pyramid](screenshots/09_ages17-18_medicine_difficult_pyramid.png)
- **Ages 17–18 · Physics · Expert I · Bridge**
  ![Ages 17-18 Physics Expert I Bridge](screenshots/10_ages17-18_physics_expert1_bridge.png)
- **Ages 17–18 · Engineering · Expert I · Fortress**
  ![Ages 17-18 Engineering Expert I Fortress](screenshots/11_ages17-18_engineering_expert1_fortress.png)
- **Ages 18+ · Maths (English UK) · Expert II · Classic Pyramid**
  ![Ages 18+ Maths UK Expert II Classic Pyramid](screenshots/12_ages18plus_maths_expert2_pyramid.png)
- **Ages 18+ · Literature & Law · Expert II · Bridge**
  ![Ages 18+ Literature and Law Expert II Bridge](screenshots/13_ages18plus_literature_expert2_bridge.png)

## How to Play
1. **Pick free tiles in order** to spell each word on the board. A tile is free when no tile sits on top of it and at least its left or right side is open. Clicking a locked tile briefly flashes a red **No Entry** sign over it.
2. **Use the corner emojis and visual clues:** Every tile belonging to the same generating word shares the same full-color corner emoji in opposing corners. Font families group words on `Easy`, `Standard`, and `Expert I`, while ink colors group ancestral etymology roots (`Blue = Greek`, `Black = Latin`, `Orange-Red = English`, `Green = French`, `Purple = German`, `Teal = Other`).
3. **Starter hint & manual hints:** On a fresh board (or after undoing back to the initial board), the first tile of one fully playable word is highlighted in green. Use **Undo**, **Backspace**, or **Hint** along the tray as needed.
4. **Full Screen:** Click the **4-arrow `F11`** button in the top-left corner of the playing board (or press `F11`) to toggle Full Screen.
5. **Best Times:** Enter your player name in the top-left box to track your personal Top 5 fastest times per board combination.

## Features
- **12 Languages:** English (UK), English (US), French, Spanish, German, Italian, Portuguese, Russian, Filipino, Korean, Japanese, and Simplified Chinese — with native orthography, multi-country flag ensembles, and grammatical gender tile shading on gendered languages.
- **Dual Mode (2 Bees, Easy only):** Play two synchronized boards side by side with matched translation pairs between any two supported languages.
- **6 Age Tiers:** `Ages 5–8`, `Ages 8–10`, `Ages 11–13`, `Ages 14–16`, `Ages 17–18`, and `Ages 18+`.
- **Subject Dictionaries:** General (random subject mix), Chemistry, Biology, Medicine, Engineering, Math / Maths, Physics, History & Geography, and Literature & Law — backed by Princeton WordNet cross-referenced with Hunspell.
- **3 Layered 3D Layouts:** `Classic Pyramid`, `Fortress`, and `Bridge`.

## Difficulty & Stacking Progression
| Level | Words | Max Stack Height | Word List | Timer & Hint Rules |
| :--- | :---: | :---: | :---: | :--- |
| **Easy** | 12 | 3 layers | Visible (A–Z) | Open timer; removable-tile highlight for Ages 5–13 |
| **Standard** | 15 | 5 layers | Hidden | Exact-length static tray; no removable-tile highlight |
| **Difficult** | 20 | 5 layers | Hidden | Uniform font (root colors kept); max 10 hints |
| **Expert I** | 25 | 5 layers | Hidden | 60-minute countdown timer (`-5:00` per manual hint) |
| **Expert II** | 30 | 7 layers | Hidden | Uniform font; 60-minute countdown timer (`-5:00` per manual hint); max 10 hints |

## Running the Web Browser Edition
Host `index.html`, `wordnet_en_bank.json`, `multilang_bank.json`, and `spellhjong_icon.png` together (for example via GitHub Pages or any static web server):

```bash
python3 -m http.server 8765 --bind 127.0.0.1
# Open http://127.0.0.1:8765/index.html in your browser
```

## Running the Python Desktop Edition (Linux)
### Requirements
- Python 3 with GTK 3, Cairo, PangoCairo, and `Noto Color Emoji` (`python3-gi`, `python3-gi-cairo`, `gir1.2-gtk-3.0`, `gir1.2-pango-1.0`, `fonts-noto-color-emoji`)

### Launch
```bash
python3 ./spellhjong.py
```

## Modification Log

- **2026 Dec 28 (`v5.8.25` desktop / `v5.8.28-web` browser):** Added `multilang_bank.json` (120,000 entries: 12,000 words each for French, Spanish, German, Italian, Portuguese, Russian, Filipino/Tagalog, Korean, Japanese, and Simplified Chinese from public Hunspell, GNU Aspell, JMdict, and CC-CEDICT dictionaries), expanding Spellhjong to ~154,000+ words across all 12 languages.

- **2026 Dec 28 (`v5.8.24` desktop / `v5.8.27-web` browser):** Renamed application, files, desktop launcher, icon, and project directory from `Spelljhong` to `Spellhjong`.

- **2026 Dec 28 (`v5.8.23` desktop / `v5.8.26-web` browser):** Prevented prefix-collision word pairs (such as `wind` and `window`) from being dealt onto the same board in Single mode, Dual mode, and fallback board generation so spelling a longer word cannot be prematurely cleared by a shorter prefix word.
### 2026 Dec 28 (v5.8.22 / v5.8.25-web)
- Allowed `Expert II` boards in both `spellhjong.py` and `index.html` to stack up to **7 layers high** (`z = 0..6`), while keeping `Easy` capped at 3 layers and `Standard`, `Difficult`, and `Expert I` capped at 5 layers.

### 2026 Dec 28 (v5.8.21 / v5.8.24-web)
- Made board word count strictly increase with every difficulty level in both `spellhjong.py` and `index.html`: **Easy = 12**, **Standard = 15**, **Difficult = 20**, **Expert I = 25**, **Expert II = 30**.

### 2026 Dec 28 (v5.8.20 / v5.8.23-web)
- Fixed automatic starter hint (and next-word tray target selection) in both `spellhjong.py` and `index.html` to require that every tile of the chosen word is currently free and playable, not just its first letter.

### 2026 Dec 28 (v5.8.19 / v5.8.22-web)
- Added a custom golden honeycomb bumblebee icon (`spellhjong_icon.png`) for the Spellhjong desktop window, `.desktop` launcher, and browser tab favicon in place of the default `gnome-mahjongg` icon.

### 2026 Dec 28 (v5.8.18 / v5.8.21-web)
- Shortened the post-clear status line in both `spellhjong.py` and `index.html` to `Eliminated -- X words left` without repeating the cleared word(s).

### 2026 Dec 28 (v5.8.17 / v5.8.20-web)
- Cleared old status comments whenever a new game starts (including after completing a board) in both `spellhjong.py` and `index.html`.
- Updated the post-clear status line to display previously eliminated words alongside how many words remain (`Eliminated: … — N words left`).

### 2026 Dec 28 (v5.8.16 / v5.8.19-web)
- Replaced the monochrome corner glyphs in both `spellhjong.py` and `index.html` with 30 distinct full-color Unicode emojis (`🌸 🌻 🍀 🌹 🌷 🍁 🍄 🌺 🌵 🌴 🌙 ⭐ ☀️ ❄️ 🌈 🔥 💧 💎 🎀 🎈 🔔 👑 🎵 ⚓ 🐚 🐝 🐞 🐢 🐬 🍒`) rendered with `Noto Color Emoji` in opposing corners of each tile.

### 2026 Dec 28 (v5.8.15 / v5.8.18-web)
- Restricted the automatic green first-letter hint in both `spellhjong.py` and `index.html` so it only appears on the initial game board (0 words cleared) or if the player undoes all the way back to the initial board.

### 2026 Dec 28 (v5.8.14 / v5.8.17-web)
- Automatically cleared the `Cleared! <word>` status message once the cleared word leaves the tray (~1.2–1.3s), and immediately refreshed the starter hint and tray slots to match the next playable word's exact letter count in both `spellhjong.py` and `index.html`.

### 2026 Dec 28 (v5.8.13 / v5.8.16-web)
- Removed removable-tile highlighting on `Standard`, `Difficult`, `Expert I`, and `Expert II` across all age groups in both `spellhjong.py` and `index.html` (kept on `Easy` for Ages 5–13 only).
- Added a temporary red No Entry driving symbol (red circle with white horizontal bar, ~0.8s) over any locked tile when clicked.

### 2026 Dec 28 (v5.8.15-web)
- Stacked Standard, Difficult, Expert I, and Expert II web boards up to a maximum height of 5 layers (`z = 0..4`) across `Classic Pyramid`, `Fortress`, and `Bridge`, while keeping `Easy` at a maximum height of 3 layers (`z = 0..2`), with guaranteed backwards-solvable generation and 5-step elevation shading.

### 2026 Dec 28 (v5.8.14-web)
- Updated web board slot trimming and expansion in `index.html` so tiles stack up to a height of 3 layers (`z = 0, 1, 2`) across all board sizes and difficulties, preserving 3-high stacks on smaller boards and capping expansion at 3 layers on larger boards.

### 2026 Dec 28 (v5.8.12 / v5.8.13-web)
- Updated the on-board Full Screen button in both `spellhjong.py` and `index.html` to show four outward-expanding corner arrows when windowed and four inward-pointing corner arrows when in Full Screen, alongside `F11`, and removed the redundant Full Screen popup banner/toast.

### 2026 Dec 28 (v5.8.11 / v5.8.12-web)
- Moved the Full Screen button onto the top-left corner of the playing board in both `spellhjong.py` and `index.html`, enlarged it, and included `(F11)` directly in the button label (`⛶ Full Screen (F11)` / `⛶ Exit Full Screen (F11)`).

### 2026 Dec 28 (v5.8.10 / v5.8.11-web)
- Simplified automatic green starter hints in both `spellhjong.py` and `index.html` so every difficulty level and every age group always highlights the first tile of the next playable word.

### 2026 Dec 28 (v5.8.9 / v5.8.10-web)
- Standardized the Hint button across all five difficulty levels (Easy, Standard, Difficult, Expert I, and Expert II) in both `spellhjong.py` and `index.html` to a single consistent rounded button labeled `Hint`.

### 2026 Dec 28 (v5.8.8 / v5.8.9-web)
- Added a Full Screen toggle button in the top header bar, `F11` keyboard toggle, and an on-screen notice reminding the player they can press `F11` (or `Esc` in the browser) to leave Full Screen mode in both `spellhjong.py` and `index.html`.
- Set the desktop window icon name in `spellhjong.py` to `gnome-mahjongg` to avoid a missing-icon placeholder in the desktop dock.

### 2026 Dec 28 (v5.8.7 / v5.8.8-web)
- Changed Expert I and Expert II automatic green starter hint in both `spellhjong.py` and `index.html` to highlight only the first tile of the next playable word (instead of the first two tiles).

### 2026 Dec 28 (v5.8.7-web)
- Enhanced 3D tile depth and layer legibility in `index.html`: increased per-layer offset (`0.16x`) and tile thickness (`0.15x`), added two-tone directional jade side walls with an ivory middle chamfer, layer-elevation brightness shading by `z`, a top-left face highlight, and stronger soft cast shadows for elevated layers.

### 2026 Dec 28 (v4.3-web)
- Added standalone single-file web browser edition (`index.html`) matching Spellhjong v4.3 (all 8 single languages, flags, gender shading, Easy/Standard/Difficult rules, Quit-to-Easy, and CC BY-ND 4.0 board notice), ready for direct browser play or GitHub Pages.

### 2026 Dec 28 (v4.3)
- Enabled grammatical gender tile shading on all six gendered languages (French, Spanish, German, Italian, Portuguese, Russian): pink for feminine, blue for masculine, pale green for neuter (German & Russian), and warm cream for English.

### 2026 Dec 28 (v4.2)
- Added a **Quit** button on the top ribbon that returns to a fresh **Easy** game (offering to show the word list if quitting an unfinished Standard or Difficult board).
- Updated difficulty progression so players in **Standard** can step up to **Difficult** (with a fresh word list), but cannot drop back down to Standard or Easy unless **Quit** is pressed.

### 2026 Dec 28 (v4.1)
- Replaced the UK/US ribbon toggle with a labeled **Language** dropdown supporting **English (UK)**, **English (US)**, **French**, **Spanish**, **German**, **Italian**, **Portuguese**, and **Russian** (single-language boards).
- Added `lang_words.py` multilingual word banks and upper-left vector country flags for all eight languages.

### 2026 Dec 28 (v4.0)
- Added a discreet `© 2026 Cindy Krieger · CC BY-ND 4.0` licensing notice directly on the bottom-right of the game board.
- Added the active country flag (Union Jack for UK English, Stars & Stripes for US English) in the upper-left corner of the game board.
- Added difficulty-specific board backgrounds and tray tints: green for Easy, blue for Standard, and slate gray for Difficult.
- Changed Latin-rooted word colors and legend from brown to black shades for clear contrast against English (red).

### 2026 Dec 28 (v3.9)
- Scaled difficulty purely by number of words while keeping word selection strictly from the chosen grade/year level and subject dictionary: **Easy** = 12 words, **Standard** = 15 words, **Difficult** = 25 words (or 20 for smaller subject pools).

### 2026 Dec 28 (v3.8)
- Added three difficulty modes: **Easy** (15 words, visible alphabetical list), **Standard** (15 words, hidden list, next-letter hint), and **Difficult** (25 words on expanded 150–152 tile layouts, hidden list, next-letter hint).
- Locked difficulty switching once Standard or Difficult is chosen and always deal a brand-new word list.
- Added a quit prompt in Standard and Difficult modes asking whether the player wants to see the word list before leaving.

### 2026 Dec 28 (v3.7)
- In Standard Mode, `Hint` now brightens only the single next letter tile (continuing any valid selected prefix or showing the starting letter of a playable word) instead of the whole word.
- Choosing Standard Mode now always deals a fresh word list and locks the mode toggle so players cannot switch back and forth to Easy Mode.

### 2026 Dec 28 (v3.6)
- Updated completion dialog phrasing to `"You spelled all 15 words from English (UK) in ..."` (and `from English (US)`).

### 2026 Dec 28 (v3.5)
- Added a `56×56` Backspace key symbol button (`⌫`) beside the curved reverse-arrow `Undo` button on the left of the `_ _ _` tray to remove the last selected letter while keeping the curved reverse arrow for undoing a whole cleared word.

### 2026 Dec 28 (v3.4)
- Moved `Hint` out of the top header bar into a matching `56×56` forward-arrow button on the far right of the `_ _ _` tray, with a quick simultaneous brighten-and-return pulse (`~0.75s`) on the hinted word's tiles.

### 2026 Dec 28 (v3.3)
- Placed a larger (`56×56`) reverse-arrow `Undo` button directly on the far left of the `_ _ _` display tray and restored the centered `CC BY-ND 4.0` footer below.

### 2026 Dec 28 (v3.2)
- Moved the `Undo` button out of the top header bar into a reverse-arrow button in the lower-left corner.

### 2026 Dec 28 (v3.1)
- Added automatic UK English localization for school level labels (`Years 4–6 (Primary)`, `Years 7–9 (KS3)`, `Years 10–11 (GCSE)`, `Sixth Form (A-Level)`, `University`) and subject names (`Math` → `Maths`).
- Added header subtitle and updated `README.md` to highlight 15-word strategy-based spelling, UK & US English, guaranteed-completable boards, Easy current level, and selectable grade/year level and subject dictionaries.

### 2026 Dec 28 (v3.0 — Spellhjong)
- Renamed application to **Spellhjong** (single-language USA & UK English release) and hid the multi-language panel toggle.
- Expanded `word_bank.py` with 55 additional US/UK spelling pairs (`flavour`, `theatre`, `metre`, `defence`, `dialogue`, `cancelled`, `jewellery`, `aluminium`, `sceptical`, `judgement`, `anaemia`, `aeroplane`, `plough`, `cheque`, `tyre`, `grey`, etc.).
- Added `--uk` and `--us` command-line flags.

### 2026 Dec 28 (v2.5)
- Added singular/plural stem deduplication (`word_stem_key`) so both forms of the same word never appear together on the same board.

### 2026 Dec 28 (v2.4)
- Hid the `Speak` and `Muted` header buttons and kept pronunciation disabled across all languages for now.

### 2026 Dec 28 (v2.3)
- Resized layouts (`Classic Pyramid` 94 tiles, `Fortress` 87 tiles, `Bridge` 94 tiles) and updated `generate_solvable_board` to produce exactly 15 words per board.

### 2026 Dec 28 (v2.2)
- Disabled automatic pronunciation by default (`Muted`).

### 2026 Dec 28 (v2.1)
- Made the Easy Mode side word-list panel width dynamically adapt to the longest word on the current board.
- Added automatic pronunciation with a Mute toggle.

### 2026 Dec 28 (v2.0)
- Modularized vocabulary into `word_bank.py` across grades 3–College, academic subjects, commonly misspelled words, ACT/SAT antonyms, US/UK variants, capitalized proper nouns, and nationality roots.
- Sorted Easy Mode side list alphabetically, bolded all capital letters, separated font-by-word from color-shade-by-root, and added Easy Mode timer, completion dialog, and `CC BY-ND 4.0` footer.

### 2026 Dec 28 (v1.0)
- Initial release built with Python 3, GTK 3, Cairo, and PangoCairo with three layered Mahjong layouts, guaranteed-solvable backwards generator, Easy/Standard modes, and falling-tile animation.

### 2026 Dec 28 — v4.4 & v4.4-web
- Expanded to **12 languages**: English (UK), English (US), French, Spanish, German, Italian, Portuguese, Russian, Filipino, Korean, Japanese, and Simplified Chinese.
- Updated word banks with mixed parts of speech (prepositions, pronouns, adjectives, adverbs, infinitives, conjugated verbs), native accents/umlauts/`ß`/`ñ`/`ç`/`ё`, German compound nouns, 4- to 6-character Chinese compounds, and tricky/advanced English words.
- Replaced school-system grade labels with universal age tiers (**Ages 5–8**, **Ages 8–10**, **Ages 11–13**, **Ages 14–16**, **Ages 17–18**, **Ages 18+**) and renamed `General (All)` to `Subject`.
- Raised max word length to 24 characters with dynamic single-row tray scaling and compact-script board sizing for Korean, Japanese, and Simplified Chinese.
- Kept per-word font clues on Easy, Standard, and Expert I; Difficult and Expert II keep etymology root colors with uniform font, a 10-hint maximum, and a right-pointing fat pentagon arrow Hint icon.
- Added **Expert I** (Standard on a 45-minute countdown timer, `-5:00` per hint) and **Expert II** (Difficult on a 45-minute countdown timer, `-5:00` per hint, game over at `00:00`).
- Centered **Spellhjong** on its own top header line with golden honeycomb bumblebee icons on both sides (left bee lit in Single mode, both bees lit in Easy-only Dual mode), with a compact submenu ribbon underneath (`New Game`, `Game Board`, `Age`, `Subject`, `Language`, `Pair`, `Level`, Timer, `Clear`, `Quit`).
- Added **Easy-only Dual/Paired mode** (15 matched translation pairs: Left board, centered left/right-justified translation list, Right board), left-hand word list + far-right vertical multi-country flag ensembles (including New Zealand and nation hover tooltips) in Single mode, and credited the **GNOME Mahjongg developers** for board layout inspiration.



## Dictionary Attribution
- English definitions and expanded vocabulary cross-referenced with Hunspell are sourced from **Princeton WordNet** (Princeton University, "About WordNet", https://wordnet.princeton.edu/, WordNet License) and **Open Multilingual Wordnet (OMW 1.4)**.
