"""Builds the overview (German) and the before/after picture for Discord (English) from the dctest screenshots
of the cooking scene: python3 make_images.py SP FONT OUT_DIR (runs cook_before and cook_after in $SP/dcrun)."""
import sys
from PIL import Image, ImageDraw, ImageFont

SP, FONT, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
BEFORE, AFTER = SP + "/dcrun/cook_before/", SP + "/dcrun/cook_after/"
GUI = (536, 156, 1068, 714)   # the Cooking Table screen in the 1600x900 screenshots
RED, GREEN = (235, 80, 70), (90, 200, 110)


def font(px):
    return ImageFont.truetype(FONT, px)


def tile(path, title, text, color, w=560):
    im = Image.open(path).convert("RGB").crop(GUI)
    im = im.resize((w, w * im.height // im.width), Image.LANCZOS)
    head, cap = 56, 84
    out = Image.new("RGB", (w, head + im.height + cap), (24, 26, 32))
    d = ImageDraw.Draw(out)
    d.rectangle((0, 0, w, head - 6), fill=color)
    d.text((16, 10), title, font=font(28), fill=(16, 16, 16))
    out.paste(im, (0, head))
    y = head + im.height + 12
    for line in text.split("\n"):
        d.text((16, y), line, font=font(22), fill=(240, 240, 240))
        y += 30
    return out


def sheet(tiles, title, path):
    gap = 12
    W = sum(t.width for t in tiles) + gap * (len(tiles) + 1)
    H = max(t.height for t in tiles) + 2 * gap + 64
    out = Image.new("RGB", (W, H), (12, 13, 16))
    ImageDraw.Draw(out).text((gap + 4, 16), title, font=font(32), fill=(255, 255, 255))
    x = gap
    for t in tiles:
        out.paste(t, (x, 64 + gap))
        x += t.width + gap
    out.save(path)


# 1. Overview for the archive (German)
sheet([
    tile(BEFORE + "0004_c_03_bread_selected.png", "V1.6.8: Brot angeklickt",
         "Kein Rezept („Select an item …“),\nnichts lässt sich kochen", RED),
    tile(AFTER + "0004_c_03_bread_selected.png", "V1.6.9: Brot angeklickt",
         "Rezept da: 3 Weizen, „2“ = genug für\nzwei Brote (Inventar + Kühlschrank)", GREEN),
    tile(AFTER + "0005_c_04_after_craft.png", "V1.6.9: Shift-Klick",
         "2 Brote in der Leiste, der Weizen aus\nInventar und Kühlschrank ist verbraucht", GREEN),
], "Cooking for Blockheads – Kochtisch in Dreamcraft (Test 16.12.2026)", OUT + "/01_vorher_nachher.png")

# 2. For Discord (English)
sheet([
    tile(BEFORE + "0004_c_03_bread_selected.png", "Dreamcraft V1.6.8",
         "Click bread: no recipe,\nnothing can be cooked", RED),
    tile(AFTER + "0004_c_03_bread_selected.png", "Dreamcraft V1.6.9",
         "Click bread: the recipe shows up\n(wheat from inventory and fridge)", GREEN),
    tile(AFTER + "0005_c_04_after_craft.png", "Dreamcraft V1.6.9",
         "Shift-click: two loaves of bread cooked", GREEN),
], "Cooking Table fixed in Dreamcraft V1.6.9", OUT + "/02_before_after_for_discord.png")
