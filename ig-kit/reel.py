#!/usr/bin/env python3
"""reel.py: build an ApartmentIQ reel from clips + spec.json. This is the method used for
the first reel ("March vs December", 2026-11-27), turned into a script.

USE
  python3 -I ig-kit/reel.py instagram/<date>-<slug>/spec.json instagram/<date>-<slug>
Needs ffmpeg. Reads the clips named in the spec (paths relative to the spec's folder).
Writes reel.mp4 (1080x1920, 24 fps, H.264 + AAC), contact.jpg (one frame per caption at
phone width) and build.json. LOOK AT contact.jpg before pushing.

HOW IT IS BUILT, AND WHY
- Clips from Google Flow are 24 fps, so the reel is 24 fps. Converting to 30 makes slow
  camera moves judder.
- One encoded file per scene with identical settings, joined with ffmpeg's concat
  demuxer and "-c copy". A caption change then re-renders one scene, not the film.
- Captions are drawn by this script, never by the video model: AI footage cannot spell.
  Each scene gets a soft navy band behind its caption only, so the picture stays clean
  and Flow's own watermark (bottom right) is never covered. Never crop or cover it.
- Scene lengths must be multiples of 12 frames (0.5 s) so every cut lands on the music's
  beat (120 bpm).
- Caption on screen from frame 1 of scene 1 (the hook). Later captions fade in 0.12 s
  after the cut and slide up 26 px.
- Sound = an original music bed made in code (no licence needed) + each clip's own room
  sound underneath, normalised to about -15 LUFS.

SPEC (reel)
  {"format": "reel", "ai_footage": true, "publish_date": "...", "slug": "...",
   "scenes": [
     {"clip": "clips/s1.mp4", "in": 0.5, "frames": 72, "position": "top"|"low",
      "chip": "SITE VISIT · MARCH · 11 AM", "lines": ["You saw the flat", "in **March.**"],
      "sub": null, "size": 96, "mark": false, "mood": "bright"|"dark"|"build"|"warm",
      "ambience_db": 10, "then": {"at": 3.3, "chip": ..., "lines": [...], "sub": ...}}],
   "end": {"title": ["See the sun your flat", "**actually gets.**"],
           "cta": "Free report during pre-launch", "cities": "NOIDA · GURUGRAM",
           "url": "apartmentiq.in",
           "footnote": ["Scenes are illustrative.", "Report numbers come from our 3D sun model."]},
   "end_seconds": 5, "sources": [...]}
"position": "top" when the subject or the light you want seen is in the lower half.
"then" swaps to a second caption inside the same scene (used for a two-part sentence).
"say": up to 2 speech bubbles in a scene. Each pops in at "at" seconds and stays to the cut:
  [{"who": "Dhoop", "text": "Where is my sun?", "at": 0.9, "tip": [330, 1290], "box": [340, 1185]}]
  tip = the speaker's head, box = the bubble's centre, in pixels of the 1080x1920 frame. Find them by
  pulling a frame at that moment and looking: the animals move. 6 words at most. Keep bubbles below
  y 590 when the caption is at the top, and out of the bottom right corner (Flow's mark).

STILL REELS (2026-12-13): the 0-credit fallback when Flow credits run out. Rule: CONTENT_RULES.md section 9.
A scene may take one of these in place of "clip". Both need "position": "top".
"still": "<name>"   a picture from ig-kit/cast/ (cast.json), shown whole as a card (912x684 at y 640), never
                    cropped or covered. Its "say" uses the picture's fractions from cast.json, as on a carousel:
                    {"who": "Dhoop", "text": "Not in here.", "at": 2.3, "tip": [0.45, 0.72], "box": [0.23, 0.62]}
                    A bubble must stay on the picture and off the picture's Flow mark (bottom right).
"diagram": {"type": "noon_angle", "place": "noida", "dates": ["2026-12-21", "2026-06-21"],
            "labels": ["21 DEC · 38.0°", "21 JUN · 84.9°"]}
                    the noon sun's angle above the southern horizon, drawn to scale. The first date's sun climbs
                    to its angle; the others appear as dashed rays for comparison. Each label must read exactly
                    "<day> <MON> · <noon_altitude_deg, 1 decimal>°" as sun_facts.py prints it, or the build
                    stops. The labels are also checked by lint_aiq.py against spec.sources. No speech here.
A still or diagram scene has no room sound; the music bed carries it.

FULL-SCREEN PICTURES (2026-12-20): the reel format Rajat passed on 19 Dec 2026. Rule: CONTENT_RULES.md section 11.
"picture": "pictures/<name>.jpg"   in place of "clip": one 9:16 picture from the post's folder, shown whole and
                    full screen for the length of the scene. It is scaled to 1080x1920, never cropped, with one
                    exception: a 768x1376 Flow still loses its top 11 rows (PIC_TRIM_TOP). The build
                    stops if the picture is not 9:16, is under 720 px wide, or is missing. The cut is a hard cut,
                    as with a Flow clip, and there is no room sound. "say" is in pixels of the 1080x1920 frame,
                    as for a clip; "say_px" sets the bubble size (the 19 Dec reels use 36 to 46).
"picture_then": {"at": 1.0, "picture": "pictures/<other>.jpg", "mood": "dark"}   THE VANISH CUT (2026-12-29), on a
                    picture scene only: a hard cut to a second picture inside the scene. "at" falls on the half-second
                    beat. "mood" (optional) changes the music on the cut. Make the second picture from the first with
                    Flow's Edit, so the two line up. Rule: CONTENT_RULES.md lesson 28.
"lines_from_s": 1.5  from scene 2 on only: the words wait, 2 seconds at the latest. Refused in scene 1, where the hook is on
                    screen from the first frame (Rajat, 2 Jan 2027). From scene 2 on
                    a picture scene may hold its words with no swap (the cut is what happens): use it when the caption
                    band would hide what the picture has to show.
"end": {..., "picture": "pictures/end.jpg",
        "share": {"who": "Batra Uncle", "text": "Send this to the friend whose washing never dries.",
                  "tip": [438, 964], "box": [399, 861]}, "pop_at": 1.8}
                    the end card drawn on a full-screen picture: navy at the top fading into the picture, with the
                    mark, "title" (2 lines at most), "cta", "url" and "footnote" (2 lines at most). The share corner
                    is one white bubble with no name on it, on 2 lines, that pops in at "pop_at" seconds (1.8 if
                    left out). tip = the speaker's head, box = the bubble's centre, in frame pixels. Put a line
                    break in "text" with \n to choose it yourself. The build writes end.png and end-share.png
                    next to the reel. It stops if the bubble covers the card's words or runs off the frame.
                    A spec may still give a finished card as "img" and "img_pop" (the 19 Dec reels do), not both.
"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import F, MONO, diamond, spans, text_w, draw_line, bubble, cast_image, CAST, NAVY, EMER, ACCENT, WHITE, ONNAVY, ONNAVY_M, LINE, TONE  # noqa: E402
import sun_facts  # noqa: E402
import datetime as dt  # noqa: E402

W, H, FPS = 1080, 1920, 24
TOP, LOW = 400, 1350
CARD_X, CARD_Y, CARD_W, CARD_H = 84, 640, 912, 684  # still and diagram scenes (2026-12-13)
SAY_CARD = 40  # bubble size on a still card
MONTHS = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()
ENC = ["-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", str(FPS),
       "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-an"]


def sh(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("ffmpeg failed:\n" + " ".join(cmd[:12]) + " ...\n" + r.stderr[-1500:])


# ---------- caption layers ----------
def scrim(cy, half, strength):
    g = Image.new("L", (1, H), 0); px = g.load()
    for y in range(H):
        t = abs(y - cy) / half
        if t < 1:
            px[0, y] = int(strength * (0.5 + 0.5 * math.cos(math.pi * t)) ** 0.9)
    im = Image.new("RGBA", (W, H), NAVY + (0,)); im.putalpha(g.resize((W, H)))
    return im


def chip(im, text, cy, mark):
    d = ImageDraw.Draw(im); f = MONO("SemiBold", 35); tr = 3.4
    tw = sum(d.textlength(c, font=f) + tr for c in text) - tr
    lead = 48 if mark else 32
    w = tw + 34 + lead + 12; x0 = (W - w) / 2; h = 70
    d.rounded_rectangle([x0, cy - h / 2, x0 + w, cy + h / 2], radius=h / 2, fill=NAVY + (235,), outline=(255, 255, 255, 46), width=2)
    if mark:
        im.alpha_composite(diamond(40, ONNAVY), (int(x0 + 18), int(cy - 20)))
    else:
        d.ellipse([x0 + 24, cy - 8, x0 + 40, cy + 8], fill=EMER)
    x = x0 + 18 + lead
    for ch in text:
        d.text((x, cy - 24), ch, font=f, fill=ONNAVY); x += d.textlength(ch, font=f) + tr


def caption(c, cy):
    size = c.get("size", 88); f = F("ExtraBold", size); lh = int(size * 1.12)
    lines = [spans(l, WHITE, EMER) for l in c["lines"]]
    total = len(lines) * lh + (70 if c.get("sub") else 0); y0 = cy - total // 2
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); shd = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im); ds = ImageDraw.Draw(shd)
    for i, sp in enumerate(lines):
        w = text_w(d, sp, f)
        assert w <= 960, f"caption line too wide ({int(w)} px > 960) at size {size}: {c['lines'][i]!r}"
        draw_line(ds, (W - w) / 2, y0 + i * lh + 4, [(t, (4, 12, 22, 190)) for t, _ in sp], f)
    im = Image.alpha_composite(shd.filter(ImageFilter.GaussianBlur(10)), im); d = ImageDraw.Draw(im)
    for i, sp in enumerate(lines):
        draw_line(d, (W - text_w(d, sp, f)) / 2, y0 + i * lh, sp, f)
    if c.get("sub"):
        fs = F("SemiBold", 40); w = d.textlength(c["sub"], font=fs)
        assert w <= 960, f"sub line too wide: {c['sub']!r}"
        d.text(((W - w) / 2, y0 + len(lines) * lh + 22), c["sub"], font=fs, fill=ONNAVY)
    if c.get("chip"):
        chip(im, c["chip"], y0 - 70, c.get("mark", False))
    return im


def end_card(e):
    im = Image.new("RGBA", (W, H), NAVY + (255,))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([140, 300, 940, 1100], fill=ACCENT + (70,))
    im = Image.alpha_composite(im, glow.filter(ImageFilter.GaussianBlur(190)))
    im.alpha_composite(diamond(190, ONNAVY), ((W - 190) // 2, 430)); d = ImageDraw.Draw(im)

    def centre(y, sp, font, tr=0.0):
        w = sum(d.textlength(ch, font=font) + tr for t, _ in sp for ch in t) - tr
        x = (W - w) / 2
        for t, col in sp:
            for ch in t:
                d.text((x, y), ch, font=font, fill=col); x += d.textlength(ch, font=font) + tr
    centre(660, [("APARTMENT", WHITE), ("IQ", EMER)], F("Bold", 96), -1.9)
    centre(782, [("APARTMENT INTELLIGENCE", ONNAVY_M)], MONO("Medium", 30), 4.8)
    for i, l in enumerate(e["title"]):
        centre(930 + i * 86, spans(l, WHITE, EMER), F("ExtraBold", 74))
    fp = F("Bold", 42); t = e.get("cta", "Free report during pre-launch"); w = d.textlength(t, font=fp)
    d.rounded_rectangle([(W - w) / 2 - 44, 1180, (W + w) / 2 + 44, 1272], radius=46, fill=ACCENT)
    d.text(((W - w) / 2, 1200), t, font=fp, fill=WHITE)
    centre(1318, [(e.get("cities", "NOIDA · GURUGRAM"), ONNAVY)], MONO("SemiBold", 34), 5)
    centre(1412, [(e.get("url", "apartmentiq.in"), WHITE)], F("ExtraBold", 84))
    for i, t in enumerate(e.get("footnote", [])):
        centre(1560 + i * 42, [(t, ONNAVY_M)], F("Medium", 30))
    return im.convert("RGB")


# ---------- picture ----------
def still(idx, dur):
    return f"[{idx}:v]format=rgba,loop=loop=-1:size=1:start=0,setpts=N/({FPS}*TB),trim=duration={dur}"



# ---------- full-screen pictures (2026-12-20): the format Rajat passed on 19 Dec 2026 ----------
PIC_MIN_W = 720  # Flow's 9:16 stills are 756 x 1344 or, seen on 27 Dec 2026, 768 x 1376
# 768 x 1376 is 0.8% too tall for 9:16. Rajat, 27 Dec 2026: "Yea", to trimming 11 rows off the top of this size only.
# The top is plain ceiling; Flow's mark is at the bottom right. Any other size that is not 9:16 is still refused.
PIC_TRIM_TOP = {(768, 1376): 11}
INK = (11, 31, 51)
# How much navy lies over the end card's picture, by row. Measured on 20 Dec 2026 from the end card of
# instagram/2026-12-29-batra-uncle-washing/ (Rajat, 19 Dec 2026: "Nice. Schedule it").
END_FADE = [(0, 1.0), (560, 0.987), (620, 0.973), (680, 0.929), (770, 0.857), (800, 0.804), (1010, 0.0)]


def picture(src_dir, rel, where):
    """A 9:16 picture from the post's folder, whole, at 1080x1920. Never cropped (but see PIC_TRIM_TOP), never stretched."""
    parts = str(rel).replace("\\", "/").split("/")
    assert not os.path.isabs(rel) and ".." not in parts, f"{where}: picture {rel!r} must be inside the post's folder"
    path = os.path.join(src_dir, rel)
    assert os.path.isfile(path), f"{where}: picture not found: {rel}"
    im = Image.open(path).convert("RGB")
    if im.size in PIC_TRIM_TOP:
        im = im.crop((0, PIC_TRIM_TOP[im.size], im.width, im.height))
    w, h = im.size
    assert abs(w * 16 - h * 9) <= 0.005 * h * 9, (f"{where}: picture {rel} is {w}x{h}, not 9:16. Make it again at 9:16: "
                                                  "the kit never crops or stretches a picture")
    assert w >= PIC_MIN_W, f"{where}: picture {rel} is too small ({w}x{h}): it must be {PIC_MIN_W} px wide or more"
    return im.resize((W, H), Image.LANCZOS)


