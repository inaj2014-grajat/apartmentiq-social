# ig-kit: how an ApartmentIQ post is made

Four scripts. Run every one with `python3 -I` from the repo root.

| Script | Does | When |
|---|---|---|
| `sun_facts.py` | Prints sun numbers for a place and date | Before writing any number |
| `render.py` | Draws a carousel from `spec.json` | Carousels (old posts only: no new carousels from 20 Dec 2026, `CONTENT_RULES.md` section 11) |
| `reel.py` | Builds a reel from `spec.json` and full-screen pictures (the agreed format), Flow clips, or cast cards and sun diagrams (still reels) | Reels |
| `lint_aiq.py` | The gate. Exit 1 = do not publish | Every draft, and again before publishing |
| `test_kit.py` | Plants faults and proves the gate refuses them | After any change to the kit |

Needs: Python 3.10+, `pillow`, `numpy`, `scipy`, and `ffmpeg` for reels.
`pip install pillow numpy scipy --break-system-packages -q` if an import fails. Fonts are in `fonts/`.

## The order of work for one post

1. **Pick the one idea.** One post, one idea a buyer or renter can picture.
2. **Get the numbers first.** Run `sun_facts.py` and copy the values into `spec.sources`. Never write a number from memory, and never do the arithmetic in your head.
3. **Write `spec.json` and `caption.txt`** in `instagram/<publish-date>-<slug>/`.
4. **Lint.** Fix until it passes. Do not edit the lint to make a post pass.
5. **Render**, then **look at `contact.jpg`** (the list below).
6. Push. Confirm every raw URL returns 200.

## Carousel spec, complete example

`instagram/2026-12-01-december-noon-sun/spec.json` is the reference. Slide types are listed at the top of `render.py`.
Each `sources` entry is one of:

```json
{"display": "38.0°", "script": "sun_facts.py", "args": "--place noida --date 2026-12-21", "field": "noon_altitude_deg", "format": "{:.1f}°"}
{"display": "100 m", "given": "example tower height chosen for the drawing; an input, not a measurement"}
```

`display` is the exact text on the slide. The lint runs the script and compares. `given` is only for inputs and labels, and each one prints as a warning for the reviewer.

## Reel spec

`instagram/2026-11-27-march-vs-december/spec.json` is the reference (the first reel, rebuilt by `reel.py`). Fields are listed at the top of `reel.py`.

## Look at it (checks no script can make)

Open `contact.jpg` and answer each one. Any "no" goes back to the spec.

1. Can every line be read at phone width? Nothing clipped, no word alone on a line.
2. Does slide or frame 1 make sense with nothing else, and say something specific?
3. If two things are compared, do both halves name the same kind of thing (month against month, floor against floor)?
4. Is each picture a new picture? Never repeat a shot to make the second point.
5. Reels: is the sun where it could really be for the month and hour named? Check with `sun_facts.py --time`. Morning sun is in the east, evening sun in the west, and the winter noon sun is low in the south.
6. Reels: is Flow's sparkle watermark (bottom right) uncovered and uncropped?
7. Reels: no garbled letters, no card or sign with fake text, no broken hands, no exaggerated faces.
8. Is every claim one the live site makes? If you are not sure, leave it out.
9. Does each picture show what the words under it say? Not just "does not contradict them". If no, remake the picture or change the words. Do not push it with a note (`CONTENT_RULES.md` lesson 14).

## Making reel footage in Google Flow (live sitting, through Chrome)

Settings: model **Omni 1.2 Flash**, 9:16, 1 output, 8 seconds, 720p. Flow quotes 24 credits a clip and asks for approval each time: approve only if it shows 24 or fewer. Budget: at most 3 clips a reel, 4 reels a sitting.

