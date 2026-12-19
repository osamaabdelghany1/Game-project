# Issues

## #1 [feature] Code skeleton from the Ibn Battuta template, with the plan bugs fixed

Status: open — plan awaiting approval

Source: `/home/ibrahim/Desktop/GD/ibn-battota-game`. Kids (≤14) build levels on top of this, so it must follow the kid-simple rules.

Bugs to fix in the template:
1. Secret items get wiped: `main.switch_screen` calls `reset()` on every entry, and "caught → restart" resets too. The good ending needs the 3 secrets to survive restarts and be readable from the ending screen.
2. Levels return `"map"`; the game is a fixed linear order (Museum → Persia → Greece → Rome → Hidden City → Finale → ending).
3. `mission_overlay.py` shows exactly one picture per level; the story needs 2–3 comic panels per level.
4. Only `level_timbuktu.py` has a fail state; every level needs "caught/fell → Try again → restart".

Agreed design (patterns in `KID-PATTERNS.md`):
- Copy `main.py`, `start_screen.py`, `tests/smoke_test.py`, `requirements.txt`, UI/platform/character images and Kenney sounds. Drop `mission_overlay.py` (panels are in-level) and leaf particles.
- `main.py`: `LEVEL_ORDER` list; a level returning `"next"` advances; after the last → `ending`. Placeholder `map` screen (design TBD) reached by each level's back button.
- `levels/level_template.py`: Tangier rewritten to every pattern (state word, panels, plain lists, ENGINE block, caught/restart, secret outside reset, return "next").
- `levels/level_museum.py`: copy of the template so the game runs end to end.
- `ending.py`: good/normal placeholder picture from the 3 `secret_found` flags (missing era levels count as not found).

Out of scope: level mechanics, story, art, caption placement (decided later), Arabic.

## #2 [refactor] Join the GitHub repo (osamaabdelghany1/Game-project) and use the kids' pictures

Status: done in branch `feature/first-demo`, PR open

From now on `origin` = https://github.com/osamaabdelghany1/Game-project and we push there. Its `main` has 4 commits of pictures only (63 files, 67 MB) and no history shared with ours.

Decisions (2026-12-19):
- Picture layout: keep the kids' `images/phase_N/{backgrounds,characters,items}`. Ours move in: `persia_lvl1/2` → `phase_2/backgrounds/`, `map` + `start_btn` → `images/ui/`. `character.png` goes.
- Fix the pictures in one commit: lowercase_underscore names (2 have spaces), backgrounds resized 1672x941 → 1280x720, characters turned from ~1000px JPEGs with a white/black box into ~100px-tall transparent PNGs. Originals stay in git history.
- New story plan: heroes Adam, Seif, Youssef. Levels museum (phase 1) → persia (2, Youssef) → greece (3, Seif) → rome (4, Adam). City and finale stay open.
- Push: merge `origin/main` into `feature/first-demo` with `--allow-unrelated-histories`, push the branch, open a PR into `main`. Never push to `main` directly.

Steps:
1. `git merge origin/main --allow-unrelated-histories` (no file overlaps: theirs are all under `images/phase_*`).
2. Move our pictures into the new layout; rename, resize and cut out the kids' pictures.
3. Levels: `level_1.py` → `level_persia.py`; delete `level_china.py`; keep museum, greece, rome, city, finale. Point each at its phase background and hero. `main.py` and `game_map.py` follow the new names.
4. Docs: `CLAUDE.md` (layout, cast, level order), `KID-PATTERNS.md` picture paths, this file's #1 level order, `docs/prompts/persia.md` path.
5. Run the game and the smoke checks; push the branch; open the PR.

Out of scope: the handouts (`docs/handouts/`) and the Arabic story still name the old cast and China; updating them is a separate issue.
