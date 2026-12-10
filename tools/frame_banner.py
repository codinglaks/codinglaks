"""Frames assets/banner.gif on all 4 sides (purple border, inner line, corner brackets).

Run from the repository root (D:\\codinglaks):
    python tools\\frame_banner.py

What it does:
  1. Reads      assets\\banner.gif
  2. Backs up   assets\\banner-original.gif   (only the first time)
  3. Writes     assets\\banner.gif            (framed, animation kept)
So after running it you only need to commit and push assets\\banner.gif.
"""
import os
import shutil
import sys
from PIL import Image, ImageDraw, ImageSequence

root = os.getcwd()
src = os.path.join(root, "assets", "banner.gif")
backup = os.path.join(root, "assets", "banner-original.gif")
if len(sys.argv) > 1:
    src = sys.argv[1]
    backup = None

if not os.path.exists(src):
    sys.exit(f"Could not find {src}. Run this from D:\\codinglaks and keep the banner at assets\\banner.gif")

# Always frame the ORIGINAL (so running twice never double-frames)
original = backup if backup and os.path.exists(backup) else src
if backup and not os.path.exists(backup):
    shutil.copyfile(src, backup)
    original = backup

BG, PURPLE, LIGHT = (13, 17, 23), (124, 58, 237), (167, 139, 250)
PAD = 22                       # space between banner and outer border

im = Image.open(original)
w, h = im.size
W, H = w + PAD * 2, h + PAD * 2

def make_frame():
    c = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((1, 1, W - 2, H - 2), radius=14, outline=PURPLE, width=4)     # outer border (4 sides)
    d.rounded_rectangle((8, 8, W - 9, H - 9), radius=10, outline=(48, 54, 61), width=1)  # inner hairline
    d.rectangle((PAD - 2, PAD - 2, PAD + w + 1, PAD + h + 1), outline=LIGHT, width=2)    # frame around the image
    L = 26                                                                                # corner brackets
    for cx, cy, sx, sy in ((PAD - 8, PAD - 8, 1, 1), (PAD + w + 8, PAD - 8, -1, 1),
                           (PAD - 8, PAD + h + 8, 1, -1), (PAD + w + 8, PAD + h + 8, -1, -1)):
        d.line((cx, cy, cx + sx * L, cy), fill=LIGHT, width=3)
        d.line((cx, cy, cx, cy + sy * L), fill=LIGHT, width=3)
    return c

base = make_frame()
frames, durations = [], []
for f in ImageSequence.Iterator(im):
    c = base.copy()
    c.paste(f.convert("RGB"), (PAD, PAD))
    frames.append(c.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE))
    durations.append(f.info.get("duration", im.info.get("duration", 80)))

out = src
frames[0].save(out, save_all=True, append_images=frames[1:], duration=durations,
               loop=im.info.get("loop", 0), disposal=2, optimize=False)
print(f"Done: {out}  ({W}x{H}, {len(frames)} frame(s)). Original saved as {backup or '(not backed up)'}")