Prompts that worked:
- Plain description, in this order: what kind of shot, the place, the light, who is there and one action, the camera move, the sound, then "No text, no captions, no logos, no music."
- No instructions to the agent mixed into the description, and no colour codes: an early prompt with both was blocked.
- People: "Indian", an age, plain clothes, "natural and understated". One action per clip.
- To keep the **same room and people** in a second mood (sunny, then dark): open the first clip, and use "Describe how to edit this video" with "Keep the same room, the same camera move and the same people. Change ...".
- To keep the **same person in a new scene**: open the clip, move the playhead to a frame with a clear face, press "Save frame", add that image to the prompt with "+", and write "Use the attached image only as a reference for the same woman and the same room. It is not the first frame."
- Flow cannot use a video as a reference, only an image.
- Two prompts that worked first time on 28 Nov 2026 (both start "Photorealistic aerial time-lapse from a drone of a cluster of modern high-rise residential apartment towers in an Indian city, pale cream facades with balconies, green lawns below"): (1) a new tower rising on an empty plot between existing towers: "Between the towers is one empty construction plot of bare earth. Thin pale blue glowing lines of a floor plan appear on the empty plot. Concrete columns rise from the lines, floor slabs stack up storey by storey, and a new apartment tower grows fast in time-lapse until it stands taller than the towers around it. The existing towers stay exactly as they are." (2) a shadow climbing a neighbour: "The sun moves fast across the sky. The long dark shadow of the tall new tower sweeps steadily across the facade of the neighbouring older tower, and its balconies fall into shade floor after floor. Camera almost still with a very slow push-in." Start from these words; a reference image was not needed.
- In Chrome, click Flow's buttons by element reference (find, then click the ref) and focus the prompt box before typing. Clicking by screen position opened the wrong item on 28 Nov, and on 7 Dec it hit "Always approve in project" on a credit quote (`CONTENT_RULES.md` lesson 18). Always approve a quote through the radio named exactly "Approve", then read back which radio is checked.
- A **moving shadow on real buildings** did not work (two tries, 27 Nov 2026): one gave a day-to-dusk fade, one a still aerial. What worked first time: a white **scale model** on a drawing in a dim studio with "a single warm lamp moves slowly in a low arc ... the tall tower's long dark shadow sweeps slowly across the low blocks". Use the model shot when the shadow itself is the point.
- A drawing in shot grows small fake dimension numbers even when the prompt says "no writing". Place the caption band over them and check the first frame.
- A "plan grows into a building" clip works in one 8 second shot: drawing, glowing lines, columns, slabs, finished tower. Split it into two scenes at the 4 second mark.
- **Animated series clips (The Flat Hunt, stylised 3D):** first make each shot's first frame as a still ("Generate one still image, vertical 9:16, with Nano Banana", with a reference image attached; 0 credits and no approval step), check it, then attach that still and ask for "one 8 second video" with it "as the first frame". On 28 Nov 2026 this kept the two people and the two animals the same across four shots in three rooms, first try each. Full prompt blocks: `series/the-flat-hunt/SERIES.md`.
- The Flow agent takes the next request while a video is still rendering: send clip 2 as soon as the prompt box shows the send arrow again, about 80 seconds after approving clip 1. In the editor, the strip of titles along the top switches between clips, so all downloads can be done without going back to the project page.
- Download each clip as **1080p (Upscaled)**. It takes about a minute. Clips land in the Downloads folder. Wait a full 90 seconds before moving the file: a move tried while Chrome is still writing fails and leaves the file locked for the session. If that happens, download it again and move the copy named "(1)". Find the file by a name search; do not list the whole Downloads folder.

## What the kit refuses

See the docstring of `lint_aiq.py`. In short: a typed number, a number with no source, a builder or project name, an app or website screen (the society view is allowed in reels, `CONTENT_RULES.md` section 12), a claim the site does not make, AI footage without "Scenes are illustrative.", a caption without `apartmentiq.in`.

## Cast pictures in carousels and posts (2026-11-28)