def share_lines(d, text, font, width):
    """The share line on 2 lines of about equal width (or as the writer broke it with a line break)."""
    if "\n" in text:
        lines = [l.strip() for l in text.split("\n") if l.strip()]
    else:
        words = text.split()
        cuts = [(" ".join(words[:i]), " ".join(words[i:])) for i in range(1, len(words))]
        lines = list(min(cuts, key=lambda c: abs(d.textlength(c[0], font=font) - d.textlength(c[1], font=font)))) if cuts else [text]
    assert 1 <= len(lines) <= 2, f"end card: the share line takes 2 lines at most: {text!r}"
    for l in lines:
        assert d.textlength(l, font=font) <= width, f"end card: share line too long to fit: {l!r}"
    return lines


def share_bubble(im, text, tip, box, floor):
    """The share corner: a white bubble with no name on it. floor = the lowest row the card's words reach."""
    d = ImageDraw.Draw(im); size = 44; f = F("Bold", size); lh, px, py = 54, 33, 17
    lines = share_lines(d, text, f, W - 2 * 40 - 2 * px)
    w = max(d.textlength(l, font=f) for l in lines) + 2 * px; h = len(lines) * lh + 2 * py
    x0 = box[0] - w / 2; y0 = box[1] - h / 2; x1 = x0 + w; y1 = y0 + h
    assert y0 >= floor + 16, f"end card: the share line {text!r} covers the end card's words: move its box down (its top is at {int(y0)}, the words end at {int(floor)})"
    assert x0 >= 40 and x1 <= W - 40 and y1 <= H - 40, f"end card: the share line {text!r} runs off the frame: move its box"
    assert x1 < 840 or y1 < 1640, f"end card: the share line {text!r} covers Flow's mark at the bottom right: move its box"
    assert tip[1] > y1 + 12 or tip[1] < y0 - 12, f"end card: the share line's tip must sit below or above its box, on the speaker's head"
    cx = min(max(tip[0], x0 + 60), x1 - 60); edge = y1 - 2 if tip[1] > y1 else y0 + 2
    sh_ = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh_).rounded_rectangle([x0, y0 + 6, x1, y1 + 6], radius=32, fill=(4, 12, 22, 120))
    im.alpha_composite(sh_.filter(ImageFilter.GaussianBlur(12)))
    d = ImageDraw.Draw(im)
    d.polygon([(cx - 22, edge), (cx + 22, edge), tuple(tip)], fill=WHITE)
    d.rounded_rectangle([x0, y0, x1, y1], radius=32, fill=WHITE)
    for i, l in enumerate(lines):
        d.text((box[0] - d.textlength(l, font=f) / 2, y0 + py - 4 + i * lh), l, font=f, fill=INK)
    return (x0, y0, x1, y1)


