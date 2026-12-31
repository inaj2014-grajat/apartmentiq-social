#!/usr/bin/env python3
"""Draws the Instagram Highlight frames (1080x1920) and covers. Draft for Rajat, 20 Dec 2026.
Run from the repo root: python3 -I instagram/highlights/make.py
Words come from the live site's FAQ and steps (read 20 Dec 2026) and CONTENT_RULES.md section 2."""
import importlib.util, math, os
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("r", os.path.join(HERE, "../../ig-kit/render.py"))
r = importlib.util.module_from_spec(s); s.loader.exec_module(r)
W, H, M = 1080, 1920, 96
CARD = (20, 47, 72); OFF = (44, 74, 100); SUN = (251, 191, 36)

def base():
    im = Image.new("RGBA", (W, H), r.NAVY + (255,))
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([W - 620, -200, W + 260, 680], fill=r.ACCENT + (64,))
    return Image.alpha_composite(im, g.filter(ImageFilter.GaussianBlur(200)))

def tower(d, x, y, w, h, cols, rows, lit=()):
    d.rounded_rectangle([x, y, x + w, y + h], 14, fill=CARD)
    cw, rh = w / cols, h / rows
    for a in range(cols):
        for b in range(rows):
            d.rounded_rectangle([x + a*cw + cw*.24, y + b*rh + rh*.26, x + (a+1)*cw - cw*.24, y + (b+1)*rh - rh*.26], 5,
                                fill=SUN if (a, b) in lit else OFF)

