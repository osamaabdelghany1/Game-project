# Level finale: walk with LEFT/RIGHT, jump with SPACE. (starter copy of level_1)
from pgzero.actor import Actor

SPEED = 5
FLOOR = 600

player = Actor("characters/character", (200, FLOOR))


def draw(screen):
    screen.blit("backgrounds/persia_lvl1", (0, 0))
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
