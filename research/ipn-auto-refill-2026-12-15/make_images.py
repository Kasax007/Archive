"""Builds the overview (German) and the settings picture for Discord (English) from the dctest screenshots."""
import sys
from PIL import Image, ImageDraw, ImageFont

SP, FONT = sys.argv[1], sys.argv[2]
R1, R2 = SP + "/dcrun/refill1/", SP + "/dcrun/refill2/"
YEL = (255, 212, 0)


def font(px):
    return ImageFont.truetype(FONT, px)


def mark(im, boxes):
    d = ImageDraw.Draw(im)
    for b in boxes:
        d.rounded_rectangle(b, radius=10, outline=YEL, width=6)
    return im


def settings_page():
    im = Image.open(R1 + "0019_refill_m4_auto_refill.png").convert("RGB")
    return mark(im, [(24, 458, 300, 530), (302, 494, 1408, 566)])


def panel(im, text, w=800):
    im = im.resize((w, w * 9 // 16), Image.LANCZOS)
    cap = 74
    out = Image.new("RGB", (w, im.height + cap), (24, 26, 32))
    out.paste(im, (0, 0))
    d = ImageDraw.Draw(out)
    f = font(21)
    lines = text.split("\n")
    y = im.height + (cap - len(lines) * 27) // 2
    for line in lines:
        d.text((16, y), line, font=f, fill=(240, 240, 240))
        y += 27
    return out


# 1. Overview for the archive and the user (German captions)
tiles = [
    panel(Image.open(R2 + "0003_refill_a_2_alert.png").convert("RGB"),
          "1  Wie Dreamcraft ausgeliefert wird: Warnung bei 25, 20 und 15\n     Haltbarkeit (dazu ein Ton)"),
    panel(Image.open(R2 + "0005_refill_a_4_alert.png").convert("RGB"),
          "2  Bei 10 tauscht IPN die Spitzhacke gegen die Ersatz-Spitzhacke,\n     die alte (10 übrig) liegt danach im Inventar"),
    panel(Image.open(R2 + "0009_refill_b_after.png").convert("RGB"),
          "3  „Replace Tools Before They Break“ aus: keine Warnung, die Spitz-\n     hacke bricht bei 0, die Ersatz-Spitzhacke kommt sofort in die Hand"),
    panel(settings_page(),
          "4  Einstellung: Esc → Mods → Inventory Profiles Next → Einstellungen\n     (oder R halten + C) → Auto Refill → Replace Tools Before They Break"),
]
gap = 10
W = tiles[0].width * 2 + gap * 3
H = tiles[0].height * 2 + gap * 3 + 70
out = Image.new("RGB", (W, H), (12, 13, 16))
d = ImageDraw.Draw(out)
d.text((gap + 6, 18), "Inventory Profiles Next – Auto Refill im Dreamcraft-Pack (Test 15.12.2026)", font=font(30), fill=(255, 255, 255))
for i, t in enumerate(tiles):
    out.paste(t, (gap + (i % 2) * (t.width + gap), 70 + gap + (i // 2) * (t.height + gap)))
out.save(SP + "/ipn/ipn_auto_refill_test.png")

# 2. The setting for Discord (English)
page = settings_page()
top, bottom = 118, 96
img = Image.new("RGB", (page.width, page.height + top + bottom), (24, 26, 32))
img.paste(page, (0, top))
d = ImageDraw.Draw(img)
d.text((28, 18), "Esc → Mods (the small list icon) → search \"Inventory Profiles\" → click it → settings icon (top right)",
       font=font(30), fill=(255, 255, 255))
d.text((28, 64), "or in game: hold R and press C", font=font(30), fill=(200, 205, 215))
d.text((28, page.height + top + 26), "Auto Refill → \"Replace Tools Before They Break\" → click true so it says false",
       font=font(34), fill=YEL)
img.save(SP + "/ipn/ipn_setting_for_discord.png")
print("ok")