def end_on_picture(e, src_dir):
    """The end card drawn on a full-screen picture. Returns (the card, the card with its share corner or None)."""
    pic = picture(src_dir, e["picture"], "end card").convert("RGBA")
    a = np.interp(np.arange(H), [p[0] for p in END_FADE], [p[1] for p in END_FADE])
    navy = Image.new("RGBA", (W, H), NAVY + (255,))
    navy.putalpha(Image.fromarray(np.repeat((a * 255).round().astype(np.uint8)[:, None], W, axis=1), "L"))
    im = Image.alpha_composite(pic, navy); d = ImageDraw.Draw(im)

    def centre(y, sp, font, tr=0.0, x=None):
        w = sum(d.textlength(ch, font=font) + tr for t, _ in sp for ch in t) - tr
        x = (W - w) / 2 if x is None else x
        for t, col in sp:
            for ch in t:
                d.text((x, y), ch, font=font, fill=col); x += d.textlength(ch, font=font) + tr
        return w
    im.alpha_composite(diamond(52, ONNAVY), (319, 271)); d = ImageDraw.Draw(im)
    centre(266, [("APARTMENT", WHITE), ("IQ", EMER)], F("Bold", 50), -0.8, x=394)
    title = e["title"]; assert 1 <= len(title) <= 2, "end card on a picture: the title takes 1 or 2 lines"
    ft = F("ExtraBold", 78)
    for i, l in enumerate(title):
        sp = spans(l, WHITE, EMER)
        assert text_w(d, sp, ft) <= 960, f"end card: title line too wide: {l!r}"
        centre(350 + i * 88, sp, ft)
    fp = F("Bold", 42); t = e.get("cta", "Free report during pre-launch"); w = d.textlength(t, font=fp)
    assert w <= 860, f"end card: the button line is too wide: {t!r}"
    d.rounded_rectangle([(W - w) / 2 - 44, 552, (W + w) / 2 + 44, 638], radius=43, fill=ACCENT)
    d.text(((W - w) / 2, 569), t, font=fp, fill=WHITE)
    centre(656, [(e.get("url", "apartmentiq.in"), WHITE)], F("ExtraBold", 64))
    foot = e.get("footnote", []); assert len(foot) <= 2, "end card on a picture: 2 footnote lines at most"
    ff = F("Medium", 27)
    for i, t in enumerate(foot):
        assert d.textlength(t, font=ff) <= 1000, f"end card: footnote line too wide: {t!r}"
        centre(741 + i * 35, [(t, ONNAVY)], ff)
    floor = 766 + 35 * (len(foot) - 1) if foot else 730
    pop = None
    if e.get("share"):
        s = e["share"]
        assert s.get("who") in CAST, f"end card: the share line's speaker {s.get('who')!r} is not in the cast: {', '.join(CAST)}"
        assert s.get("text") and len(s["text"].split()) <= 12, f"end card: the share line takes 1 to 12 words: {s.get('text')!r}"
        pop = im.copy(); share_bubble(pop, s["text"], tuple(s["tip"]), tuple(s["box"]), floor)
        pop = pop.convert("RGB")
    return im.convert("RGB"), pop


