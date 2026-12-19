# Issues

## #1 [feature] Code skeleton from the Ibn Battuta template, with the plan bugs fixed

Status: open — plan awaiting approval

Source: `/home/ibrahim/Desktop/GD/ibn-battota-game`. Kids (≤14) build levels on top of this, so it must follow the kid-simple rules.

Bugs to fix in the template:
1. Secret items get wiped: `main.switch_screen` calls `reset()` on every entry, and "caught → restart" resets too. The good ending needs the 3 secrets to survive restarts and be readable from the ending screen.
2. Levels return `"map"`; the game is a fixed linear order (Museum → Rome → Greece → China → Hidden City → Finale → ending).
3. `mission_overlay.py` shows exactly one picture per level; the story needs 2–3 comic panels per level.
4. Only `level_timbuktu.py` has a fail state; every level needs "caught/fell → Try again → restart".

Agreed design (patterns in `KID-PATTERNS.md`):
- Copy `main.py`, `start_screen.py`, `tests/smoke_test.py`, `requirements.txt`, UI/platform/character images and Kenney sounds. Drop `mission_overlay.py` (panels are in-level) and leaf particles.
- `main.py`: `LEVEL_ORDER` list; a level returning `"next"` advances; after the last → `ending`. Placeholder `map` screen (design TBD) reached by each level's back button.
- `levels/level_template.py`: Tangier rewritten to every pattern (state word, panels, plain lists, ENGINE block, caught/restart, secret outside reset, return "next").
- `levels/level_museum.py`: copy of the template so the game runs end to end.
- `ending.py`: good/normal placeholder picture from the 3 `secret_found` flags (missing era levels count as not found).

Out of scope: level mechanics, story, art, caption placement (decided later), Arabic.
