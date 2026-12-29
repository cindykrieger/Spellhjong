#!/usr/bin/env python3
"""Spellhjong - Single-Language USA & UK English Word-Spelling Mahjong Solitaire.

Modification log:
2026 Dec 28 (v5.8.25):
- Added multilang_bank.json (120,000 words across FR, ES, DE, IT, PT, RU, TL,
  KO, JA, and ZH from public Hunspell, GNU Aspell, JMdict, and CC-CEDICT packs),
  expanding Spellhjong to ~154,000+ words across all 12 languages.

2026 Dec 28 (v5.8.24):
- Renamed application, files, desktop launcher, icon, and project directory
  from Spelljhong to Spellhjong.

2026 Dec 28 (v5.8.23):
- Prevented prefix-collision word pairs (such as 'wind' and 'window') from
  being dealt onto the same board in Single mode, Dual mode, and fallback
  board generation so spelling a longer word can never be prematurely cleared
  by a shorter prefix word.

2026 Dec 28 (v5.8.22):
- Allowed Expert II boards to stack up to 7 layers high (z = 0..6) while
  keeping Easy at 3 layers and Standard/Difficult/Expert I at up to 5 layers.

2026 Dec 28 (v5.8.21):
- Made board word count strictly increase with every difficulty level:
  Easy = 12, Standard = 15, Difficult = 20, Expert I = 25, Expert II = 30.
- Updated generate_fixed_words_board to support expanding up to 5 layers for
  larger Expert I / Expert II boards (always guaranteed solvable).

2026 Dec 28 (v5.8.20):
- Fixed automatic starter hint selection to require that ALL tiles of the
  chosen word are currently free and playable (not just its first letter).

2026 Dec 28 (v5.8.19):
- Created custom golden honeycomb bumblebee icon (spellhjong_icon.png) and set
  it as the application and desktop launcher icon instead of gnome-mahjongg.

2026 Dec 28 (v5.8.18):
- Shortened post-clear status line to 'Eliminated -- X words left' without
  repeating the cleared word(s).

2026 Dec 28 (v5.8.17):
- Cleared old status comments when a new game starts (including after board
  completion).
- Updated post-clear status line to list previously eliminated words alongside
  how many words remain on the board.

2026 Dec 28 (v5.8.16):
- Replaced monochrome corner glyphs with 30 visually distinct full-color
  Unicode emojis rendered with Noto Color Emoji in opposing tile corners.

2026 Dec 28 (v5.8.15):
- Restricted the automatic green first-letter hint so it only appears on the
  initial game board (0 words cleared) or when the player undoes all the way
  back to the initial board.

2026 Dec 28 (v5.8.14):
- Automatically clear the 'Cleared! <word>' status message when the cleared
  word fades from the tray, and update the next tray to show the next playable
  word's exact letter count.

2026 Dec 28 (v5.8.13):
- Disabled removable-tile highlighting on Standard, Difficult, Expert I, and
  Expert II for all age groups (kept on Easy for Ages 5-13 only).
- Added a temporary red No Entry driving symbol (red circle with horizontal
  white bar, ~0.8s) drawn over any locked tile when clicked.

2026 Dec 28 (v5.8.12):
- Updated the on-board Full Screen button to draw four outward-expanding corner
  arrows when windowed and four inward-pointing corner arrows when in Full
  Screen, paired with 'F11', and removed the redundant Full Screen info banner.

2026 Dec 28 (v5.8.11):
- Moved the Full Screen button onto the top-left of the playing board, enlarged
  it (200x42), and included '(F11)' directly in the button label.

2026 Dec 28 (v5.8.10):
- Simplified automatic green starter hint to always highlight the first tile of
  the next playable word across all difficulty levels and all age groups.

2026 Dec 28 (v5.8.9):
- Standardized the Hint button across all five difficulty levels (Easy,
  Standard, Difficult, Expert I, and Expert II) to a single consistent rounded
  button labeled 'Hint'.

2026 Dec 28 (v5.8.8):
- Added a Full Screen toggle button in the top header bar, F11 keyboard toggle,
  and an on-screen notice reminding the player they can press F11 to leave
  Full Screen mode.
- Set default window icon name to 'gnome-mahjongg' to avoid a missing-icon
  placeholder in the desktop dock.

2026 Dec 28 (v5.8.7):
- Changed Expert I and Expert II automatic green starter hint to highlight only
  the first tile of the next playable word (instead of the first two tiles).

2026 Dec 28 (v4.4):
- Expanded single-language support to 12 languages: English (UK), English (US),
  French, Spanish, German, Italian, Portuguese, Russian, Filipino, Korean,
  Japanese, and Simplified Chinese.
- Updated word banks with mixed parts of speech (prepositions, pronouns,
  adjectives, adverbs, infinitives, conjugated verbs), native accents/umlauts/
  ß/ñ/ç/ё, German compound nouns, 4- to 6-character Chinese compounds, and
  tricky/advanced English spelling words.
- Replaced school-system grade labels with universal age tiers: Ages 5–8,
  Ages 8–10, Ages 11–13, Ages 14–16, Ages 17–18, and Ages 18+.
- Changed "General (All)" subject label to "Subject".
- Raised max word length to 24 characters with dynamic single-row tray slot &
  font scaling, plus compact-script board sizing for Korean, Japanese, and
  Simplified Chinese.
- Kept per-word font clues on Easy, Standard, and Expert I; Difficult and
  Expert II keep etymology root colors with uniform font, a 10-hint maximum,
  and a right-pointing fat pentagon arrow Hint icon.
- Added Expert I (Standard on a 1-hour countdown timer, -5:00 per hint) and
  Expert II (Difficult on a 1-hour countdown timer, -5:00 per hint, game
  over at 00:00).
- Centered Spellhjong on its own top header line with no description, flanked
  on both sides by a golden honeycomb hexagon containing a bumblebee (left bee
  lit in Single mode, both bees lit in Easy-only Dual mode), with the compact
  submenu ribbon underneath (New Game, Game Board, Age, Subject, Language,
  Pair, Level, Timer, Clear, Quit).
- Added Easy-only Dual/Paired mode (15 matched translation pairs: Left board,
  centered left/right-justified translation list, Right board), trimmed side
  panel padding for extra board room, vertical multi-country flag ensembles
  down the outer edges, and GNOME Mahjongg layout inspiration credit.

2026 Dec 28 (v4.3):
- Enabled grammatical gender tile shading across all gendered languages
  (French, Spanish, German, Italian, Portuguese, Russian): slight/stronger
  pink for feminine, slight/stronger blue for masculine, pale/stronger green
  for neuter (German and Russian), while keeping English tiles warm cream.

2026 Dec 28 (v4.2):
- Added a Quit button on the top ribbon that returns the player to a fresh
  Easy game (prompting first to optionally view the word list if quitting an
  unfinished Standard or Difficult board).
- Updated difficulty progression to allow moving upward from Standard to
  Difficult (with a fresh word list), while preventing dropping back down to
  Standard or Easy unless Quit is pressed.

2026 Dec 28 (v4.1):
- Replaced the UK/US ribbon toggle with a labeled Language dropdown offering
  English (UK), English (US), French, Spanish, German, Italian, Portuguese,
  and Russian (single-language mode per selection).
- Added lang_words.py word banks and upper-left vector country flags for
  Spain, Germany, Italy, Portugal, and Russia alongside UK, US, and France.

2026 Dec 28 (v4.0):
- Rendered a discreet CC BY-ND 4.0 licensing notice directly on the bottom-right
  of the game board canvas.
- Rendered the active country flag (Union Jack for UK English, Stars & Stripes
  for US English, French tricolor for French panels) in the upper-left corner
  of the game board.
- Added difficulty-specific board backgrounds and tray tints: green for Easy,
  blue for Standard, and slate gray for Difficult.
- Changed Latin-rooted word color palette and legend from brown to black shades
  for clear contrast against English (red).

2026 Dec 28 (v3.9):
- Scaled difficulty purely by board word count while keeping vocabulary
  driven strictly by the chosen grade/year level and subject dictionary:
  Easy = 12 words (74-76 tile layouts), Standard = 15 words (87-94 tile
  layouts), Difficult = 25 words (144-152 tile layouts, or 20 words when a
  narrow subject pool has fewer unique stems).

2026 Dec 28 (v3.8):
- Added three difficulty levels: Easy (15 words), Standard (15 words, hidden
  list, next-letter hint), and Difficult (25 words on expanded 150-152 tile
  layouts, hidden list, next-letter hint).
- Replaced the Easy/Standard toggle with a Difficulty dropdown that locks
  once Standard or Difficult is chosen and always deals a fresh word list.
- Added a window-close prompt in Standard and Difficult modes when words
  remain, asking whether the player wants to see the full word list before
  leaving.

2026 Dec 28 (v3.7):
- In Standard Mode, Hint now brightens only the single next letter tile
  (continuing the player's current valid prefix if one is selected, or
  showing the first letter of a playable word) instead of the whole word.
- Switching into Standard Mode now always restarts with a brand-new word
  list and locks the mode toggle so players cannot switch back and forth
  to peek at Easy Mode's word list.

2026 Dec 28 (v3.6):
- Updated completion dialog wording to use the preposition "from" before the
  words' language (e.g., "You spelled all 15 words from English (UK) in ...").

2026 Dec 28 (v3.5):
- Added a Backspace key symbol button (pentagon outline with X) right next
  to the curved reverse-arrow Undo button on the left of the _ _ _ tray to
  remove just the last selected letter, keeping the curved reverse arrow for
  undoing a whole cleared word.

2026 Dec 28 (v3.4):
- Removed the Hint text button from the header bar and added a matching
  56x56 forward-arrow Hint button on the far right of the _ _ _ tray.
- Replaced persistent green hint highlighting with a brief simultaneous
  brightening pulse (~0.75s) on the hinted word's tiles that smoothly
  returns to normal.

2026 Dec 28 (v3.3):
- Moved the Undo reverse-arrow button into the _ _ _ display tray on the far
  left as a larger (54x54) clickable vector button, restoring the centered
  CC BY-ND 4.0 footer bar below.

2026 Dec 28 (v3.2):
- Removed the Undo button from the upper header bar and placed it as a
  reverse-arrow button (edit-undo-symbolic) in the lower-left corner.

2026 Dec 28 (v3.1):
- Localized Grade/Year level labels and subject names when toggling between
  US English and UK English (UK: Years 4-6 (Primary), Years 7-9 (KS3),
  Years 10-11 (GCSE), Sixth Form (A-Level), University; Math -> Maths).
- Added concise game subtitle in the header bar noting 15-word strategy
  spelling, guaranteed solvable, US/UK English, selectable level & subject.

2026 Dec 28 (v3.0 - Spellhjong):
- Renamed application to Spellhjong (single-language USA & UK English release).
- Hid the EN | FR double-panel toggle so this release focuses cleanly on
  single-language USA English and UK English.
- Expanded word_bank.py with 55 additional authentic US/UK spelling pairs
  (flavour, theatre, metre, defence, dialogue, cancelled, jewellery, aluminium,
  sceptical, judgement, anaemia, aeroplane, plough, cheque, tyre, grey, etc.).
- Added --uk and --us command-line flags to launch directly in UK or US English.

2026 Dec 28 (v2.5):
- Prevented singular and plural forms of the same word (e.g. 'forest' and
  'forests', 'city' and 'cities') from appearing together on the same board
  via stem deduplication in generate_solvable_board.

2026 Dec 28 (v2.4):
- Removed the Speak and Muted buttons from the header bar and kept audio
  pronunciation disabled across all languages (English and foreign languages)
  for now.

2026 Dec 28 (v2.3):
- Updated all three Mahjong Solitaire layouts (Classic Pyramid: 94 tiles,
  Fortress: 92 tiles, Bridge: 94 tiles) and the backwards board generator
  to produce exactly 15 words per board.

2026 Dec 28 (v2.2):
- Disabled automatic pronunciation by default (`muted = True`, Sound button
  starts as "Muted") until a higher-quality pronunciation engine/audio source
  is configured.

2026 Dec 28 (v2.1):
- Made the Easy Mode side word-list panel width adapt dynamically to the
  longest word currently on the board (including French translations in
  double-panel mode) using Pango pixel measurements.
- Enabled automatic pronunciation whenever a word is spelled and cleared
  (in both single-language and double-panel modes), with a Mute toggle
  button in the header bar so players can silence auto-speech if desired.

2026 Dec 28 (v2.0):
- Modularized vocabulary into word_bank.py with 325+ entries spanning school
  grade levels (3rd Grade through College), academic subjects (Chemistry,
  Biology, Medicine, Engineering, Mathematics, Physics, History & Geography,
  Literature & Law), commonly misspelled words, ACT/SAT words with antonym
  pairs, US/UK spelling variants, and capitalized proper nouns (excluding
  people's first names).
- Sorted the Easy Mode side word list alphabetically (case-insensitive).
- Changed tile lettering to preserve exact lowercase/capitalized spelling and
  bold all capital letters automatically via Pango.
- Separated visual cues: individual generating words are grouped by distinct
  font families/styles, while etymology/nationality roots are grouped by color
  shades (Blue: Greek, Brown: Latin, Red: English, Green: French, Purple:
  German/Norse, Teal: Other).
- Added US / UK English spelling toggle, Grade Level selector, Academic Subject
  selector, live Easy Mode timer (MM:SS) with completion compliment dialog,
  Pronounce audio button with language-specific voice routing (espeak-ng /
  espeak / spd-say), and Creative Commons CC BY-ND 4.0 footer.
- Added toggleable Single (EN) / Double Panel (EN | FR) side-by-side mode with
  warm cream English tiles, gender/number-tinted French tiles (slight/stronger
  pink for feminine singular/plural, slight/stronger blue for masculine
  singular/plural, pale/stronger green palette ready for neuter), and drawn
  male/female gender-number hint symbols below the French spelling tray.

2026 Dec 28 (v1.0):
- Initial release built with Python 3, GTK 3, Cairo, and PangoCairo.
- Implemented GNOME Mahjongg-style layered 3D beveled tile rendering with
  three classic layouts (Classic Pyramid, Fortress, Bridge), guaranteed-solvable
  backwards word-peeling generator, Easy/Standard modes, and falling-tile
  animation into the horizontal _ _ _ character tray.
"""

import datetime
import json
import math
import os
import random
import shutil
import subprocess
import sys
import time

import cairo
import gi

gi.require_version("Gtk", "3.0")
gi.require_version("Gdk", "3.0")
gi.require_version("Pango", "1.0")
gi.require_version("PangoCairo", "1.0")
from gi.repository import Gdk, GLib, Gtk, Pango, PangoCairo

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

import word_bank
import lang_words

LANGUAGE_OPTIONS = [
    ("English (UK)", "UK"),
    ("English (US)", "US"),
    ("French", "FR"),
    ("Spanish", "ES"),
    ("German", "DE"),
    ("Italian", "IT"),
    ("Portuguese", "PT"),
    ("Russian", "RU"),
    ("Filipino", "TL"),
    ("Korean", "KO"),
    ("Japanese", "JA"),
    ("Simplified Chinese", "ZH"),
]
FLAG_NAMES = {
    "UK": "United Kingdom",
    "US": "United States",
    "CA": "Canada",
    "AU": "Australia",
    "IE": "Ireland",
    "NZ": "New Zealand",
    "FR": "France",
    "BE": "Belgium",
    "CH": "Switzerland",
    "ES": "Spain",
    "MX": "Mexico",
    "AR": "Argentina",
    "CO": "Colombia",
    "DE": "Germany",
    "AT": "Austria",
    "IT": "Italy",
    "PT": "Portugal",
    "BR": "Brazil",
    "RU": "Russia",
    "TL": "Philippines",
    "KO": "South Korea",
    "JA": "Japan",
    "ZH": "China",
    "SG": "Singapore",
}
FLAG_ENSEMBLES = {
    "UK": ["UK", "CA", "AU", "NZ", "IE"],
    "US": ["US"],
    "FR": ["FR", "CA", "BE", "CH"],
    "ES": ["ES", "MX", "AR", "CO"],
    "DE": ["DE", "AT", "CH"],
    "IT": ["IT", "CH"],
    "PT": ["PT", "BR"],
    "RU": ["RU"],
    "TL": ["TL"],
    "KO": ["KO"],
    "JA": ["JA"],
    "ZH": ["ZH", "SG"],
}
DIFFICULTY_ORDER = ["Easy", "Standard", "Difficult", "Expert I", "Expert II"]
LANGUAGE_LABELS = {code: label for label, code in LANGUAGE_OPTIONS}


# Distinct font families/styles used to group each generating word's letters in Easy Mode.
WORD_FONTS = [
    ("DejaVu Serif", "Normal", "Normal"),
    ("DejaVu Sans", "Normal", "Normal"),
    ("DejaVu Sans Mono", "Normal", "Normal"),
    ("Century Schoolbook L", "Normal", "Italic"),
    ("Liberation Sans Narrow", "Normal", "Normal"),
    ("Bitstream Charter", "Normal", "Normal"),
    ("Courier 10 Pitch", "Normal", "Normal"),
    ("FreeSerif", "Normal", "Italic"),
    ("FreeSans", "Normal", "Normal"),
    ("Liberation Serif", "Normal", "Italic"),
    ("FreeMono", "Normal", "Normal"),
    ("Liberation Sans", "Normal", "Italic"),
    ("DejaVu Serif", "Normal", "Italic"),
    ("DejaVu Sans", "Normal", "Oblique"),
    ("Century Schoolbook L", "Normal", "Normal"),
    ("Courier 10 Pitch", "Normal", "Italic"),
]

# Nationality / etymology root color families (multiple distinct shades per root).
ROOT_PALETTES = {
    "greek": [  # Shades of Blue
        ((0.08, 0.24, 0.62), "#143D9E"),
        ((0.12, 0.36, 0.72), "#1F5CB8"),
        ((0.06, 0.18, 0.48), "#0F2E7A"),
        ((0.18, 0.42, 0.78), "#2E6BC7"),
    ],
    "latin": [  # Shades of Black / Charcoal
        ((0.06, 0.06, 0.06), "#101010"),
        ((0.15, 0.15, 0.17), "#26262B"),
        ((0.24, 0.24, 0.26), "#3D3D42"),
        ((0.11, 0.11, 0.12), "#1C1C1F"),
    ],
    "english": [
        ((0.43, 0.05, 0.11), "#6E0D1B"),  # deep maroon
        ((0.58, 0.08, 0.14), "#941424"),  # dark crimson
        ((0.73, 0.12, 0.15), "#BA1F26"),  # rich red
        ((0.82, 0.22, 0.10), "#D1381A"),  # vermilion
        ((0.87, 0.34, 0.04), "#DE570A"),  # burnt orange
        ((0.85, 0.44, 0.00), "#D97000"),  # warm orange
    ],
    "french": [  # Shades of Green
        ((0.08, 0.44, 0.22), "#147038"),
        ((0.14, 0.52, 0.28), "#248547"),
        ((0.06, 0.36, 0.18), "#0F5C2E"),
        ((0.20, 0.48, 0.16), "#337A29"),
    ],
    "german": [  # Shades of Purple (German / Norse)
        ((0.44, 0.14, 0.56), "#70248F"),
        ((0.34, 0.16, 0.62), "#57299E"),
        ((0.54, 0.16, 0.50), "#8A2980"),
    ],
    "other": [  # Shades of Teal (Arabic / Spanish / Italian / etc.)
        ((0.05, 0.43, 0.48), "#0D6E7A"),
        ((0.08, 0.36, 0.44), "#145C70"),
        ((0.10, 0.50, 0.52), "#1A8085"),
    ],
}


