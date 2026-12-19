# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## State of the project

A Pygame Zero game built by 3 students aged ≤14, with AI only explaining and fixing. The real skeleton is still issue #1 in `docs/ISSUES.md`, copied from `/home/ibrahim/Desktop/GD/ibn-battota-game` (read that repo's `CLAUDE.md` for the screen-router architecture). For now the game is a demo: `main.py` switches between `game_map.py` (a START button) and `levels/level_museum.py` (the character walks with LEFT/RIGHT and jumps with SPACE). Each screen file has `draw(screen)`; levels also have `update(keyboard)`.

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt   # pgzero 1.2.1, same as the template
.venv/bin/python main.py
```

Git remote `origin` is https://github.com/osamaabdelghany1/Game-project (the kids push pictures there). Work on a branch and open a pull request into main; never push to main directly.

`main.py` ends with `pgzrun.go()` (as in the template), so the VS Code play button runs it once `.venv` is the selected interpreter.

Layout:

```text
main.py                 screen switcher (teacher only)
game_map.py             map screen + START button
demo.py                 one-file Pygame Zero tour for teaching (800x600)
levels/level_*.py       one file per level: museum, persia, greece, rome, city, finale (main.py opens museum only for now)
sounds/, music/         empty for now (.gitkeep)
images/ui/              map, start_button
images/heroes/          Adam, Seif, Youssef in modern clothes (walk_1, walk_2), shared by all levels
images/<era>/           museum, persia, greece, rome, each with:
  backgrounds/          <era>_<what>, exactly 1280x720 (the window size)
  characters/           <who>_<outfit>_walk_<n>, transparent PNGs, 100px tall
  items/                collectibles and puzzle pieces
tests/check_images.py   run before every push: names, 1280x720, transparency, every name in the code exists
docs/prompts/<era>.md   the AI prompt behind every picture, one file per era
docs/story/             the Arabic story source
docs/ISSUES.md          work items
docs/KID-PATTERNS.md    the students' code cheat sheet
docs/handouts/          game vision and team handout: hand-written .html + .pdf, their CSS and logos
```

Picture names are lowercase_with_underscores, no spaces, no phase number. Code refers to them without `images/` or `.png`, e.g. `"persia/backgrounds/persia_market"`. Characters must be transparent PNGs: a JPEG keeps its white or black box. When a picture is generated, save its prompt in `docs/prompts/`.

Schedule: one session a week until the end of Feb 2027, two a week in Feb. Until mid-Dec the sessions cover game design and art, then coding.

## Game decisions

- 6 short levels in `LEVEL_ORDER`: museum, persia, greece, rome, city (hidden Egyptian city), finale, then the ending. A map-style progress screen replaces Ibn Battuta's world map. Its design is still open.
- Each friend plays in his era (Youssef/Persia, Seif/Greece, Adam/Rome; decided 2026-12-19 from the kids' pictures). Who plays the museum, city and finale is for the kids to decide.
- Museum: a tutorial room first, then one slow guard near the secret door.
- Choices: each era level hides one secret item, hinted at by a supporting character. All 3 found = good ending (Amun freed), otherwise the normal ending (Amun stays trapped).
- English text for now; Arabic decided later. Phones are story only. AI-generated art. Controls as in Ibn Battuta.
- The game name is not decided; "Gate of Civilizations" / بوابة الحضارات is a working title.
- Docs (`docs/`) use no emoji for characters, levels or student roles: use initials, level numbers or drawn shapes.
- Left to the students: the other level mechanics (menu in the grilling notes), the plot holes listed in the design doc, the cast, the historical eras, sound, and where captions go.

The story source is `docs/story/بوابة_الحضارات_الجزء_الأول.md` (Arabic). Keep its style when editing it: tables, and checkboxes for open questions. Tick a question only when it is decided, and update every section it affects.

## Kid-simple code rules

All code follows `docs/KID-PATTERNS.md`, the students' cheat sheet. When code differs from it, fix the code or update the sheet; keep the two the same. In short:

- One `state` word per level (`story` / `play` / `caught` / `won`). Story panels are full-screen images. Things live in plain lists of Actors. Timers count frames.
- A level returns `"next"` when won. `main.py` owns `LEVEL_ORDER` and the screen order, and only the teacher edits it.
- `secret_found` is set at the top of the level file and is never reset. `ending.py` reads `level_rome.secret_found` etc. directly.
- Physics is copied into each level between `# ---- ENGINE` comments. Repetition beats abstraction.
- Plain variables, functions, loops and `if`s. No classes, decorators, comprehensions, type hints, generators or `try/except`. Constants in CAPITALS with a why-comment. `pgzero` is the only library.
- Each student edits only their own `levels/level_*.py`.