# ---------- still reels (2026-12-13): a cast picture or a sun diagram in place of a Flow clip ----------
def check_base(k, sc, src_dir=None):
    """Refuse a bad still or diagram scene before anything is built. Returns the diagram's angles, if any."""
    kinds = [x for x in ("clip", "still", "diagram", "picture") if x in sc]
    swap, late = sc.get("picture_then"), sc.get("lines_from_s")  # 2026-12-29: the vanish cut
    assert not swap or "picture" in sc, f"scene {k + 1}: only a picture scene takes picture_then"
    if swap:
        picture(src_dir, swap["picture"], f"scene {k + 1}, picture_then")
        assert (swap["at"] * FPS) % 12 == 0, f"scene {k + 1}: picture_then must fall on the half-second beat, not at {swap['at']} s"
        assert 0.5 <= swap["at"] <= sc["frames"] / FPS - 1, f"scene {k + 1}: picture_then needs 0.5 s before it and 1 s after it"
    if late is not None:
        assert k, "scene 1: the hook must be on screen from the first frame (Rajat, 2 Jan 2027): take lines_from_s out"
        assert swap or (k and "picture" in sc), f"scene {k + 1}: lines_from_s holds the words back, but nothing happens before it. Give the scene a picture_then"
        assert not swap or late > swap["at"], f"scene {k + 1}: the words must land after the picture changes ({swap and swap['at']} s), not at {late} s"
        assert late <= 2.0, f"scene {k + 1}: the words land 2 seconds at the latest, not at {late} s"
    assert len(kinds) == 1, f"scene {k + 1}: give exactly one of clip, still, diagram or picture (it has {kinds or 'none'})"
    if kinds[0] == "clip":
        return None
    if kinds[0] == "picture":  # 2026-12-20: a full-screen picture; stops here if it is missing, small or not 9:16
        picture(src_dir, sc["picture"], f"scene {k + 1}")
        return None
    assert sc.get("position") == "top", f"scene {k + 1}: a still or diagram scene needs its caption at the top (\"position\": \"top\")"
    if kinds[0] == "still":
        cast_image(sc["still"])  # stops if the name is not in cast.json
        keep = (CARD_W * 0.80, CARD_H * 0.74, CARD_W, CARD_H)  # the picture's own Flow mark, as on a carousel
        for b in sc.get("say", []):
            layer = Image.new("RGBA", (CARD_W, CARD_H), (0, 0, 0, 0))
            bubble(layer, b["who"], b["text"], (b["tip"][0] * CARD_W, b["tip"][1] * CARD_H),
                   (b["box"][0] * CARD_W, b["box"][1] * CARD_H), SAY_CARD, keep_out=keep)
        return None
    dg = sc["diagram"]
    assert dg.get("type") == "noon_angle", f"scene {k + 1}: unknown diagram type {dg.get('type')!r} (only noon_angle)"
    assert not sc.get("say"), f"scene {k + 1}: no speech on a diagram scene; the cast speaks on pictures"
    dates, labels = dg.get("dates", []), dg.get("labels", [])
    assert 1 <= len(dates) <= 2 and len(labels) == len(dates), f"scene {k + 1}: a noon_angle diagram takes 1 or 2 dates, one label each"
    angles = []
    for d, lab in zip(dates, labels):
        day = dt.date.fromisoformat(d)
        alt = sun_facts.facts(dg["place"], day)["noon_altitude_deg"]
        want = f"{day.day} {MONTHS[day.month - 1]} · {alt:.1f}°"
        assert lab == want, f"TYPED NUMBER: diagram label {lab!r} but sun_facts.py --place {dg['place']} --date {d} gives {want!r}"
        angles.append((alt, lab, day.month))
    return angles


