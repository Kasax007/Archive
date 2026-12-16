"""Mock-up of the TikTok v3 overlays (hook title, progress bar, chapter label, caption) on two v2 frames.

python3 mockup.py OUT.jpg  (frames from footage/dc, caption style from dreamcraft/tiktok/tools/cut.py)
"""
import math
import os
import subprocess
import sys
import tempfile

ARCHIVE = '/home/user/Archive'
sys.path.insert(0, ARCHIVE + '/dreamcraft/tiktok/tools')
os.environ.setdefault('FONTS', ARCHIVE + '/fonts')
import cut  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

TMP = tempfile.mkdtemp(prefix='mockup_')
W, H = 1080, 1920
GOLD = cut.PINK
STAGES = ['EARLY', 'MID', 'LATE', 'END']


def paste_center(frame, img, y):
    frame.alpha_composite(img, ((W - img.width) // 2, int(y - img.height / 2)))


def star(d, cx, cy, r, fill):
    pts = []
    for k in range(10):
        rr = r if k % 2 == 0 else r * 0.45
        a = -math.pi / 2 + k * math.pi / 5
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=fill, outline=(0, 0, 0), width=4)


def progress(frame, pos, y=230):
    """Four-stage bar under the TikTok header; pos 0..1 is where the star stands."""
    x0, x1, h, gap = 170, 910, 14, 10
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle((x0 - 26, y - 58, x1 + 26, y + 30), radius=26, fill=(0, 0, 0, 120))
    seg = (x1 - x0 - 3 * gap) / 4
    font = ImageFont.truetype(ARCHIVE + '/fonts/InterDisplay-Bold.otf', 27)
    fx = x0 + pos * (x1 - x0)
    for i, name in enumerate(STAGES):
        a = x0 + i * (seg + gap)
        b = a + seg
        d.rounded_rectangle((a, y - h / 2, b, y + h / 2), radius=7, fill=(255, 255, 255, 90))
        if fx > a:
            d.rounded_rectangle((a, y - h / 2, min(b, fx), y + h / 2), radius=7, fill=GOLD + (255,))
        tw = d.textlength(name, font=font)
        col = GOLD + (255,) if a <= fx <= b + gap else (255, 255, 255, 235)
        d.text(((a + b) / 2 - tw / 2, y - 48), name, font=font, fill=col, stroke_width=3, stroke_fill=(0, 0, 0, 255))
    star(d, fx, y, 22, GOLD + (255,))
    frame.alpha_composite(layer)


def grab(clip, t=1.0):
    """One frame of a v2 clip in footage/dc as a JPEG in a temp folder."""
    out = os.path.join(TMP, clip + '.jpg')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(t), '-i', f'{ARCHIVE}/footage/dc/{clip}.mp4',
                    '-frames:v', '1', '-q:v', '2', out], check=True)
    return out


def panel(src, hook=None, stage=None, chapter=None, caption=None):
    frame = Image.open(src).convert('RGBA').resize((W, H))
    if stage is not None:
        progress(frame, stage)
    if chapter:
        paste_center(frame, cut._caption_image(chapter, 'tag', GOLD, 58), 330)
    for i, line in enumerate(hook or []):
        paste_center(frame, cut._caption_image(line, 'hook', GOLD, 124), 380 + i * 128)
    if caption:
        paste_center(frame, cut._caption_image(caption, 'cap', GOLD, 84), 1400)
    return frame.convert('RGB')


def main(out):
    a = panel(grab('end'), hook=['251 MODS.', '*ONE DREAM.*'], caption='you wake up in a *dream*')
    b = panel(grab('magic'), stage=0.40, chapter='*4.* PATHS OF POWER', caption='Now pick your path: *wizard*,')
    sheet = Image.new('RGB', (1080 + 24, 960), (20, 20, 24))
    sheet.paste(a.resize((540, 960), Image.LANCZOS), (0, 0))
    sheet.paste(b.resize((540, 960), Image.LANCZOS), (564, 0))
    sheet.save(out, quality=84, optimize=True)


if __name__ == '__main__':
    main(sys.argv[1])
