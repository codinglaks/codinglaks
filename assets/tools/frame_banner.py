"""Adds a professional frame to banner.gif (neon border, corner brackets, title bar).

Usage (Windows, from D:\\codinglaks):
    pip install pillow
    python frame_banner.py assets\\banner.gif assets\\banner-framed.gif
Then rename banner-framed.gif to banner.gif (or keep both and change the README path).
"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageSequence

src = sys.argv[1] if len(sys.argv) > 1 else "assets/banner.gif"
dst = sys.argv[2] if len(sys.argv) > 2 else "assets/banner-framed.gif"

BG, PURPLE, LIGHT, GRAY = (13, 17, 23), (124, 58, 237), (167, 139, 250), (139, 148, 158)
PAD, BAR = 22, 34

def font(size):
    for name in ("consola.ttf", "Consolas.ttf", "DejaVuSansMono.ttf", "arial.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()

im = Image.open(src)
w, h = im.size
W, H = w + PAD * 2, h + PAD * 2 + BAR
x0, y0 = PAD, PAD + BAR

def frame_canvas():
    c = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(c)
    # outer neon border + inner hairline
    d.rounded_rectangle((1, 1, W - 2, H - 2), radius=16, outline=PURPLE, width=4)
    d.rounded_rectangle((8, 8, W - 9, H - 9), radius=11, outline=(48, 54, 61), width=1)
    # title bar
    for i, col in enumerate(((255, 95, 86), (255, 189, 46), (39, 201, 63))):
        cx = 28 + i * 18
        d.ellipse((cx - 5, 21 - 5, cx + 5, 21 + 5), fill=col)
    d.text((W // 2, 21), "codinglaks  |  full stack web developer", fill=GRAY, font=font(13), anchor="mm")
    d.line((14, BAR + 6, W - 14, BAR + 6), fill=(33, 38, 45), width=1)
    # image frame
    d.rectangle((x0 - 2, y0 - 2, x0 + w + 1, y0 + h + 1), outline=LIGHT, width=2)
    # corner brackets
    L = 26
    for (cx, cy, sx, sy) in ((x0 - 8, y0 - 8, 1, 1), (x0 + w + 8, y0 - 8, -1, 1),
                             (x0 - 8, y0 + h + 8, 1, -1), (x0 + w + 8, y0 + h + 8, -1, -1)):
        d.line((cx, cy, cx + sx * L, cy), fill=LIGHT, width=3)
        d.line((cx, cy, cx, cy + sy * L), fill=LIGHT, width=3)
    return c

base = frame_canvas()
frames, durations = [], []
for f in ImageSequence.Iterator(im):
    c = base.copy()
    c.paste(f.convert("RGB"), (x0, y0))
    frames.append(c.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE))
    durations.append(f.info.get("duration", im.info.get("duration", 80)))

frames[0].save(dst, save_all=True, append_images=frames[1:], duration=durations,
               loop=im.info.get("loop", 0), disposal=2, optimize=False)
print(f"Saved {dst}  ({W}x{H}, {len(frames)} frames)")