def card_bg():
    im = Image.new("RGBA", (W, H), NAVY + (255,))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([W - 620, -260, W + 260, 620], fill=ACCENT + (64,))
    return Image.alpha_composite(im, glow.filter(ImageFilter.GaussianBlur(160)))


def tone(month):
    return TONE["winter"] if month in (11, 12, 1, 2) else TONE["summer"] if month in (4, 5, 6, 7, 8) else NAVY


def make_base(k, sc, work, first, angles, src_dir=None):
    """Write the scene's picture as a silent clip in place of a Flow clip. Returns its path."""
    frames = sc["frames"]; out = f"{work}/base{k}.mp4"
    if "picture" in sc:  # the whole picture, full screen; a hard cut, as with a Flow clip
        picture(src_dir, sc["picture"], f"scene {k + 1}").save(f"{work}/base{k}.png")
        if sc.get("picture_then"):
            picture(src_dir, sc["picture_then"]["picture"], f"scene {k + 1}").save(f"{work}/base{k}b.png"); n1 = int(sc["picture_then"]["at"] * FPS)
            sh(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-i", f"{work}/base{k}.png", "-loop", "1", "-framerate", str(FPS), "-i", f"{work}/base{k}b.png",
                "-filter_complex", f"[0:v]trim=end_frame={n1}[a];[1:v]trim=end_frame={frames - n1},setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1,scale=out_color_matrix=bt709:out_range=tv[o]",
                "-map", "[o]", "-frames:v", str(frames)] + ENC + [out])
            return out
        sh(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-i", f"{work}/base{k}.png",
            "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-frames:v", str(frames)] + ENC + [out])
        return out
    fade = [] if first else ["-vf", "fade=t=in:st=0:d=0.3:color=0x0b1f33"]
    if "still" in sc:
        im = card_bg(); pic = cast_image(sc["still"]).resize((CARD_W, CARD_H), Image.LANCZOS)
        mask = Image.new("L", (CARD_W, CARD_H), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, CARD_W - 1, CARD_H - 1], radius=24, fill=255)
        im.paste(pic, (CARD_X, CARD_Y), mask)  # the whole picture: never cropped, never covered
        ImageDraw.Draw(im).rounded_rectangle([CARD_X, CARD_Y, CARD_X + CARD_W - 1, CARD_Y + CARD_H - 1], radius=24,
                                             outline=(255, 255, 255, 46), width=2)
        im.convert("RGB").save(f"{work}/base{k}.png")
        sh(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-i", f"{work}/base{k}.png"] + fade
           + ["-frames:v", str(frames)] + ENC + [out])
        return out
    # noon_angle diagram, drawn at 2x and scaled down so the lines are smooth
    S = 2; pw, ph = CARD_W * S, CARD_H * S
    ox, oy, R = 150 * S, 560 * S, 470 * S
    fm = MONO("SemiBold", 32 * S); fs = MONO("SemiBold", 28 * S)
    panel = Image.new("RGB", (pw, ph), (255, 255, 255)); d = ImageDraw.Draw(panel)
    d.line([(60 * S, oy), (852 * S, oy)], fill=NAVY, width=4 * S)
    d.text((852 * S - d.textlength("SOUTH", font=fs), oy + 24 * S), "SOUTH", font=fs, fill=(71, 85, 105))
    pt = lambda a, r: (ox + r * math.cos(math.radians(a)), oy - r * math.sin(math.radians(a)))
    main_alt, main_lab, main_m = angles[0]; mc = tone(main_m)
    # label boxes, checked once: on the panel and apart from each other
    p = pt(main_alt, R); main_box = d.textbbox((p[0] + 40 * S, p[1] + 50 * S), main_lab, font=fm)
    others = []
    for alt, lab, m in angles[1:]:
        q = pt(alt, R - 120 * S); others.append((alt, lab, tone(m), q, d.textbbox((q[0] + 24 * S, q[1] - 4 * S), lab, font=fm)))
    boxes = [main_box] + [o[4] for o in others]
    for bx in boxes:
        assert bx[0] >= 16 * S and bx[2] <= pw - 16 * S and bx[1] >= 16 * S and bx[3] <= ph - 16 * S, f"scene {k + 1}: diagram label runs off the panel"
    if len(boxes) == 2:
        a, b = boxes
        assert a[2] < b[0] or b[2] < a[0] or a[3] < b[1] or b[3] < a[1], f"scene {k + 1}: diagram labels overlap"
    rise0, rise1 = 0.5, 2.7   # the sun climbs between these seconds
    pipe = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                             "-r", str(FPS), "-i", "-"] + fade + ["-frames:v", str(frames)] + ENC + [out], stdin=subprocess.PIPE)
    bg = card_bg().convert("RGB")
    pmask = Image.new("L", (CARD_W, CARD_H), 0)
    ImageDraw.Draw(pmask).rounded_rectangle([0, 0, CARD_W - 1, CARD_H - 1], radius=28, fill=255)
    for f in range(frames):
        t = f / FPS; u = min(1, max(0, (t - rise0) / (rise1 - rise0))); u = u * u * (3 - 2 * u)
        a = main_alt * u; im = panel.copy(); d = ImageDraw.Draw(im)
        show_rest = t >= rise1 + 0.2
        if show_rest:
            for alt, lab, col, q, bx in others:
                n = 14; L = math.hypot(q[0] - ox, q[1] - oy)
                for i in range(0, int(L / (n * S)), 2):  # dashed ray
                    s0, s1 = i * n * S / L, min(1, (i + 1) * n * S / L)
                    d.line([(ox + (q[0] - ox) * s0, oy + (q[1] - oy) * s0), (ox + (q[0] - ox) * s1, oy + (q[1] - oy) * s1)], fill=col, width=5 * S)
                d.text((bx[0], bx[1] - (d.textbbox((0, 0), lab, font=fm)[1])), lab, font=fm, fill=col)
        e = pt(a, R - 34 * S); d.line([(ox, oy), e], fill=mc, width=7 * S)
        d.arc([ox - 110 * S, oy - 110 * S, ox + 110 * S, oy + 110 * S], -a, 0, fill=mc, width=4 * S)
        sx, sy = pt(a, R); r = 28 * S
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(245, 158, 11), outline=(255, 255, 255), width=6 * S)
        d.ellipse([ox - 9 * S, oy - 9 * S, ox + 9 * S, oy + 9 * S], fill=NAVY)
        if t >= rise1:
            d.text((main_box[0], main_box[1] - d.textbbox((0, 0), main_lab, font=fm)[1]), main_lab, font=fm, fill=mc)
        fr = bg.copy(); fr.paste(im.resize((CARD_W, CARD_H), Image.LANCZOS), (CARD_X, CARD_Y), pmask)
        pipe.stdin.write(fr.tobytes())
    pipe.stdin.close()
    assert pipe.wait() == 0, f"scene {k + 1}: ffmpeg failed while writing the diagram"
    return out

