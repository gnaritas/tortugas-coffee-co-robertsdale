#!/usr/bin/env python3
"""make_og.py — og.png 1200x630 for Tortuga's Coffee Co. demo host (t_711e1e9a).
Lane painter pattern (awe-so-sweet lineage): hard text column (measured lines
must end <= TEXT_RIGHT), art geometry >= ART_LEFT, asserted before save."""
import os, sys, math
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")
W, H = 1200, 630
TEXT_RIGHT = 742
ART_LEFT = 780
fails = []

SEA_HI = (19, 71, 59)     # sea2
SEA_LO = (11, 47, 39)     # sea
POND   = (29, 91, 74)
AMBER  = (193, 115, 31)
EMBER  = (224, 154, 63)
CREAM  = (252, 248, 236)
MINT   = (191, 224, 210)
SAND   = (245, 238, 221)

def F(size, bold=False):
    for cand in (
        "/System/Library/Fonts/Supplemental/Avenir Next Heavy.ttc" if bold else "/System/Library/Fonts/Supplemental/Avenir Next.ttc",
        "/System/Library/Fonts/Supplemental/Arial Black.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
    ):
        if os.path.exists(cand):
            try:
                return ImageFont.truetype(cand, size, index=(2 if bold else 0) if "Avenir" in cand else 0)
            except Exception:
                continue
    return ImageFont.load_default()

def SERIF(size):
    for cand in (
        "/System/Library/Fonts/Supplemental/Didot Bold.ttf",
        "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf",
        "/System/Library/Fonts/Times.ttc",
    ):
        if cand and os.path.exists(cand):
            try:
                return ImageFont.truetype(cand, size, index=0)
            except Exception:
                continue
    return ImageFont.load_default()

img = Image.new("RGB", (W, H))
d = ImageDraw.Draw(img)
for y in range(H):  # deep-sea gradient by rows
    t = y / H
    d.line([(0, y), (W, y)], fill=tuple(int(SEA_HI[i] + (SEA_LO[i] - SEA_HI[i]) * t) for i in range(3)))
# amber horizon rule + thin mint line above it
d.rectangle([0, H - 64, W, H - 58], fill=EMBER)
d.rectangle([0, H - 14, W, H], fill=AMBER)

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if d.textlength(trial, font=font) <= maxw:
            cur = trial
        else:
            lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

X0 = 64
y = 58
k = F(21, True)
kick = "NOW OPEN  \u00b7  HIGHWAY 59 SOUTH"
if X0 + d.textlength(kick, font=k) > TEXT_RIGHT: fails.append(f"kick too wide: ends {X0 + d.textlength(kick, font=k):.0f}")
d.text((X0, y), kick, font=k, fill=EMBER)
y += 46

h1 = SERIF(62)
for ln in ["Tortuga\u2019s Coffee Co."]:
    w_ = d.textlength(ln, font=h1)
    if X0 + w_ > TEXT_RIGHT: fails.append(f"h1 line too wide: {ln!r} ends {X0 + w_:.0f} > {TEXT_RIGHT}")
    d.text((X0, y), ln, font=h1, fill=(255, 255, 255))
    y += 76

h2 = SERIF(34)
for ln in ["Hand-roasted organic coffee,", "same Bushwacker — new shores."]:
    w_ = d.textlength(ln, font=h2)
    if X0 + w_ > TEXT_RIGHT: fails.append(f"h2 line too wide: {ln!r}")
    d.text((X0, y), ln, font=h2, fill=MINT if "Bushwacker" in ln else CREAM)
    y += 46

sub = F(22)
y += 6
for ln in wrap("Dirty sodas, 12 ice cream flavors, chicken and waffles & biscuits — Robertsdale, Alabama.", sub, TEXT_RIGHT - X0):
    w_ = d.textlength(ln, font=sub)
    if X0 + w_ > TEXT_RIGHT: fails.append(f"sub line too wide: {ln!r}")
    d.text((X0, y), ln, font=sub, fill=(232, 242, 234))
    y += 32