def art(d, kind):
    t = 400  # art band: y 400 to 880
    if kind == "tower":
        tower(d, 170, t+150, 200, 330, 3, 6); tower(d, 710, t+110, 200, 370, 3, 7)
        tower(d, 420, t+10, 240, 470, 4, 9)
        d.rounded_rectangle([404, t-6, 676, t+496], 24, outline=r.EMER, width=7)
    elif kind == "flat":
        tower(d, 330, t, 420, 480, 4, 5, {(2, 2)})
        d.rounded_rectangle([542, t+196, 643, t+284], 14, outline=r.EMER, width=7)
    elif kind == "score":  # the low winter sun; blue is the 21 December colour
        BL = (125, 200, 245); cy = t+400
        d.arc([140, cy-210, 940, cy+210], 180, 360, fill=BL, width=8); d.line([M, cy, W-M, cy], fill=OFF, width=6)
        d.ellipse([496, cy-254, 584, cy-166], fill=BL)
        f = r.MONO("SemiBold", 44); n = "21 DECEMBER"; tw = d.textlength(n, font=f) + 4*len(n)
        r.tracked(d, 540 - tw/2, cy-100, n, f, BL, 4)
    elif kind == "sun":
        cx, cy, R = 540, t+440, 400
        d.arc([cx-R, cy-R, cx+R, cy+R], 180, 360, fill=OFF, width=8)
        d.line([M, cy, W-M, cy], fill=OFF, width=6)
        for k in range(1, 8):
            a = math.pi * k / 8; x, y = cx - R*math.cos(a), cy - R*math.sin(a); q = 44 if k == 4 else 17
            d.ellipse([x-q, y-q, x+q, y+q], fill=SUN)
        tower(d, 470, t+200, 140, 240, 2, 5, {(0, 1)})
    elif kind == "areas":  # the six areas in CONTENT_RULES.md section 2
        for i, ls in enumerate((("NOIDA",), ("GURUGRAM",), ("GREATER", "NOIDA"), ("GREATER", "NOIDA WEST"), ("GHAZIABAD",), ("YAMUNA", "EXPRESSWAY"))):
            x, y = M + (i % 2)*456, t + (i // 2)*168
            d.rounded_rectangle([x, y, x+432, y+144], 20, fill=CARD)
            for k, h in enumerate((62, 92, 48)):
                d.rounded_rectangle([x+30+k*28, y+118-h, x+52+k*28, y+118], 5, fill=r.EMER if k == 1 else OFF)
            f = r.MONO("SemiBold", 34); ty = y + 72 - 22*len(ls)
            for l in ls: r.tracked(d, x+138, ty, l, f, r.ONNAVY, 3); ty += 44
    elif kind == "list":
        for i in range(4):
            y = t + 20 + i*118
            d.rounded_rectangle([170, y, 910, y+92], 20, fill=CARD, outline=r.EMER if i == 1 else None, width=6)
            d.rounded_rectangle([206, y+34, 206+[360, 440, 300, 400][i], y+58], 12, fill=r.EMER if i == 1 else OFF)
    elif kind == "free":
        d.rounded_rectangle([290, t, 790, t+480], 28, fill=r.WHITE)
        d.rounded_rectangle([336, t+50, 580, t+74], 12, fill=r.NAVY)
        for i, v in enumerate((60, 120, 185, 230, 190, 125, 70)):
            d.rounded_rectangle([340 + i*58, t+390-v, 380 + i*58, t+390], 8, fill=SUN)
        d.line([336, t+396, 744, t+396], fill=r.INK2, width=5)
    elif kind == "keys":
        for i, n in enumerate(("NEW", "RESALE", "RENTED")):
            x = 120 + i*290; tower(d, x, t+60, 260, 340, 3, 5, {(i, 2)})
            f = r.MONO("SemiBold", 32); tw = d.textlength(n, font=f) + 3*len(n)
            r.tracked(d, x + 130 - tw/2, t+424, n, f, r.ONNAVY_M, 3)
    elif kind == "out":
        for i, n in enumerate(("TREES", "TEMPORARY STRUCTURES", "NOT YET SANCTIONED")):
            y = t + 40 + i*145
            d.rounded_rectangle([170, y, 910, y+112], 20, fill=CARD)
            f = r.MONO("SemiBold", 36); r.tracked(d, 216, y+32, n, f, r.ONNAVY, 3)
            d.line([820, y+38, 856, y+74], fill=r.ONNAVY_M, width=7); d.line([856, y+38, 820, y+74], fill=r.ONNAVY_M, width=7)

def frame(name, kicker, kind, title, sub, i, n):
    im = base(); im.alpha_composite(r.diamond(52, r.ONNAVY), (M-6, 250)); d = ImageDraw.Draw(im)
    f = r.F("Bold", 34); d.text((M+54, 256), "APARTMENT", font=f, fill=r.WHITE)
    d.text((M+54+d.textlength("APARTMENT", font=f), 256), "IQ", font=f, fill=r.EMER)
    k = f"{kicker} · {i}/{n}"; fm = r.MONO("SemiBold", 28); tw = sum(d.textlength(c, font=fm)+2 for c in k)
    r.tracked(d, W-M-tw, 260, k, fm, r.ONNAVY_M, 2)
    art(d, kind); y = 1000; ft = r.F("ExtraBold", 84)
    for l in title:
        sp = r.spans(l, r.WHITE, r.EMER); assert r.text_w(d, sp, ft) <= W-2*M, l
        r.draw_line(d, M, y, sp, ft); y += 100
    y += 30; fs = r.F("Medium", 44)
    for p in sub:
        for l in r.wrap(d, p, fs, W-2*M): d.text((M, y), l, font=fs, fill=r.ONNAVY); y += 60
        y += 22
    assert y < H-320, (name, y)
    im.convert("RGB").save(f"{HERE}/{name}-{i}.jpg", quality=93); return im

def cover(name, kind):
    im = base(); d = ImageDraw.Draw(im); cx, cy = 540, 960
    if kind == "how":
        d.rounded_rectangle([cx-150, cy-230, cx+150, cy+230], 22, fill=r.EMER)
        for a in range(2):
            for b in range(3):
                x, y = cx-100+a*120, cy-175+b*130
                d.rounded_rectangle([x, y, x+80, y+80], 10, fill=SUN if (a, b) == (1, 1) else r.NAVY)
    elif kind == "areas":
        d.ellipse([cx-150, cy-220, cx+150, cy+80], fill=r.EMER); d.polygon([(cx-134, cy+0), (cx+134, cy+0), (cx, cy+230)], fill=r.EMER)
        d.ellipse([cx-58, cy-128, cx+58, cy-12], fill=r.NAVY)
    else:
        for k in range(12):
            a = math.pi*k/6; d.line([cx+175*math.cos(a), cy+175*math.sin(a), cx+235*math.cos(a), cy+235*math.sin(a)], fill=SUN, width=24)
        d.ellipse([cx-125, cy-125, cx+125, cy+125], fill=SUN)
    im.convert("RGB").save(f"{HERE}/{name}-cover.jpg", quality=93); return im

SETS = [
 ("how", "HOW IT WORKS", [
  ("tower", ["Pick your", "**tower.**"], ["Tell us your society or project at apartmentiq.in."]),
  ("flat", ["Pick your", "**flat.**"], ["Floor and flat number. Every flat has its own windows and its own neighbours."]),
  ("sun", ["Get your", "**sun report.**"], ["Hour by hour, season by season. How much direct sun your flat gets, and what blocks it."]),
  ("score", ["What is a", "**Sun Score?**"], ["The hours of direct sun your flat gets on 21 December, the shortest day of the year."])]),
 ("areas", "AREAS", [
  ("areas", ["Six areas", "**in NCR.**"], ["Not every society is modelled yet. Check yours at apartmentiq.in."]),
  ("list", ["Is your society", "**on the list?**"], ["Search the ready societies at apartmentiq.in.", "Not there, or elsewhere in NCR? Send us the name. We'll tell you honestly if we can model it."])]),
 ("free", "FREE REPORT", [
  ("free", ["Your sun report", "**is free.**"], ["Free during pre-launch. Most reports are ready within 48 hours."]),
  ("keys", ["Buying or", "**renting.**"], ["New, resale or rented. The sun works the same way."]),
  ("out", ["What we", "**leave out.**"], ["Trees, temporary structures and buildings not yet sanctioned."]),
  ("tower", ["Ask for", "**yours.**"], ["Tap the link in our profile and tell us your society."])])]
rows = []
for name, kick, fr in SETS:
    rows.append([cover(name, name)] + [frame(name, kick, *f, i, len(fr)) for i, f in enumerate(fr, 1)])
tw, th, g = 324, 576, 24
sheet = Image.new("RGB", (5*(tw+g)+g, 3*(th+g)+g), (226, 232, 240))
for y, row in enumerate(rows):
    for x, im in enumerate(row): sheet.paste(im.convert("RGB").resize((tw, th), Image.LANCZOS), (g+x*(tw+g), g+y*(th+g)))
sheet.save(f"{HERE}/contact.jpg", quality=92)