def build_scene(k, sc, src_dir, work, first, last):
    frames = sc["frames"]; dur = frames / FPS
    assert frames % 12 == 0, f"scene {k + 1}: frames must be a multiple of 12 (0.5 s) so cuts land on the beat"
    top = sc.get("position", "low") == "top"; cy = TOP if top else LOW
    (scrim(cy - 20, 400, 150) if top else scrim(cy, 360, 176)).save(f"{work}/scrim{k}.png")
    t0 = sc.get("lines_from_s", None if first else 0.12)  # the vanish cut holds the words, and the band behind them, back
    band = f",fade=t=in:st={t0}:d=0.28:alpha=1" if "lines_from_s" in sc else ""
    caps = [(sc, t0, None)]
    if sc.get("then"):
        t = sc["then"]["at"]; caps = [(sc, t0, t - 0.3), (sc["then"], t, None)]
    clip = sc["_base"] if "_base" in sc else os.path.join(src_dir, sc["clip"])
    inputs = ["-ss", str(0 if "_base" in sc else sc.get("in", 0)), "-i", clip, "-framerate", str(FPS), "-i", f"{work}/scrim{k}.png"]
    g = [f"[0:v]fps={FPS},scale={W}:{H}:flags=lanczos,setsar=1,format=yuv420p[v0]", still(1, dur) + band + "[sc]", "[v0][sc]overlay=format=auto[v1]"]
    lastv = "v1"
    for i, (c, t_in, t_out) in enumerate(caps):
        caption(c, cy).save(f"{work}/cap{k}_{i}.png")
        inputs += ["-framerate", str(FPS), "-i", f"{work}/cap{k}_{i}.png"]
        f = still(2 + i, dur)
        if t_in is not None:
            f += f",fade=t=in:st={t_in}:d=0.28:alpha=1"
        if t_out is not None:
            f += f",fade=t=out:st={t_out}:d=0.22:alpha=1"
        g.append(f + f"[c{i}]")
        y = "0" if t_in is None else f"if(lt(t,{t_in}),26,if(lt(t,{t_in + 0.28}),26*(1-(t-{t_in})/0.28),0))"
        g.append(f"[{lastv}][c{i}]overlay=x=0:y='{y}':format=auto[v{2 + i}]"); lastv = f"v{2 + i}"
    # speech bubbles (2026-11-28): each pops in at its "at" time and stays to the end of the scene
    says = sc.get("say", [])
    assert len(says) <= 2, f"scene {k + 1}: 2 speech bubbles at most"
    for j, b in enumerate(says):
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        if "still" in sc:  # picture fractions from cast.json, onto the card; the picture's own Flow mark stays clear
            x0, y0, x1, y1 = bubble(layer, b["who"], b["text"], (CARD_X + b["tip"][0] * CARD_W, CARD_Y + b["tip"][1] * CARD_H),
                                    (CARD_X + b["box"][0] * CARD_W, CARD_Y + b["box"][1] * CARD_H), SAY_CARD,
                                    keep_out=(CARD_X + CARD_W * 0.80, CARD_Y + CARD_H * 0.74, CARD_X + CARD_W, CARD_Y + CARD_H))
        else:
            x0, y0, x1, y1 = bubble(layer, b["who"], b["text"], tuple(b["tip"]), tuple(b["box"]), sc.get("say_px", 52), keep_out=(840, 1640, W, H))
        if top:
            assert y0 > 590, f"scene {k + 1}: speech bubble {b['text']!r} sits in the caption band at the top: move its box down"
        assert 0.2 <= b["at"] <= dur - 1.2, f"scene {k + 1}: speech bubble {b['text']!r} needs at least 1.2 s on screen"
        layer.save(f"{work}/say{k}_{j}.png")
        idx = 2 + len(caps) + j
        inputs += ["-framerate", str(FPS), "-i", f"{work}/say{k}_{j}.png"]
        t = b["at"]
        g.append(still(idx, dur) + f",fade=t=in:st={t}:d=0.16:alpha=1[b{j}]")
        y = f"if(lt(t,{t}),18,if(lt(t,{t + 0.16}),18*(1-(t-{t})/0.16),0))"
        g.append(f"[{lastv}][b{j}]overlay=x=0:y='{y}':format=auto[w{j}]"); lastv = f"w{j}"
    tail = f"[{lastv}]format=yuv420p"
    if last:
        tail += f",fade=t=out:st={dur - 0.35}:d=0.35:color=0x0b1f33"
    g.append(tail + "[out]")
    out = f"{work}/s{k}.mp4"
    sh(["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", ";".join(g), "-map", "[out]", "-frames:v", str(frames)] + ENC + [out])
    return out