Rule and limits: `CONTENT_RULES.md` section 7. Pictures: `ig-kit/cast/*.jpg`, described in `ig-kit/cast/cast.json`.

```json
{"type": "hook",  "image": "balcony_tall_tower", "kicker": "SUN FACTS · NOIDA",
 "title": ["In December the noon sun", "sits only **38°** high."], "sub": "One or two short lines."}
{"type": "scene", "image": "winter_lamp", "kicker": "WHAT IT MEANS",
 "title": ["A flat bright in summer", "can be **shaded in winter.**"], "sub": "One short line."}
```

- A picture slide is dark, with the picture as a card (912 x 684) and the words under it. Title: 1 to 3 short lines, default size 68. Two title lines and a two-line `sub` fit; the renderer stops if the words reach the page counter.
- The spec needs `"ai_footage": true` and the caption needs "Scenes are illustrative." `lint_aiq.py` checks both, and that the name is in `cast.json`.
- Full example to copy: `ig-kit/examples/carousel-with-cast/spec.json`. `test_kit.py` covers it (18/18 on 28 Nov 2026).
- To add a picture (live chat only, 0 credits): `series/the-flat-hunt/SERIES.md`, section "Cast pictures".

## Speech bubbles (2026-11-28)

Rule: `CONTENT_RULES.md` section 7 item 8. Voices: `series/the-flat-hunt/SERIES.md`, section "Voices".

- Picture slide: `"say": [{"who": "Dhoop", "text": "Not the sun.", "tip": [0.37, 0.80], "box": [0.385, 0.66]}]`. `tip` is the speaker's head and `box` the bubble's centre, as fractions of the picture from its top left.
- Reel scene: `"say": [{"who": "Dhoop", "text": "Where is my sun?", "at": 0.9, "tip": [330, 1285], "box": [330, 1170]}]`. Pixels of the 1080x1920 frame; `at` is seconds after the cut.
- `who` must be in the `CAST` list in `lint_aiq.py`: Meera, Kabir, Dhoop, Chhaya, Gutar, Dadi, Dadu, Neighbour or Batra Uncle (read 20 Dec 2026). Six words at most. Two bubbles at most.
- The kit stops if a bubble runs off the picture, sits in a reel's top caption band, or touches the bottom right corner where Flow's mark is. `test_kit.py`: 23/23 on 28 Nov 2026.
- Always look at the result. The kit cannot tell whether a bubble covers a face.

## Still reels (2026-12-13)

Rule: `CONTENT_RULES.md` section 9. The 0-credit fallback when Flow credits run out.

```json
{"still": "no_sun_patch", "frames": 96, "position": "top", "chip": "THE FLAT HUNT", "lines": ["..."],
 "say": [{"who": "Dhoop", "text": "Not in here.", "at": 2.3, "tip": [0.45, 0.72], "box": [0.23, 0.62]}]}
{"diagram": {"type": "noon_angle", "place": "noida", "dates": ["2026-12-21", "2026-06-21"],
             "labels": ["21 DEC · 38.0°", "21 JUN · 84.9°"]}, "frames": 120, "position": "top", "lines": ["..."]}
```

- A scene takes exactly one of `clip`, `still` or `diagram`. Still and diagram scenes need `"position": "top"`.
- `still`: the whole picture as a card (912x684 at y 640). `say` uses the picture's fractions from `cast.json`, at bubble size 40. The kit stops a bubble that runs off the picture or covers the picture's Flow mark.
- `diagram`: the noon sun's angle above the southern horizon, to scale. The first date's sun climbs from 0.5 s to 2.7 s; a second date appears as a dashed ray. Labels must read exactly as `sun_facts.py` prints them, or the build stops ("TYPED NUMBER"). No speech on a diagram.
- No room sound in these scenes; the music bed carries them.
- Example: `examples/still-reel/` (lints clean; built in `test_kit.py`). `test_kit.py`: 36/36 on 13 Dec 2026.
- Seen while testing: a `say` tip that sits level with the bottom of its box gets a short tail. Look at the frame; if the tail is hard to see, move the box up a little toward the middle.

