# The map screen with a START button.
from pgzero.actor import Actor

start_button = Actor("ui/start_btn", (640, 640))


def draw(screen):
    screen.blit("backgrounds/map", (0, 0))
    start_button.draw()