# ---------- music: an original bed, 120 bpm, cuts on the half-second grid ----------
SR = 48000
CHORDS = {"bright": [48, 55, 64, 67, 71, 74], "dark": [33, 45, 52, 57, 60], "build": [45, 52, 55, 60, 64],
          "warm": [36, 48, 55, 60, 64, 67], "end": [36, 48, 55, 64, 67, 71, 74]}
ARPS = {"bright": [72, 76, 79, 83, 84, 88, 91, 88], "dark": [57, None, None, None, 60, None, None, None],
        "build": [69, 72, 76, 79, 76, 72, 69, 72], "warm": [76, 79, 84, 83, 79, 81, 84, 88], "end": [84, 79, 86, None, 88, 91, 96, None]}


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def pluck(m, dur=1.6):
    t = np.arange(int(dur * SR)) / SR; f = hz(m); s = np.zeros_like(t)
    for k in range(1, 9):
        if f * k > 9000:
            break
        s += 1 / k ** 1.6 * np.sin(2 * np.pi * f * k * t) * np.exp(-t * (2.2 + 1.3 * k))
    return s * np.minimum(1, t / 0.004)


def pad(notes, dur, rng):
    n = int((dur + 0.9) * SR); t = np.arange(n) / SR; l = np.zeros(n); r = np.zeros(n)
    for m in notes:
        for det, side in ((-0.0035, -1), (0.0035, 1), (0.0, 0)):
            ph = rng.uniform(0, 6.28); s = sum(0.55 ** (k - 1) / k * np.sin(2 * np.pi * hz(m) * (1 + det) * k * t + ph * k) for k in range(1, 6) if hz(m) * k < 5000)
            if side <= 0: l += s
            if side >= 0: r += s
    env = np.minimum(1, t / 0.3) * np.minimum(1, np.maximum(0, (dur + 0.9 - t) / 0.9)) / len(notes)
    return l * env, r * env


def thump(deep):
    t = np.arange(int((2.0 if deep else 0.35) * SR)) / SR
    f = (38 + 48 * np.exp(-t * 9)) if deep else (46 + 70 * np.exp(-t * 28))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * (2.2 if deep else 11))


def music(scenes, end_s, path):
    rng = np.random.default_rng(7); total = sum(s["frames"] for s in scenes) / FPS + end_s
    n = int(total * SR); L = np.zeros(n); R = np.zeros(n)

    def add(sig, t0, gain, pan=0.0):
        i = int(t0 * SR)
        if i < n:
            m = min(len(sig), n - i)
            L[i:i + m] += gain * math.sqrt(0.5 * (1 - pan)) * sig[:m]; R[i:i + m] += gain * math.sqrt(0.5 * (1 + pan)) * sig[:m]
    t0 = 0.0
    parts = []
    for s in scenes:
        d = s["frames"] / FPS; sw = s.get("picture_then") or {}
        parts += [(s.get("mood", "build"), sw["at"]), (sw["mood"], d - sw["at"])] if sw.get("mood") else [(s.get("mood", "build"), d)]
    parts.append(("end", end_s))
    for idx, (mood, dur) in enumerate(parts):
        pl, pr = pad(CHORDS[mood], dur, rng); i = int(t0 * SR); m = min(len(pl), n - i)
        L[i:i + m] += 0.22 * pl[:m]; R[i:i + m] += 0.22 * pr[:m]
        if idx:
            add(thump(mood in ("dark", "warm")), t0, 0.5 if mood == "dark" else 0.32)
        add(pluck(CHORDS[mood][0], 2.5), t0, 0.3)
        for j in range(int(round(dur / 0.25))):
            note = ARPS[mood][j % 8]
            if note:
                add(pluck(note, 1.2), t0 + j * 0.25, 0.17 if mood != "dark" else 0.2, 0.45 * math.sin(j * 1.7))
        if mood in ("build", "warm"):
            for j in range(int(dur / 0.5)):
                add(thump(False), t0 + j * 0.5, 0.3)
        t0 += dur
    tt = np.arange(int(1.8 * SR)) / SR; ir = rng.standard_normal((2, len(tt))) * np.exp(-tt * 3.4)
    ir = sosfilt(butter(2, 5200, "low", fs=SR, output="sos"), ir, axis=1); ir /= np.sqrt((ir ** 2).sum(axis=1, keepdims=True))
    L = L + 0.3 * fftconvolve(L, ir[0])[:n]; R = R + 0.3 * fftconvolve(R, ir[1])[:n]
    hp = butter(2, 28, "high", fs=SR, output="sos"); L, R = sosfilt(hp, L), sosfilt(hp, R)
    t = np.arange(n) / SR; fade = np.minimum(1, np.maximum(0, (total - t) / 1.6)) ** 1.5 * np.minimum(1, t / 0.01)
    st = np.tanh(np.stack([L * fade, R * fade], axis=1) * 1.6) / 1.6; st = st / np.abs(st).max() * 0.89
    wavfile.write(path, SR, (st * 32767).astype(np.int16))
    return total