## Reel scripts (2026-12-20)

Rule: `CONTENT_RULES.md` section 11. Every post is a reel now, and the agreed reel uses a new full-screen picture for each scene. A scheduled run cannot make pictures, so it files the reel as a script.

- A script is a folder `instagram/<publish-date>-<slug>/` with `spec.json`, `caption.txt` and `SCRIPT.md`. No clips, no pictures, no `reel.mp4`.
- The spec is a normal reel spec with `"script_only": true`. Each scene names the picture it will use (`"picture": "pictures/<name>.jpg"`), and `end` names its picture too (`"picture": "pictures/end.jpg"`). `say` carries `who`, `text` and `at` only: `tip` and `box` are added when the picture exists. The share-corner line goes in `"end": {"share": {"who": "...", "text": "Send this to ..."}}` so the lint reads it.
- Lint a script with `--script`: `python3 -I ig-kit/lint_aiq.py --spec <dir>/spec.json --caption <dir>/caption.txt --script`. Numbers, claims, names, speech and the caption are checked as on any post.
- Linted without `--script` (the way the publish run lints), a script FAILS with "SCRIPT ONLY". That is the gate that keeps a script out of Buffer. Do not pass `--script` in a publish run.
- `SCRIPT.md` holds what the spec cannot: the one idea, the three hooks, what each picture shows, the light check and the picture prompts.
- Example: `examples/reel-script/` (the approved 29 Dec reel written back as a script).
- To build a script into a reel (live chat only): the next section, and `CONTENT_RULES.md` section 11, item 4.

## Reels from full-screen pictures (2026-12-20)

Rule: `CONTENT_RULES.md` section 11. This is the format Rajat passed on 19 Dec 2026. Rajat, 20 Dec 2026: "Yes", to adding these two build steps to the kit with tests.

```json
{"picture": "pictures/wet.jpg", "frames": 120, "position": "top", "mood": "dark", "chip": "WINTER WASHING",
 "lines": ["Washed on Sunday.", "**Still wet on Wednesday.**"], "size": 72, "say_px": 46,
 "say": [{"who": "Kabir", "text": "Office jaana hai!", "at": 1.0, "tip": [374, 720], "box": [262, 656]}]}

"end": {"title": ["See the sun your flat", "**actually gets.**"], "cta": "Free report during pre-launch",
        "url": "apartmentiq.in", "footnote": ["Scenes are illustrative."], "picture": "pictures/end.jpg",
        "share": {"who": "Batra Uncle", "text": "Send this to the friend whose washing never dries.",
                  "tip": [438, 964], "box": [399, 861]}}
```

