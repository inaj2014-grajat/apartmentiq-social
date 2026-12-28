# SCRIPT — The Flat Hunt · Dhoop's March bed

Written 20 Dec 2026 in a live chat. Rajat said "Yes" to a draft of "a March/December sequel script for 31 Dec".
It returns to the idea of the first reel, `instagram/2026-11-27-march-vs-december/`. That reel was boosted (Instagram
shows "Boost again"), so its play count is not proof that the idea works unpaid. This reel is a test.

- **Revision 2, 28 Dec 2026.** Rajat said "Yes" in chat to a new opening (the "Vanish" cut) and two stills. Nothing else is agreed yet.
- Publish date: **not set.** 31 Dec went to "Same floor, which side?" (Rajat, 21 Dec 2026). The folder and `spec.json` still carry the old date; change it when Rajat picks a new one.
- Pillar: Blind spot
- Length: 24.0 s (three scenes and a 5 s end card)
- State: script, plus the two opening stills. No reel. Linted with `--script`.

## The one idea

A spot that is sunny in March can get no sun in December, because the sun is lower.

## Hook

Picked (revision 2): **Sunny in March. No sun here in December.** (then and now). It lands at 1.5 s, after the cut.
Revision 1 used: In March, this was the sunniest spot.

Not picked:
- The cat left his bed. Look up. (the small sign)
- Same balcony. Same bed. Different month. (same, but)

## Scenes

| # | Seconds | Chip | Caption | The picture | Speech |
|---|---|---|---|---|---|
| 1 | 4.5 | SAME BED · DECEMBER (from 1.5 s) | From 1.5 s: Sunny in March. **No sun here in December.** | **The Vanish cut.** 0 to 1.0 s, `march.jpg`: Dhoop asleep in his bed in a hard patch of sun, no words. At 1.0 s, a hard cut to `december_empty.jpg`: same framing, no sun, empty bed. | none |
| 2 | 5.0 | THE NEW OWNER | The sun moved out. **Chhaya moved in.** | Same balcony, still in shade. Chhaya the dog is squeezed into the tiny bed, delighted. Dhoop sits beside it and glares. | Dhoop: I want a refund. · Chhaya: I want to stay. |
| 3 | 9.5 | NOON SUN · NOIDA | 21 March: 61.3° up. **21 December: 38.0°.** Then, at 5.0 s, chip APARTMENTIQ: Check every season **before you buy.** · hour by hour, on your exact flat | From behind, Kabir in a shawl and Meera look up from the shaded balcony at the tower opposite. The sun is hidden behind it, with a bright rim of light at its edge. | Kabir: We only visited in March. |

## Movement, light, camera, sound (scene 1)

- Movement: the cut is the only action. Dhoop is asleep, so he holds still before it.
- Light: the bright spot is the sunlit floor round the bed. After the cut there is no bright spot, on purpose.
- Camera: locked. The two pictures must line up, or the cut looks like a mistake.
- Sound: a warm bed under March. It thins to a cold one on the cut. No whoosh.

## The kit cannot build scene 1 yet

`reel.py` shows one picture a scene and puts the hook up from frame 1. It needs `picture_then` and `lines_from_s`
(both already in `spec.json`), added with tests (PLAYBOOK.md section 6). Until then the build ignores them.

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
2. `pictures/december.jpg`. Same balcony, same camera angle, same teal bed, same tower opposite. A cold clear winter midday. The sun is hidden behind the opposite tower. No direct sunlight and no patch of sun on the balcony. The same black labrador is squeezed into the small cat bed, far too big for it, very happy. The same ginger tabby cat sits next to the bed and glares at the dog.
3. `pictures/tower.jpg`. Same balcony in the same winter shade, seen from behind the couple. The same man in the teal henley shirt with a grey shawl round his shoulders and the same woman in the yellow kurta look up at the opposite tower. The sun is hidden behind the tower, with a thin bright rim of light along its edge. No patch of sun on the balcony.
4. `pictures/end.jpg`. Close-up of the same ginger tabby cat wrapped in a grey shawl, looking straight at the camera, unimpressed, the shaded balcony blurred behind him. Keep the top half of the picture plain.

## What happens next

Rajat's yes to these words and a date, then three more free stills (december, tower, end) as a storyboard, the kit change, then the build (CONTENT_RULES.md section 11, item 4).