# ---------- main ----------
def main(spec_path, out_dir):
    spec = json.load(open(spec_path, encoding="utf-8")); src = os.path.dirname(os.path.abspath(spec_path))
    scenes = spec["scenes"]; end_s = spec.get("end_seconds", 5)
    work = os.path.join(out_dir, "_work"); os.makedirs(work, exist_ok=True)
    angles = [check_base(k, sc, src) for k, sc in enumerate(scenes)]  # every scene is checked before anything is built
    e = spec["end"]
    assert not (e.get("img") and e.get("picture")), 'end: give "picture" (the kit draws the card) or "img" (a finished card), not both'
    if e.get("picture"):  # 2026-12-20: the kit draws the end card and its share corner on a picture
        card, pop = end_on_picture(e, src)
        card.save(os.path.join(out_dir, "end.png")); (pop or card).save(os.path.join(out_dir, "end-share.png"))
        e = dict(e, img=os.path.join(os.path.abspath(out_dir), "end.png"), img_pop=os.path.join(os.path.abspath(out_dir), "end-share.png"),
                 pop_at=e.get("pop_at", 1.8))
    for k, sc in enumerate(scenes):
        if "clip" not in sc:
            sc["_base"] = make_base(k, sc, work, k == 0, angles[k], src)
    files = [build_scene(k, sc, src, work, k == 0, k == len(scenes) - 1) for k, sc in enumerate(scenes)]
    if e.get("img"):  # end card picture with a share corner that pops in
        sh(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-i", os.path.join(src, e["img"]), "-loop", "1", "-framerate", str(FPS), "-i", os.path.join(src, e["img_pop"]),
            "-filter_complex", f"[0:v][1:v]overlay=enable='gte(t,{e['pop_at']})',format=yuv420p,fade=t=in:st=0:d=0.35:color=0x0b1f33[out]", "-map", "[out]", "-frames:v", str(int(end_s * FPS))] + ENC + [f"{work}/end.mp4"])
    else:
        end_card(e).save(f"{work}/end.png")
        sh(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{work}/end.png", "-filter_complex",
            f"[0:v]format=yuv420p,loop=loop=-1:size=1:start=0,setpts=N/({FPS}*TB),trim=duration={end_s},fade=t=in:st=0:d=0.35:color=0x0b1f33[out]",
            "-map", "[out]", "-frames:v", str(int(end_s * FPS))] + ENC + [f"{work}/end.mp4"])
    open(f"{work}/list.txt", "w").write("".join(f"file '{os.path.abspath(f)}'\n" for f in files + [f"{work}/end.mp4"]))
    sh(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{work}/list.txt", "-c", "copy", f"{work}/picture.mp4"])
    total = music(scenes, end_s, f"{work}/music.wav")
    amb = []
    for k, sc in enumerate(scenes):
        d = sc["frames"] / FPS; o = f"{work}/amb{k}.wav"
        if "clip" not in sc:  # still and diagram scenes have no room sound
            sh(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-t", str(d), "-i", "anullsrc=r=48000:cl=stereo", "-c:a", "pcm_s16le", o])
            amb.append(o); continue
        sh(["ffmpeg", "-v", "error", "-y", "-ss", str(sc.get("in", 0)), "-t", str(d), "-i", os.path.join(src, sc["clip"]), "-vn", "-af",
            f"aresample=48000,volume={sc.get('ambience_db', 0)}dB,afade=t=in:d=0.04,afade=t=out:st={d - 0.06}:d=0.06,apad=whole_dur={d},atrim=duration={d}",
            "-ac", "2", "-c:a", "pcm_s16le", o]); amb.append(o)
    sh(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-t", str(end_s), "-i", "anullsrc=r=48000:cl=stereo", "-c:a", "pcm_s16le", f"{work}/ambend.wav"])
    open(f"{work}/amb.txt", "w").write("".join(f"file '{os.path.abspath(f)}'\n" for f in amb + [f"{work}/ambend.wav"]))
    sh(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{work}/amb.txt", "-c", "copy", f"{work}/amb.wav"])
    sh(["ffmpeg", "-v", "error", "-y", "-i", f"{work}/music.wav", "-i", f"{work}/amb.wav", "-filter_complex",
        "[0:a]volume=-5dB[m];[1:a]volume=-6dB[a];[m][a]amix=inputs=2:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000[o]",
        "-map", "[o]", "-t", str(total), "-c:a", "pcm_s16le", f"{work}/mix.wav"])
    rev = spec.get("revision", 1); name = "reel.mp4" if rev == 1 else f"reel-r{rev}.mp4"
    tmp = os.path.join(out_dir, "reel.tmp.mp4")
    sh(["ffmpeg", "-v", "error", "-y", "-i", f"{work}/picture.mp4", "-i", f"{work}/mix.wav", "-map", "0:v", "-map", "1:a",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", tmp])
    os.replace(tmp, os.path.join(out_dir, name))
    # contact sheet: one frame from the middle of each caption, plus the end card
    times, t0 = [], 0.0
    for sc in scenes:
        d = sc["frames"] / FPS
        times += ([t0 + sc["picture_then"]["at"] / 2] if sc.get("picture_then") else []) + [t0 + (sc["lines_from_s"] + 0.6 if "lines_from_s" in sc else min(1.0, d / 2))] + ([t0 + (sc["then"]["at"] + d) / 2] if sc.get("then") else [])
        t0 += d
    times.append(t0 + end_s / 2); thumbs = []
    for i, t in enumerate(times):
        sh(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", os.path.join(out_dir, name), "-frames:v", "1", "-vf", "scale=390:-2", f"{work}/f{i}.jpg"])
        thumbs.append(Image.open(f"{work}/f{i}.jpg"))
    sheet = Image.new("RGB", (390 * len(thumbs), thumbs[0].size[1]))
    for i, th in enumerate(thumbs):
        sheet.paste(th, (i * 390, 0))
    sheet.save(os.path.join(out_dir, "contact.jpg"), quality=88)
    json.dump({"file": name, "seconds": round(total, 2), "scenes": len(scenes), "frame_times": times}, open(os.path.join(out_dir, "build.json"), "w"))
    print(json.dumps({"reel": name, "seconds": round(total, 2), "contact": "contact.jpg"}))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