strip = F(19, True)
sy = H - 50
for ln in ["21951 HIGHWAY 59 S  \u00b7  ROBERTSDALE, AL 36567", "OPEN MON\u2013FRI 6:30A\u20134P \u00b7 SAT 7A\u20133P \u00b7 SUN 8A\u20131P"]:
    w_ = d.textlength(ln, font=strip)
    if X0 + w_ > TEXT_RIGHT: fails.append(f"strip line too wide: {ln!r}")
    d.text((X0, sy), ln, font=strip, fill=SAND)
    sy += 26

# ---- art: sea-turtle shell with coffee bean scutes (right column) ----
cx, cy, R = 1000, 300, 168
if cx - R - 12 < ART_LEFT: fails.append(f"shell left edge {cx - R - 12} < ART_LEFT")

def poly(points, **kw):
    d.polygon(points, **kw)

import math
def pt(ang, rad=1.0):
    a = math.radians(ang)
    return (cx + rad * R * math.cos(a), cy + rad * R * math.sin(a))

# flippers behind the shell
for ang in (-150, -30, 150, 40):
    fx, fy = pt(ang, 1.18)
    nx, ny = pt(ang, 1.02)
    d.line([(nx, ny), (fx, fy)], fill=POND, width=34)
# head + tail
hx, hy = pt(90 + 180, 0.0)  # placeholder no-op guard
d.ellipse([cx - 34, cy - R - 58, cx + 34, cy - R + 6], fill=POND, outline=(9, 40, 32), width=6)   # head up
d.polygon([pt(-82, 1.02), pt(-90, 1.34), pt(-98, 1.02)], fill=POND, outline=(9, 40, 32))          # tail down
# shell: outer ring + 10-gon rim
d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(16, 60, 49), outline=(9, 40, 32), width=8)
rim = [pt(90 - i * 36, 0.92) for i in range(10)]
d.polygon(rim, fill=AMBER, outline=(9, 40, 32))
# marginal scutes: rim lines
for i in range(10):
    d.line([pt(90 - i * 36, 0.92), pt(90 - i * 36, 0.62)], fill=(9, 40, 32), width=5)
# central scutes ring (5 beans around center)
beanring = [pt(90 - i * 72, 0.42) for i in range(5)]
d.polygon(beanring, fill=EMBER, outline=(9, 40, 32))
for i in range(5):
    d.line([pt(90 - i * 72, 0.42), pt(90 - i * 72, 0.62)], fill=(9, 40, 32), width=5)
# coffee beans: center + ring dots (ellipse + crease)
def bean(bx, by, r, tilt=0):
    d.ellipse([bx - r, by - r * 0.72, bx + r, by + r * 0.72], fill=(252, 248, 236), outline=(9, 40, 32), width=4)
    a = math.radians(tilt)
    d.line([(bx - r * 0.55 * math.cos(a), by - r * 0.55 * math.sin(a)), (bx + r * 0.55 * math.cos(a), by + r * 0.55 * math.sin(a))], fill=(163, 92, 20), width=4)
bean(cx, cy, 34, 20)
for i in range(5):
    bx, by = pt(90 - i * 72 - 36, 0.42 * 1.05)
    bean(int(bx), int(by), 22, -10 + i * 14)
# wake arcs under the turtle
for i, rr in enumerate((120, 168, 216)):
    d.arc([cx - rr, cy + 150 + i * 26, cx + rr, cy + 330 + i * 26], start=200, end=340, fill=(63, 151, 129) if i else MINT, width=5)

img.save(OUT, "PNG")
w2, h2 = Image.open(OUT).size
assert (w2, h2) == (1200, 630), f"og size {w2}x{h2}"
if fails:
    print("OG-FAIL:")
    for f in fails: print(" ", f)
    os.remove(OUT)
    sys.exit(1)
import sys
print("og.png OK", os.path.getsize(OUT), "bytes", w2, h2)
