# SCRIPT — The Flat Hunt · Dhoop's March bed

Written 20 Dec 2026 in a live chat. Rajat said "Yes" to a draft of "a March/December sequel script for 31 Dec".
It returns to the idea of the first reel, `instagram/2026-11-27-march-vs-december/`. That reel was boosted (Instagram
shows "Boost again"), so its play count is not proof that the idea works unpaid. This reel is a test.

- Publish date: Thu 31 Dec 2026, 7:30 PM IST
- Pillar: Blind spot
- Length: 24.5 s (three scenes and a 5 s end card)
- State: script only. No pictures, no video. Linted with `--script`.

## The one idea

A spot that is sunny in March can get no sun in December, because the sun is lower.

## Hook

Picked: **In March, this was the sunniest spot.** (then and now)

Not picked:
- The cat left his bed. Look up. (the small sign)
- Same balcony. Same bed. Different month. (same, but)

## Scenes

| # | Seconds | Chip | Caption | The picture | Speech |
|---|---|---|---|---|---|
| 1 | 5.0 | THE BALCONY · MARCH | In March, this was **the sunniest spot.** | A round cat bed in a hard bright patch of sun on the balcony. Dhoop sprawls in it. Meera crouches beside it, pleased. | Meera: Dhoop, your new bed. · Dhoop: Finally. Some respect. |
| 2 | 5.0 | SAME SPOT · DECEMBER | In December, the sun **didn't reach it.** | Same balcony, same bed, all in shade. Chhaya the dog is squeezed into the tiny bed, delighted. Dhoop sits beside it and glares. | Dhoop: I want a refund. · Chhaya: I want to stay. |
| 3 | 9.5 | NOON SUN · NOIDA | 21 March: 61.3° up. **21 December: 38.0°.** Then, at 5.0 s, chip APARTMENTIQ: Check every season **before you buy.** · hour by hour, on your exact flat | From behind, Kabir in a shawl and Meera look up from the shaded balcony at the tower opposite. The sun is hidden behind it, with a bright rim of light at its edge. | Kabir: We only visited in March. |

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
Scene 1: sun high, short shadows, hard patch. Scenes 2 and 3: no patch of sun anywhere on the balcony.

## Picture prompts (for the live chat that builds the reel)

Start each from the still prompt block in `series/the-flat-hunt/SERIES.md`, 9:16, and end with "Keep the top third of
the picture plain. No text, no signs, no logos." Make picture 1 first and attach it to 2 and 3, so the balcony, the
bed and the tower stay the same.

1. `pictures/march.jpg`. Scene: the balcony of a flat high in a tower, one other apartment tower directly opposite. Bright spring midday, the sun high above the top of the opposite tower, a hard bright patch of sun on the balcony floor. A small round teal cat bed sits in the patch. The same ginger tabby cat sprawls in it on his back. The same woman in the yellow kurta crouches beside the bed, smiling.
2. `pictures/december.jpg`. Same balcony, same camera angle, same teal bed, same tower opposite. A cold clear winter midday. The sun is hidden behind the opposite tower. No direct sunlight and no patch of sun on the balcony. The same black labrador is squeezed into the small cat bed, far too big for it, very happy. The same ginger tabby cat sits next to the bed and glares at the dog.
3. `pictures/tower.jpg`. Same balcony in the same winter shade, seen from behind the couple. The same man in the teal henley shirt with a grey shawl round his shoulders and the same woman in the yellow kurta look up at the opposite tower. The sun is hidden behind the tower, with a thin bright rim of light along its edge. No patch of sun on the balcony.
4. `pictures/end.jpg`. Close-up of the same ginger tabby cat wrapped in a grey shawl, looking straight at the camera, unimpressed, the shaded balcony blurred behind him. Keep the top half of the picture plain.

## What happens next

Rajat's yes to these words, then four free stills as a storyboard, then the build (CONTENT_RULES.md section 11, item 4).