# Small Mahjong-style corner glyphs so players can quickly associate letters belonging to the same word
WORD_GLYPHS_GENERAL = [
    "🌸", "🌻", "🍀", "🌹", "🌷", "🍁", "🍄", "🌺", "🌵", "🌴",
    "🌙", "⭐", "☀️", "❄️", "🌈", "🔥", "💧", "💎", "🎀", "🎈",
    "🔔", "👑", "🎵", "⚓", "🐚", "🐝", "🐞", "🐢", "🐬", "🍒",
]
WORD_GLYPHS_BY_SUBJECT = {
    "chemistry": ["⚛", "⚗", "◈", "⬡", "◆", "✦", "●", "▲", "❖", "⚡", "★", "♦", "❄", "❂", "⟐", "✚", "♣", "♠", "☀", "☾", "⚙", "⬟", "⚑", "✪", "✿"],
    "biology": ["☘", "✿", "❀", "❁", "☀", "☾", "●", "◆", "★", "✦", "❖", "▲", "♦", "♣", "❄", "❂", "☤", "◈", "⬟", "⚑", "⚓", "♫", "⚡", "✪", "⟐"],
    "medicine": ["✚", "☤", "♥", "●", "◆", "★", "✦", "❖", "▲", "♦", "☘", "✿", "❄", "☀", "☾", "◈", "⬟", "⚡", "❂", "⚑", "⚓", "♫", "⚙", "✪", "⟐"],
    "engineering": ["⚙", "⬡", "▲", "◆", "■", "❖", "⚡", "★", "✦", "◈", "⬟", "⟐", "⚓", "⚑", "●", "♦", "♣", "♠", "✚", "☀", "☾", "❄", "❂", "✪", "✿"],
    "math": ["∑", "π", "∞", "Δ", "Ω", "√", "≠", "≈", "∫", "θ", "λ", "φ", "◆", "▲", "●", "★", "✦", "❖", "◈", "⬟", "⟐", "♦", "♣", "♠", "✚"],
    "physics": ["⚛", "⚡", "☀", "☾", "★", "✦", "Δ", "Ω", "λ", "∞", "◆", "▲", "●", "❖", "◈", "⟐", "⬟", "❂", "❄", "♦", "♣", "♠", "⚙", "✪", "⚑"],
    "history": ["♛", "♞", "⚑", "⚓", "⚐", "★", "✦", "☀", "☾", "◆", "❖", "▲", "●", "♦", "♣", "♠", "✿", "☘", "◈", "⬟", "⟐", "❂", "✚", "✪", "♫"],
    "literature": ["✎", "♫", "♛", "★", "✦", "✿", "☾", "☀", "♦", "♣", "♠", "◆", "❖", "▲", "●", "⚑", "⚓", "☘", "◈", "⬟", "⟐", "❂", "❄", "✪", "✚"],
}

STANDARD_FONT = ("DejaVu Serif", "Normal", "Normal")
STANDARD_COLOR = ((0.14, 0.16, 0.22), "#242938")

AGE_OPTIONS = [
    ("Ages 5–8", 2),
    ("Ages 8–10", 3),
    ("Ages 11–13", 6),
    ("Ages 14–16", 9),
    ("Ages 17–18", 12),
    ("Ages 18+", 14),
]
GRADE_OPTIONS_BY_DIALECT = {
    "US": AGE_OPTIONS,
    "UK": AGE_OPTIONS,
}

SUBJECT_OPTIONS_BY_DIALECT = {
    "US": [
        ("Subject", "general"),
        ("Chemistry", "chemistry"),
        ("Biology", "biology"),
        ("Medicine", "medicine"),
        ("Engineering", "engineering"),
        ("Math", "math"),
        ("Physics", "physics"),
        ("History & Geography", "history"),
        ("Literature & Law", "literature"),
    ],
    "UK": [
        ("Subject", "general"),
        ("Chemistry", "chemistry"),
        ("Biology", "biology"),
        ("Medicine", "medicine"),
        ("Engineering", "engineering"),
        ("Maths", "math"),
        ("Physics", "physics"),
        ("History & Geography", "history"),
        ("Literature & Law", "literature"),
    ],
}

# Language voice mapping (includes Castilian Spanish, European Portuguese, and distinct Balkan voices)
LANGUAGE_VOICES = {
    "EN-US": "en-us",
    "EN-UK": "en-gb",
    "French": "fr",
    "Spanish (Spain)": "es",
    "German": "de",
    "Portuguese (Portugal)": "pt-pt",
    "Italian": "it",
    "Polish": "pl",
    "Romanian": "ro",
    "Russian": "ru",
    "Czech": "cs",
    "Bulgarian": "bg",
    "Flemish (Belgium)": "nl",
    "Dutch": "nl",
    "Norwegian": "nb",
    "Swedish": "sv",
    "Danish": "da",
    "Slovak": "sk",
    "Croatian": "hr",
    "Serbian": "sr",
    "Bosnian": "bs",
    "Slovenian": "sl",
    "Macedonian": "mk",
    "Albanian": "sq",
}

COMPLIMENTS = [
    "Splendid work!",
    "Sharp eye and great spelling!",
    "Bravo—every tile cleared cleanly!",
    "Well done—that was a crisp run!",
    "Excellent focus and vocabulary!",
]


def build_layouts():
    """Return Mahjong Solitaire layouts sized for 15-word boards (92-94 tiles)."""
    layouts = {}

    # 1. Classic Pyramid (94 tiles, 4 layers)
    pyr = []
    # Layer 0: 9x6 base (54) + 4 side wings (58)
    for row in range(6):
        for col in range(9):
            pyr.append((col * 2 + 2, row * 2, 0))
    pyr.extend([(0, 4, 0), (0, 6, 0), (20, 4, 0), (20, 6, 0)])
    # Layer 1: 6x4 (24) -> total 82
    for row in range(4):
        for col in range(6):
            pyr.append((col * 2 + 5, row * 2 + 2, 1))
    # Layer 2: 4x2 (8) -> total 90
    for row in range(2):
        for col in range(4):
            pyr.append((col * 2 + 7, row * 2 + 4, 2))
    # Layer 3: 2x2 crown (4) -> total 94
    for row in range(2):
        for col in range(2):
            pyr.append((col * 2 + 9, row * 2 + 4, 3))
    layouts["Classic Pyramid"] = pyr

    # 2. Fortress (92 tiles, 3 layers)
    fort = []
    # Layer 0: 9x6 full base (54)
    for row in range(6):
        for col in range(9):
            fort.append((col * 2, row * 2, 0))
    # Layer 1: perimeter wall + inner courtyard (28) -> total 82
    for row in range(5):
        for col in range(7):
            if row in (0, 4) or col in (0, 6) or (2 <= col <= 4 and row == 2):
                fort.append((col * 2 + 2, row * 2 + 1, 1))
    # Layer 2: 4 corner keeps + 6-tile center keep (10) -> total 92
    fort.extend([
        (2, 1, 2), (14, 1, 2), (2, 9, 2), (14, 9, 2),
        (6, 5, 2), (8, 5, 2), (10, 5, 2),
        (6, 3, 2), (8, 3, 2), (10, 3, 2),
    ])
    layouts["Fortress"] = fort

    # 3. Bridge (94 tiles, 3 layers)
    bridge = []
    # Layer 0: 9x6 (54)
    for row in range(6):
        for col in range(9):
            bridge.append((col * 2, row * 2, 0))
    # Layer 1: 7x4 (28) -> total 82
    for row in range(4):
        for col in range(7):
            bridge.append((col * 2 + 2, row * 2 + 2, 1))
    # Layer 2: 6x2 center span (12) -> total 94
    for row in range(2):
        for col in range(6):
            bridge.append((col * 2 + 3, row * 2 + 4, 2))
    layouts["Bridge"] = bridge

    return layouts


LAYOUTS = build_layouts()


def build_easy_layouts():
    """Return Mahjong Solitaire layouts sized for 12-word Easy boards (74-76 tiles)."""
    layouts = {}

    # 1. Classic Pyramid Easy (76 tiles, 4 layers)
    pyr = []
    # Layer 0: 8x6 base (48) + 4 side wings (52)
    for row in range(6):
        for col in range(8):
            pyr.append((col * 2 + 2, row * 2, 0))
    pyr.extend([(0, 4, 0), (0, 6, 0), (18, 4, 0), (18, 6, 0)])
    # Layer 1: 4x4 (16) -> 68
    for row in range(4):
        for col in range(4):
            pyr.append((col * 2 + 6, row * 2 + 2, 1))
    # Layer 2: 3x2 (6) -> 74
    for row in range(2):
        for col in range(3):
            pyr.append((col * 2 + 7, row * 2 + 4, 2))
    # Layer 3: 2 crown tiles -> 76
    pyr.extend([(8, 5, 3), (10, 5, 3)])
    layouts["Classic Pyramid"] = pyr

    # 2. Fortress Easy (74 tiles, 3 layers)
    fort = []
    # Layer 0: 8x6 full base (48)
    for row in range(6):
        for col in range(8):
            fort.append((col * 2, row * 2, 0))
    # Layer 1: perimeter + center (20) -> 68
    for row in range(5):
        for col in range(6):
            if row in (0, 4) or col in (0, 5) or (2 <= col <= 3 and row == 2):
                fort.append((col * 2 + 2, row * 2 + 1, 1))
    # Layer 2: 4 corner keeps + 2 center tiles (6) -> 74
    fort.extend([(2, 1, 2), (12, 1, 2), (2, 9, 2), (12, 9, 2), (6, 5, 2), (8, 5, 2)])
    layouts["Fortress"] = fort

    # 3. Bridge Easy (76 tiles, 3 layers)
    bridge = []
    # Layer 0: 8x6 (48)
    for row in range(6):
        for col in range(8):
            bridge.append((col * 2, row * 2, 0))
    # Layer 1: 5x4 (20) -> 68
    for row in range(4):
        for col in range(5):
            bridge.append((col * 2 + 3, row * 2 + 2, 1))
    # Layer 2: 4x2 center span (8) -> 76
    for row in range(2):
        for col in range(4):
            bridge.append((col * 2 + 4, row * 2 + 4, 2))
    layouts["Bridge"] = bridge

    return layouts


EASY_LAYOUTS = build_easy_layouts()


def build_difficult_layouts():
    """Return expanded Mahjong Solitaire layouts sized for 25-word Difficult boards (150-152 tiles)."""
    layouts = {}

    # 1. Classic Pyramid Difficult (152 tiles, 4 layers)
    pyr = []
    # Layer 0: 12x7 base (84) + 4 side wings (88)
    for row in range(7):
        for col in range(12):
            pyr.append((col * 2 + 2, row * 2, 0))
    pyr.extend([(0, 4, 0), (0, 8, 0), (26, 4, 0), (26, 8, 0)])
    # Layer 1: 8x5 (40) -> 128
    for row in range(5):
        for col in range(8):
            pyr.append((col * 2 + 6, row * 2 + 2, 1))
    # Layer 2: 6x3 (18) -> 146
    for row in range(3):
        for col in range(6):
            pyr.append((col * 2 + 8, row * 2 + 4, 2))
    # Layer 3: 3x2 crown (6) -> 152
    for row in range(2):
        for col in range(3):
            pyr.append((col * 2 + 11, row * 2 + 5, 3))
    layouts["Classic Pyramid"] = pyr

    # 2. Fortress Difficult (150 tiles, 3 layers)
    fort = []
    # Layer 0: 12x7 full base (84)
    for row in range(7):
        for col in range(12):
            fort.append((col * 2, row * 2, 0))
    # Layer 1: 10x5 perimeter + inner courtyard (46) -> 130
    for row in range(5):
        for col in range(10):
            if row in (0, 4) or col in (0, 9) or (2 <= col <= 7 and row in (1, 2, 3)):
                if row in (0, 4) or col in (0, 9) or (2 <= col <= 7 and row == 2) or (3 <= col <= 6 and row in (1, 3)):
                    fort.append((col * 2 + 2, row * 2 + 2, 1))
    # Layer 2: 4 corner keeps + 16-tile center keep (20) -> 150
    fort.extend([
        (2, 2, 2), (20, 2, 2), (2, 10, 2), (20, 10, 2),
        (6, 4, 2), (8, 4, 2), (10, 4, 2), (12, 4, 2), (14, 4, 2), (16, 4, 2),
        (6, 6, 2), (8, 6, 2), (10, 6, 2), (12, 6, 2), (14, 6, 2), (16, 6, 2),
        (8, 8, 2), (10, 8, 2), (12, 8, 2), (14, 8, 2),
    ])
    layouts["Fortress"] = fort

    # 3. Bridge Difficult (152 tiles, 3 layers)
    bridge = []
    # Layer 0: 12x7 (84)
    for row in range(7):
        for col in range(12):
            bridge.append((col * 2, row * 2, 0))
    # Layer 1: 10x5 (50) -> 134
    for row in range(5):
        for col in range(10):
            bridge.append((col * 2 + 2, row * 2 + 2, 1))
    # Layer 2: 6x3 center span (18) -> 152
    for row in range(3):
        for col in range(6):
            bridge.append((col * 2 + 6, row * 2 + 4, 2))
    layouts["Bridge"] = bridge

    return layouts


DIFFICULT_LAYOUTS = build_difficult_layouts()


def is_slot_free(slot, remaining_set):
    """Mahjong Solitaire free-tile rule on half-grid coordinates (gx, gy, layer)."""
    gx, gy, z = slot
    left_blocked = False
    right_blocked = False
    for ox, oy, oz in remaining_set:
        if oz == z + 1 and abs(ox - gx) < 2 and abs(oy - gy) < 2:
            return False
        if oz == z and abs(oy - gy) < 2:
            if ox == gx - 2:
                left_blocked = True
            elif ox == gx + 2:
                right_blocked = True
    return not (left_blocked and right_blocked)


def french_with_article(word, fr_tag):
    """Return spoken French phrase with le/la/l'/les when applicable."""
    if not word:
        return word
    vowels = "aeiouyhAEIOUYH"
    starts_vowel = word[0] in vowels
    if fr_tag == "f_sg":
        return ("l'" + word) if starts_vowel else ("la " + word)
    if fr_tag == "m_sg":
        return ("l'" + word) if starts_vowel else ("le " + word)
    if fr_tag in ("f_pl", "m_pl"):
        return "les " + word
    return word


