#!/usr/bin/env python3
"""shsheet.py OUT.jpg COLS WIDTH picture… : contact sheet of game pictures (low memory: one picture at a time)."""
import sys, os
from PIL import Image, ImageDraw
out, cols, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); P = sys.argv[4:]
h = w * 9 // 16; S = Image.new('RGB', (w * cols, h * ((len(P) + cols - 1) // cols)))
for i, p in enumerate(P):
    im = Image.open(p); im.draft('RGB', (w, h)); im = im.convert('RGB').resize((w, h), Image.BILINEAR)
    ImageDraw.Draw(im).text((6, 4), os.path.basename(p)[:-4], fill=(255, 255, 0)); S.paste(im, (w * (i % cols), h * (i // cols))); del im
S.save(out, quality=85)
