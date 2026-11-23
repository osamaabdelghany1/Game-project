# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## State of the project

A Pygame Zero game built by 3 students aged ≤14, with AI only explaining and fixing. The code is not written yet: the skeleton is issue #1 in `ISSUES.md`. It is copied from `/home/ibrahim/Desktop/GD/ibn-battota-game` (read that repo's `CLAUDE.md` for the screen-router architecture). When code lands, add the run/test commands here.

Schedule: one session a week until the end of Feb 2027, two a week in Feb. Until mid-Dec the sessions cover game design and art, then coding.

## Game decisions

- 6 short levels in `LEVEL_ORDER`: museum, rome, greece, china, city (hidden Egyptian city), finale, then the ending. A map-style progress screen replaces Ibn Battuta's world map. Its design is still open.
- Each friend plays in his era (Ahmed/Rome, Osama/Greece, Mohamed/China). Who plays the museum, city and finale is for the kids to decide.
- Museum: a tutorial room first, then one slow guard near the secret door.
- Choices: each era level hides one secret item, hinted at by a supporting character. All 3 found = good ending (Amun freed), otherwise the normal ending (Amun stays trapped).
- English text for now; Arabic decided later. Phones are story only. AI-generated art. Controls as in Ibn Battuta.
- The game name is not decided; "Gate of Civilizations" / بوابة الحضارات is a working title.
- Docs (`docs/`) use no emoji for characters, levels or student roles: use initials, level numbers or drawn shapes.
- Left to the students: the other level mechanics (menu in the grilling notes), the plot holes listed in the design doc, the cast, the historical eras, sound, and where captions go.

The story source is `بوابة_الحضارات_الجزء_الأول.md` (Arabic). Keep its style when editing it: tables, and checkboxes for open questions. Tick a question only when it is decided, and update every section it affects.

## Kid-simple code rules

All code follows `KID-PATTERNS.md`, the students' cheat sheet. When code differs from it, fix the code or update the sheet; keep the two the same. In short:

- One `state` word per level (`story` / `play` / `caught` / `won`). Story panels are full-screen images. Things live in plain lists of Actors. Timers count frames.
- A level returns `"next"` when won. `main.py` owns `LEVEL_ORDER` and the screen order, and only the teacher edits it.
- `secret_found` is set at the top of the level file and is never reset. `ending.py` reads `level_rome.secret_found` etc. directly.
- Physics is copied into each level between `# ---- ENGINE` comments. Repetition beats abstraction.
- Plain variables, functions, loops and `if`s. No classes, decorators, comprehensions, type hints, generators or `try/except`. Constants in CAPITALS with a why-comment. `pgzero` is the only library.
- Each student edits only their own `levels/level_*.py`.
