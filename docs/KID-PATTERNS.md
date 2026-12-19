# Kid Patterns — how we write code in this game

Every level is one file in `levels/`. Every level uses the same patterns below, so you can read anyone's level.
Start from `levels/level_template.py` and copy it.

## 1. One `state` word

A level is always in exactly one state: `"story"`, `"play"`, `"caught"` or `"won"`.

```python
state = "story"

def update(keyboard):
    if state != "play":
        return
    # ... moving, jumping, collecting
```

Why: one word can't contradict itself. You can't be "won" and "caught" at the same time.

## 2. Story panels

Full-screen pictures, one after another. SPACE shows the next one.

```python
PANELS = ["phase_4/panels/rome_1", "phase_4/panels/rome_2", "phase_4/panels/rome_3"]
panel_number = 0

# in draw():
if state == "story":
    screen.blit(PANELS[panel_number], (0, 0))

# in on_key_down():
if state == "story" and key == keys.SPACE:
    panel_number = panel_number + 1
    if panel_number == len(PANELS):
        state = "play"
```

## 3. Things live in plain lists of Actors

```python
coins = []

def reset():
    coins.clear()
    coins.append(Actor("phase_4/items/coin", (300, 500)))
    coins.append(Actor("phase_4/items/coin", (600, 400)))

# in update():
for coin in coins:
    if player.colliderect(coin):
        coins.remove(coin)
        sounds.collect.play()
        break   # stop the loop: the list just changed
```

## 4. The engine block

Jumping, gravity and platforms are the same in every level. They sit between these two comments:

```python
# ---- ENGINE: don't change ----
...
# ---- END ENGINE ----
```

Change the CONSTANTS at the top of the file (`GRAVITY`, `JUMP_STRENGTH`, `MOVE_SPEED`) instead.

## 5. Caught → try again

```python
# when something touches the player:
state = "caught"

# in on_key_down():
if state == "caught" and key == keys.SPACE:
    reset()
    state = "play"   # skip the story this time
```

## 6. The secret item

Every era level hides one secret. Find all 3 secrets to get the good ending.

```python
# top of the file, NOT inside reset(): a restart must not lose it
secret_found = False
secret = Actor("phase_4/items/secret_coin", (1150, 200))

# in draw():
if not secret_found:
    secret.draw()

# in update():  (add secret_found to the global line)
if not secret_found and player.colliderect(secret):
    secret_found = True
```

## 7. Winning

When the level is done, set `state = "won"`, then return `"next"` on SPACE. You don't need to know which level comes next. `main.py` knows.

```python
if state == "won" and key == keys.SPACE:
    return "next"
```

## 8. Text with numbers

```python
screen.draw.text(f"Coins: {coins_found}/5", topleft=(20, 20), fontsize=40, color="white")
```

## 9. Timers count frames

The game runs 60 frames every second.

```python
SECONDS_TO_SURVIVE = 30
timer = 0

# in update():
timer = timer + 1
if timer > SECONDS_TO_SURVIVE * 60:
    state = "won"
```

## 10. Something that walks back and forth (guards, carts…)

```python
guard_speed = 2

# in update():
guard.x = guard.x + guard_speed
if guard.x > 900 or guard.x < 400:
    guard_speed = -guard_speed   # turn around
if player.colliderect(guard):
    state = "caught"
```

## Rules

- `global` line: if a function changes a top-of-file variable, list it after `global`.
- Numbers go in CAPITAL constants at the top with a comment saying why.
- Plain variables, functions, loops and `if`s. No classes.
- Only change your own level file. Ask the teacher to add your level to `main.py`.