def speak_text(text, voice_code="en-us"):
    """Speak text asynchronously using available local Linux TTS engine."""
    if not text:
        return False
    for engine in ("espeak-ng", "espeak"):
        if shutil.which(engine):
            try:
                subprocess.Popen(
                    [engine, "-v", voice_code, "-s", "150", text],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )
                return True
            except Exception:
                pass
    if shutil.which("spd-say"):
        try:
            subprocess.Popen(
                ["spd-say", "-l", voice_code.split("-")[0], text],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            return True
        except Exception:
            pass
    return False


def word_stem_key(word):
    """Normalize common singular/plural endings so both forms never share a board."""
    w = word.lower()
    if len(w) <= 3:
        return w
    if w.endswith("ies") and len(w) > 4:
        return w[:-3] + "y"
    if w.endswith("ves") and len(w) > 4:
        return w[:-3] + "f"
    if w.endswith("aux") and len(w) > 4:
        return w[:-3] + "al"
    if w.endswith(("ches", "shes", "sses", "xes", "zes")) and len(w) > 5:
        return w[:-2]
    if w.endswith(("s", "x")) and not w.endswith(("ss", "us", "is", "ous")):
        return w[:-1]
    return w


def has_prefix_conflict(word, existing_words):
    """Return True if word starts with any existing word or vice versa (e.g. 'wind' vs 'window')."""
    w = (word or "").lower().strip()
    if not w:
        return False
    for other in existing_words:
        o = (other or "").lower().strip()
        if not o:
            continue
        if w.startswith(o) or o.startswith(w):
            return True
    return False


def generate_solvable_board(layout_name, pool, use_french=False, target_words=15):
    """Build a guaranteed-solvable Word Mahjong board with target_words words."""
    if target_words <= 12:
        slots = list(EASY_LAYOUTS[layout_name])
    elif target_words >= 20:
        slots = list(DIFFICULT_LAYOUTS[layout_name])
    else:
        slots = list(LAYOUTS[layout_name])
    by_len = {}
    all_lens = []
    for entry in pool:
        w = entry["fr"] if use_french else entry["en"]
        if 2 <= len(w) <= 24:
            by_len.setdefault(len(w), []).append(entry)
            all_lens.append(len(w))

    min_l = min(by_len.keys()) if by_len else 3
    max_l = max(by_len.keys()) if by_len else 24
    avg_pool_len = (sum(all_lens) / float(len(all_lens))) if all_lens else 6.0

    if avg_pool_len < 5.0 and len(slots) > int(target_words * avg_pool_len * 1.15):
        desired_slots = max(target_words * max(min_l, 2), int(round(target_words * min(max_l - 0.3, max(avg_pool_len, 3.0)))))
        if desired_slots < len(slots):
            slots.sort(key=lambda s: (s[2], abs(s[0] - 12) + abs(s[1] - 6)))
            slots = slots[:desired_slots]

    for _attempt in range(250):
        remaining = set(slots)
        used_words = set()
        used_stems = set()
        assignments = {}
        words_info = []
        root_counters = {}
        ok = True

        while remaining:
            rem_count = len(remaining)
            words_left = target_words - len(words_info)
            if words_left <= 0:
                ok = False
                break

            free_slots = [s for s in remaining if is_slot_free(s, remaining)]
            if not free_slots:
                ok = False
                break

            if words_left == 1:
                valid_lens = [rem_count] if (rem_count in by_len and rem_count <= len(free_slots)) else []
            else:
                rem_words = words_left - 1
                min_after = rem_words * min_l
                max_after = rem_words * min(max_l, 18)
                valid_lens = [
                    L for L in by_len
                    if L <= len(free_slots)
                    and min_after <= (rem_count - L) <= max_after
                ]

            if not valid_lens:
                ok = False
                break

            # Prefer lengths close to the running average needed for target_words
            avg_needed = rem_count / float(words_left)
            weights = [1.0 / (1.0 + abs(L - avg_needed)) for L in valid_lens]
            chosen_len = random.choices(valid_lens, weights=weights, k=1)[0]
            candidates = [
                e for e in by_len[chosen_len]
                if (e["fr"] if use_french else e["en"]) not in used_words
                and not has_prefix_conflict((e["fr"] if use_french else e["en"]), used_words)
                and word_stem_key(e["en"]) not in used_stems
                and word_stem_key(e["fr"]) not in used_stems
            ]
            if not candidates:
                ok = False
                break

            entry = random.choice(candidates)
            word = entry["fr"] if use_french else entry["en"]
            used_words.add(word)
            used_stems.add(word_stem_key(entry["en"]))
            used_stems.add(word_stem_key(entry["fr"]))
            chosen_slots = random.sample(free_slots, chosen_len)

            word_id = len(words_info)
            font_idx = word_id % len(WORD_FONTS)
            root = entry["root"]
            r_idx = root_counters.get(root, 0)
            root_counters[root] = r_idx + 1
            pal = ROOT_PALETTES.get(root, ROOT_PALETTES["other"])
            color_rgb, color_hex = pal[r_idx % len(pal)]

            words_info.append({
                "id": word_id,
                "word": word,
                "en": entry["en"],
                "fr": entry["fr"],
                "fr_tag": entry["fr_tag"],
                "root": root,
                "antonym": entry["antonym"],
                "pos": entry.get("pos", "n."),
                "font_idx": font_idx,
                "glyph": WORD_GLYPHS_GENERAL[word_id % len(WORD_GLYPHS_GENERAL)],
                "color_rgb": color_rgb,
                "color_hex": color_hex,
                "cleared": False,
            })

            for ch, sl in zip(word, chosen_slots):
                assignments[sl] = (ch, word_id)
                remaining.remove(sl)

        if ok and not remaining and len(words_info) == target_words:
            tiles = []
            for tid, sl in enumerate(slots):
                ch, wid = assignments[sl]
                tiles.append({
                    "id": tid,
                    "gx": sl[0],
                    "gy": sl[1],
                    "z": sl[2],
                    "letter": ch,
                    "word_id": wid,
                    "removed": False,
                })
            words_info.sort(key=lambda w: w["word"].lower())
            return tiles, words_info

    raise RuntimeError("Could not generate a solvable 15-word board for layout: " + layout_name)



def generate_fixed_words_board(layout_name, entries, difficulty="Easy"):
    """Build a guaranteed-solvable layered Mahjong board containing the exact entries given."""
    max_layers = 3 if difficulty == "Easy" else (7 if difficulty == "Expert II" else 5)
    base_slots = list(LAYOUTS[layout_name])
    total_tiles = sum(len(e["en"]) for e in entries)
    if total_tiles <= len(base_slots) and max_layers <= 3:
        slots = sorted(base_slots, key=lambda s: (s[2], abs(s[0] - 12) + abs(s[1] - 6)))[:total_tiles]
    else:
        big_slots = list(DIFFICULT_LAYOUTS[layout_name])
        if total_tiles <= len(big_slots) and difficulty != "Expert II":
            slots = sorted(big_slots, key=lambda s: (s[2], abs(s[0] - 12) + abs(s[1] - 6)))[:total_tiles]
        else:
            slots = list(big_slots)
            exist = set(slots)
            # For Expert II, preferentially build taller stacks (up to z = 6) before widening
            if difficulty == "Expert II":
                for z in range(3, max_layers):
                    if len(slots) >= total_tiles:
                        break
                    for r in range(1, 7):
                        if len(slots) >= total_tiles:
                            break
                        for c in range(0, 12):
                            if len(slots) >= total_tiles:
                                break
                            pt = (c * 2, r * 2, z)
                            if pt not in exist and (c * 2, r * 2, z - 1) in exist:
                                exist.add(pt)
                                slots.append(pt)
            for z in range(max_layers):
                if len(slots) >= total_tiles:
                    break
                for r in range(8):
                    if len(slots) >= total_tiles:
                        break
                    for c in range(-3, 15):
                        if len(slots) >= total_tiles:
                            break
                        pt = (c * 2, r * 2, z)
                        if pt in exist:
                            continue
                        if z > 0 and (c * 2, r * 2, z - 1) not in exist:
                            continue
                        exist.add(pt)
                        slots.append(pt)

    ordered = sorted(entries, key=lambda e: -len(e["en"]))
    for _attempt in range(120):
        remaining = set(slots)
        assignments = {}
        words_info = []
        root_counters = {}
        ok = True
        for idx, entry in enumerate(ordered):
            word = entry["en"]
            L = len(word)
            free_slots = [s for s in remaining if is_slot_free(s, remaining)]
            if len(free_slots) < L:
                ok = False
                break
            chosen_slots = random.sample(free_slots, L)
            root = entry["root"]
            rc = root_counters.get(root, 0)
            root_counters[root] = rc + 1
            pal = ROOT_PALETTES.get(root, ROOT_PALETTES["other"])
            rgb, hx = pal[rc % len(pal)]
            wid = idx
            words_info.append({
                "id": wid,
                "word": word,
                "en": entry["en"],
                "fr": entry["fr"],
                "root": root,
                "fr_tag": entry["fr_tag"],
                "antonym": entry.get("antonym"),
                "pair_idx": entry.get("pair_idx", idx),
                "pos": entry.get("pos", "n."),
                "font_idx": wid % len(WORD_FONTS),
                "glyph": WORD_GLYPHS_GENERAL[wid % len(WORD_GLYPHS_GENERAL)],
                "color_rgb": rgb,
                "color_hex": hx,
                "cleared": False,
            })
            for ch, sl in zip(word, chosen_slots):
                assignments[sl] = (ch, wid)
                remaining.remove(sl)
        if ok and not remaining:
            tiles = []
            for tid, sl in enumerate(sorted(slots, key=lambda s: (s[2], s[1], s[0]))):
                ch, wid = assignments[sl]
                tiles.append({
                    "id": tid, "gx": sl[0], "gy": sl[1], "z": sl[2],
                    "letter": ch, "word_id": wid, "removed": False,
                })
            return tiles, words_info
    tiles = []
    words_info = []
    tid = 0
    for wid, entry in enumerate(entries):
        word = entry["en"]
        root = entry["root"]
        pal = ROOT_PALETTES.get(root, ROOT_PALETTES["other"])
        rgb, hx = pal[wid % len(pal)]
        words_info.append({
            "id": wid, "word": word, "en": entry["en"], "fr": entry["fr"],
            "root": root, "fr_tag": entry["fr_tag"], "antonym": None,
            "pair_idx": entry.get("pair_idx", wid),
            "pos": entry.get("pos", "n."),
            "font_idx": wid % len(WORD_FONTS), "glyph": WORD_GLYPHS_GENERAL[wid % len(WORD_GLYPHS_GENERAL)], "color_rgb": rgb, "color_hex": hx, "cleared": False,
        })
        for ch in word:
            tiles.append({"id": tid, "gx": (tid % 14) * 2, "gy": (tid // 14) * 2, "z": 0, "letter": ch, "word_id": wid, "removed": False})
            tid += 1
    return tiles, words_info


class BoardPanel(Gtk.DrawingArea):
    """Self-contained Mahjong board + falling-tile _ _ _ spelling tray."""

    def __init__(self, parent_win, lang_mode="EN"):
        super().__init__()
        self.parent_win = parent_win
        self.lang_mode = lang_mode  # "EN" or "FR"
        self.set_hexpand(True)
        self.set_vexpand(True)
        self.add_events(Gdk.EventMask.BUTTON_PRESS_MASK)
        self.flag_rects = []
        self.hover_def_text = ""
        self.set_has_tooltip(True)
        self.connect("query-tooltip", self._on_query_tooltip)
        self.connect("draw", self._on_draw)
        self.connect("button-press-event", self._on_click)

        self.tiles = []
        self.words_info = []
        self.words_by_id = {}
        self.selected_ids = []
        self.hint_ids = set()
        self.auto_hint_ids = set()
        self.hints_used = 0
        self.max_hints = 10 if getattr(self, "board_difficulty", "Easy") in ("Difficult", "Expert II") else None
        self.board_difficulty = "Easy"
        self.flag_code = "UK"
        self.undo_stack = []
        self.status_text = "Click free tiles to spell a generating word."
        self.status_is_good = False
        self.last_word_for_speech = ""

        self.falling_tiles = []
        self.completed_tray_word = ""
        self.completed_tray_word_obj = None
        self.tray_clear_timer = None
        self.anim_timer = None
        self.tile_rects = {}
        self.undo_btn_rect = None
        self.backspace_btn_rect = None
        self.hint_btn_rect = None
        self.fs_btn_rect = None
        self.locked_flash_id = None
        self._locked_flash_timer = None
        self.hint_pulse_start = None
        self.hint_pulse_duration = 0.75
        self.hint_pulse_timer = None

    def load_board(self, tiles, words_info):
        self._cancel_timers()
        self.tiles = tiles
        self.words_info = words_info
        self.words_by_id = {w["id"]: w for w in words_info}
        self.hints_used = 0
        self.max_hints = 10 if getattr(self, "board_difficulty", "Easy") in ("Difficult", "Expert II") else None
        self.selected_ids = []
        self.hint_ids = set()
        self.auto_hint_ids = set()
        self.undo_stack = []
        self.falling_tiles = []
        self.completed_tray_word = ""
        self.completed_tray_word_obj = None
        self.last_word_for_speech = ""
        self.locked_flash_id = None
        if getattr(self, "_locked_flash_timer", None) is not None:
            GLib.source_remove(self._locked_flash_timer)
            self._locked_flash_timer = None
        self.status_text = ""
        self.status_is_good = False
        self._refresh_auto_hint()
        self.queue_draw()

    def _refresh_auto_hint(self, prefer_word_id=None):
        """Highlight the first tile of a playable word in green only on the
        initial game board (or after undoing all the way back to it)."""
        self.auto_hint_ids = set()
        if any(w["cleared"] for w in self.words_info):
            return
        need_n = 1

        active_slots = self._active_slot_set()
        free_tiles = [t for t in self.tiles if not t["removed"] and self._is_tile_free(t, active_slots)]
        if not free_tiles:
            return
        free_ids = {t["id"] for t in free_tiles}

        # Pick only a word whose EVERY tile is currently free and playable
        fallback_ids = None
        ordered_words = list(self.words_info)
        if prefer_word_id is not None:
            ordered_words.sort(key=lambda w: (0 if w["id"] == prefer_word_id else 1))
        for w in ordered_words:
            if w["cleared"] or not w["word"]:
                continue
            word_tiles = [t for t in self.tiles if not t["removed"] and t["word_id"] == w["id"]]
            if not word_tiles or not all(t["id"] in free_ids for t in word_tiles):
                continue
            w_str = w["word"]
            first_ch = w_str[0]
            first_candidates = [t for t in word_tiles if t["letter"] == first_ch]
            if not first_candidates:
                continue
            t1 = first_candidates[0]
            if need_n == 1 or len(w_str) < 2:
                self.auto_hint_ids = {t1["id"]}
                return
            second_ch = w_str[1]
            # Prefer a second tile that is also currently free right now
            second_now = [t for t in free_tiles if t["word_id"] == w["id"] and t["id"] != t1["id"] and t["letter"] == second_ch]
            if second_now:
                self.auto_hint_ids = {t1["id"], second_now[0]["id"]}
                return
            # Otherwise check if second tile becomes free immediately after removing t1
            after_slots = set(active_slots)
            after_slots.discard((t1["gx"], t1["gy"], t1["z"]))
            second_after = [
                t for t in self.tiles
                if not t["removed"] and t["word_id"] == w["id"] and t["id"] != t1["id"]
                and t["letter"] == second_ch and self._is_tile_free(t, after_slots)
            ]
            if second_after and fallback_ids is None:
                fallback_ids = {t1["id"], second_after[0]["id"]}
        if fallback_ids:
            self.auto_hint_ids = fallback_ids

    def _cancel_timers(self):
        if self.anim_timer is not None:
            GLib.source_remove(self.anim_timer)
            self.anim_timer = None
        if self.tray_clear_timer is not None:
            GLib.source_remove(self.tray_clear_timer)
            self.tray_clear_timer = None
        if self.hint_pulse_timer is not None:
            GLib.source_remove(self.hint_pulse_timer)
            self.hint_pulse_timer = None
        self.hint_pulse_start = None

    def _active_slot_set(self):
        return {(t["gx"], t["gy"], t["z"]) for t in self.tiles if not t["removed"]}

    def _is_tile_free(self, tile, active_slots=None):
        if tile["removed"]:
            return False
        if active_slots is None:
            active_slots = self._active_slot_set()
        return is_slot_free((tile["gx"], tile["gy"], tile["z"]), active_slots)

    def clear_selection(self):
        if self.selected_ids:
            self.selected_ids = []
            self.status_text = "Selection cleared."
            self.status_is_good = False
            self.queue_draw()

    def backspace_letter(self):
        if self.falling_tiles or not self.selected_ids:
            return
        removed_tid = self.selected_ids.pop()
        ch = self.tiles[removed_tid]["letter"]
        if self.selected_ids:
            spelled = "".join(self.tiles[tid]["letter"] for tid in self.selected_ids)
            self.status_text = "Spelling: %s" % spelled
        else:
            self.status_text = "Removed '%s'." % ch
        self.status_is_good = False
        self.queue_draw()

    def undo(self):
        if self.falling_tiles or not self.undo_stack:
            return
        entry = self.undo_stack.pop()
        for tid in entry["tile_ids"]:
            self.tiles[tid]["removed"] = False
        self.words_by_id[entry["word_id"]]["cleared"] = False
        self.selected_ids = []
        self.hint_ids = set()
        self.completed_tray_word = ""
        self.completed_tray_word_obj = None
        self.status_text = "Undid %s." % entry["word"]
        self.status_is_good = False
        self._refresh_auto_hint(prefer_word_id=entry["word_id"])
        self.parent_win.on_board_changed()
        self.queue_draw()

    def show_hint(self):
        if getattr(self.parent_win, "game_over", False):
            return
        if getattr(self, "max_hints", None) is not None and getattr(self, "hints_used", 0) >= self.max_hints:
            self.status_text = "No hints left (max 10 in %s)." % self.board_difficulty
            self.status_is_good = False
            self.queue_draw()
            return
        active_slots = self._active_slot_set()
        free_tiles = [t for t in self.tiles if self._is_tile_free(t, active_slots)]

        # Standard Mode: brighten only the single next letter tile!
        if not self.parent_win.easy_mode:
            spelled = "".join(self.tiles[tid]["letter"] for tid in self.selected_ids)
            selected_set = set(self.selected_ids)

            # First try to continue the player's current valid prefix
            if spelled:
                for w in self.words_info:
                    if w["cleared"]:
                        continue
                    word_str = w["word"]
                    if word_str.startswith(spelled) and len(spelled) < len(word_str):
                        next_ch = word_str[len(spelled)]
                        word_free = [t for t in free_tiles if t["word_id"] == w["id"] and t["id"] not in selected_set]
                        for t in word_free:
                            if t["letter"] == next_ch:
                                self.hint_ids = {t["id"]}
                                self.hint_pulse_start = time.monotonic()
                                self.status_text = "Hint: watch the next letter."
                                self.status_is_good = False
                                if self.hint_pulse_timer is not None:
                                    GLib.source_remove(self.hint_pulse_timer)
                                self.hints_used = getattr(self, "hints_used", 0) + 1
                                if getattr(self, "max_hints", None) is not None:
                                    self.status_text += " (%d left)" % max(0, self.max_hints - self.hints_used)
                                if self.board_difficulty in ("Expert I", "Expert II"):
                                    self.parent_win.apply_expert_hint_penalty()
                                self.hint_pulse_timer = GLib.timeout_add(16, self._on_hint_pulse_tick)
                                self.queue_draw()
                                return

            # Otherwise pick a playable word (all tiles free) and show just its first letter
            for w in self.words_info:
                if w["cleared"]:
                    continue
                word_tiles = [t for t in free_tiles if t["word_id"] == w["id"]]
                if len(word_tiles) == len(w["word"]):
                    first_ch = w["word"][0]
                    target = next((t for t in word_tiles if t["letter"] == first_ch), word_tiles[0])
                    self.hint_ids = {target["id"]}
                    self.hint_pulse_start = time.monotonic()
                    self.status_text = "Hint: watch the starting letter."
                    self.status_is_good = False
                    if self.hint_pulse_timer is not None:
                        GLib.source_remove(self.hint_pulse_timer)
                    self.hints_used = getattr(self, "hints_used", 0) + 1
                    if getattr(self, "max_hints", None) is not None:
                        self.status_text += " (%d left)" % max(0, self.max_hints - self.hints_used)
                    if self.board_difficulty in ("Expert I", "Expert II"):
                        self.parent_win.apply_expert_hint_penalty()
                    self.hint_pulse_timer = GLib.timeout_add(16, self._on_hint_pulse_tick)
                    self.queue_draw()
                    return

            self.status_text = "No playable hint available — you may have made a strategic mistake. Try Undo."
            self.status_is_good = False
            self.queue_draw()
            return

        # Easy Mode: brighten all tiles of a playable word simultaneously
        for w in self.words_info:
            if w["cleared"]:
                continue
            word_tiles = [t for t in free_tiles if t["word_id"] == w["id"]]
            if len(word_tiles) == len(w["word"]):
                self.hint_ids = {t["id"] for t in word_tiles}
                self.hint_pulse_start = time.monotonic()
                self.status_text = "Hint: watch the brightened tiles (%d letters)." % len(w["word"])
                self.status_is_good = False
                if self.hint_pulse_timer is not None:
                    GLib.source_remove(self.hint_pulse_timer)
                self.hints_used = getattr(self, "hints_used", 0) + 1
                if getattr(self, "max_hints", None) is not None:
                    self.status_text += " (%d left)" % max(0, self.max_hints - self.hints_used)
                if self.board_difficulty in ("Expert I", "Expert II"):
                    self.parent_win.apply_expert_hint_penalty()
                self.hint_pulse_timer = GLib.timeout_add(16, self._on_hint_pulse_tick)
                self.queue_draw()
                return
        self.status_text = "No playable hint available — you may have made a strategic mistake. Try Undo."
        self.status_is_good = False
        self.queue_draw()

    def _on_hint_pulse_tick(self):
        if self.hint_pulse_start is None:
            self.hint_pulse_timer = None
            return False
        elapsed = time.monotonic() - self.hint_pulse_start
        if elapsed >= self.hint_pulse_duration:
            self.hint_ids = set()
            self.hint_pulse_start = None
            self.hint_pulse_timer = None
            self.queue_draw()
            return False
        self.queue_draw()
        return True

    def _current_hint_glow(self):
        """Return 0.0..1.0 smooth sine brightness pulse for hinted tiles."""
        if self.hint_pulse_start is None:
            return 0.0
        t = (time.monotonic() - self.hint_pulse_start) / self.hint_pulse_duration
        if t <= 0.0 or t >= 1.0:
            return 0.0
        return math.sin(math.pi * t)

    def _find_matching_word(self, spelled):
        selected_wids = {self.tiles[tid]["word_id"] for tid in self.selected_ids}
        if len(selected_wids) == 1:
            wid = next(iter(selected_wids))
            w = self.words_by_id[wid]
            if not w["cleared"] and w["word"] == spelled:
                return w
        for w in self.words_info:
            if not w["cleared"] and w["word"] == spelled:
                return w
        return None

    def _on_click(self, _widget, event):
        if event.button == 3:
            self.clear_selection()
            return True
        if event.button != 1:
            return False

        self.parent_win.ensure_timer_started()

        if self.completed_tray_word and not self.falling_tiles:
            self.completed_tray_word = ""
            self.completed_tray_word_obj = None
            if self.tray_clear_timer is not None:
                GLib.source_remove(self.tray_clear_timer)
                self.tray_clear_timer = None

        if self.falling_tiles:
            return True

        mx, my = event.x, event.y
        if self.undo_btn_rect:
            ux, uy, uw, uh = self.undo_btn_rect
            if ux <= mx <= ux + uw and uy <= my <= uy + uh:
                self.undo()
                return True
        if self.backspace_btn_rect:
            bx, by, bw, bh = self.backspace_btn_rect
            if bx <= mx <= bx + bw and by <= my <= by + bh:
                self.backspace_letter()
                return True
        if self.fs_btn_rect:
            fx, fy, fw, fh = self.fs_btn_rect
            if fx <= mx <= fx + fw and fy <= my <= fy + fh:
                if self.parent_win and hasattr(self.parent_win, "_on_toggle_fullscreen"):
                    self.parent_win._on_toggle_fullscreen()
                return True
        if self.hint_btn_rect:
            hx, hy, hw, hh = self.hint_btn_rect
            if hx <= mx <= hx + hw and hy <= my <= hy + hh:
                self.show_hint()
                return True
        active_tiles = [t for t in self.tiles if not t["removed"]]
        active_tiles.sort(key=lambda t: (t["z"], t["gy"], t["gx"]), reverse=True)

        hit = None
        for t in active_tiles:
            rect = self.tile_rects.get(t["id"])
            if rect and rect[0] <= mx <= rect[0] + rect[2] and rect[1] <= my <= rect[1] + rect[3]:
                hit = t
                break

        if hit is None:
            return True

        active_slots = self._active_slot_set()
        if not self._is_tile_free(hit, active_slots):
            self.status_text = "Blocked tile—pick one with an open left or right side and nothing on top."
            self.status_is_good = False
            self.locked_flash_id = hit["id"]
            if self._locked_flash_timer is not None:
                GLib.source_remove(self._locked_flash_timer)
            self._locked_flash_timer = GLib.timeout_add(800, self._clear_locked_flash)
            self.queue_draw()
            return True

        self.hint_ids = set()
        if hit["id"] in self.selected_ids:
            self.selected_ids.remove(hit["id"])
            self.status_text = "Removed '%s'." % hit["letter"]
            self.status_is_good = False
            self.queue_draw()
            return True

        if not self.parent_win.easy_mode:
            tw = self._active_tray_target_word()
            if tw is not None and len(self.selected_ids) >= len(tw["word"]):
                self.status_text = "Exceeding word length (%d letters)—use Backspace or Clear." % len(tw["word"])
                self.status_is_good = False
                self.queue_draw()
                return True

        if len(self.selected_ids) >= 24:
            self.status_text = "Selection full—right-click or click Clear."
            self.status_is_good = False
            self.queue_draw()
            return True

        self.selected_ids.append(hit["id"])
        spelled = "".join(self.tiles[tid]["letter"] for tid in self.selected_ids)
        matched = self._find_matching_word(spelled)
        if matched is not None:
            self._trigger_word_clear(matched, list(self.selected_ids))
        else:
            self.status_text = "Spelling: %s" % spelled
            self.status_is_good = False
            self.queue_draw()
        return True

    def _trigger_word_clear(self, word_obj, tile_ids):
        self.selected_ids = []
        self.hint_ids = set()
        word_str = word_obj["word"]
        self.last_word_for_speech = (
            french_with_article(word_str, word_obj["fr_tag"])
            if self.lang_mode == "FR"
            else word_str
        )
        self.parent_win.last_spoken_target = (self.last_word_for_speech, self.lang_mode)
        self.parent_win.auto_speak(self.last_word_for_speech, self.lang_mode)

        for tid in tile_ids:
            self.tiles[tid]["removed"] = True
        word_obj["cleared"] = True
        self.undo_stack.append({
            "word_id": word_obj["id"],
            "word": word_str,
            "tile_ids": list(tile_ids),
        })
        self._refresh_auto_hint()

        alloc = self.get_allocation()
        slot_rects = self._compute_tray_slots(alloc.width, alloc.height, len(word_str))

        now = time.monotonic()
        self.falling_tiles = []
        for idx, tid in enumerate(tile_ids):
            sx, sy, sw, sh = self.tile_rects.get(tid, (alloc.width / 2, 100, 44, 56))
            dx, dy, dw, dh = slot_rects[idx]
            self.falling_tiles.append({
                "letter": self.tiles[tid]["letter"],
                "word_obj": word_obj,
                "sx": sx, "sy": sy, "sw": sw, "sh": sh,
                "dx": dx, "dy": dy, "dw": dw, "dh": dh,
                "start_time": now + idx * 0.045,
                "duration": 0.42,
            })

        self.completed_tray_word = word_str
        self.completed_tray_word_obj = word_obj

        rem = sum(1 for w in self.words_info if not w["cleared"])
        ant_note = (" (antonym: %s)" % word_obj["antonym"]) if word_obj.get("antonym") and self.lang_mode == "EN" else ""
        if rem == 0:
            self.status_text = "Cleared! %s%s — Board complete!" % (word_str, ant_note)
        else:
            self.status_text = "Cleared! %s%s (%d left)" % (word_str, ant_note, rem)
        self.status_is_good = True

        self.parent_win.on_board_changed()
        if self.anim_timer is not None:
            GLib.source_remove(self.anim_timer)
        self.anim_timer = GLib.timeout_add(16, self._on_anim_tick)
        self.queue_draw()

    def _on_anim_tick(self):
        now = time.monotonic()
        all_done = all(now >= ft["start_time"] + ft["duration"] for ft in self.falling_tiles)
        self.queue_draw()
        if all_done:
            self.falling_tiles = []
            self.anim_timer = None
            if self.tray_clear_timer is not None:
                GLib.source_remove(self.tray_clear_timer)
            self.tray_clear_timer = GLib.timeout_add(1300, self._clear_completed_tray)
            if all(w["cleared"] for w in self.words_info):
                self.parent_win.on_board_completed(self.lang_mode, len(self.words_info))
            return False
        return True

    def _eliminated_summary_text(self):
        rem = sum(1 for w in self.words_info if not w["cleared"])
        if rem == len(self.words_info):
            return ""
        if rem == 0:
            return "Board complete!"
        return "Eliminated -- %d %s left" % (rem, "word" if rem == 1 else "words")

    def _clear_completed_tray(self):
        self.completed_tray_word = ""
        self.completed_tray_word_obj = None
        self.tray_clear_timer = None
        if self.status_text.startswith("Cleared!") and not all(w["cleared"] for w in self.words_info):
            self.status_text = self._eliminated_summary_text()
            self.status_is_good = False
        self._refresh_auto_hint()
        self.queue_draw()
        return False

    def _compute_tray_slots(self, width, height, count, has_ellipsis=False):
        tray_h = 116.0
        tray_top = height - tray_h
        left_margin = 156.0
        right_margin = 92.0
        avail_w = max(200.0, width - left_margin - right_margin)
        eff_count = max(count, 8)
        gap = 8.0 if eff_count <= 10 else (5.0 if eff_count <= 16 else 3.0)
        extra_mid = 24.0 if (has_ellipsis and count == 8) else 0.0
        slot_w = min(52.0, max(16.0, (avail_w - max(0, eff_count - 1) * gap - extra_mid) / float(eff_count)))
        slot_h = min(58.0, max(36.0, slot_w * 1.25))
        total_w = count * slot_w + max(0, count - 1) * gap + extra_mid
        centered_x = left_margin + (avail_w - total_w) / 2.0
        start_x = max(left_margin, centered_x)
        slot_y = tray_top + 30.0 + (58.0 - slot_h) / 2.0
        res = []
        for i in range(count):
            shift = extra_mid if (extra_mid > 0.0 and i >= 4) else 0.0
            res.append((start_x + i * (slot_w + gap) + shift, slot_y, slot_w, slot_h))
        return res

    def _active_tray_target_word(self):
        """Return the active target word dict for static exact-length tray panels."""
        if self.selected_ids:
            first_tid = self.selected_ids[0]
            if 0 <= first_tid < len(self.tiles):
                w = self.words_by_id.get(self.tiles[first_tid]["word_id"])
                if w and not w["cleared"]:
                    return w
        if self.auto_hint_ids:
            tid = next(iter(self.auto_hint_ids))
            if 0 <= tid < len(self.tiles):
                w = self.words_by_id.get(self.tiles[tid]["word_id"])
                if w and not w["cleared"]:
                    return w
        active_slots = self._active_slot_set()
        free_tiles = [t for t in self.tiles if not t["removed"] and self._is_tile_free(t, active_slots)]
        for w in self.words_info:
            if w["cleared"] or not w["word"]:
                continue
            if any(t["word_id"] == w["id"] and t["letter"] == w["word"][0] for t in free_tiles):
                return w
        for w in self.words_info:
            if not w["cleared"] and w["word"]:
                return w
        return None

    def _desired_tray_slot_info(self):
        """Return (slot_count, is_generic_tray).
        - Non-word-list panels (Standard, Difficult, Expert I, Expert II): always static exact word length.
        - Word list visible (Easy mode): exact word length for Ages 5-8; generic 8-slot ellipsis tray for Ages 8+.
        """
        if self.falling_tiles:
            return len(self.falling_tiles), False
        if self.completed_tray_word:
            return len(self.completed_tray_word), False

        word_list_visible = bool(self.parent_win.easy_mode)
        max_grade = getattr(self.parent_win, "max_grade", 12)

        # Non-word-list panels: static exact word length always
        if not word_list_visible:
            tw = self._active_tray_target_word()
            if tw is not None:
                return len(tw["word"]), False
            return 8, False

        # Easy mode with word list visible: Ages 5-8 gets exact length; Ages 8+ gets generic 8-slot ellipsis tray
        if max_grade <= 2:
            tw = self._active_tray_target_word()
            if tw is not None:
                return len(tw["word"]), False
            return 8, False

        if self.selected_ids:
            return max(8, len(self.selected_ids)), True
        return 8, True

    def _desired_tray_slot_count(self):
        return self._desired_tray_slot_info()[0]

    def _tile_face_colors(self, word_obj, selected, hinted, dimmed):
        """Return (top_rgb, bottom_rgb) for tile face respecting English cream & French gender/number tints."""
        if selected:
            return (1.00, 0.96, 0.74), (0.98, 0.88, 0.46)
        if hinted:
            return (0.88, 1.00, 0.84), (0.72, 0.94, 0.68)

        # English: always warm cream!
        if self.flag_code in ("UK", "US", "TL", "KO", "JA", "ZH") or word_obj is None:
            top, bot = (0.99, 0.98, 0.94), (0.93, 0.90, 0.82)
        else:
            tag = word_obj.get("fr_tag", "inv")
            if tag == "f_sg":      # slight pink (la)
                top, bot = (0.99, 0.92, 0.95), (0.96, 0.84, 0.88)
            elif tag == "f_pl":    # stronger pink (feminine plural)
                top, bot = (0.97, 0.78, 0.85), (0.93, 0.62, 0.73)
            elif tag == "m_sg":    # slight blue (le)
                top, bot = (0.91, 0.95, 0.99), (0.82, 0.89, 0.97)
            elif tag == "m_pl":    # stronger blue (masculine plural)
                top, bot = (0.74, 0.84, 0.98), (0.58, 0.74, 0.96)
            elif tag == "n_sg":    # pale green (neuter singular for 3-gender languages)
                top, bot = (0.90, 0.98, 0.91), (0.81, 0.94, 0.83)
            elif tag == "n_pl":    # stronger green (neuter plural)
                top, bot = (0.74, 0.93, 0.77), (0.58, 0.86, 0.63)
            else:
                top, bot = (0.99, 0.98, 0.94), (0.93, 0.90, 0.82)

        if dimmed:
            top = tuple(c * 0.78 for c in top)
            bot = tuple(c * 0.75 for c in bot)
        return top, bot

    def _draw_rounded_rect(self, cr, x, y, w, h, r):
        cr.new_sub_path()
        cr.arc(x + w - r, y + r, r, -math.pi / 2, 0)
        cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
        cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
        cr.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
        cr.close_path()

    def _draw_tile(self, cr, x, y, w, h, letter, word_obj, selected=False, hinted=False, dimmed=False, hint_glow=0.0, removable_hl=False):
        r = max(4.0, min(8.0, w * 0.13))
        depth_x = max(3.5, w * 0.10)
        depth_y = max(4.5, h * 0.10)

        # Drop shadow
        self._draw_rounded_rect(cr, x + depth_x + 2, y + depth_y + 3, w, h, r)
        cr.set_source_rgba(0.0, 0.0, 0.0, 0.34)
        cr.fill()

        # 3D jade tile edge
        self._draw_rounded_rect(cr, x + depth_x, y + depth_y, w, h, r)
        cr.set_source_rgb(0.18, 0.45, 0.34)
        cr.fill()

        # Mid bevel
        self._draw_rounded_rect(cr, x + depth_x * 0.5, y + depth_y * 0.5, w, h, r)
        cr.set_source_rgb(0.76, 0.72, 0.62)
        cr.fill()

        # Tile face
        self._draw_rounded_rect(cr, x, y, w, h, r)
        top_rgb, bot_rgb = self._tile_face_colors(word_obj, selected, hinted, dimmed)
        if hint_glow > 0.0:
            # Blend smoothly toward bright warm white/gold glow and back to normal
            top_rgb = tuple(c + (1.0 - c) * hint_glow for c in top_rgb)
            bot_rgb = (
                bot_rgb[0] + (1.00 - bot_rgb[0]) * hint_glow,
                bot_rgb[1] + (0.98 - bot_rgb[1]) * hint_glow,
                bot_rgb[2] + (0.76 - bot_rgb[2]) * hint_glow,
            )
        pat = cairo.LinearGradient(x, y, x, y + h)
        pat.add_color_stop_rgb(0, *top_rgb)
        pat.add_color_stop_rgb(1, *bot_rgb)
        cr.set_source(pat)
        cr.fill_preserve()

        if selected:
            cr.set_source_rgb(0.88, 0.44, 0.04)
            cr.set_line_width(2.5)
        elif hint_glow > 0.05:
            cr.set_source_rgba(1.00, 0.90, 0.32, 0.45 + 0.55 * hint_glow)
            cr.set_line_width(1.2 + 2.2 * hint_glow)
        elif hinted:
            cr.set_source_rgb(0.14, 0.62, 0.24)
            cr.set_line_width(2.3)
        elif removable_hl:
            cr.set_source_rgba(0.95, 0.74, 0.10, 0.96)
            cr.set_line_width(2.4)
        else:
            cr.set_source_rgb(0.55, 0.52, 0.45)
            cr.set_line_width(1.1)
        cr.stroke()

        # Font clues stay on Easy, Standard, Expert I; Difficult & Expert II use uniform font.
        # Etymology root colors stay visible across all levels.
        if word_obj is not None:
            ir, ig, ib = word_obj["color_rgb"]
            if self.board_difficulty not in ("Difficult", "Expert II"):
                fam, _weight, slant = WORD_FONTS[word_obj["font_idx"]]
            else:
                fam, _weight, slant = STANDARD_FONT
        else:
            fam, _weight, slant = STANDARD_FONT
            ir, ig, ib = STANDARD_COLOR[0]

        # All capital letters are bolded!
        weight = "Bold" if letter.isupper() else "Normal"
        slant_str = ("" if slant == "Normal" else (" " + slant))
        pt_size = max(8, int(min(w * 0.54, h * 0.50)))
        layout = PangoCairo.create_layout(cr)
        layout.set_font_description(Pango.FontDescription("%s %s%s %d" % (fam, weight, slant_str, pt_size)))
        layout.set_text(letter, -1)
        tw, th = layout.get_pixel_size()

        cr.save()
        if dimmed:
            cr.set_source_rgba(ir, ig, ib, 0.56)
        else:
            cr.set_source_rgb(ir, ig, ib)
        cr.move_to(x + (w - tw) / 2.0, y + (h - th) / 2.0)
        PangoCairo.show_layout(cr, layout)
        cr.restore()

        # Small Mahjong-style corner glyph to associate letters of the same word
        if word_obj is not None and word_obj.get("glyph"):
            cr.save()
            gl = PangoCairo.create_layout(cr)
            g_pt = max(8.5, min(13.5, w * 0.27))
            gl.set_font_description(Pango.FontDescription("Noto Color Emoji, DejaVu Sans %.1f" % g_pt))
            gl.set_text(word_obj["glyph"], -1)
            gw, gh = gl.get_pixel_size()
            cr.set_source_rgba(ir, ig, ib, 0.45 if dimmed else 0.85)
            pad_gx = max(2.5, w * 0.07)
            pad_gy = max(1.5, h * 0.03)
            # Top-left corner
            cr.move_to(x + pad_gx, y + pad_gy)
            PangoCairo.show_layout(cr, gl)
            # Opposing bottom-right corner
            cr.move_to(x + w - gw - pad_gx, y + h - gh - pad_gy)
            PangoCairo.show_layout(cr, gl)
            cr.restore()

    def _draw_gender_symbol(self, cr, cx, cy, is_female, color):
        """Draw crisp female (circle + plus) or male (circle + arrow) vector symbol."""
        cr.save()
        cr.set_source_rgb(*color)
        cr.set_line_width(2.0)
        r = 6.0
        cr.arc(cx, cy, r, 0, 2 * math.pi)
        cr.stroke()
        if is_female:
            cr.move_to(cx, cy + r)
            cr.line_to(cx, cy + r + 8)
            cr.move_to(cx - 4.5, cy + r + 4.5)
            cr.line_to(cx + 4.5, cy + r + 4.5)
            cr.stroke()
        else:
            ax, ay = cx + r * 0.71, cy - r * 0.71
            ex, ey = ax + 6.5, ay - 6.5
            cr.move_to(ax, ay)
            cr.line_to(ex, ey)
            cr.move_to(ex - 4.5, ey)
            cr.line_to(ex, ey)
            cr.line_to(ex, ey + 4.5)
            cr.stroke()
        cr.restore()

    def _draw_undo_button(self, cr, tray_top):
        """Draw a large reverse-arrow Undo button on the far left of the _ _ _ tray."""
        bx, by, bw, bh = 18.0, tray_top + 30.0, 56.0, 56.0
        self.undo_btn_rect = (bx, by, bw, bh)
        has_undo = bool(self.undo_stack) and not self.falling_tiles

        self._draw_rounded_rect(cr, bx, by, bw, bh, 10.0)
        if has_undo:
            cr.set_source_rgba(0.20, 0.44, 0.34, 0.95)
        else:
            cr.set_source_rgba(0.14, 0.24, 0.20, 0.70)
        cr.fill_preserve()
        if has_undo:
            cr.set_source_rgba(0.74, 0.95, 0.82, 0.85)
        else:
            cr.set_source_rgba(0.60, 0.70, 0.65, 0.35)
        cr.set_line_width(1.8)
        cr.stroke()

        # Crisp large curved reverse arrow (counter-clockwise undo arrow)
        cr.save()
        if has_undo:
            cr.set_source_rgb(0.95, 0.99, 0.96)
        else:
            cr.set_source_rgba(0.70, 0.78, 0.74, 0.45)
        cr.set_line_width(3.4)
        cr.set_line_cap(cairo.LINE_CAP_ROUND)
        cr.set_line_join(cairo.LINE_JOIN_ROUND)

        cx = bx + bw * 0.52
        cy = by + bh * 0.54
        r = 13.5
        # Arc from bottom-right around to top-left
        cr.arc_negative(cx, cy, r, 0.35 * math.pi, -0.82 * math.pi)
        cr.stroke()

        # Arrowhead pointing left/down-left at the end of the arc
        ax = cx + r * math.cos(-0.82 * math.pi)
        ay = cy + r * math.sin(-0.82 * math.pi)
        cr.move_to(ax - 1.5, ay - 7.5)
        cr.line_to(ax - 3.5, ay + 2.0)
        cr.line_to(ax + 6.5, ay + 1.5)
        cr.stroke()
        cr.restore()

    def _draw_backspace_button(self, cr, tray_top):
        """Draw a 56x56 Backspace key symbol button next to Undo to remove the last letter."""
        bx, by, bw, bh = 84.0, tray_top + 30.0, 56.0, 56.0
        self.backspace_btn_rect = (bx, by, bw, bh)
        has_sel = bool(self.selected_ids) and not self.falling_tiles

        self._draw_rounded_rect(cr, bx, by, bw, bh, 10.0)
        if has_sel:
            cr.set_source_rgba(0.20, 0.44, 0.34, 0.95)
        else:
            cr.set_source_rgba(0.14, 0.24, 0.20, 0.70)
        cr.fill_preserve()
        if has_sel:
            cr.set_source_rgba(0.74, 0.95, 0.82, 0.85)
        else:
            cr.set_source_rgba(0.60, 0.70, 0.65, 0.35)
        cr.set_line_width(1.8)
        cr.stroke()

        # Classic Backspace key symbol (left-pointing pentagon with X inside)
        cr.save()
        if has_sel:
            cr.set_source_rgb(0.95, 0.99, 0.96)
        else:
            cr.set_source_rgba(0.70, 0.78, 0.74, 0.45)
        cr.set_line_width(2.8)
        cr.set_line_cap(cairo.LINE_CAP_ROUND)
        cr.set_line_join(cairo.LINE_JOIN_ROUND)

        cy = by + bh * 0.50
        left_tip_x = bx + 11.0
        shoulder_x = bx + 22.0
        right_x = bx + 45.0
        half_h = 11.0

        cr.move_to(left_tip_x, cy)
        cr.line_to(shoulder_x, cy - half_h)
        cr.line_to(right_x, cy - half_h)
        cr.line_to(right_x, cy + half_h)
        cr.line_to(shoulder_x, cy + half_h)
        cr.close_path()
        cr.stroke()

        # X inside the Backspace key
        xc = bx + 33.5
        xr = 5.0
        cr.move_to(xc - xr, cy - xr)
        cr.line_to(xc + xr, cy + xr)
        cr.move_to(xc + xr, cy - xr)
        cr.line_to(xc - xr, cy + xr)
        cr.stroke()
        cr.restore()

    def _clear_locked_flash(self):
        self._locked_flash_timer = None
        self.locked_flash_id = None
        self.queue_draw()
        return False

    def _draw_no_entry_symbol(self, cr, x, y, w, h):
        """Draw a temporary red No Entry driving sign centered over a locked tile."""
        cx = x + w * 0.5
        cy = y + h * 0.5
        rad = min(w, h) * 0.34
        cr.save()
        # Subtle shadow
        cr.arc(cx + 1.5, cy + 2.0, rad + 1.5, 0, 2 * math.pi)
        cr.set_source_rgba(0, 0, 0, 0.35)
        cr.fill()
        # White outer rim
        cr.arc(cx, cy, rad + 1.8, 0, 2 * math.pi)
        cr.set_source_rgba(1.0, 1.0, 1.0, 0.96)
        cr.fill()
        # Red circle
        cr.arc(cx, cy, rad, 0, 2 * math.pi)
        cr.set_source_rgba(0.85, 0.14, 0.14, 0.95)
        cr.fill()
        # Crisp horizontal white bar (Do Not Enter / No Entry sign)
        bar_w = rad * 1.38
        bar_h = rad * 0.42
        self._draw_rounded_rect(cr, cx - bar_w * 0.5, cy - bar_h * 0.5, bar_w, bar_h, 2.0)
        cr.set_source_rgba(1.0, 1.0, 1.0, 0.98)
        cr.fill()
        cr.restore()

    def _draw_fullscreen_button(self, cr):
        """Draw an on-board Full Screen toggle with 4 expanding/contracting arrows + F11."""
        if self.parent_win and getattr(self.parent_win, "dual_mode", False) and self is not getattr(self.parent_win, "board", None):
            self.fs_btn_rect = None
            return
        is_fs = bool(getattr(self.parent_win, "_is_fullscreen", False)) if self.parent_win else False
        bw, bh = 104.0, 46.0
        bx, by = 14.0, 12.0
        self.fs_btn_rect = (bx, by, bw, bh)

        self._draw_rounded_rect(cr, bx, by, bw, bh, 10.0)
        cr.set_source_rgba(0.10, 0.24, 0.19, 0.92)
        cr.fill_preserve()
        cr.set_source_rgba(0.98, 0.90, 0.48, 0.90)
        cr.set_line_width(2.0)
        cr.stroke()

        # Draw 4 diagonal corner arrows (expanding out when windowed, pointing in when full screen)
        cr.save()
        cr.set_source_rgb(0.99, 0.97, 0.86)
        cr.set_line_width(2.2)
        cr.set_line_cap(cairo.LINE_CAP_ROUND)
        cr.set_line_join(cairo.LINE_JOIN_ROUND)
        icx = bx + 26.0
        icy = by + bh * 0.5
        inner = 3.5
        outer = 12.0
        head = 5.0
        for sx in (-1.0, 1.0):
            for sy in (-1.0, 1.0):
                x_in, y_in = icx + sx * inner, icy + sy * inner
                x_out, y_out = icx + sx * outer, icy + sy * outer
                cr.move_to(x_in, y_in)
                cr.line_to(x_out, y_out)
                cr.stroke()
                if not is_fs:
                    # Arrowhead at outer corner pointing outward
                    cr.move_to(x_out - sx * head, y_out)
                    cr.line_to(x_out, y_out)
                    cr.line_to(x_out, y_out - sy * head)
                    cr.stroke()
                else:
                    # Arrowhead at inner end pointing inward toward center
                    cr.move_to(x_in + sx * head, y_in)
                    cr.line_to(x_in, y_in)
                    cr.line_to(x_in, y_in + sy * head)
                    cr.stroke()

        # Draw bold 'F11' label on the right half
        layout = PangoCairo.create_layout(cr)
        layout.set_font_description(Pango.FontDescription("Sans Bold 13"))
        layout.set_text("F11", -1)
        tw, th = layout.get_pixel_size()
        cr.move_to(bx + 50.0 + (bw - 56.0 - tw) / 2.0, by + (bh - th) / 2.0)
        PangoCairo.show_layout(cr, layout)
        cr.restore()

    def _draw_hint_button(self, cr, width, tray_top):
        """Draw a consistent rounded 'Hint' button on the far right of the tray across all levels."""
        bw, bh = 68.0, 48.0
        bx, by = width - bw - 18.0, tray_top + 34.0
        self.hint_btn_rect = (bx, by, bw, bh)
        has_tiles = any(not t["removed"] for t in self.tiles) and not self.falling_tiles
        hints_exhausted = getattr(self, "max_hints", None) is not None and getattr(self, "hints_used", 0) >= self.max_hints
        enabled = has_tiles and not hints_exhausted

        self._draw_rounded_rect(cr, bx, by, bw, bh, 10.0)
        if enabled:
            cr.set_source_rgba(0.20, 0.44, 0.34, 0.95)
        else:
            cr.set_source_rgba(0.14, 0.24, 0.20, 0.70)
        cr.fill_preserve()
        if enabled:
            cr.set_source_rgba(0.98, 0.90, 0.48, 0.85)
        else:
            cr.set_source_rgba(0.60, 0.70, 0.65, 0.35)
        cr.set_line_width(1.8)
        cr.stroke()

        cr.save()
        if enabled:
            cr.set_source_rgb(0.99, 0.97, 0.82)
        else:
            cr.set_source_rgba(0.70, 0.78, 0.74, 0.45)
        layout = PangoCairo.create_layout(cr)
        layout.set_font_description(Pango.FontDescription("Sans Bold 13"))
        layout.set_text("Hint", -1)
        tw, th = layout.get_pixel_size()
        cr.move_to(bx + (bw - tw) / 2.0, by + (bh - th) / 2.0)
        PangoCairo.show_layout(cr, layout)
        cr.restore()

    def _draw_gender_hint_bar(self, cr, width, tray_top):
        """Draw male/female single or plural icon group below the French tray for active word."""
        if self.lang_mode != "FR":
            return
        w_obj = self.completed_tray_word_obj
        if w_obj is None and self.selected_ids:
            wids = {self.tiles[tid]["word_id"] for tid in self.selected_ids}
            if len(wids) == 1:
                w_obj = self.words_by_id[next(iter(wids))]
        if w_obj is None:
            return
        tag = w_obj.get("fr_tag", "inv")
        cy = tray_top + 101
        cx = width / 2.0
        if tag == "f_sg":
            self._draw_gender_symbol(cr, cx, cy - 4, True, (0.98, 0.70, 0.80))
        elif tag == "f_pl":
            self._draw_gender_symbol(cr, cx - 10, cy - 4, True, (0.96, 0.48, 0.66))
            self._draw_gender_symbol(cr, cx + 10, cy - 4, True, (0.96, 0.48, 0.66))
        elif tag == "m_sg":
            self._draw_gender_symbol(cr, cx, cy, False, (0.68, 0.84, 0.99))
        elif tag == "m_pl":
            self._draw_gender_symbol(cr, cx - 11, cy, False, (0.45, 0.70, 0.98))
            self._draw_gender_symbol(cr, cx + 11, cy, False, (0.45, 0.70, 0.98))

    def _draw_country_flag(self, cr, x, y, w, h, code):
        """Draw a crisp vector country flag (UK, US, or FR) in the upper-left of the board."""
        cr.save()
        # Subtle shadow
        cr.set_source_rgba(0, 0, 0, 0.30)
        self._draw_rounded_rect(cr, x + 1.5, y + 2.0, w, h, 3.0)
        cr.fill()

        # Clip to rounded flag rectangle
        self._draw_rounded_rect(cr, x, y, w, h, 3.0)
        cr.clip()

        if code == "UK":
            # Navy field
            cr.set_source_rgb(0.01, 0.13, 0.41)
            cr.rectangle(x, y, w, h)
            cr.fill()
            # White diagonals (St. Andrew)
            cr.set_source_rgb(1.0, 1.0, 1.0)
            cr.set_line_width(h * 0.21)
            cr.move_to(x, y)
            cr.line_to(x + w, y + h)
            cr.move_to(x + w, y)
            cr.line_to(x, y + h)
            cr.stroke()
            # Red diagonals (St. Patrick)
            cr.set_source_rgb(0.78, 0.06, 0.18)
            cr.set_line_width(h * 0.085)
            cr.move_to(x, y)
            cr.line_to(x + w, y + h)
            cr.move_to(x + w, y)
            cr.line_to(x, y + h)
            cr.stroke()
            # White central cross
            cr.set_source_rgb(1.0, 1.0, 1.0)
            cr.rectangle(x + w * 0.5 - h * 0.16, y, h * 0.32, h)
            cr.rectangle(x, y + h * 0.5 - h * 0.16, w, h * 0.32)
            cr.fill()
            # Red central cross (St. George)
            cr.set_source_rgb(0.78, 0.06, 0.18)
            cr.rectangle(x + w * 0.5 - h * 0.095, y, h * 0.19, h)
            cr.rectangle(x, y + h * 0.5 - h * 0.095, w, h * 0.19)
            cr.fill()
        elif code == "FR":
            bw = w / 3.0
            cr.set_source_rgb(0.0, 0.14, 0.58)
            cr.rectangle(x, y, bw, h)
            cr.fill()
            cr.set_source_rgb(1.0, 1.0, 1.0)
            cr.rectangle(x + bw, y, bw, h)
            cr.fill()
            cr.set_source_rgb(0.93, 0.16, 0.22)
            cr.rectangle(x + 2 * bw, y, bw + 0.5, h)
            cr.fill()
        elif code == "ES":
            cr.set_source_rgb(0.67, 0.08, 0.11)
            cr.rectangle(x, y, w, h * 0.25)
            cr.rectangle(x, y + h * 0.75, w, h * 0.25)
            cr.fill()
            cr.set_source_rgb(0.95, 0.75, 0.06)
            cr.rectangle(x, y + h * 0.25, w, h * 0.50)
            cr.fill()
            # Subtle Spanish crest dot
            cr.set_source_rgb(0.67, 0.08, 0.11)
            cr.rectangle(x + w * 0.24, y + h * 0.36, w * 0.12, h * 0.28)
            cr.fill()
        elif code == "DE":
            bh = h / 3.0
            cr.set_source_rgb(0.05, 0.05, 0.05)
            cr.rectangle(x, y, w, bh)
            cr.fill()
            cr.set_source_rgb(0.87, 0.0, 0.0)
            cr.rectangle(x, y + bh, w, bh)
            cr.fill()
            cr.set_source_rgb(1.0, 0.81, 0.0)
            cr.rectangle(x, y + 2 * bh, w, bh + 0.5)
            cr.fill()
        elif code == "IT":
            bw = w / 3.0
            cr.set_source_rgb(0.0, 0.55, 0.27)
            cr.rectangle(x, y, bw, h)
            cr.fill()
            cr.set_source_rgb(1.0, 1.0, 1.0)
            cr.rectangle(x + bw, y, bw, h)
            cr.fill()
            cr.set_source_rgb(0.80, 0.13, 0.18)
            cr.rectangle(x + 2 * bw, y, bw + 0.5, h)
            cr.fill()
        elif code == "PT":
            gw = w * 0.40
            cr.set_source_rgb(0.0, 0.40, 0.18)
            cr.rectangle(x, y, gw, h)
            cr.fill()
            cr.set_source_rgb(0.85, 0.08, 0.12)
            cr.rectangle(x + gw, y, w - gw, h)
            cr.fill()
            cr.set_source_rgb(0.98, 0.82, 0.09)
            cr.arc(x + gw, y + h * 0.5, h * 0.20, 0, 2 * math.pi)
            cr.fill()
            cr.set_source_rgb(0.85, 0.08, 0.12)
            cr.arc(x + gw, y + h * 0.5, h * 0.11, 0, 2 * math.pi)
            cr.fill()
        elif code == "RU":
            bh = h / 3.0
            cr.set_source_rgb(1.0, 1.0, 1.0)
            cr.rectangle(x, y, w, bh)
            cr.fill()
            cr.set_source_rgb(0.0, 0.22, 0.65)
            cr.rectangle(x, y + bh, w, bh)
            cr.fill()
            cr.set_source_rgb(0.84, 0.17, 0.12)
            cr.rectangle(x, y + 2 * bh, w, bh + 0.5)
            cr.fill()
        elif code == "CA":
            cr.set_source_rgb(0.84, 0.09, 0.14)
            cr.rectangle(x, y, w * 0.25, h)
            cr.rectangle(x + w * 0.75, y, w * 0.25, h)
            cr.fill()
            cr.set_source_rgb(1.0, 1.0, 1.0)
            cr.rectangle(x + w * 0.25, y, w * 0.50, h)
            cr.fill()
            # Stylized maple leaf silhouette
            cr.set_source_rgb(0.84, 0.09, 0.14)
            pts = [
                (0.50, 0.16), (0.54, 0.34), (0.61, 0.28), (0.59, 0.43),
                (0.68, 0.40), (0.64, 0.52), (0.67, 0.57), (0.56, 0.62),
                (0.57, 0.68), (0.52, 0.66), (0.52, 0.84), (0.48, 0.84),
                (0.48, 0.66), (0.43, 0.68), (0.44, 0.62), (0.33, 0.57),
                (0.36, 0.52), (0.32, 0.40), (0.41, 0.43), (0.39, 0.28),
                (0.46, 0.34),
            ]
            cr.move_to(x + w * pts[0][0], y + h * pts[0][1])
            for px, py in pts[1:]:
                cr.line_to(x + w * px, y + h * py)
            cr.close_path()
            cr.fill()
        elif code == "AU":
            cr.set_source_rgb(0.01, 0.13, 0.45)
            cr.rectangle(x, y, w, h)
            cr.fill()
            cr.set_source_rgb(1.0, 1.0, 1.0)
            cr.rectangle(x, y + h * 0.20, w * 0.46, h * 0.10)
            cr.rectangle(x + w * 0.19, y, w * 0.08, h * 0.50)
            cr.fill()
            cr.set_source_rgb(0.80, 0.08, 0.18)
            cr.rectangle(x, y + h * 0.22, w * 0.46, h * 0.06)
            cr.rectangle(x + w * 0.21, y, w * 0.04, h * 0.50)
            cr.fill()
            cr.set_source_rgb(1.0, 1.0, 1.0)
            for sx, sy in ((0.74, 0.25), (0.84, 0.45), (0.72, 0.72), (0.64, 0.50), (0.24, 0.75)):
                cr.arc(x + w * sx, y + h * sy, h * 0.06, 0, 2 * math.pi)
                cr.fill()
        elif code == "NZ":
            cr.set_source_rgb(0.01, 0.13, 0.45)
            cr.rectangle(x, y, w, h)
            cr.fill()
            cr.set_source_rgb(1.0, 1.0, 1.0)
            cr.rectangle(x, y + h * 0.20, w * 0.46, h * 0.10)
            cr.rectangle(x + w * 0.19, y, w * 0.08, h * 0.50)
            cr.fill()
            cr.set_source_rgb(0.80, 0.08, 0.18)
            cr.rectangle(x, y + h * 0.22, w * 0.46, h * 0.06)
            cr.rectangle(x + w * 0.21, y, w * 0.04, h * 0.50)
            cr.fill()
            for sx, sy in ((0.74, 0.24), (0.85, 0.46), (0.74, 0.74), (0.64, 0.48)):
                cr.set_source_rgb(1.0, 1.0, 1.0)
                cr.arc(x + w * sx, y + h * sy, h * 0.075, 0, 2 * math.pi)
                cr.fill()
                cr.set_source_rgb(0.84, 0.09, 0.14)
                cr.arc(x + w * sx, y + h * sy, h * 0.05, 0, 2 * math.pi)
                cr.fill()
        elif code == "IE":
            bw = w / 3.0
            cr.set_source_rgb(0.09, 0.61, 0.38)
            cr.rectangle(x, y, bw, h)
            cr.fill()
            cr.set_source_rgb(1.0, 1.0, 1.0)
            cr.rectangle(x + bw, y, bw, h)
            cr.fill()
            cr.set_source_rgb(1.0, 0.53, 0.24)
            cr.rectangle(x + 2 * bw, y, bw + 0.5, h)
            cr.fill()
        elif code == "BE":
            bw = w / 3.0
            cr.set_source_rgb(0.05, 0.05, 0.05)
            cr.rectangle(x, y, bw, h)
            cr.fill()
            cr.set_source_rgb(0.98, 0.85, 0.16)
            cr.rectangle(x + bw, y, bw, h)
            cr.fill()
            cr.set_source_rgb(0.84, 0.14, 0.18)
            cr.rectangle(x + 2 * bw, y, bw + 0.5, h)
            cr.fill()
        elif code == "CH":
            cr.set_source_rgb(0.85, 0.06, 0.12)
            cr.rectangle(x, y, w, h)
            cr.fill()
            cr.set_source_rgb(1.0, 1.0, 1.0)
            cr.rectangle(x + w * 0.41, y + h * 0.20, w * 0.18, h * 0.60)
            cr.rectangle(x + w * 0.28, y + h * 0.39, w * 0.44, h * 0.22)
            cr.fill()
        elif code == "MX":
            bw = w / 3.0
            cr.set_source_rgb(0.0, 0.41, 0.28)
            cr.rectangle(x, y, bw, h)
            cr.fill()
            cr.set_source_rgb(1.0, 1.0, 1.0)
            cr.rectangle(x + bw, y, bw, h)
            cr.fill()
            cr.set_source_rgb(0.81, 0.07, 0.15)
            cr.rectangle(x + 2 * bw, y, bw + 0.5, h)
            cr.fill()
            cr.set_source_rgb(0.48, 0.32, 0.14)
            cr.arc(x + w * 0.50, y + h * 0.50, h * 0.14, 0, 2 * math.pi)
            cr.fill()
        elif code == "AR":
            bh = h / 3.0
            cr.set_source_rgb(0.46, 0.75, 0.94)
            cr.rectangle(x, y, w, bh)
            cr.rectangle(x, y + 2 * bh, w, bh + 0.5)
            cr.fill()
            cr.set_source_rgb(1.0, 1.0, 1.0)
            cr.rectangle(x, y + bh, w, bh)
            cr.fill()
            cr.set_source_rgb(0.95, 0.74, 0.15)
            cr.arc(x + w * 0.50, y + h * 0.50, h * 0.13, 0, 2 * math.pi)
            cr.fill()
        elif code == "CO":
            cr.set_source_rgb(0.99, 0.82, 0.09)
            cr.rectangle(x, y, w, h * 0.50)
            cr.fill()
            cr.set_source_rgb(0.0, 0.22, 0.58)
            cr.rectangle(x, y + h * 0.50, w, h * 0.25)
            cr.fill()
            cr.set_source_rgb(0.81, 0.07, 0.15)
            cr.rectangle(x, y + h * 0.75, w, h * 0.25)
            cr.fill()
        elif code == "AT":
            bh = h / 3.0
            cr.set_source_rgb(0.85, 0.12, 0.18)
            cr.rectangle(x, y, w, bh)
            cr.rectangle(x, y + 2 * bh, w, bh + 0.5)
            cr.fill()
            cr.set_source_rgb(1.0, 1.0, 1.0)
            cr.rectangle(x, y + bh, w, bh)
            cr.fill()
        elif code == "BR":
            cr.set_source_rgb(0.0, 0.61, 0.23)
            cr.rectangle(x, y, w, h)
            cr.fill()
            cr.set_source_rgb(1.0, 0.87, 0.0)
            cr.move_to(x + w * 0.50, y + h * 0.12)
            cr.line_to(x + w * 0.86, y + h * 0.50)
            cr.line_to(x + w * 0.50, y + h * 0.88)
            cr.line_to(x + w * 0.14, y + h * 0.50)
            cr.close_path()
            cr.fill()
            cr.set_source_rgb(0.0, 0.15, 0.46)
            cr.arc(x + w * 0.50, y + h * 0.50, h * 0.22, 0, 2 * math.pi)
            cr.fill()
        elif code == "TL":
            cr.set_source_rgb(0.0, 0.22, 0.66)
            cr.rectangle(x, y, w, h * 0.50)
            cr.fill()
            cr.set_source_rgb(0.81, 0.07, 0.15)
            cr.rectangle(x, y + h * 0.50, w, h * 0.50)
            cr.fill()
            cr.set_source_rgb(1.0, 1.0, 1.0)
            cr.move_to(x, y)
            cr.line_to(x + w * 0.44, y + h * 0.50)
            cr.line_to(x, y + h)
            cr.close_path()
            cr.fill()
            cr.set_source_rgb(0.99, 0.82, 0.09)
            cr.arc(x + w * 0.16, y + h * 0.50, h * 0.15, 0, 2 * math.pi)
            cr.fill()
        elif code == "KO":
            cr.set_source_rgb(1.0, 1.0, 1.0)
            cr.rectangle(x, y, w, h)
            cr.fill()
            cr.set_source_rgb(0.80, 0.12, 0.20)
            cr.arc(x + w * 0.50, y + h * 0.50, h * 0.24, math.pi, 2 * math.pi)
            cr.fill()
            cr.set_source_rgb(0.0, 0.28, 0.63)
            cr.arc(x + w * 0.50, y + h * 0.50, h * 0.24, 0, math.pi)
            cr.fill()
            cr.set_source_rgb(0.08, 0.08, 0.08)
            cr.set_line_width(1.6)
            for cx, cy in ((0.22, 0.24), (0.78, 0.24), (0.22, 0.76), (0.78, 0.76)):
                cr.move_to(x + w * cx - 3.5, y + h * cy)
                cr.line_to(x + w * cx + 3.5, y + h * cy)
                cr.stroke()
        elif code == "JA":
            cr.set_source_rgb(1.0, 1.0, 1.0)
            cr.rectangle(x, y, w, h)
            cr.fill()
            cr.set_source_rgb(0.74, 0.0, 0.18)
            cr.arc(x + w * 0.50, y + h * 0.50, h * 0.28, 0, 2 * math.pi)
            cr.fill()
        elif code == "ZH":
            cr.set_source_rgb(0.87, 0.16, 0.06)
            cr.rectangle(x, y, w, h)
            cr.fill()
            cr.set_source_rgb(1.0, 0.87, 0.0)
            cr.arc(x + w * 0.22, y + h * 0.30, h * 0.14, 0, 2 * math.pi)
            cr.fill()
            for sx, sy in ((0.38, 0.16), (0.43, 0.28), (0.43, 0.42), (0.38, 0.52)):
                cr.arc(x + w * sx, y + h * sy, h * 0.055, 0, 2 * math.pi)
                cr.fill()
        elif code == "SG":
            cr.set_source_rgb(0.93, 0.16, 0.22)
            cr.rectangle(x, y, w, h * 0.50)
            cr.fill()
            cr.set_source_rgb(1.0, 1.0, 1.0)
            cr.rectangle(x, y + h * 0.50, w, h * 0.50)
            cr.fill()
            cr.set_source_rgb(1.0, 1.0, 1.0)
            cr.arc(x + w * 0.20, y + h * 0.25, h * 0.15, 0, 2 * math.pi)
            cr.fill()
            cr.set_source_rgb(0.93, 0.16, 0.22)
            cr.arc(x + w * 0.25, y + h * 0.25, h * 0.13, 0, 2 * math.pi)
            cr.fill()
        else:
            # US Stars & Stripes
            stripe_h = h / 13.0
            for i in range(13):
                if i % 2 == 0:
                    cr.set_source_rgb(0.70, 0.13, 0.20)
                else:
                    cr.set_source_rgb(1.0, 1.0, 1.0)
                cr.rectangle(x, y + i * stripe_h, w, stripe_h + 0.3)
                cr.fill()
            canton_w = w * 0.42
            canton_h = stripe_h * 7.0
            cr.set_source_rgb(0.11, 0.18, 0.38)
            cr.rectangle(x, y, canton_w, canton_h)
            cr.fill()
            cr.set_source_rgb(1.0, 1.0, 1.0)
            for row in range(4):
                cols = 5 if row % 2 == 0 else 4
                for col in range(cols):
                    sx = x + canton_w * ((col + (0.6 if row % 2 == 0 else 1.1)) / 5.2)
                    sy = y + canton_h * ((row + 0.65) / 4.3)
                    cr.arc(sx, sy, 0.95, 0, 2 * math.pi)
                    cr.fill()

        cr.restore()
        # Clean subtle frame
        cr.save()
        cr.set_source_rgba(1.0, 1.0, 1.0, 0.42)
        cr.set_line_width(1.0)
        self._draw_rounded_rect(cr, x, y, w, h, 3.0)
        cr.stroke()
        cr.restore()

    def _on_query_tooltip(self, _widget, x, y, _keyboard_mode, tooltip):
        for fx, fy, fw, fh, fcode in getattr(self, "flag_rects", []):
            if fx <= x <= fx + fw and fy <= y <= fy + fh:
                tooltip.set_text(FLAG_NAMES.get(fcode, fcode))
                return True
        return False

    def _on_draw(self, widget, cr):
        alloc = widget.get_allocation()
        width, height = alloc.width, alloc.height
        tray_h = 116
        board_h = max(180, height - tray_h)

        bg = cairo.LinearGradient(0, 0, 0, board_h)
        if self.board_difficulty in ("Standard", "Expert I"):
            bg.add_color_stop_rgb(0, 0.14, 0.27, 0.46)
            bg.add_color_stop_rgb(1, 0.08, 0.16, 0.32)
            tray_rgb = (0.06, 0.12, 0.23)
        elif self.board_difficulty in ("Difficult", "Expert II"):
            bg.add_color_stop_rgb(0, 0.33, 0.36, 0.40)
            bg.add_color_stop_rgb(1, 0.21, 0.23, 0.27)
            tray_rgb = (0.15, 0.17, 0.20)
        else:
            bg.add_color_stop_rgb(0, 0.14, 0.34, 0.24)
            bg.add_color_stop_rgb(1, 0.09, 0.24, 0.17)
            tray_rgb = (0.08, 0.16, 0.13)
        cr.set_source(bg)
        cr.rectangle(0, 0, width, board_h)
        cr.fill()

        # Country flag ensemble: horizontal along top in Dual mode; vertical along far right in Single mode
        ensemble = FLAG_ENSEMBLES.get(self.flag_code, [self.flag_code])
        self.flag_rects = []
        if self.parent_win.double_panel:
            fw, fh, fgap = 34.0, 22.0, 8.0
            total_fw = len(ensemble) * fw + max(0, len(ensemble) - 1) * fgap
            fx0 = max(8.0, (width - total_fw) / 2.0)
            fy = 8.0
            for f_idx, f_code in enumerate(ensemble):
                fx = fx0 + f_idx * (fw + fgap)
                self._draw_country_flag(cr, fx, fy, fw, fh, f_code)
                self.flag_rects.append((fx, fy, fw, fh, f_code))
        else:
            flag_x = width - 52.0
            for f_idx, f_code in enumerate(ensemble):
                fy = 12.0 + f_idx * 34.0
                self._draw_country_flag(cr, flag_x, fy, 40.0, 26.0, f_code)
                self.flag_rects.append((flag_x, fy, 40.0, 26.0, f_code))

        if self.tiles:
            min_gx = min(t["gx"] for t in self.tiles)
            max_gx = max(t["gx"] for t in self.tiles) + 2
            min_gy = min(t["gy"] for t in self.tiles)
            max_gy = max(t["gy"] for t in self.tiles) + 2
            grid_w = max_gx - min_gx
            grid_h = max_gy - min_gy

            if self.parent_win.double_panel:
                pad_x = 10.0
                top_pad = 38.0
                bot_pad = 12.0
            else:
                pad_x = 26.0
                top_pad = 22.0
                bot_pad = 22.0
            avail_bh = max(120.0, board_h - top_pad - bot_pad)
            half_w = min((width - 2 * pad_x) / grid_w, avail_bh / (grid_h * 1.24))
            half_w = max(12.0, min(35.0, half_w))
            tile_w = half_w * 2.0 - 2.0
            tile_h = half_w * 2.48 - 2.0

            used_w = grid_w * half_w
            used_h = grid_h * (half_w * 1.24)
            ox = (width - used_w) / 2.0 - min_gx * half_w
            oy = top_pad + (avail_bh - used_h) / 2.0 - min_gy * (half_w * 1.24)

            layer_shift_x = max(4.0, tile_w * 0.11)
            layer_shift_y = max(5.0, tile_h * 0.11)

            active_slots = self._active_slot_set()
            draw_list = [t for t in self.tiles if not t["removed"]]
            draw_list.sort(key=lambda t: (t["z"], t["gy"], t["gx"]))

            self.tile_rects = {}
            for t in draw_list:
                x = ox + t["gx"] * half_w - t["z"] * layer_shift_x
                y = oy + t["gy"] * (half_w * 1.24) - t["z"] * layer_shift_y
                self.tile_rects[t["id"]] = (x, y, tile_w, tile_h)
                w_obj = self.words_by_id[t["word_id"]]
                glow = self._current_hint_glow() if (t["id"] in self.hint_ids) else 0.0
                is_free = self._is_tile_free(t, active_slots)
                show_rem_hl = self.parent_win._should_highlight_removable()
                self._draw_tile(
                    cr, x, y, tile_w, tile_h,
                    t["letter"], w_obj,
                    selected=(t["id"] in self.selected_ids),
                    hinted=(t["id"] in self.auto_hint_ids),
                    dimmed=(show_rem_hl and not is_free),
                    hint_glow=glow,
                    removable_hl=(show_rem_hl and is_free),
                )

        if self.locked_flash_id is not None and self.locked_flash_id in self.tile_rects:
            lx, ly, lw, lh = self.tile_rects[self.locked_flash_id]
            self._draw_no_entry_symbol(cr, lx, ly, lw, lh)

        # Discreet CC BY-ND 4.0 license notice on the game board (bottom-right)
        cr.save()
        lic_layout = PangoCairo.create_layout(cr)
        lic_layout.set_text("© 2026 Cindy Krieger · CC BY-ND 4.0", -1)
        lic_layout.set_font_description(Pango.FontDescription("Sans 9"))
        lw, lh = lic_layout.get_pixel_size()
        cr.set_source_rgba(1.0, 1.0, 1.0, 0.50)
        cr.move_to(width - lw - 14, board_h - lh - 8)
        PangoCairo.show_layout(cr, lic_layout)
        cr.restore()

        # Hover definition strip right above the _ _ _ tray (Single Easy mode, all ages)
        if self.hover_def_text and self.parent_win.easy_mode and not self.parent_win.double_panel:
            bar_h = 28.0
            bar_y = height - tray_h - bar_h - 4.0
            cr.save()
            self._draw_rounded_rect(cr, 14.0, bar_y, width - 28.0, bar_h, 7.0)
            cr.set_source_rgba(0.05, 0.10, 0.08, 0.86)
            cr.fill_preserve()
            cr.set_source_rgba(0.76, 0.86, 0.80, 0.45)
            cr.set_line_width(1.0)
            cr.stroke()

            dl = PangoCairo.create_layout(cr)
            dl.set_text(self.hover_def_text, -1)
            dl.set_font_description(Pango.FontDescription("Sans 10"))
            dl.set_ellipsize(Pango.EllipsizeMode.END)
            dl.set_width(int((width - 48.0) * Pango.SCALE))
            _dw, dh = dl.get_pixel_size()
            cr.set_source_rgba(0.95, 0.97, 0.94, 0.96)
            cr.move_to(24.0, bar_y + (bar_h - dh) / 2.0)
            PangoCairo.show_layout(cr, dl)
            cr.restore()

        # Horizontal _ _ _ tray
        tray_top = height - tray_h
        cr.set_source_rgb(*tray_rgb)
        cr.rectangle(0, tray_top, width, tray_h)
        cr.fill()
        cr.set_source_rgba(1.0, 1.0, 1.0, 0.16)
        cr.set_line_width(1.4)
        cr.move_to(0, tray_top)
        cr.line_to(width, tray_top)
        cr.stroke()

        status_layout = PangoCairo.create_layout(cr)
        status_layout.set_font_description(Pango.FontDescription("DejaVu Sans Bold 9.5"))
        status_layout.set_text(self.status_text, -1)
        sw, _sh = status_layout.get_pixel_size()
        cr.set_source_rgb(0.55, 0.96, 0.68) if self.status_is_good else cr.set_source_rgb(0.88, 0.92, 0.89)
        cr.move_to(max(10.0, (width - sw) / 2.0), tray_top + 6)
        PangoCairo.show_layout(cr, status_layout)

        slot_count, is_generic_tray = self._desired_tray_slot_info()
        show_ellipsis = (is_generic_tray and slot_count == 8)
        slots = self._compute_tray_slots(width, height, slot_count, has_ellipsis=show_ellipsis)
        for sx, sy, sw_box, sh_box in slots:
            self._draw_rounded_rect(cr, sx, sy, sw_box, sh_box, 5.0)
            cr.set_source_rgba(1.0, 1.0, 1.0, 0.06)
            cr.fill()
            cr.set_source_rgba(0.85, 0.92, 0.87, 0.75)
            cr.set_line_width(2.6)
            cr.move_to(sx + 5, sy + sh_box - 5)
            cr.line_to(sx + sw_box - 5, sy + sh_box - 5)
            cr.stroke()

        if show_ellipsis and len(slots) == 8:
            mid_left = slots[3][0] + slots[3][2]
            mid_right = slots[4][0]
            mid_x = (mid_left + mid_right) / 2.0
            mid_y = slots[3][1] + slots[3][3] - 14.0
            cr.save()
            el = PangoCairo.create_layout(cr)
            el.set_text("…", -1)
            el.set_font_description(Pango.FontDescription("Sans Bold 16"))
            ew, eh = el.get_pixel_size()
            cr.set_source_rgba(0.88, 0.95, 0.90, 0.85)
            cr.move_to(mid_x - ew / 2.0, mid_y - eh / 2.0)
            PangoCairo.show_layout(cr, el)
            cr.restore()

        if self.falling_tiles:
            now = time.monotonic()
            for ft in self.falling_tiles:
                t_norm = max(0.0, min(1.0, (now - ft["start_time"]) / ft["duration"]))
                ease = 1.0 - (1.0 - t_norm) ** 3
                cx = ft["sx"] + (ft["dx"] - ft["sx"]) * ease
                cy = ft["sy"] + (ft["dy"] - ft["sy"]) * ease
                cw = ft["sw"] + (ft["dw"] - ft["sw"]) * ease
                ch = ft["sh"] + (ft["dh"] - ft["sh"]) * ease
                self._draw_tile(cr, cx, cy, cw, ch, ft["letter"], ft["word_obj"], selected=(t_norm < 1.0))
        elif self.completed_tray_word:
            for idx, ch in enumerate(self.completed_tray_word):
                if idx < len(slots):
                    sx, sy, sw_box, sh_box = slots[idx]
                    self._draw_tile(cr, sx, sy, sw_box, sh_box, ch, self.completed_tray_word_obj, hinted=True)
        elif self.selected_ids:
            for idx, tid in enumerate(self.selected_ids):
                if idx < len(slots):
                    t = self.tiles[tid]
                    sx, sy, sw_box, sh_box = slots[idx]
                    self._draw_tile(cr, sx, sy, sw_box, sh_box, t["letter"], self.words_by_id[t["word_id"]], selected=True)

        self._draw_undo_button(cr, tray_top)
        self._draw_backspace_button(cr, tray_top)
        self._draw_hint_button(cr, width, tray_top)
        self._draw_fullscreen_button(cr)
        self._draw_gender_hint_bar(cr, width, tray_top)
        return False




DEFS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "wordnet_defs.json")
_DEFS_CACHE = None


def _lookup_word_definition(word, lang_code):
    global _DEFS_CACHE
    if _DEFS_CACHE is None:
        try:
            with open(DEFS_FILE, "r", encoding="utf-8") as f:
                _DEFS_CACHE = json.load(f)
        except Exception:
            _DEFS_CACHE = {"EN": {}, "LANG": {}}
    wl = word.lower()
    if lang_code in ("UK", "US"):
        return _DEFS_CACHE.get("EN", {}).get(wl, "")
    return _DEFS_CACHE.get("LANG", {}).get(lang_code, {}).get(wl, "")

SCORES_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "player_scores.json")


def _load_scores_db():
    try:
        with open(SCORES_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, dict) and isinstance(data.get("players"), dict):
                return data
    except Exception:
        pass
    return {"last_player": "", "players": {}}


def _save_scores_db(data):
    try:
        with open(SCORES_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    except Exception:
        pass


def _format_mmss(sec):
    s = max(0, int(round(float(sec))))
    return "%02d:%02d" % (s // 60, s % 60)


def _today_ymd():
    return datetime.date.today().strftime("%Y %b %d")


class WordMahjongWindow(Gtk.Window):
    def __init__(self, initial_dialect="US"):
        super().__init__(title="Spellhjong")
        self.set_default_size(1220, 760)
        self.set_position(Gtk.WindowPosition.CENTER)

        self.layout_name = "Classic Pyramid"
        self.difficulty = "Easy"
        self.easy_mode = True
        self.dialect = initial_dialect
        self.max_grade = 2
        self.subject = "general"
        self.double_panel = False
        self.pair_lang = None
        self.expert_limit_secs = 60 * 60
        self.expert_penalty_secs = 0
        self.game_over = False  # Starts in English USA single-panel mode as requested!
        self.last_spoken_target = ("", "EN")
        self.muted = True
        self._updating_combos = False

        # Easy Mode Timer
        self.timer_start = None
        self.timer_elapsed = 0.0
        self.timer_running = False
        self.timer_tick_id = None

        self.connect("delete-event", self._on_delete_event)
        self._build_ui()
        self.new_game()

    def _make_honeycomb_bee_icon(self, is_right=False):
        """Vector bumblebee inside a golden honeycomb hexagon; lights up when active."""
        da = Gtk.DrawingArea()
        da.set_size_request(34, 30)
        def on_draw(_w, cr):
            lit = (not is_right) or self.double_panel
            cx, cy, r = 17.0, 15.0, 13.0
            cr.save()
            for i in range(6):
                ang = math.radians(60 * i - 30)
                px = cx + r * math.cos(ang)
                py = cy + r * math.sin(ang)
                if i == 0:
                    cr.move_to(px, py)
                else:
                    cr.line_to(px, py)
            cr.close_path()
            if lit:
                cr.set_source_rgb(0.99, 0.82, 0.20)
            else:
                cr.set_source_rgba(0.75, 0.72, 0.62, 0.35)
            cr.fill_preserve()
            cr.set_source_rgb(0.68, 0.44, 0.06) if lit else cr.set_source_rgba(0.50, 0.48, 0.42, 0.55)
            cr.set_line_width(2.0 if lit else 1.3)
            cr.stroke()
            alpha = 1.0 if lit else 0.38
            cr.set_source_rgba(0.97, 0.99, 1.0, 0.88 * alpha)
            for dx in (-2.2, 2.2):
                cr.save()
                cr.translate(cx + dx, cy - 4.2)
                cr.scale(3.2, 4.4)
                cr.arc(0, 0, 1.0, 0, 2 * math.pi)
                cr.fill()
                cr.restore()
            cr.save()
            cr.translate(cx, cy + 1.2)
            cr.scale(6.8, 4.6)
            cr.arc(0, 0, 1.0, 0, 2 * math.pi)
            cr.set_source_rgba(1.0, 0.84, 0.10, alpha)
            cr.fill_preserve()
            cr.set_source_rgba(0.12, 0.10, 0.08, alpha)
            cr.set_line_width(0.18)
            cr.stroke()
            cr.restore()
            cr.set_source_rgba(0.10, 0.09, 0.08, alpha)
            cr.set_line_width(1.8)
            for sx in (-2.4, 0.4, 3.0):
                cr.move_to(cx + sx, cy - 2.6)
                cr.line_to(cx + sx, cy + 5.0)
                cr.stroke()
            cr.arc(cx - 6.0, cy + 1.2, 2.3, 0, 2 * math.pi)
            cr.fill()
            cr.restore()
            return False
        da.connect("draw", on_draw)
        return da

    def _build_ui(self):
        hb = Gtk.HeaderBar()
        self.header_bar = hb
        hb.set_show_close_button(True)
        title_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        self.left_bee = self._make_honeycomb_bee_icon(is_right=False)
        self.right_bee = self._make_honeycomb_bee_icon(is_right=True)
        title_box.pack_start(self.left_bee, False, False, 0)
        title_lbl = Gtk.Label()
        title_lbl.set_markup('<span size="x-large" weight="bold">Spellhjong</span>')
        title_box.pack_start(title_lbl, False, False, 0)
        title_box.pack_start(self.right_bee, False, False, 0)
        title_box.show_all()
        hb.set_custom_title(title_box)

        # Personal player name + private Top 5 fastest times button on header bar
        self.scores_db = _load_scores_db()
        player_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=4)
        self.player_entry = Gtk.Entry()
        self.player_entry.set_placeholder_text("Player name")
        self.player_entry.set_width_chars(12)
        self.player_entry.set_max_length(32)
        self.player_entry.set_tooltip_text("Enter your name to save your personal Top 5 fastest times per board combo")
        if self.scores_db.get("last_player"):
            self.player_entry.set_text(self.scores_db["last_player"])
        self.player_entry.connect("changed", self._on_player_name_changed)
        player_box.pack_start(self.player_entry, False, False, 0)

        best_btn = Gtk.Button(label="Best Times")
        best_btn.set_tooltip_text("View your own Top 5 fastest times per board combo")
        best_btn.connect("clicked", self._on_show_best_times)
        player_box.pack_start(best_btn, False, False, 0)
        player_box.show_all()
        hb.pack_start(player_box)

        self._is_fullscreen = False
        self._fs_hide_timer = None

        _icon_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "spellhjong_icon.png")
        if os.path.exists(_icon_file):
            self.set_icon_from_file(_icon_file)
        else:
            self.set_icon_name("gnome-mahjongg")
        self.set_titlebar(hb)
        self.connect("key-press-event", self._on_key_press)
        self.connect("window-state-event", self._on_window_state)

        # Root vertical layout: compact submenu ribbon + main area + footer
        root_vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        self.add(root_vbox)



        # Submenu ribbon: New Game, Game Board, Age, Subject, Language, Pair, Level | Timer, Clear, Quit
        sub_bar = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=5)
        sub_bar.set_margin_top(3)
        sub_bar.set_margin_bottom(3)
        sub_bar.set_margin_start(6)
        sub_bar.set_margin_end(6)
        root_vbox.pack_start(sub_bar, False, False, 0)

        new_btn = Gtk.Button(label="New Game")
        new_btn.connect("clicked", self._on_new_game_clicked)
        sub_bar.pack_start(new_btn, False, False, 0)

        self.layout_combo = Gtk.ComboBoxText()
        self.layout_combo.set_tooltip_text("Game Board")
        for name in LAYOUTS:
            self.layout_combo.append_text(name)
        self.layout_combo.set_active(0)
        self.layout_combo.connect("changed", self._on_layout_changed)
        sub_bar.pack_start(self.layout_combo, False, False, 0)

        self.grade_combo = Gtk.ComboBoxText()
        self.grade_combo.set_tooltip_text("Age")
        self.grade_combo.connect("changed", self._on_grade_changed)
        sub_bar.pack_start(self.grade_combo, False, False, 0)

        self.subject_combo = Gtk.ComboBoxText()
        self.subject_combo.set_tooltip_text("Subject")
        self.subject_combo.connect("changed", self._on_subject_changed)
        sub_bar.pack_start(self.subject_combo, False, False, 0)

        self._populate_dialect_combos(grade_idx=0, subject_idx=0)

        self.language_combo = Gtk.ComboBoxText()
        self.language_combo.set_tooltip_text("Language")
        active_lang_idx = 0
        for idx, (label, code) in enumerate(LANGUAGE_OPTIONS):
            self.language_combo.append_text(label)
            if code == self.dialect:
                active_lang_idx = idx
        self.language_combo.set_active(active_lang_idx)
        self.language_combo.connect("changed", self._on_language_changed)
        sub_bar.pack_start(self.language_combo, False, False, 0)

        self.pair_combo = Gtk.ComboBoxText()
        self.pair_combo.set_tooltip_text("Optional second language for Easy-only Dual mode")
        self.pair_combo.append_text("1 Bee (Single)")
        for label, _code in LANGUAGE_OPTIONS:
            self.pair_combo.append_text("2 Bees: + " + label)
        self.pair_combo.set_active(0)
        self.pair_combo.connect("changed", self._on_pair_changed)
        sub_bar.pack_start(self.pair_combo, False, False, 0)

        self.mode_combo = Gtk.ComboBoxText()
        self.mode_combo.set_tooltip_text("Level")
        for lvl in DIFFICULTY_ORDER:
            self.mode_combo.append_text(lvl)
        self.mode_combo.set_active(0)
        self.mode_combo.connect("changed", self._on_difficulty_changed)
        sub_bar.pack_start(self.mode_combo, False, False, 0)

        quit_btn = Gtk.Button(label="Quit")
        quit_btn.set_tooltip_text("Quit current game and start a new Easy game")
        quit_btn.connect("clicked", self._on_quit_to_easy)
        sub_bar.pack_end(quit_btn, False, False, 0)

        clear_btn = Gtk.Button(label="Clear")
        clear_btn.connect("clicked", self._on_clear)
        sub_bar.pack_end(clear_btn, False, False, 0)

        self.timer_label = Gtk.Label()
        self.timer_label.set_markup("<b>00:00</b>")
        self.timer_label.set_margin_end(6)
        sub_bar.pack_end(self.timer_label, False, False, 0)

        # Main horizontal layout: Left Board | Word List (center in Dual, tight right in Single) | Right Board (Dual only)
        self.main_hbox = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=0)
        root_vbox.pack_start(self.main_hbox, True, True, 0)

        self.en_panel = BoardPanel(self, lang_mode="EN")
        self.fr_panel = BoardPanel(self, lang_mode="FR")

        self.side_frame = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
        self.side_frame.set_size_request(118, -1)
        self.side_frame.set_margin_top(6)
        self.side_frame.set_margin_bottom(4)
        self.side_frame.set_margin_start(4)
        self.side_frame.set_margin_end(4)

        side_title = Gtk.Label()
        side_title.set_markup("<b>Words (A–Z)</b>")
        side_title.set_xalign(0.0)
        self.side_frame.pack_start(side_title, False, False, 1)

        self.progress_label = Gtk.Label()
        self.progress_label.set_xalign(0.0)
        self.side_frame.pack_start(self.progress_label, False, False, 1)

        scrolled = Gtk.ScrolledWindow()
        scrolled.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        self.word_listbox = Gtk.ListBox()
        self.word_listbox.set_selection_mode(Gtk.SelectionMode.NONE)
        self.word_listbox.connect("row-activated", self._on_word_row_clicked)
        scrolled.add(self.word_listbox)
        self.side_frame.pack_start(scrolled, True, True, 1)

        legend = Gtk.Label()
        legend.set_line_wrap(True)
        legend.set_max_width_chars(18)
        legend.set_width_chars(14)
        legend.set_xalign(0.0)
        legend.set_markup(
            '<small><b>Roots:</b>\n'
            '<span foreground="#143D9E">Blue = Greek</span>\n'
            '<span foreground="#101010">Black = Latin</span>\n'
            '<span foreground="#C23812">Orange-Red = English</span>\n'
            '<span foreground="#147038">Green = French</span>\n'
            '<span foreground="#70248F">Purple = German</span>\n'
            '<span foreground="#0D6E7A">Teal = Other</span></small>'
        )
        self.side_frame.pack_start(legend, False, False, 3)
        # Single mode starts with Word List on the left, Board on the right (flags on far right)
        self.main_hbox.pack_start(self.side_frame, False, False, 0)
        self.main_hbox.pack_start(self.en_panel, True, True, 0)
        self.main_hbox.pack_start(self.fr_panel, True, True, 0)

        footer = Gtk.Label()
        footer.set_margin_top(2)
        footer.set_margin_bottom(3)
        footer.set_markup(
            '<small>Spellhjong · © 2026 Cindy Krieger · CC BY-ND 4.0 · '
            'Board layouts inspired by the GNOME Mahjongg developers</small>'
        )
        root_vbox.pack_start(footer, False, False, 0)

    def _on_pair_changed(self, combo):
        if self._updating_combos:
            return
        idx = combo.get_active()
        if idx <= 0:
            self.double_panel = False
            self.pair_lang = None
            self.fr_panel.hide()
            self.main_hbox.reorder_child(self.side_frame, 0)
            self.main_hbox.reorder_child(self.en_panel, 1)
            self._set_difficulty_choices(DIFFICULTY_ORDER, active_level=self.difficulty)
        else:
            code = LANGUAGE_OPTIONS[idx - 1][1]
            self.double_panel = True
            self.pair_lang = code
            self.difficulty = "Easy"
            self.easy_mode = True
            self._set_difficulty_choices(["Easy"], active_level="Easy")
            self.side_frame.show_all()
            self.timer_label.show()
            self.main_hbox.reorder_child(self.en_panel, 0)
            self.main_hbox.reorder_child(self.side_frame, 1)
            self.main_hbox.reorder_child(self.fr_panel, 2)
            self.fr_panel.show()
        self.left_bee.queue_draw()
        self.right_bee.queue_draw()
        self.new_game()

    def _on_layout_changed(self, combo):
        txt = combo.get_active_text()
        if txt and txt != self.layout_name:
            self.layout_name = txt
            self.new_game()

    def _populate_dialect_combos(self, grade_idx=None, subject_idx=None):
        self._updating_combos = True
        if grade_idx is None:
            grade_idx = max(0, self.grade_combo.get_active())
        if subject_idx is None:
            subject_idx = max(0, self.subject_combo.get_active())

        self.grade_combo.remove_all()
        for label, _g in GRADE_OPTIONS_BY_DIALECT["UK" if self.dialect == "UK" else "US"]:
            self.grade_combo.append_text(label)
        self.grade_combo.set_active(grade_idx)

        self.subject_combo.remove_all()
        for label, _s in SUBJECT_OPTIONS_BY_DIALECT["UK" if self.dialect == "UK" else "US"]:
            self.subject_combo.append_text(label)
        self.subject_combo.set_active(subject_idx)
        self._updating_combos = False

    def _on_grade_changed(self, combo):
        if self._updating_combos:
            return
        idx = combo.get_active()
        opts = GRADE_OPTIONS_BY_DIALECT["UK" if self.dialect == "UK" else "US"]
        if 0 <= idx < len(opts):
            self.max_grade = opts[idx][1]
            self.new_game()

    def _on_subject_changed(self, combo):
        if self._updating_combos:
            return
        idx = combo.get_active()
        opts = SUBJECT_OPTIONS_BY_DIALECT["UK" if self.dialect == "UK" else "US"]
        if 0 <= idx < len(opts):
            self.subject = opts[idx][1]
            self.new_game()

    def _on_language_changed(self, combo):
        idx = combo.get_active()
        if idx < 0 or idx >= len(LANGUAGE_OPTIONS):
            return
        new_code = LANGUAGE_OPTIONS[idx][1]
        if new_code == self.dialect:
            return
        self.dialect = new_code
        self._populate_dialect_combos()
        self.new_game()

    def _on_double_panel_toggle(self, btn):
        self.double_panel = btn.get_active()
        if self.double_panel:
            self.fr_panel.show()
        else:
            self.fr_panel.hide()
        self._rebuild_word_list()

    def _set_difficulty_choices(self, allowed_levels, active_level):
        """Populate the difficulty dropdown with only permitted levels (upward-only until Quit)."""
        self._updating_combos = True
        self.mode_combo.remove_all()
        active_idx = 0
        for idx, lvl in enumerate(allowed_levels):
            self.mode_combo.append_text(lvl)
            if lvl == active_level:
                active_idx = idx
        self.mode_combo.set_active(active_idx)
        self.mode_combo.set_sensitive(len(allowed_levels) > 1)
        if active_level == "Standard":
            self.mode_combo.set_tooltip_text("You may step up to Difficult, or press Quit to return to Easy")
        elif active_level == "Difficult":
            self.mode_combo.set_tooltip_text("Difficult is locked — press Quit to return to Easy")
        else:
            self.mode_combo.set_tooltip_text("Choose Easy (12), Standard (15), or Difficult (25)")
        self._updating_combos = False

    def _on_difficulty_changed(self, combo):
        if self._updating_combos:
            return
        lvl = combo.get_active_text()
        if not lvl or lvl == self.difficulty:
            return
        self.difficulty = lvl
        if lvl == "Easy":
            self.easy_mode = True
            self._set_difficulty_choices(DIFFICULTY_ORDER if not self.double_panel else ["Easy"], "Easy")
            self.side_frame.show_all()
            self.timer_label.show()
            self.new_game()
        else:
            # Upward-only progression once leaving Easy; must press Quit to return to Easy
            self.easy_mode = False
            idx = DIFFICULTY_ORDER.index(lvl) if lvl in DIFFICULTY_ORDER else 1
            self._set_difficulty_choices(DIFFICULTY_ORDER[idx:], lvl)
            self.side_frame.hide()
            if lvl in ("Expert I", "Expert II"):
                self.timer_label.show()
            else:
                self.timer_label.hide()
            self.new_game()

    def _prompt_word_list_before_leaving(self):
        """Return True if leaving should proceed, False to keep playing."""
        remaining = [w for w in self.en_panel.words_info if not w["cleared"]]
        if not self.easy_mode and remaining:
            dlg = Gtk.MessageDialog(
                transient_for=self,
                flags=0,
                message_type=Gtk.MessageType.QUESTION,
                buttons=Gtk.ButtonsType.NONE,
                text="Before you leave, would you like to see the word list?",
            )
            dlg.format_secondary_text(
                "%d of %d words still remain on this %s board." % (
                    len(remaining), len(self.en_panel.words_info), self.difficulty
                )
            )
            dlg.add_button("Keep Playing", Gtk.ResponseType.CANCEL)
            dlg.add_button("No, Quit", Gtk.ResponseType.NO)
            dlg.add_button("Yes, Show Words", Gtk.ResponseType.YES)
            resp = dlg.run()
            dlg.destroy()

            if resp == Gtk.ResponseType.CANCEL or resp == Gtk.ResponseType.DELETE_EVENT:
                return False  # Stay in game
            if resp == Gtk.ResponseType.YES:
                words_sorted = sorted(self.en_panel.words_info, key=lambda w: w["word"].lower())
                lines = [
                    ("✓ " if w["cleared"] else "• ") + w["word"]
                    for w in words_sorted
                ]
                list_dlg = Gtk.MessageDialog(
                    transient_for=self,
                    flags=0,
                    message_type=Gtk.MessageType.INFO,
                    buttons=Gtk.ButtonsType.CLOSE,
                    text="Word List (%s · %d words)" % (self.difficulty, len(words_sorted)),
                )
                list_dlg.format_secondary_text("\n".join(lines))
                list_dlg.run()
                list_dlg.destroy()
        return True

    def _should_highlight_removable(self):
        """Removable-tile highlighting is shown on Easy only (Ages 5-13),
        never on Standard, Difficult, Expert I, or Expert II."""
        return self.difficulty == "Easy" and self.max_grade in (2, 3, 6)

    def _on_new_game_clicked(self, _btn):
        """Return to the default Easy single-language game at the previously selected age level."""
        self.double_panel = False
        self.pair_lang = None
        self.difficulty = "Easy"
        self.easy_mode = True
        self._updating_combos = True
        self.pair_combo.set_active(0)
        self._updating_combos = False
        self._set_difficulty_choices(DIFFICULTY_ORDER, active_level="Easy")
        self.fr_panel.hide()
        self.main_hbox.reorder_child(self.side_frame, 0)
        self.main_hbox.reorder_child(self.en_panel, 1)
        self.side_frame.show_all()
        self.timer_label.show()
        self.left_bee.queue_draw()
        self.right_bee.queue_draw()
        self.new_game()

    def _on_quit_to_easy(self, _btn):
        """Quit current game (offering word list for unfinished Standard/Difficult) and start a fresh Easy game."""
        if not self._prompt_word_list_before_leaving():
            return
        self.difficulty = "Easy"
        self.easy_mode = True
        self._set_difficulty_choices(["Easy"] if self.double_panel else DIFFICULTY_ORDER, "Easy")
        self.side_frame.show_all()
        self.timer_label.show()
        self.new_game()

    def _on_delete_event(self, _widget, _event):
        """If closing an unfinished Standard/Difficult game, ask if they want to see the word list."""
        if not self._prompt_word_list_before_leaving():
            return True  # Stay in game
        return False  # Proceed to quit

    def _reset_timer(self):
        self.timer_start = None
        self.timer_elapsed = 0.0
        self.timer_running = False
        if self.timer_tick_id is not None:
            GLib.source_remove(self.timer_tick_id)
            self.timer_tick_id = None
        self.timer_label.set_markup("<b>00:00</b>")

    def ensure_timer_started(self):
        if not self.timer_running:
            self.timer_running = True
            self.timer_start = time.monotonic() - self.timer_elapsed
            if self.timer_tick_id is None:
                self.timer_tick_id = GLib.timeout_add(500, self._on_timer_tick)

    def apply_expert_hint_penalty(self):
        """Deduct 5 minutes from the Expert countdown timer when a Hint is used."""
        self.expert_penalty_secs += 5 * 60
        self._update_expert_timer_display()

    def _update_expert_timer_display(self):
        rem = max(0, int(self.expert_limit_secs - self.timer_elapsed - self.expert_penalty_secs))
        mins, secs = rem // 60, rem % 60
        color = "#D93025" if rem <= 300 else "#1B1F23"
        self.timer_label.set_markup('<span foreground="%s"><b>%02d:%02d</b></span>' % (color, mins, secs))
        if rem <= 0 and not self.game_over:
            self.game_over = True
            self.timer_running = False
            self.en_panel.status_text = "Time's up! Game Over — press New Game or Quit."
            self.en_panel.status_is_good = False
            self.en_panel.queue_draw()
            dlg = Gtk.MessageDialog(
                transient_for=self, flags=0, message_type=Gtk.MessageType.INFO,
                buttons=Gtk.ButtonsType.OK, text="Time's Up — Game Over"
            )
            rem_words = sum(1 for w in self.en_panel.words_info if not w["cleared"])
            dlg.format_secondary_text(
                "Your 1-hour %s timer expired with %d words remaining." % (self.difficulty, rem_words)
            )
            dlg.run()
            dlg.destroy()
            return False
        return True

    def _on_timer_tick(self):
        if not self.timer_running:
            self.timer_tick_id = None
            return False
        self.timer_elapsed = time.monotonic() - self.timer_start
        if self.difficulty in ("Expert I", "Expert II"):
            return self._update_expert_timer_display()
        mins = int(self.timer_elapsed) // 60
        secs = int(self.timer_elapsed) % 60
        self.timer_label.set_markup("<b>%02d:%02d</b>" % (mins, secs))
        return True

    def new_game(self):
        self._reset_timer()
        self.expert_penalty_secs = 0
        self.game_over = False
        if self.difficulty in ("Expert I", "Expert II"):
            self.timer_label.set_markup("<b>60:00</b>")
            self.timer_label.show()
        eff_grade = 3 if self.max_grade <= 2 else self.max_grade
        if self.double_panel and self.pair_lang:
            self.difficulty = "Easy"
            self.easy_mode = True
            raw_left, raw_right, _pairs = lang_words.get_paired_concepts(
                self.dialect, self.pair_lang, max_grade=eff_grade, count=24
            )
            left_pool, right_pool = [], []
            used_l_words, used_r_words = [], []
            used_l_stems, used_r_stems = set(), set()
            for le, re_ in zip(raw_left, raw_right):
                lw = le["en"]
                rw = re_["en"]
                lsk, rsk = word_stem_key(lw), word_stem_key(rw)
                if (lsk not in used_l_stems and rsk not in used_r_stems
                        and not has_prefix_conflict(lw, used_l_words)
                        and not has_prefix_conflict(rw, used_r_words)):
                    used_l_stems.add(lsk)
                    used_r_stems.add(rsk)
                    used_l_words.append(lw)
                    used_r_words.append(rw)
                    left_pool.append(le)
                    right_pool.append(re_)
                    if len(left_pool) >= 15:
                        break
            en_tiles, en_words = generate_fixed_words_board(self.layout_name, left_pool)
            fr_tiles, fr_words = generate_fixed_words_board(self.layout_name, right_pool)
            self.en_panel.board_difficulty = "Easy"
            self.en_panel.flag_code = self.dialect
            self.fr_panel.board_difficulty = "Easy"
            self.fr_panel.flag_code = self.pair_lang
            self.en_panel.load_board(en_tiles, en_words)
            self.fr_panel.load_board(fr_tiles, fr_words)
            self.fr_panel.show()
        else:
            if self.dialect in ("UK", "US"):
                pool = word_bank.get_word_pool(eff_grade, self.subject, self.dialect)
            else:
                pool = lang_words.get_language_pool(self.dialect, eff_grade, self.subject)
            diff_counts = {
                "Easy": 12,
                "Standard": 15,
                "Difficult": 20,
                "Expert I": 25,
                "Expert II": 30,
            }
            target_words = diff_counts.get(self.difficulty, 15)
            cand_pool = list(pool)
            if self.max_grade <= 2:
                short_pool = [e for e in pool if len(e["en"]) <= 6]
                if len(short_pool) >= target_words:
                    cand_pool = short_pool
            chosen = []
            used_stems = set()
            used_words = []
            random.shuffle(cand_pool)
            for e in cand_pool:
                w = e["en"]
                sk = word_stem_key(w)
                if sk not in used_stems and not has_prefix_conflict(w, used_words):
                    used_stems.add(sk)
                    used_words.append(w)
                    chosen.append(e)
                    if len(chosen) >= target_words:
                        break
            if len(chosen) >= target_words:
                en_tiles, en_words = generate_fixed_words_board(self.layout_name, chosen, self.difficulty)
            else:
                en_tiles, en_words = generate_solvable_board(self.layout_name, pool, use_french=False, target_words=min(target_words, max(12, len(chosen))))
            self.en_panel.board_difficulty = self.difficulty
            self.en_panel.flag_code = self.dialect
            self.en_panel.load_board(en_tiles, en_words)
            self.fr_panel.hide()
        self.last_spoken_target = (en_words[0]["word"] if en_words else "", "EN")
        self._rebuild_word_list()

    def on_board_changed(self):
        self._rebuild_word_list()

    def _current_player_name(self):
        return self.player_entry.get_text().strip() if hasattr(self, "player_entry") else ""

    def _on_player_name_changed(self, _entry):
        name = self._current_player_name()
        self.scores_db["last_player"] = name
        _save_scores_db(self.scores_db)

    def _current_combo_key(self):
        age_lbl = self.grade_combo.get_active_text() or ("Grade %s" % self.max_grade)
        subj_lbl = self.subject_combo.get_active_text() or self.subject
        if self.double_panel and self.pair_lang:
            lang_lbl = "%s + %s (Dual)" % (self.dialect, self.pair_lang)
        else:
            lang_lbl = self.dialect
        return "%s | %s | %s | %s | %s" % (
            self.layout_name, age_lbl, subj_lbl, lang_lbl, self.difficulty
        )

    def _record_player_time(self, elapsed_sec):
        name = self._current_player_name()
        if not name:
            return None, []
        pkey = name.lower()
        combo = self._current_combo_key()
        self.scores_db = _load_scores_db()
        self.scores_db["last_player"] = name
        players = self.scores_db.setdefault("players", {})
        prec = players.setdefault(pkey, {"display_name": name, "combos": {}})
        prec["display_name"] = name
        combos = prec.setdefault("combos", {})
        entries = list(combos.get(combo, []))
        new_rec = {"seconds": round(float(elapsed_sec), 2), "date": _today_ymd()}
        entries.append(new_rec)
        entries.sort(key=lambda r: float(r.get("seconds", 1e9)))
        entries = entries[:5]
        combos[combo] = entries
        _save_scores_db(self.scores_db)
        rank = None
        for idx, rec in enumerate(entries, start=1):
            if rec is new_rec:
                rank = idx
                break
        return rank, entries

    def _on_toggle_fullscreen(self, _widget=None):
        if self._is_fullscreen:
            self.unfullscreen()
        else:
            self.fullscreen()

    def _on_key_press(self, _widget, event):
        if event.keyval == Gdk.KEY_F11:
            self._on_toggle_fullscreen()
            return True
        return False

    def _on_window_state(self, _widget, event):
        is_fs = bool(event.new_window_state & Gdk.WindowState.FULLSCREEN)
        was_fs = self._is_fullscreen
        self._is_fullscreen = is_fs
        if hasattr(self, "board") and self.board:
            self.board.queue_draw()

        return False

    def _on_show_best_times(self, _btn):
        name = self._current_player_name()
        if not name:
            dlg = Gtk.MessageDialog(
                transient_for=self,
                flags=0,
                message_type=Gtk.MessageType.INFO,
                buttons=Gtk.ButtonsType.OK,
                text="Enter a player name first",
            )
            dlg.format_secondary_text(
                "Type your name in the Player name box at the top left to track and view your own Top 5 fastest times."
            )
            dlg.run()
            dlg.destroy()
            return

        self.scores_db = _load_scores_db()
        pkey = name.lower()
        prec = self.scores_db.get("players", {}).get(pkey)
        combos = prec.get("combos", {}) if prec else {}
        cur_combo = self._current_combo_key()

        dlg = Gtk.Dialog(
            title="%s's Top 5 Fastest Times" % name,
            transient_for=self,
            flags=0,
        )
        dlg.add_button("Close", Gtk.ResponseType.CLOSE)
        dlg.set_default_size(460, 360)
        box = dlg.get_content_area()
        box.set_margin_top(10)
        box.set_margin_bottom(10)
        box.set_margin_start(14)
        box.set_margin_end(14)
        box.set_spacing(8)

        sw = Gtk.ScrolledWindow()
        sw.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        sw.set_vexpand(True)
        inner = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        sw.add(inner)
        box.pack_start(sw, True, True, 0)

        # Current board combo first
        cur_hdr = Gtk.Label()
        cur_hdr.set_xalign(0.0)
        cur_hdr.set_markup("<b>Current Board Combo</b>\n<small>%s</small>" % GLib.markup_escape_text(cur_combo))
        inner.pack_start(cur_hdr, False, False, 0)

        cur_list = combos.get(cur_combo, [])
        if cur_list:
            lines = []
            for idx, rec in enumerate(cur_list[:5], start=1):
                lines.append("  #%d   <b>%s</b>   <span foreground='#66706C'>(%s)</span>" % (
                    idx, _format_mmss(rec.get("seconds", 0)), GLib.markup_escape_text(rec.get("date", ""))
                ))
            lbl = Gtk.Label()
            lbl.set_xalign(0.0)
            lbl.set_markup("\n".join(lines))
            inner.pack_start(lbl, False, False, 0)
        else:
            lbl = Gtk.Label(label="  No completed times recorded yet for this board combo.")
            lbl.set_xalign(0.0)
            inner.pack_start(lbl, False, False, 0)

        # Other combos completed by this player ONLY
        other_keys = sorted(k for k in combos.keys() if k != cur_combo and combos.get(k))
        if other_keys:
            sep = Gtk.Separator(orientation=Gtk.Orientation.HORIZONTAL)
            inner.pack_start(sep, False, False, 4)
            oth_hdr = Gtk.Label()
            oth_hdr.set_xalign(0.0)
            oth_hdr.set_markup("<b>Your Other Board Combos</b>")
            inner.pack_start(oth_hdr, False, False, 0)
            for k in other_keys:
                kh = Gtk.Label()
                kh.set_xalign(0.0)
                kh.set_markup("<small><b>%s</b></small>" % GLib.markup_escape_text(k))
                inner.pack_start(kh, False, False, 0)
                lines = []
                for idx, rec in enumerate(combos[k][:5], start=1):
                    lines.append("  #%d   <b>%s</b>   <span foreground='#66706C'>(%s)</span>" % (
                        idx, _format_mmss(rec.get("seconds", 0)), GLib.markup_escape_text(rec.get("date", ""))
                    ))
                kl = Gtk.Label()
                kl.set_xalign(0.0)
                kl.set_markup("\n".join(lines))
                inner.pack_start(kl, False, False, 0)

        dlg.show_all()
        dlg.run()
        dlg.destroy()

    def on_board_completed(self, lang_mode, word_count):
        # In Dual mode, wait until BOTH panels are cleared before stopping timer & recording time
        if self.double_panel:
            left_done = all(w["cleared"] for w in self.en_panel.words_info)
            right_done = all(w["cleared"] for w in self.fr_panel.words_info)
            if not (left_done and right_done):
                return
            word_count = len(self.en_panel.words_info) + len(self.fr_panel.words_info)

        self.timer_running = False
        if self.timer_start is not None:
            self.timer_elapsed = time.monotonic() - self.timer_start
        mins = int(self.timer_elapsed) // 60
        secs = int(self.timer_elapsed) % 60
        if mins > 0:
            t_str = "%d minute%s %d second%s" % (mins, "" if mins == 1 else "s", secs, "" if secs == 1 else "s")
        else:
            t_str = "%d second%s" % (secs, "" if secs == 1 else "s")
        compliment = random.choice(COMPLIMENTS)
        if self.double_panel and self.pair_lang:
            board_lbl = "%s + %s" % (
                LANGUAGE_LABELS.get(self.dialect, self.dialect),
                LANGUAGE_LABELS.get(self.pair_lang, self.pair_lang),
            )
        else:
            board_lbl = LANGUAGE_LABELS.get(self.dialect, self.dialect)

        rank, top5 = self._record_player_time(self.timer_elapsed)
        name = self._current_player_name()
        extra = ""
        if name and top5:
            if rank == 1:
                extra = "\n\nNew #1 personal best for %s!" % name
            elif rank is not None:
                extra = "\n\nPersonal Top 5 (#%d) for %s!" % (rank, name)
            lines = ["  #%d  %s  (%s)" % (i, _format_mmss(r["seconds"]), r["date"]) for i, r in enumerate(top5, 1)]
            extra += "\nYour Top 5 for this board combo:\n" + "\n".join(lines)
        elif not name:
            extra = "\n\nEnter your name at top left to save your personal Top 5 fastest times."

        dlg = Gtk.MessageDialog(
            transient_for=self,
            flags=0,
            message_type=Gtk.MessageType.INFO,
            buttons=Gtk.ButtonsType.OK,
            text=compliment,
        )
        dlg.format_secondary_text(
            "You spelled all %d words from %s in %s.%s" % (word_count, board_lbl, t_str, extra)
        )
        dlg.run()
        dlg.destroy()

    def _on_hint(self, _btn):
        self.en_panel.show_hint()
        if self.double_panel:
            self.fr_panel.show_hint()

    def _on_undo(self, _btn):
        self.en_panel.undo()
        if self.double_panel:
            self.fr_panel.undo()

    def _on_clear(self, _btn):
        self.en_panel.clear_selection()
        if self.double_panel:
            self.fr_panel.clear_selection()

    def _on_mute_toggled(self, btn):
        self.muted = btn.get_active()
        btn.set_label("Muted" if self.muted else "Sound: On")

    def auto_speak(self, text, lang_mode="EN"):
        return

    def _on_speak_clicked(self, _btn):
        text, lang = self.last_spoken_target
        if self.en_panel.selected_ids:
            text = "".join(self.en_panel.tiles[tid]["letter"] for tid in self.en_panel.selected_ids)
            lang = "EN"
        elif self.double_panel and self.fr_panel.selected_ids:
            text = "".join(self.fr_panel.tiles[tid]["letter"] for tid in self.fr_panel.selected_ids)
            lang = "FR"
        if not text:
            return
        voice = LANGUAGE_VOICES["French"] if lang == "FR" else LANGUAGE_VOICES["EN-" + self.dialect]
        ok = speak_text(text, voice)
        if not ok:
            self.en_panel.status_text = "Install espeak-ng (`sudo apt install espeak-ng`) to hear pronunciation."
            self.en_panel.queue_draw()

    def _on_word_row_clicked(self, _listbox, row):
        if self.muted:
            return
        if hasattr(row, "speak_phrase"):
            voice = LANGUAGE_VOICES["French"] if row.speak_lang == "FR" else LANGUAGE_VOICES["EN-" + self.dialect]
            speak_text(row.speak_phrase, voice)

    def _format_word_markup(self, word, fam, slant, hex_col, cleared, pt_size=12):
        slant_str = "" if slant == "Normal" else (" " + slant)
        body = GLib.markup_escape_text(word)
        if cleared:
            return '<span font_desc="%s%s %g" foreground="#7A8580" strikethrough="true">&#x2713; %s</span>' % (
                fam, slant_str, max(9.0, pt_size - 1.0), body
            )
        return '<span font_desc="%s%s %g" foreground="%s">%s</span>' % (
            fam, slant_str, pt_size, hex_col, body
        )

    def _gender_abbr(self, lang_code, fr_tag):
        if lang_code in ("UK", "US", "TL", "KO", "JA", "ZH"):
            return ""
        if fr_tag in ("m_sg", "m_pl"):
            return "m"
        if fr_tag in ("f_sg", "f_pl"):
            return "f"
        if fr_tag in ("n_sg", "n_pl"):
            return "nt"
        return ""

    def _build_pos_tag(self, pos_str, left_lang, left_tag, right_lang=None, right_tag=None):
        if not pos_str:
            return ""
        if pos_str != "n.":
            return pos_str
        lg = self._gender_abbr(left_lang, left_tag)
        if right_lang is None:
            return ("n.%s" % lg) if lg else "n."
        rg = self._gender_abbr(right_lang, right_tag)
        if lg and rg:
            return "%s · n. · %s" % (lg, rg)
        if lg:
            return "%s · n." % lg
        if rg:
            return "n. · %s" % rg
        return "n."

    def _on_word_row_hover(self, _widget, _event, word_text):
        # Hover definitions disabled pending accurate sense disambiguation
        return False

    def _on_word_row_leave(self, _widget, _event):
        if self.en_panel.hover_def_text:
            self.en_panel.hover_def_text = ""
            self.en_panel.queue_draw()
        return False

    def _format_pos_markup(self, pos_str, cleared=False, pt_size=8.5):
        if not pos_str:
            return ""
        col = "#B4BCB8" if cleared else "#9BA4A0"
        return '<span font_desc="Sans %g" foreground="%s">(%s)</span>' % (
            pt_size, col, GLib.markup_escape_text(pos_str)
        )

    def _rebuild_word_list(self):
        # Always enforce panel order: Single = [Word List | Board]; Dual = [Left Board | Word List | Right Board]
        if self.double_panel:
            self.main_hbox.reorder_child(self.en_panel, 0)
            self.main_hbox.reorder_child(self.side_frame, 1)
            self.main_hbox.reorder_child(self.fr_panel, 2)
        else:
            self.main_hbox.reorder_child(self.side_frame, 0)
            self.main_hbox.reorder_child(self.en_panel, 1)

        for child in self.word_listbox.get_children():
            self.word_listbox.remove(child)

        en_words = sorted(self.en_panel.words_info, key=lambda w: w["word"].lower())
        cleared = sum(1 for w in en_words if w["cleared"])
        self.progress_label.set_markup(
            "<small>%d of %d words cleared</small>" % (cleared, len(en_words))
        )

        fr_by_pair = {w.get("pair_idx"): w for w in self.fr_panel.words_info} if self.double_panel else {}
        word_pt = 10.5 if self.double_panel else 12.0
        pos_pt = 7.5 if self.double_panel else 8.5

        for w in en_words:
            row = Gtk.ListBoxRow()
            row.speak_phrase = w["word"]
            row.speak_lang = "EN"
            fam, _wt, slant = WORD_FONTS[w["font_idx"]]
            mk_left = self._format_word_markup(w["word"], fam, slant, w["color_hex"], w["cleared"], pt_size=word_pt)
            pos_str = w.get("pos", "")
            if self.double_panel:
                hbox = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=4)
                hbox.set_margin_top(1)
                hbox.set_margin_bottom(1)
                hbox.set_margin_start(2)
                hbox.set_margin_end(2)

                lbl_l = Gtk.Label()
                lbl_l.set_xalign(0.0)
                lbl_l.set_markup(mk_left)
                hbox.pack_start(lbl_l, True, True, 0)

                rw = fr_by_pair.get(w.get("pair_idx"))
                both_cleared = w["cleared"] and (rw["cleared"] if rw is not None else False)
                lbl_pos = Gtk.Label()
                lbl_pos.set_xalign(0.5)
                rtag = rw.get("fr_tag", "inv") if rw is not None else "inv"
                tag_txt = self._build_pos_tag(pos_str, self.dialect, w.get("fr_tag", "inv"), self.pair_lang, rtag)
                lbl_pos.set_markup(self._format_pos_markup(tag_txt, both_cleared, pt_size=pos_pt))
                hbox.set_center_widget(lbl_pos)

                if rw is not None:
                    rfam, _rwt, rslant = WORD_FONTS[rw["font_idx"]]
                    mk_right = self._format_word_markup(rw["word"], rfam, rslant, rw["color_hex"], rw["cleared"], pt_size=word_pt)
                else:
                    mk_right = GLib.markup_escape_text(w.get("fr", ""))
                lbl_r = Gtk.Label()
                lbl_r.set_xalign(1.0)
                lbl_r.set_markup(mk_right)
                hbox.pack_end(lbl_r, True, True, 0)
                row.add(hbox)
            else:
                hbox = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=18)
                hbox.set_margin_top(1)
                hbox.set_margin_bottom(1)
                hbox.set_margin_start(4)
                hbox.set_margin_end(4)

                lbl_l = Gtk.Label()
                lbl_l.set_xalign(0.0)
                lbl_l.set_markup(mk_left)
                hbox.pack_start(lbl_l, True, True, 0)

                lbl_pos = Gtk.Label()
                lbl_pos.set_xalign(1.0)
                tag_txt = self._build_pos_tag(pos_str, self.dialect, w.get("fr_tag", "inv"))
                lbl_pos.set_markup(self._format_pos_markup(tag_txt, w["cleared"], pt_size=pos_pt))
                hbox.pack_end(lbl_pos, False, False, 0)

                ev = Gtk.EventBox()
                ev.set_visible_window(False)
                ev.add_events(Gdk.EventMask.ENTER_NOTIFY_MASK | Gdk.EventMask.LEAVE_NOTIFY_MASK)
                ev.add(hbox)
                w_word = w["word"]
                ev.connect("enter-notify-event", self._on_word_row_hover, w_word)
                ev.connect("leave-notify-event", self._on_word_row_leave)
                row.add(ev)
            self.word_listbox.add(row)

        # Dynamically adapt side panel width:
        # Single mode gives clean separation between word & right-justified POS;
        # Dual mode stays compressed so both tile boards get maximum room.
        pctx = self.get_pango_context()
        max_px = 130
        for w in en_words:
            fam, _wt, slant = WORD_FONTS[w["font_idx"]]
            slant_str = "" if slant == "Normal" else (" " + slant)
            sample = w["word"]
            if self.double_panel:
                rw = fr_by_pair.get(w.get("pair_idx"))
                rword = rw["word"] if rw is not None else w.get("fr", "")
                sample += "  (nt · n. · f)  " + rword
            pl = Pango.Layout(pctx)
            pl.set_font_description(Pango.FontDescription("%s Bold%s %g" % (fam, slant_str, word_pt)))
            pl.set_text("✓ " + sample, -1)
            pw, _ph = pl.get_pixel_size()
            if pw > max_px:
                max_px = pw
        if not self.double_panel:
            adaptive_w = max(185, min(285, max_px + 72))
        else:
            adaptive_w = max(175, min(255, max_px + 24))
        self.side_frame.set_size_request(adaptive_w, -1)

        if self.easy_mode:
            self.side_frame.show_all()
        else:
            self.side_frame.hide()

def main():
    initial_dialect = "UK" if "--uk" in sys.argv else "US"
    win = WordMahjongWindow(initial_dialect=initial_dialect)
    win.connect("destroy", Gtk.main_quit)
    win.show_all()
    if not win.double_panel:
        win.fr_panel.hide()
    if not win.easy_mode:
        win.side_frame.hide()
        win.timer_label.hide()
    Gtk.main()


if __name__ == "__main__":
    main()
