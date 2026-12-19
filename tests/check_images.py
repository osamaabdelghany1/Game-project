# Checks the pictures before you push:  python tests/check_images.py        (report only)
#                                       python tests/check_images.py --fix  (resize 16:9 backgrounds of the wrong size)
import glob, os, re, sys
import pygame

FIX = "--fix" in sys.argv
BACKGROUND_SIZE = (1280, 720)   # the game window
problems = []

# 1. names: lowercase letters, digits and underscores only
for f in glob.glob("images/**/*.*", recursive=True):
    if not re.fullmatch(r"[a-z0-9_]+\.(png|jpg)", os.path.basename(f)):
        problems.append(f + ": use lowercase_with_underscores and .png or .jpg")

# 2. every background (and the map) is exactly 1280x720
for f in glob.glob("images/*/backgrounds/*.*") + ["images/ui/map.png"]:
    image = pygame.image.load(f)
    if image.get_size() != BACKGROUND_SIZE:
        w, h = image.get_size()
        if FIX and abs(w / h - 16 / 9) < 0.01:
            pygame.image.save(pygame.transform.smoothscale(image, BACKGROUND_SIZE), f)
            print("resized", f, (w, h))
        else:
            problems.append("%s: is %dx%d, must be 1280x720 (--fix only resizes 16:9 pictures)" % (f, w, h))

# 3. characters are PNGs with a transparent corner
for f in glob.glob("images/*/characters/*.*") + glob.glob("images/heroes/*.*"):
    image = pygame.image.load(f)
    if not f.endswith(".png") or image.get_at((0, 0)).a != 0:
        problems.append(f + ": characters must be PNGs with a transparent background")

# 4. every picture name written in the code exists
for code in glob.glob("*.py") + glob.glob("levels/*.py"):
    for name in re.findall(r'"((?:ui|heroes|museum|persia|greece|rome)/[a-z0-9_/]+)"', open(code).read()):
        if not glob.glob("images/" + name + ".*"):
            problems.append(code + ': picture "' + name + '" does not exist')

print("\n".join(problems) if problems else "all pictures ok")
sys.exit(1 if problems else 0)
