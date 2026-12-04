#!/usr/bin/env python3
"""Refresh text on news-image-20261203 entry.png (deterministic PIL edit) — v2.

Paints out old text blocks with sampled paper colour (+ subtle grain) and
draws the verified Dec-3 updates in matching fonts. All painting happens
BEFORE any drawing, so no new glyph is ever painted over. Loose pixel
detection (diff from paper > 15) catches anti-aliased glyph edges the
first version missed. Operates on the ORIGINAL entry.png every run.
"""
import random
from PIL import Image, ImageDraw, ImageFont

SRC = '/home/hatch/workspace/makefun/news-image-20261203/entry.png'
DST = '/home/hatch/workspace/makefun/news-image-20261203/entry-new.png'

SERIF_B = '/usr/share/fonts/truetype/noto/NotoSerif-CondensedBold.ttf'
SANS = '/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf'
SANS_SB = '/usr/share/fonts/truetype/noto/NotoSans-SemiBold.ttf'

im = Image.open(SRC).convert('RGB')
W, H = im.size
assert (W, H) == (1024, 1024), (W, H)
d = ImageDraw.Draw(im)
rng = random.Random(20261203)

PAPER = (248, 244, 238)
INK = (28, 28, 32)
TICKER_INK = (238, 234, 224)


def loose_bbox(x0, y0, x1, y1, thr=15):
    """Bounding box of pixels differing from paper by > thr (any channel)."""
    xs, ys = [], []
    px = im.load()
    for y in range(y0, y1):
        for x in range(x0, x1):
            p = px[x, y]
            if max(abs(p[i] - PAPER[i]) for i in range(3)) > thr:
                xs.append(x)
                ys.append(y)
    if not xs:
        return None
    return (min(xs), min(ys), max(xs), max(ys))


def paint_paper(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=PAPER)
    for _ in range((x1 - x0) * (y1 - y0) // 90):
        x = rng.randint(x0, x1)
        y = rng.randint(y0, y1)
        v = rng.randint(-4, 4)
        p = im.getpixel((x, y))
        im.putpixel((x, y), tuple(max(0, min(255, c + v)) for c in p))


def paint_zone(x0, y0, x1, y1, pad=3):
    bb = loose_bbox(x0, y0, x1, y1)
    print('zone', (x0, y0, x1, y1), '-> ink bbox', bb)
    if bb:
        paint_paper(bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad)


def wrap(text, font, width):
    lines, cur = [], ''
    for word in text.split(' '):
        trial = (cur + ' ' + word).strip()
        if d.textlength(trial, font=font) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_block(x, y, lines, font, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


def fit_text(text, font_path, size, width, max_lines, leading_ratio=1.22):
    s = size
    while s >= 12:
        f = ImageFont.truetype(font_path, s)
        lines = wrap(text, f, width)
        if len(lines) <= max_lines:
            return f, lines, round(s * leading_ratio)
        s -= 1
    f = ImageFont.truetype(font_path, 12)
    return f, wrap(text, f, width), round(12 * leading_ratio)


# --- paint all old text first ----------------------------------------------
paint_zone(510, 350, 997, 425)    # lead caption
paint_zone(274, 490, 480, 582)    # kim headline
paint_zone(274, 590, 480, 694)    # kim caption
paint_zone(746, 489, 997, 598)    # india headline
paint_zone(746, 592, 997, 696)    # india caption
paint_zone(274, 858, 490, 938)    # epstein caption

# ticker strip: repaint whole band
col = [im.getpixel((500, y)) for y in range(930, 1024)]
strip_top = next(930 + i for i, p in enumerate(col) if sum(p) < 200)
STRIP = (25, 33, 51)
d.rectangle([40, strip_top, 990, 1023], fill=STRIP)

# --- draw new text ----------------------------------------------------------
# 1. Lead caption
f, lines, lead = fit_text(
    "IRGC claims another tanker hit a mine; Brent nears $96 as shipping fears grow.",
    SANS, 23, 478, 3)
draw_block(515, 354, lines, f, INK, lead)
print('lead cap', len(lines), 'lines, size', f.size)

# 2. Kim headline + caption
f = ImageFont.truetype(SERIF_B, 37)
draw_block(278, 496, ["KIM HEADS", "HOME"], f, INK, 39)
f, lines, lead = fit_text(
    "Kim ends first state visit to China; Xi and Kim hail ties at a 'new higher stage'.",
    SANS, 20, 196, 4)
draw_block(278, 594, lines, f, INK, lead)
print('kim cap', len(lines), 'lines, size', f.size)

# 3. India headline + caption (33px so line 3 clears the caption zone)
f = ImageFont.truetype(SERIF_B, 33)
draw_block(750, 493, ["INDIA PASSES", "PARLIAMENT", "EXPANSION"], f, INK, 35)
f, lines, lead = fit_text(
    "Rajya Sabha clears 850 seats and 33% women's quota, 177\u201365.",
    SANS, 20, 243, 3)
draw_block(750, 598, lines, f, INK, lead)
print('india cap', len(lines), 'lines, size', f.size)

# 4. Epstein caption (18px so 4 lines clear the ticker)
f, lines, lead = fit_text(
    "House votes 419\u20134, Senate unanimous; Trump has 10 days to sign or veto.",
    SANS, 18, 196, 4)
draw_block(278, 860, lines, f, INK, lead)
print('epstein cap', len(lines), 'lines, size', f.size)

# 5. Ticker
ticker = ("ALSO: State of emergency in California after deadly floods \u2022 "
          "Tributes pour in for Warren Buffett, 96")
s = 23
while s >= 14:
    f = ImageFont.truetype(SANS_SB, s)
    if d.textlength(ticker, font=f) <= 940:
        break
    s -= 1
tw = d.textlength(ticker, font=f)
d.text(((1024 - tw) / 2, strip_top + (1023 - strip_top - s) / 2 - 2),
       ticker, font=f, fill=TICKER_INK)
print('ticker size', s, 'width', round(tw))

im.save(DST, optimize=True)
import os
print('saved', DST, os.path.getsize(DST), 'bytes')
