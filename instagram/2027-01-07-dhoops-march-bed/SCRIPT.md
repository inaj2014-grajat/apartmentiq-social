# SCRIPT — The Flat Hunt · Dhoop's March bed

> **Superseded on 2 Jan 2027.** This is the revision 3 script. The finished reel is revision 5: `spec.json`, `caption.txt`, `reel-r5.mp4`. Its pictures are in `pictures/` with `-r3` in the name.

Written 20 Dec 2026 in a live chat. Rajat said "Yes" to a draft of "a March/December sequel script for 31 Dec".
It returns to the idea of the first reel, `instagram/2026-11-27-march-vs-december/`. That reel was boosted (Instagram
shows "Boost again"), so its play count is not proof that the idea works unpaid. This reel is a test.

- **Revision 3, 29 Dec 2026.** Rajat: "Yes" to 7 January, the three stills and the kit change, then "And hooks need to be stronger". New hook, new ask in scene 3, all five pictures made. Revision 2 (28 Dec) brought in the Vanish cut.
- Publish date: Thu 7 Jan 2027, 7:30 PM IST
- Pillar: Blind spot
- Length: 24.0 s (three scenes and a 5 s end card)
- State: script with all five pictures. A draft was built to test the kit and shown to Rajat. It is not in the repo and not approved.

## The one idea

A spot that is sunny in March can get no sun in December, because the sun is lower.

## Hook

Picked (revision 3): **Flat bought in March. This is December.** (then and now; `CONTENT_RULES.md` lesson 34). 7 words. It lands at 1.5 s, after the cut. It is about the viewer's decision and leaves "so what went wrong?" open; scene 3 answers it.
Revision 2 used "Sunny in March. No sun here in December.", which gave the answer away. Revision 1 used "In March, this was the sunniest spot."

Not picked:
- The cat left his bed. Look up. (the small sign)
- Same balcony. Same bed. Different month. (same, but)

## Scenes

| # | Seconds | Chip | Caption | The picture | Speech |
|---|---|---|---|---|---|
| 1 | 4.5 | none | From 1.5 s: Flat bought in March. **This is December.** | **The Vanish cut.** 0 to 1.0 s, `march.jpg`: Dhoop asleep in his bed in a hard patch of sun, no words. At 1.0 s, a hard cut to `december_empty.jpg`: same framing, no sun, empty bed. | none |
| 2 | 5.0 | THE NEW OWNER | The sun moved out. **Chhaya moved in.** | Same balcony, still in shade. Chhaya the dog is squeezed into the tiny bed, delighted. Dhoop sits beside it and glares. | Dhoop: I want a refund. · Chhaya: I want to stay. |
| 3 | 9.5 | NOON SUN · NOIDA | 21 March: 61.3° up. **21 December: 38.0°.** The words wait until 1.6 s, so the sun behind the roof is seen first. Then, at 5.0 s, chip APARTMENTIQ: Tell us your tower and floor. **Get its December sun, free.** · Noida and Gurugram · apartmentiq.in | From behind, Kabir in a shawl and Meera look up from the shaded balcony at the tower opposite. The sun is hidden behind it, with a bright rim of light at its edge. | Kabir: We only visited in March. |

## Movement, light, camera, sound (scene 1)

- Movement: the cut is the only action. Dhoop is asleep, so he holds still before it.
- Light: the bright spot is the sunlit floor round the bed. After the cut there is no bright spot, on purpose.
- Camera: locked. The two pictures must line up, or the cut looks like a mistake.
- Sound: a warm bed under March. It thins to a cold one on the cut. No whoosh.

## Kit

`picture_then` and `lines_from_s` were added to `reel.py` on 29 Dec 2026 with 13 tests (73/73 pass).

## End card (5 s)

Standard words: See the sun your flat **actually gets.** · Free report during pre-launch · apartmentiq.in ·
Scenes are illustrative. Sun angles: flat ground, clear sky.

Picture: close-up of Dhoop wrapped in Kabir's shawl, unimpressed.
Share corner at 1.8 s. Dhoop: **Send this to someone who visited in March.**

## Numbers

- 61.3°: `sun_facts.py --place noida --date 2026-03-21`, noon_altitude_deg
- 38.0°: `sun_facts.py --place noida --date 2026-12-21`, noon_altitude_deg

Both are the sun's height at solar noon, over flat ground under a clear sky. Neither is a flat's sun hours.

## Light check

The balcony faces south. The tower stands opposite, to the south, the same size in every picture. From the bed its
top is between the two noon heights: the March sun passes over it, the December sun goes behind it.
March picture: sun high, short shadows, hard patch. After the cut, and in scenes 2 and 3: no patch of sun anywhere on the balcony.

## Picture prompts (for the live chat that builds the reel)

Start each from the still prompt block in `series/the-flat-hunt/SERIES.md`, 9:16, and end with "Keep the top third of
the picture plain. No text, no signs, no logos." Make picture 1 first and attach it to 2 and 3, so the balcony, the
bed and the tower stay the same.

1. `pictures/march.jpg`. **Made 28 Dec 2026** (0 credits). The balcony seen straight on, one tower opposite, a teal bed in a hard patch of sun, Dhoop asleep in it. No people.
1b. `pictures/december_empty.jpg`. **Made 28 Dec 2026** (0 credits) with Flow's Edit on picture 1: same framing, empty bed, even cool shade. The first try kept railing shadows on the wall and a cast shadow by the bed, which need direct sun, so it was edited once more in Flow and the faint remains were retouched by code on the right wall and the floor by the bed. Flow's mark was not touched (0 pixels changed). Attach this one to 2 and 3.
2. `pictures/december.jpg`. **Made 29 Dec 2026** (0 credits), from 1b with Flow's Edit. Chhaya squeezed into the bed, smiling; Dhoop beside it, glaring.
3. `pictures/tower.jpg`. **Made 29 Dec 2026** (0 credits). Kabir in a shawl and Meera, from behind, look up at the tower. The sun is behind its roof.
4. `pictures/end.jpg`. **Made 29 Dec 2026** (0 credits). Dhoop in a grey shawl, unimpressed.

Retouched by code after Flow, never on Flow's mark (0 pixels changed): leftover sun shadows on the right wall (1b, 2, 3) and the floor (1b, 2); in 3 the glow was lowered so its centre sits behind the roof line, not above it.

## What happens next

Rajat looks at the draft. On his yes: remove `script_only`, build into this folder, lint without `--script`, push, update the Notion row. He sets Approved himself.
