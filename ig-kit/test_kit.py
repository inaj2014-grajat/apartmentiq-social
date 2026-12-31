#!/usr/bin/env python3
"""test_kit.py: proves the gate works. Run after ANY change to the kit, before pushing.

  python3 -I ig-kit/test_kit.py

It takes a known-good post, checks that it passes, then plants one fault at a time and
checks that lint_aiq.py REFUSES each one. A gate that has only ever been seen passing
has not been tested (ApartmentIQ rule: simulate before implementing, with a failure path).
"""
import copy, json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
GOOD_SPEC = {
    "format": "carousel", "pillar": "sun-fact", "publish_date": "2026-12-01", "ai_footage": False,
    "slides": [
        {"type": "hook", "kicker": "SUN FACTS · NOIDA", "title": ["Noon sun in December:", "**38.0°**"], "sub": "Low."},
        {"type": "fact", "kicker": "NOON", "value": "38.0°", "label": "above the horizon", "sub": "21 DEC"},
        {"type": "end", "title": ["See the sun your flat", "**actually gets.**"], "sources": ["NOAA solar equations"]},
    ],
    "sources": [
        {"display": "38.0°", "script": "sun_facts.py", "args": "--place noida --date 2026-12-21",
         "field": "noon_altitude_deg", "format": "{:.1f}°"},
        {"display": "21 DEC", "given": "date label for the fact"},
    ],
}
GOOD_CAP = "The December sun over Noida climbs only 38.0° at noon.\n\nFree sun report: apartmentiq.in\n\n#ApartmentIQ #Noida"


