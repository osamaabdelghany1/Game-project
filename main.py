# The main file: it shows the map, then the museum level.
import pgzrun
import game_map
from levels import level_museum

WIDTH = 1280
HEIGHT = 720

screen_name = "map"


def draw():
    if screen_name == "map":
        game_map.draw(screen)
    if screen_name == "level_museum":
        level_museum.draw(screen)


def update():
    if screen_name == "level_museum":
        level_museum.update(keyboard)


def on_mouse_down(pos):
    global screen_name
    if screen_name == "map" and game_map.start_button.collidepoint(pos):
        screen_name = "level_museum"


pgzrun.go()
