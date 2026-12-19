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

## #3 [refactor] Meaningful picture names, era folders, every background 1280x720

Status: done in branch `feature/first-demo`

Today: 26 backgrounds are all 1280x720 already (checked 2026-12-19), but names say nothing (`phase_3_background_4`), folders are `phase_N`, 6 hero files exist twice byte for byte, and `romanian_artifact` means Romania, not Rome.

Decisions: folders become era names (`museum`, `persia`, `greece`, `rome`); the 3 heroes in modern clothes live once in `images/heroes/`; `persia_lvl1/2` are deleted (checked: same pictures as `phase_2_background_1/2`, only resampling noise).

Naming rule: lowercase, underscores, no spaces, no phase number. Backgrounds and items `<place>_<what>`; characters `<who>_<outfit>_walk_<n>` (`adam.jpeg` + `adam2.jpeg` are two walk frames). Extensions stay as they are.

Mapping (old → new, all under `images/`; names marked ? are guessed from the picture and may change):

```text
ui/start_btn                         → ui/start_button            (ui/map stays)

phase_1/backgrounds/phase_1_background_1.jpg → museum/backgrounds/museum_exterior.jpg
phase_1/backgrounds/phase_1_background_2.jpg → museum/backgrounds/museum_hall_statue.jpg
phase_1/backgrounds/phase_1_background_3.jpg → museum/backgrounds/museum_gallery.jpg
phase_1/items/civilizations_crest            → museum/items/all_civilizations_crest
phase_1/characters/{adam,adam2}              → heroes/adam_walk_{1,2}
phase_1/characters/{seif,seif2}              → heroes/seif_walk_{1,2}
phase_1/characters/{youssef,youssef2}        → heroes/youssef_walk_{1,2}

phase_2/backgrounds/phase_2_background_1     → persia/backgrounds/persia_market
phase_2/backgrounds/phase_2_background_2     → persia/backgrounds/persia_dungeon_platforms
phase_2/backgrounds/phase_2_background_3     → persia/backgrounds/persia_prison_corridor
phase_2/backgrounds/phase_2_background_4     → persia/backgrounds/persia_palace_hall
phase_2/backgrounds/persia_lvl1, persia_lvl2 → deleted
phase_2/items/persian_crest                  → persia/items/persia_artifact
phase_2/items/piece_01..12                   → persia/items/puzzle_piece_01..12
phase_2/characters/{guards,guards_2}         → persia/characters/guard_{1,2}
phase_2/characters/prisoner                  → persia/characters/prisoner
phase_2/characters/youssef_clothe{1,2}       → persia/characters/youssef_roman_walk_{1,2}   (see problem 1)
phase_2/characters/{youssef,youssef2}        → deleted (same as heroes/)

phase_3/backgrounds/phase_3_background_1     → greece/backgrounds/greece_temple_ruins
phase_3/backgrounds/phase_3_background_2     → greece/backgrounds/greece_temple_delphi?
phase_3/backgrounds/phase_3_background_10    → greece/backgrounds/greece_temple_zeus?
phase_3/backgrounds/phase_3_background_3     → greece/backgrounds/greece_stadium_plain
phase_3/backgrounds/phase_3_background_4     → greece/backgrounds/greece_stadium_hurdles_2
phase_3/backgrounds/phase_3_background_5     → greece/backgrounds/greece_stadium_hurdles_3
phase_3/backgrounds/phase_3_background_6     → greece/backgrounds/greece_stadium_court
phase_3/backgrounds/phase_3_background_7     → greece/backgrounds/greece_stadium_sand_pit
phase_3/backgrounds/phase_3_background_8     → greece/backgrounds/greece_stadium_javelins
phase_3/backgrounds/phase_3_background_9     → greece/backgrounds/greece_stadium_markers
phase_3/items/greek_artifact                 → greece/items/greece_artifact
phase_3/characters/delphi_oracle             → greece/characters/oracle
phase_3/characters/the_king                  → greece/characters/king
phase_3/characters/seif_clothe{1,2}          → greece/characters/seif_greek_walk_{1,2}
phase_3/characters/{seif,seif2}              → deleted (same as heroes/)

phase_4/backgrounds/phase_4_background_1     → rome/backgrounds/rome_sea_raft
phase_4/backgrounds/phase_4_background_2     → rome/backgrounds/rome_sea_coast
phase_4/backgrounds/phase_4_background_3     → rome/backgrounds/rome_beach
phase_4/backgrounds/phase_4_background_4     → rome/backgrounds/rome_fortress
phase_4/backgrounds/phase_4_background_5     → rome/backgrounds/rome_cellar     (problem 2)
phase_4/backgrounds/phase_4_background_6     → rome/backgrounds/rome_colosseum
phase_4/items/romanian_artifact              → rome/items/rome_artifact
phase_4/items/wood                           → rome/items/raft_logs
phase_4/characters/adam_clothe{1,2}          → rome/characters/adam_persian_walk_{1,2}      (see problem 1)
phase_4/characters/{adam,adam2}              → deleted (same as heroes/)
```

Problems found while naming (not caused by the rename):
1. The costumes look swapped between phases: Youssef's "Persia" outfit is a Roman cuirass and red cape, Adam's "Rome" outfit is a patterned Persian-style tunic with trousers, and the Persia guards wear Roman crested helmets. Names follow what the picture shows. The kids decide: swap who plays Persia and Rome, or regenerate the costumes. `level_persia.py` and `level_rome.py` use these costumes today.
2. `rome_cellar` is black for the top 160 of 720 rows; regenerate or crop.

Safety (how nothing breaks):
1. Before: screenshot map + all 6 levels (script from the #2 check) into the scratchpad.
2. One script holds the table above. It does `git mv` per row (history follows), `git rm` for the deleted rows, then rewrites every old name in `*.py` and `*.md` from the same table. Names in code are quoted paths, so a plain replace is safe.
3. `tests/check_images.py` (stdlib + pygame, new): every picture name quoted in the code exists; every background and `ui/map` is exactly 1280x720; names are lowercase with no spaces; characters are PNGs with transparency. With `--fix` it resizes a background that is 16:9 but the wrong size, and refuses other shapes. Run before every push.
4. After: rerun the screenshots. They must be pixel-identical to the "before" ones, except `level_persia` and `level_rome` only if the costume decision changes them.
5. One commit on `feature/first-demo`, so PR #1 updates and the kids pull the new names once, before they save new pictures. Kids with unpushed pictures in `phase_N/` must push first (their new files would not conflict, but they would land in a folder that no longer exists).

Out of scope: shrinking the big item pictures (1300px crests, 362px pieces); new art.

Done 2026-12-19: renamed as in the table (the `?` names kept), `tests/check_images.py` added, before/after screenshots of the map and all 6 levels are pixel-identical.
- Costumes (problem 1): not changed now, fixed later. Files are named after what they show, so `persia/characters/youssef_roman_walk_*` and `rome/characters/adam_persian_walk_*` stay until the kids decide.
- `rome_cellar` (problem 2): cropped. The picture only filled a 1280x412 strip, so the 16:9 window that holds the door (732x412) was cut out and enlarged 1.75x; the left 548 px (the SPQR emblem) are gone. Regenerate it at full height to get the whole room back.