def run(spec, cap, extra=()):
    with tempfile.TemporaryDirectory() as d:
        json.dump(spec, open(f"{d}/spec.json", "w", encoding="utf-8"), ensure_ascii=False)
        open(f"{d}/caption.txt", "w", encoding="utf-8").write(cap)
        r = subprocess.run([sys.executable, "-I", f"{HERE}/lint_aiq.py", "--spec", f"{d}/spec.json",
                            "--caption", f"{d}/caption.txt", *extra], capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr


def mutate(fn):
    s = copy.deepcopy(GOOD_SPEC)
    fn(s)
    return s


def typed(s):       s["slides"][1]["value"] = "41.5°"; s["sources"][0]["display"] = "41.5°"
def unsourced(s):   s["slides"][1]["sub"] = "That is 47 degrees lower than June. 47°"
def builder(s):     s["slides"][0]["sub"] = "Ask anyone at DLF."
def app_screen(s):  s["assets"] = [{"type": "app_screen", "url": "x"}]
def not_live(s):    s["slides"][0]["sub"] = "Check the Vastu too."


CASES = [  # name, spec, caption, expected exit code, text that must appear in the output
    ("good post passes", GOOD_SPEC, GOOD_CAP, 0, "RESULT PASS"),
    ("a typed number is refused", mutate(typed), GOOD_CAP.replace("38.0°", "41.5°"), 1, "TYPED NUMBER"),
    ("a number with no source is refused", mutate(unsourced), GOOD_CAP, 1, "has no entry in spec.sources"),
    ("a builder name is refused", mutate(builder), GOOD_CAP, 1, "names a builder"),
    ("an app screen is refused", mutate(app_screen), GOOD_CAP, 1, "never show the app"),
    ("a pillar that is not live is refused", mutate(not_live), GOOD_CAP, 1, "not live"),
    ("a guarantee in the caption is refused", GOOD_SPEC, GOOD_CAP.replace("Free sun report", "Guaranteed sun. Free report"), 1, "banned phrase"),
    ("a caption without the site address is refused", GOOD_SPEC, GOOD_CAP.replace("apartmentiq.in", "our site"), 1, "site address"),
    ("more than 10 hashtags are refused", GOOD_SPEC, GOOD_CAP + " " + " ".join(f"#tag{i}" for i in range(10)), 1, "hashtags"),
    ("a caption read back from Notion as markup is refused", GOOD_SPEC,
     GOOD_CAP.replace("apartmentiq.in", "[apartmentiq.in](http://apartmentiq.in)").replace("\n\n", "<br /><br />", 1), 1, "Notion markup"),
    ("AI footage without the illustrative line is refused",
     {"format": "reel", "publish_date": "2026-12-03", "ai_footage": True, "sources": [],
      "scenes": [{"clip": "a.mp4", "frames": 96, "lines": ["One"]}, {"clip": "b.mp4", "frames": 96, "lines": ["Two"]}]},
     "A reel.\n\napartmentiq.in\n\n#ApartmentIQ", 1, "Scenes are illustrative"),
]

# 2026-11-28: cast pictures in carousels (Rajat: "i want these charectors to be used in carousals and posts as well")
CAST_SPEC = copy.deepcopy(GOOD_SPEC); CAST_SPEC["ai_footage"] = True; CAST_SPEC["slides"][0]["image"] = "visit_sunny"
CAST_CAP = GOOD_CAP.replace("\n\n#", "\n\nScenes are illustrative.\n\n#")
def no_flag(s):     s["ai_footage"] = False
def not_cast(s):    s["slides"][0]["image"] = "some_other_photo"
def mutate_cast(fn):
    s = copy.deepcopy(CAST_SPEC); fn(s); return s
CASES += [
    ("a carousel with a cast picture and the illustrative line passes", CAST_SPEC, CAST_CAP, 0, "RESULT PASS"),
    ("a cast picture without ai_footage true is refused", mutate_cast(no_flag), CAST_CAP, 1, "set ai_footage true"),
    ("a picture that is not in the cast library is refused", mutate_cast(not_cast), CAST_CAP, 1, "not in the cast library"),
    ("a cast picture without the illustrative line is refused", CAST_SPEC, GOOD_CAP, 1, "Scenes are illustrative"),
    ("a carousel with no picture still may not claim AI footage", mutate(lambda s: s.update(ai_footage=True)), CAST_CAP, 1, "no cast picture"),
]

# 2026-11-28: the cast talks (Rajat: "i want charectors to interact (dog and cat to talk in as well)")
def says(s):        s["slides"][0]["say"] = [{"who": "Dhoop", "text": "Sun! Mine.", "tip": [0.5, 0.6], "box": [0.5, 0.4]}]
def stranger(s):    says(s); s["slides"][0]["say"][0]["who"] = "The broker"
def speech(s):      says(s); s["slides"][0]["say"][0]["text"] = "I would like to give a long talk about the sun"
def on_mark(s):     says(s); s["slides"][0]["say"][0]["box"] = [0.80, 0.85]
def open_accent(s): s["slides"][0]["title"] = ["Noon sun in **December:", "38.0°**"]
CASES += [("2026-12-07: a highlight that is opened but not closed on the same title line is refused", mutate(open_accent), GOOD_CAP, 1, "highlight")]
def dadi(s):        says(s); s["slides"][0]["say"][0]["who"] = "Dadi"
def neighbour(s):   says(s); s["slides"][0]["say"][0]["who"] = "Neighbour"
CASES += [
    ("2026-12-07: Dadi, Dadu and a neighbour may speak (Rajat: \"Add additional characters. Grandparents\")", mutate_cast(dadi), CAST_CAP, 0, "RESULT PASS"),
    ("a neighbour may speak", mutate_cast(neighbour), CAST_CAP, 0, "RESULT PASS"),
]
CASES += [
    ("a cast picture with a short line of speech passes", mutate_cast(says), CAST_CAP, 0, "RESULT PASS"),
    ("speech from someone who is not in the cast is refused", mutate_cast(stranger), CAST_CAP, 1, "is not in the cast"),
    ("a line of speech longer than 6 words is refused", mutate_cast(speech), CAST_CAP, 1, "6 words"),
]

# 2026-12-31: the live site now covers six areas (CONTENT_RULES.md section 2), so naming one adds no warning
# (the one warning expected is the "given" date label that GOOD_SPEC always carries)
def area(name):
    return mutate(lambda s: s["slides"][0].update(sub=f"Buying in {name}."))
CASES += [(f"{n} is covered, so naming it adds no warning", area(n), GOOD_CAP, 0, "0 fail, 1 warn")
          for n in ("Noida", "Gurugram", "Greater Noida", "Greater Noida West", "Ghaziabad", "Yamuna Expressway")]
CASES += [(f"{n} is not covered, so naming it still warns", area(n), GOOD_CAP, 0, f"mentions '{n.lower()}'")
          for n in ("Faridabad", "Mumbai")]


def render(spec):
    with tempfile.TemporaryDirectory() as d:
        json.dump(spec, open(f"{d}/spec.json", "w", encoding="utf-8"), ensure_ascii=False)
        r = subprocess.run([sys.executable, "-I", f"{HERE}/render.py", f"{d}/spec.json", d], capture_output=True, text=True)
        made = sorted(f for f in os.listdir(d) if f.endswith(".jpg"))
        return r.returncode, r.stdout + r.stderr, made


RENDER_CASES = [  # name, spec, expected exit code (0 or non-zero), text that must appear, slide file that must exist
    ("render: a hook with a cast picture is drawn", CAST_SPEC, 0, "01-hook.jpg", "01-hook.jpg"),
    ("render: a picture that is not in the cast library is refused", mutate_cast(not_cast), 1, "not in the cast library", None),
    ("render: a speech bubble on a cast picture is drawn", mutate_cast(says), 0, "01-hook.jpg", "01-hook.jpg"),
    ("render: a speech bubble over Flow's mark is refused", mutate_cast(on_mark), 1, "covers Flow's mark", None),
]

# 2026-12-13: still reels, the 0-credit fallback when Flow credits run out (Rajat: "Sure", on adding the format).
# A scene takes a cast picture ("still") or a sun diagram ("diagram") in place of a Flow clip.
STILL_SPEC = {
    "format": "reel", "publish_date": "2026-12-20", "ai_footage": True, "end_seconds": 3,
    "scenes": [
        {"still": "no_sun_patch", "frames": 96, "position": "top", "mood": "dark", "chip": "THE FLAT HUNT",
         "lines": ["The flat looked fine.", "**Then the cat checked.**"], "size": 72,
         "say": [{"who": "Meera", "text": "It's daytime, Dhoop.", "at": 0.8, "tip": [0.51, 0.34], "box": [0.33, 0.2]},
                 {"who": "Dhoop", "text": "Not in here.", "at": 2.3, "tip": [0.45, 0.72], "box": [0.23, 0.62]}]},
        {"diagram": {"type": "noon_angle", "place": "noida", "dates": ["2026-12-21", "2026-06-21"],
                     "labels": ["21 DEC · 38.0°", "21 JUN · 84.9°"]},
         "frames": 120, "position": "top", "mood": "build", "chip": "SUN FACTS · NOIDA",
         "lines": ["In December the noon sun", "sits only **38.0°** high."], "size": 68,
         "sub": "Flat ground, clear sky."},
    ],
    "end": {"title": ["See the sun your flat", "**actually gets.**"], "footnote": ["Scenes are illustrative."]},
    "sources": [
        {"display": "38.0°", "script": "sun_facts.py", "args": "--place noida --date 2026-12-21", "field": "noon_altitude_deg", "format": "{:.1f}°"},
        {"display": "84.9°", "script": "sun_facts.py", "args": "--place noida --date 2026-06-21", "field": "noon_altitude_deg", "format": "{:.1f}°"},
        {"display": "21 DEC", "given": "date label for the diagram"},
        {"display": "21 JUN", "given": "date label for the diagram"},
    ],
}
STILL_CAP = "The flat looked fine. Then the cat checked.\n\nFree sun report during pre-launch. apartmentiq.in\n\nScenes are illustrative.\n\n#ApartmentIQ #Noida"
def mutate_still(fn):
    s = copy.deepcopy(STILL_SPEC); fn(s); return s
def st_unknown(s):  s["scenes"][0]["still"] = "some_other_photo"
def st_noflag(s):   s["ai_footage"] = False
def st_typed(s):    s["scenes"][1]["diagram"]["labels"][0] = "21 DEC · 41.0°"; s["sources"][0]["display"] = "41.0°"
def st_onmark(s):   s["scenes"][0]["say"][1]["box"] = [0.74, 0.82]
def st_dsay(s):     s["scenes"][1]["say"] = [{"who": "Dhoop", "text": "Low.", "at": 0.8, "tip": [0.5, 0.5], "box": [0.5, 0.3]}]
def st_low(s):      s["scenes"][0]["position"] = "low"
CASES += [
    ("still reel: a good still reel passes the lint", STILL_SPEC, STILL_CAP, 0, "RESULT PASS"),
    ("still reel: a picture not in the cast library is refused by the lint", mutate_still(st_unknown), STILL_CAP, 1, "not in the cast library"),
    ("still reel: cast pictures without ai_footage true are refused", mutate_still(st_noflag), STILL_CAP, 1, "set ai_footage true"),
    ("still reel: a typed number in a diagram label is refused by the lint", mutate_still(st_typed), STILL_CAP, 1, "TYPED NUMBER"),
]

# 2026-12-20: reel scripts. Rajat: "Change them to reels as per latest agreed format." A scheduled run cannot
# make the full-screen pictures, so it files a script ("script_only": true). The draft run lints it with --script.
# The publish run lints without --script, so a script can never be queued, even if its row is set to Approved.
SCRIPT_SPEC = {
    "format": "reel", "script_only": True, "publish_date": "2026-12-31", "ai_footage": True, "end_seconds": 5,
    "scenes": [
        {"clip": "clips/wet.mp4", "frames": 120, "position": "top", "mood": "dark", "chip": "WINTER WASHING",
         "lines": ["Washed on Sunday.", "**Still wet on Wednesday.**"], "size": 72,
         "say": [{"who": "Kabir", "text": "Office jaana hai!", "at": 1.0},
                 {"who": "Meera", "text": "Batra Uncle gets sun!", "at": 2.4}]},
        {"clip": "clips/door.mp4", "frames": 120, "position": "top", "mood": "warm", "chip": "UPSTAIRS",
         "lines": ["So they went to", "**the sunny balcony.**"], "size": 76},
    ],
    "end": {"title": ["See the sun your flat", "**actually gets.**"], "footnote": ["Scenes are illustrative."],
            "share": {"who": "Batra Uncle", "text": "Send this to the friend whose washing never dries."}},
    "sources": [],
}
SCRIPT_CAP = "The washing knows which balcony gets the winter sun.\n\nFree sun report during pre-launch. apartmentiq.in\n\nScenes are illustrative.\n\n#ApartmentIQ #Noida"
def mutate_script(fn):
    s = copy.deepcopy(SCRIPT_SPEC); fn(s); return s
def sc_typed(s):    s["scenes"][1]["lines"] = ["The sun is only **15.5°** up."]
def sc_unmarked(s): del s["script_only"]
def sc_carousel(s): s["format"] = "carousel"
SCRIPT_CASES = [  # name, spec, caption, extra lint arguments, expected exit code, text that must appear
    ("reel script: a good script passes when linted with --script", SCRIPT_SPEC, SCRIPT_CAP, ("--script",), 0, "RESULT PASS"),
    ("reel script: linted the way the publish run does (no --script), a script is refused", SCRIPT_SPEC, SCRIPT_CAP, (), 1, "SCRIPT ONLY"),
    ("reel script: a number with no source is refused even with --script", mutate_script(sc_typed), SCRIPT_CAP, ("--script",), 1, "has no entry in spec.sources"),
    ("reel script: --script on a spec that is not marked script_only is refused", mutate_script(sc_unmarked), SCRIPT_CAP, ("--script",), 1, "script_only"),
    ("reel script: script_only on a carousel is refused", mutate_script(sc_carousel), SCRIPT_CAP, ("--script",), 1, "only a reel"),
]


# 2026-12-20: reels from full-screen pictures, the format Rajat passed on 19 Dec 2026, built by the kit
# (Rajat, 20 Dec 2026: "Yes", to adding the two build steps with tests). A scene takes "picture": a 9:16
# picture shown whole, full screen. The end card is drawn on a picture, with a share corner that pops in.
PICTURE_SPEC = {
    "format": "reel", "publish_date": "2026-12-31", "ai_footage": True, "end_seconds": 3,
    "scenes": [
        {"picture": "pictures/s1.jpg", "frames": 96, "position": "top", "mood": "dark", "chip": "WINTER WASHING",
         "lines": ["Washed on Sunday.", "**Still wet on Wednesday.**"], "size": 72, "say_px": 46,
         "say": [{"who": "Kabir", "text": "Office jaana hai!", "at": 1.0, "tip": [374, 720], "box": [262, 656]},
                 {"who": "Meera", "text": "Batra Uncle gets sun!", "at": 2.2, "tip": [741, 902], "box": [775, 805]}]},
        {"picture": "pictures/s2.jpg", "frames": 72, "position": "top", "mood": "warm", "chip": "UPSTAIRS",
         "lines": ["So they went to", "**the sunny balcony.**"], "size": 76},
    ],
    "end": {"title": ["See the sun your flat", "**actually gets.**"], "cta": "Free report during pre-launch",
            "url": "apartmentiq.in", "footnote": ["Scenes are illustrative."], "picture": "pictures/end.jpg",
            "share": {"who": "Batra Uncle", "text": "Send this to the friend whose washing never dries.",
                      "tip": [438, 964], "box": [399, 861]}},
    "sources": [],
}
PICTURE_CAP = SCRIPT_CAP
def mutate_picture(fn):
    s = copy.deepcopy(PICTURE_SPEC); fn(s); return s
def pc_noflag(s):   s["ai_footage"] = False
def pc_stranger(s): s["end"]["share"]["who"] = "The Broker"
def pc_number(s):   s["end"]["share"]["text"] = "Send this to 3 friends."
def pc_both(s):     s["scenes"][1]["clip"] = "clips/x.mp4"
def pc_high(s):     s["end"]["share"]["box"] = [399, 700]
def van(s):         s["scenes"][0].update({"picture_then": {"at": 1.0, "picture": "pictures/s1b.jpg", "mood": "dark"}, "lines_from_s": 1.5, "mood": "bright"}); s["scenes"][0].pop("say")
def van_beat(s):    van(s); s["scenes"][0]["picture_then"]["at"] = 1.2
def van_miss(s):    van(s); s["scenes"][0]["picture_then"]["picture"] = "pictures/none.jpg"
def van_early(s):   van(s); s["scenes"][0]["lines_from_s"] = 0.5
def van_late(s):    van(s); s["scenes"][0]["lines_from_s"] = 2.5
def van_noswap(s):  van(s); del s["scenes"][0]["picture_then"]
def van_2nd(s):     s["scenes"][1].update({"lines_from_s": 1.5})
def van_2nd_late(s): s["scenes"][1].update({"lines_from_s": 2.5})
def van_clip(s):    s["scenes"][0] = {"clip": "clips/x.mp4", "picture_then": {"at": 1.0, "picture": "pictures/s1b.jpg"}, "frames": 96, "lines": ["Hook."]}
def pc_outside(s):  s["scenes"][0]["picture"] = "../s1.jpg"
SCRIPT_CASES += [
    ("picture reel: a reel with full-screen pictures passes the lint (a digit in a file name is not a number)", PICTURE_SPEC, PICTURE_CAP, (), 0, "RESULT PASS"),
    ("picture reel: pictures without ai_footage true are refused", mutate_picture(pc_noflag), PICTURE_CAP, (), 1, "set ai_footage true"),
    ("picture reel: a share line from someone not in the cast is refused", mutate_picture(pc_stranger), PICTURE_CAP, (), 1, "is not in the cast"),
    ("vanish: a hook that lands after the picture swap passes the lint", mutate_picture(van), PICTURE_CAP, (), 0, "RESULT PASS"),
    ("vanish: a late hook over a picture that never changes is refused by the lint", mutate_picture(van_noswap), PICTURE_CAP, (), 1, "nothing happens before it"),
    ("vanish: a hook later than 2 s is refused by the lint", mutate_picture(van_late), PICTURE_CAP, (), 1, "2 seconds at the latest"),
    ("picture reel: a number in the share line with no source is refused", mutate_picture(pc_number), PICTURE_CAP, (), 1, "has no entry in spec.sources"),
]

# Where the words sit on the end card Rajat passed (instagram/2026-12-29-batra-uncle-washing/end.png and
# end-share.png, measured 20 Dec 2026): first row, last row, first column, last column of each block.
END_LAYOUT = {"wordmark": (279, 314, 395, 706), "title 1": (366, 441, 148, 933), "title 2": (457, 530, 280, 796),
              "button": (552, 638, 193, 887), "site address": (669, 730, 306, 772), "share box": (790, 964, 66, 732)}
END_TOL = 2  # px


def measure_end(d):
    """Find the blocks of an end card drawn on a plain cream picture. Returns {name: (y0, y1, x0, x1)}."""
    import numpy as np
    from PIL import Image
    e = np.asarray(Image.open(f"{d}/end.png").convert("RGB"), int); s = np.asarray(Image.open(f"{d}/end-share.png").convert("RGB"), int)
    white = e.min(axis=2) > 200
    emer = (abs(e[:, :, 0] - 52) < 40) & (abs(e[:, :, 1] - 211) < 40) & (abs(e[:, :, 2] - 153) < 40)
    pill = (abs(e[:, :, 0] - 15) < 14) & (abs(e[:, :, 1] - 157) < 14) & (abs(e[:, :, 2] - 110) < 14)

    def box(mask, y0, y1, x0=0, x1=1080):
        ys, xs = np.nonzero(mask[y0:y1, x0:x1])
        return (y0 + int(ys.min()), y0 + int(ys.max()), x0 + int(xs.min()), x0 + int(xs.max())) if len(ys) else None
    pop = (s.min(axis=2) > 235) & (abs(s - e).sum(axis=2) > 10)
    return {"wordmark": box(white, 262, 330, 372, 710), "title 1": box(white, 340, 450), "title 2": box(emer, 446, 545),
            "button": box(pill, 540, 650), "site address": box(white, 650, 740), "share box": box(pop, 770, 1100)}


_built = {}
def build_pictures(spec, setup):
    """Build a reel from test pictures. setup: {"size": (w, h) of the pictures, "skip": a picture not to write}.
    The test pictures carry a red and a blue square in their bottom corners, so a crop would show."""
    key = (json.dumps(spec, sort_keys=True), json.dumps(setup, sort_keys=True))
    if key in _built:
        return _built[key]
    from PIL import Image, ImageDraw
    w, h = setup.get("size", (756, 1344))
    with tempfile.TemporaryDirectory() as d:
        os.makedirs(f"{d}/pictures")
        for name in ("s1.jpg", "s1b.jpg", "s2.jpg", "end.jpg"):
            if name == setup.get("skip"):
                continue
            im = Image.new("RGB", (w, h), (70, 90, 110) if name == "s1b.jpg" else (235, 218, 189)); dr = ImageDraw.Draw(im)
            if name != "end.jpg":
                dr.rectangle([0, h - h // 16, w // 9, h], fill=(210, 30, 30)); dr.rectangle([w - w // 9, h - h // 16, w, h], fill=(30, 30, 210))
            if setup.get("top_marks"):  # 11 green rows, then 13 magenta rows: shows which rows were trimmed
                dr.rectangle([0, 0, w, 10], fill=(20, 200, 20)); dr.rectangle([0, 11, w, 23], fill=(210, 20, 210))
            im.save(f"{d}/pictures/{name}", quality=95, subsampling=0)
        json.dump(spec, open(f"{d}/spec.json", "w", encoding="utf-8"), ensure_ascii=False)
        r = subprocess.run([sys.executable, "-I", f"{HERE}/reel.py", f"{d}/spec.json", d], capture_output=True, text=True)
        out = r.stdout + r.stderr
        made = sorted(f for f in os.listdir(d) if f.endswith((".mp4", ".jpg", ".png")))
        if r.returncode == 0:
            import numpy as np
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "2.0", "-i", f"{d}/reel.mp4", "-frames:v", "1", f"{d}/frame.png"], capture_output=True)
            f = np.asarray(Image.open(f"{d}/frame.png").convert("RGB"), int)
            out += f"\nframe size {f.shape[1]}x{f.shape[0]}"
            red, blue = f[1900, 20], f[1900, 1060]
            out += "\ncorners ok" if red[0] > 150 and red[2] < 90 and blue[2] > 150 and blue[0] < 90 else f"\ncorners WRONG: {tuple(red)} {tuple(blue)}"
            if setup.get("top_marks"):
                t0, t1, t2 = (f[y, 540] for y in (3, 12, 30))  # magenta rows land on y 0 to 17, plain picture after
                mag = lambda c: c[0] > 1.5 * c[1] and c[2] > 1.5 * c[1]
                out += "\ntop ok" if mag(t0) and mag(t1) and not mag(t2) else f"\ntop WRONG: {tuple(t0)} {tuple(t1)} {tuple(t2)}"
            if setup.get("held"):  # scene 2 starts at 4.0 s; its green words must be off at 5.3 s and on at 6.2 s
                def green(sec):
                    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(sec), "-i", f"{d}/reel.mp4", "-frames:v", "1", f"{d}/v.png"], capture_output=True)
                    z = np.asarray(Image.open(f"{d}/v.png").convert("RGB"), int)[300:560]
                    return bool(((abs(z[:, :, 0] - 52) < 40) & (abs(z[:, :, 1] - 211) < 40) & (abs(z[:, :, 2] - 153) < 40)).sum() > 500)
                out += "\nheld ok" if (green(5.3), green(6.2)) == (False, True) else "\nheld WRONG"
            if setup.get("vanish"):  # 2026-12-29: which picture is up, and whether the hook's green words are up
                def at(sec):
                    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{sec:.3f}", "-i", f"{d}/reel.mp4", "-frames:v", "1", f"{d}/v.png"], capture_output=True)
                    g = np.asarray(Image.open(f"{d}/v.png").convert("RGB"), int); c = g[1300, 540]; z = g[300:560]
                    return ("B" if c[0] < 120 else "A"), bool(((abs(z[:, :, 0] - 52) < 40) & (abs(z[:, :, 1] - 211) < 40) & (abs(z[:, :, 2] - 153) < 40)).sum() > 500)
                seen = [at(t) for t in (0.0, 23 / 24, 1.02, 1.4, 2.2)]
                want = [("A", False), ("A", False), ("B", False), ("B", False), ("B", True)]
                out += "\nvanish ok" if seen == want else f"\nvanish WRONG: {seen}"
                out += "\nplain ok" if abs(np.asarray(Image.open(f"{d}/v.png").convert("RGB"), int)[1900, 20] - (210, 30, 30)).max() < 60 else "\nplain WRONG"
            got = measure_end(d)
            off = {k: (got[k], want) for k, want in END_LAYOUT.items() if got[k] is None or max(abs(a - b) for a, b in zip(got[k], want)) > END_TOL}
            out += "\nlayout ok" if not off else f"\nlayout WRONG (got, wanted): {off}"
        _built[key] = (r.returncode, out, made)
        return _built[key]