- **A scene's `picture`** is one 9:16 picture in the post's folder. `reel.py` shows it whole and full screen, scaled to 1080x1920. It is never cropped or stretched, with one exception (next line). The build stops if the picture is missing, is not 9:16, is under 720 px wide, or sits outside the post's folder. Flow's 756x1344 stills pass as they are.
- **768x1376 stills (27 Dec 2026).** A still downloaded from Flow at "Original size (1K)" came out at 768x1376, 0.8% too tall for 9:16, and the build refused it. Rajat, 27 Dec 2026: "Yea", to trimming 11 rows off the top of that size only. `reel.py` does it by itself (`PIC_TRIM_TOP`); the file is not changed. Nothing is stretched, and the bottom with Flow's mark is not touched. Every other size that is not 9:16 is still refused, the same shape at 1536x2752 included. Keep the top of the picture plain, as the prompt block asks.
- A scene takes exactly one of `picture`, `clip`, `still` or `diagram`. A picture scene cuts hard, like a clip, and has no room sound.
- **Bubbles on a picture scene** use pixels of the 1080x1920 frame, as for a clip. To read a position off a picture of another size, multiply by 1080 and divide by the picture's width. On a 768x1376 picture, take 11 off the y first. `say_px` sets the size (36 to 46 on the 19 Dec reels). Keep bubbles below y 590 and out of the bottom right corner.
- **The Vanish cut (29 Dec 2026).** `"picture_then": {"at": 1.0, "picture": "pictures/<other>.jpg", "mood": "dark"}` cuts to a second picture inside a scene, and `"lines_from_s": 1.5` holds the words until after it (2 seconds at the latest). Make the second picture from the first with Flow's Edit so the two line up. From scene 2 on, `lines_from_s` also works with no swap: use it when the caption band would hide what the picture has to show. Example: `instagram/2027-01-07-dhoops-march-bed/`.
- **Flow keeps old shadows.** Asked for a balcony with no sun, Flow's Edit left railing shadows on the wall and a cast shadow on the floor, twice. Look for them at full size on every "no sun" picture (28 and 29 Dec 2026).
- **The end card on a picture:** give `end` a `picture`. `reel.py` lays navy over the top that fades into the picture, and draws the mark, the title (2 lines at most), the button, the site address and the footnote (2 lines at most). It writes `end.png` and `end-share.png` next to the reel.
- **The share corner:** `share` is one white bubble with no name on it, on 2 lines, that pops in at `pop_at` seconds (1.8 if left out). `who` must be in the cast. 12 words at most. `tip` is the speaker's head and `box` the bubble's centre, in frame pixels. To choose the line break yourself, put `\n` in `text`. The build stops if the bubble covers the card's words, runs off the frame or covers the bottom right corner.
- A spec may still give a finished card as `img` and `img_pop`, as the three 19 Dec reels do. Not both.
- **How close it is to what Rajat passed (checked 20 Dec 2026):** the 29 Dec reel was rebuilt through `picture` from its own pictures. Over 47 frames the largest average difference from the approved file was 1.77 on a scale of 255. The end card's words sit within 1 px of the approved card, and `test_kit.py` holds them there within 2 px. The 29 Dec reel built the old way (`clip`, `img`) still gives the same frames as before this change, bit for bit.
- Always look at `contact.jpg`, `end.png` and `end-share.png`. The kit cannot tell whether a bubble covers a face.
- Delete `<dir>/_work/` before you push.
- `test_kit.py`: 55/55 on 20 Dec 2026; 60/60 on 27 Dec 2026 with the five 768x1376 cases.

## Limits found while drafting the December carousels (2026-11-28)

Each was seen failing. Work round them in the post. Do not change the lint to fit a post.

- **A number followed straight by a full stop, comma or colon fails the lint.** "Sunset is at 17:28." is read as `17:28.` and finds no source. Put a word or a unit after the number ("at 17:28 by the clock", "39 m long"), or end the line without a full stop.
- **A two-part value fails the lint.** `day_length` prints "10 h 20 min"; the lint reads "20 min" as a second number with no source. So a day-length post cannot pass today. Use `sunrise` and `sunset` instead (as `instagram/2026-12-08-december-sunset/` does) until the kit is changed with a test, on Rajat's word.
- **Clock times print in the 24-hour form** ("17:28"). The lint compares the exact text, so a slide cannot say "5:28 PM".
- **A line longer than about 13 characters can run off the picture** at the bubble position in `cast.json`. Slide the `box` toward the middle only as far as needed, keep the `tip`, then look at the slide: two long lines on one picture can overlap.
- **A `shadow` slide takes two items.** A third runs out of its white box.
- **A `list` slide takes three two-line items, or four items if most fit on one line** (about 27 characters).
- **21 Dec and "the shortest day".** The live site calls 21 Dec the shortest day. By `sun_facts.py`, in 2026 the day is one minute shorter on 22 and 23 Dec (619 min against 620). On a post, say "the days are at their shortest" and "the noon sun is at its lowest" (38.0° from 21 to 24 Dec).

