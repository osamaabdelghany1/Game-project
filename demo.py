# demo.py - a tour of Pygame Zero in one small file.
# Run it, then read it from top to bottom.
import pgzrun





# 1. The window: how big it is and its name.
WIDTH = 1280
HEIGHT = 720
TITLE = "Pygame Zero demo"






# 2. An Actor is a picture that can move. Its picture is in images/.
player = Actor("phase_1/characters/adam", (400, 300))
score = 0


# 3. draw() paints the screen, 60 times every second.
def draw():
    screen.fill("skyblue")
    player.draw()
    screen.draw.text("Score: " + str(score), (20, 20), fontsize=40, color="black")



# 4. update() runs 60 times every second too. Use it to move things.
def update():
    if keyboard.right:
        player.x = player.x + 5
    if keyboard.left:
        player.x = player.x - 5
    if keyboard.up:
        player.y = player.y - 5
    if keyboard.down:
        player.y = player.y + 5


# 5. on_mouse_down() runs once when you click. pos is where you clicked.
def on_mouse_down(pos):
    global score
    if player.collidepoint(pos):
        score = score + 1


# 6. This line starts the game. It must be the last line.
pgzrun.go()