PICTURE_CASES = [  # name, spec, setup, expected exit (0 or non-zero), text that must appear, file that must exist
    ("picture build: a reel is built from full-screen pictures", PICTURE_SPEC, {}, 0, "frame size 1080x1920", "reel.mp4"),
    ("picture build: the whole picture is on screen, nothing cropped", PICTURE_SPEC, {}, 0, "corners ok", "reel.mp4"),
    ("picture build: the end card and its share corner are drawn on the picture", PICTURE_SPEC, {}, 0, "reel.mp4", "end-share.png"),
    ("picture build: the end card's words sit where they do on the end card Rajat passed", PICTURE_SPEC, {}, 0, "layout ok", "end.png"),
    # 2026-12-27: Flow gave a 9:16 still at 768x1376. Rajat: "Yea", to trimming 11 rows off its top. That size only.
    ("picture build: a 768x1376 Flow still is built, its bottom corners whole", PICTURE_SPEC, {"size": (768, 1376), "top_marks": 1}, 0, "corners ok", "reel.mp4"),
    ("picture build: a 768x1376 Flow still loses exactly its top 11 rows", PICTURE_SPEC, {"size": (768, 1376), "top_marks": 1}, 0, "top ok", "reel.mp4"),
    ("picture build: a 768x1376 end card keeps the words where Rajat passed them", PICTURE_SPEC, {"size": (768, 1376), "top_marks": 1}, 0, "layout ok", "end.png"),
    ("picture build: a near miss of another size (768x1400) is refused", PICTURE_SPEC, {"size": (768, 1400)}, 1, "not 9:16", None),
    ("picture build: the same shape at another size (1536x2752) is refused", PICTURE_SPEC, {"size": (1536, 2752)}, 1, "not 9:16", None),
    ("picture build: a picture that is not 9:16 is refused", PICTURE_SPEC, {"size": (968, 725)}, 1, "not 9:16", None),
    ("picture build: a picture that is too small is refused", PICTURE_SPEC, {"size": (360, 640)}, 1, "too small", None),
    ("picture build: a missing picture is refused", PICTURE_SPEC, {"skip": "s2.jpg"}, 1, "picture not found", None),
    ("picture build: a picture outside the post's folder is refused", mutate_picture(pc_outside), {}, 1, "inside the post's folder", None),
    ("picture build: a scene with both a clip and a picture is refused", mutate_picture(pc_both), {}, 1, "it has ['clip', 'picture']", None),
    ("vanish build: picture A, then a hard cut to B at 1.0 s, then the hook at 1.5 s", mutate_picture(van), {"vanish": 1}, 0, "vanish ok", "reel.mp4"),
    ("vanish build: the second picture is whole on screen too", mutate_picture(van), {"vanish": 1}, 0, "plain ok", "reel.mp4"),
    ("vanish build: a swap off the half-second beat is refused", mutate_picture(van_beat), {}, 1, "half-second beat", None),
    ("vanish build: a missing second picture is refused", mutate_picture(van_miss), {}, 1, "picture not found", None),
    ("vanish build: a hook that lands before the swap is refused", mutate_picture(van_early), {}, 1, "after the picture changes", None),
    ("vanish build: a hook later than 2 s is refused", mutate_picture(van_late), {}, 1, "2 seconds at the latest", None),
    ("vanish build: a late hook with no swap is refused", mutate_picture(van_noswap), {}, 1, "nothing happens before it", None),
    ("held words: from scene 2 on, words may wait with no swap, because the cut is what happens", mutate_picture(van_2nd), {"held": 1}, 0, "held ok", "reel.mp4"),
    ("held words: later than 2 s is refused there too", mutate_picture(van_2nd_late), {}, 1, "2 seconds at the latest", None),
    ("vanish build: a swap on a clip scene is refused", mutate_picture(van_clip), {}, 1, "only a picture scene", None),
    ("picture build: a share line over the end card's words is refused", mutate_picture(pc_high), {}, 1, "covers the end card's words", None),
]


