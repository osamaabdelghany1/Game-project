# Level city: walk with LEFT/RIGHT, jump with SPACE.
from pgzero.actor import Actor

SPEED = 5
FLOOR = 600   # where the feet touch the ground in this picture

player = Actor("phase_1/characters/youssef", (200, FLOOR))


def draw(screen):
    screen.blit("phase_1/backgrounds/phase_1_background_3", (0, 0))
    player.draw()


def update(keyboard):
    if keyboard.left:
        player.x = player.x - SPEED
    if keyboard.right:
        player.x = player.x + SPEED

    # gravity: always fall down
    player.y = player.y + SPEED
    if player.y > FLOOR:
        player.y = FLOOR

    # jump: only from the floor
    if keyboard.space and player.y == FLOOR:
        player.y = player.y - 150