def build(spec):
    with tempfile.TemporaryDirectory() as d:
        json.dump(spec, open(f"{d}/spec.json", "w", encoding="utf-8"), ensure_ascii=False)
        r = subprocess.run([sys.executable, "-I", f"{HERE}/reel.py", f"{d}/spec.json", d], capture_output=True, text=True)
        made = sorted(f for f in os.listdir(d) if f.endswith((".mp4", ".jpg")))
        if r.returncode == 0 and os.environ.get("KEEP_STILL_TEST"):
            import shutil; shutil.copy(f"{d}/reel.mp4", os.environ["KEEP_STILL_TEST"])
        return r.returncode, r.stdout + r.stderr, made


BUILD_CASES = [  # name, spec, expected exit (0 or non-zero), text that must appear, file that must exist
    ("build: a still reel is built with 0 Flow clips", STILL_SPEC, 0, "reel.mp4", "reel.mp4"),
    ("build: a picture not in the cast library is refused", mutate_still(st_unknown), 1, "not in the cast library", None),
    ("build: a diagram label that differs from sun_facts.py is refused", mutate_still(st_typed), 1, "TYPED NUMBER", None),
    ("build: a speech bubble over the picture's Flow mark is refused", mutate_still(st_onmark), 1, "covers Flow's mark", None),
    ("build: speech on a diagram scene is refused", mutate_still(st_dsay), 1, "no speech on a diagram", None),
    ("build: a still scene with the caption low is refused", mutate_still(st_low), 1, "caption at the top", None),
]

bad = 0
for name, spec, want, needle, must in RENDER_CASES:
    code, out, made = render(spec)
    ok = (code == 0) == (want == 0) and needle in out and (must is None or must in made)
    bad += not ok
    print(("ok   " if ok else "WRONG"), name, "" if ok else f"\n      exit {code}; made {made}; output:\n{out[-600:]}")
for name, spec, want, needle, must in BUILD_CASES:
    code, out, made = build(spec)
    ok = (code == 0) == (want == 0) and needle in out and (must is None or must in made)
    bad += not ok
    print(("ok   " if ok else "WRONG"), name, "" if ok else f"\n      exit {code}; made {made}; output:\n{out[-600:]}")
for name, spec, cap, want, needle in CASES:
    code, out = run(spec, cap)
    ok = code == want and needle in out
    bad += not ok
    print(("ok   " if ok else "WRONG"), name, "" if ok else f"\n      exit {code}, wanted {want}; output:\n{out}")
for name, spec, cap, extra, want, needle in SCRIPT_CASES:
    code, out = run(spec, cap, extra)
    ok = code == want and needle in out
    bad += not ok
    print(("ok   " if ok else "WRONG"), name, "" if ok else f"\n      exit {code}, wanted {want}; output:\n{out[-400:]}")
for name, spec, setup, want, needle, must in PICTURE_CASES:
    code, out, made = build_pictures(spec, setup)
    ok = (code == 0) == (want == 0) and needle in out and (must is None or must in made)
    bad += not ok
    print(("ok   " if ok else "WRONG"), name, "" if ok else f"\n      exit {code}; made {made}; output:\n{out[-700:]}")
N = len(CASES) + len(RENDER_CASES) + len(BUILD_CASES) + len(SCRIPT_CASES) + len(PICTURE_CASES)
print(f"{N - bad}/{N} cases behave as expected")
sys.exit(1 if bad else 0)
