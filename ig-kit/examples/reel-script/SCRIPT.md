# SCRIPT — Batra Uncle · The washing

Worked example of a reel script. It was written on 20 Dec 2026 from the finished reel
`instagram/2026-12-29-batra-uncle-washing/` (Rajat, 19 Dec 2026: "Nice. Schedule it"), so a
scheduled run has a shape to copy. The picture prompts actually used on 19 Dec are not in the
repo; the ones below describe the finished pictures.

- Publish date: Tue 29 Dec 2026, 7:30 PM IST
- Pillar: Blind spot
- Length: 23.5 s (three scenes and a 5 s end card)
- State: script only. No pictures, no video. Linted with `--script`.

## The one idea

Winter washing shows which balcony gets the sun.

## Hook

Picked: **Washed on Sunday. Still wet on Wednesday.** (then and now)

Not picked:
- Look where the neighbours dry their clothes. (the small sign)
- Same tower. One balcony dries the washing. One doesn't. (same, but)

## Scenes

Every scene is one new picture that fills the whole 9:16 frame. Captions sit at the top.

| # | Seconds | Chip | Caption | The picture | Speech |
|---|---|---|---|---|---|
| 1 | 5.0 | WINTER WASHING | Washed on Sunday. **Still wet on Wednesday.** | Meera and Kabir's balcony on a grey winter day. No direct sun. Kabir holds up a dripping white shirt. Meera holds a red bucket of wet clothes. A full drying rack in front. | Kabir: Office jaana hai! · Meera: Batra Uncle gets sun! |
| 2 | 5.0 | BATRA UNCLE'S DOOR | So they went to **Batra Uncle's sun.** | Batra Uncle's front door, warm light from inside. He opens it and stares. Meera holds the bucket. Kabir stands behind her under a tall pile of clothes. | Kabir: Uncle, bas do kapde. · Batra Uncle: Do? |
| 3 | 8.5 | ONE HOUR LATER | The washing got the sun. **Batra Uncle didn't.** Then, at 4.8 s, chip APARTMENTIQ: Check the winter sun **before you buy.** · hour by hour, on your exact flat | Batra Uncle's sunny balcony, covered in washing lines. He sits in his folding chair in the shade of the clothes, arms crossed. Kabir peeks from behind a towel. Meera pegs up a shirt. Dhoop the cat sleeps in the one patch of sun on the floor. | Meera: Uncle, chai milegi? · Batra Uncle: Pehle dhoop wapas do. |

## End card (5 s)

Standard words: See the sun your flat **actually gets.** · Free report during pre-launch · apartmentiq.in · Scenes are illustrative.

Picture: a close-up of Batra Uncle whispering behind his hand, washing in the sun behind him.

Share corner, pops in at 1.8 s. Batra Uncle: **Send this to the friend whose washing never dries.**

## Numbers

None. `sources` is empty. If a script has a number, list it here as: the value, then the
`sun_facts.py` line that printed it.

## Light check

Scene 1 says no sun, so the picture has no hard patch of sun and no sharp shadows.
Scenes 2 and 3 are sunny. No clock time is named, so there is no sun direction to check.
If a caption names a month and an hour, run `sun_facts.py --time` and write the sun's
direction and height here, so the picture can be checked against it.

## Picture prompts (for the live chat that builds the reel)

Each picture is saved in this folder under the name the spec gives it: `pictures/wet.jpg`,
`pictures/door.jpg`, `pictures/blocked.jpg` and `pictures/end.jpg`. 9:16, 720 px wide or more.

Start each from the still prompt block in `series/the-flat-hunt/SERIES.md`
("Generate one still image, vertical 9:16, with Nano Banana ..."), attach the reference
picture for the characters in the scene, and end with "Keep the top third of the picture
plain. No text, no signs, no logos."

1. Scene: an apartment balcony high in a tower on a grey, hazy winter day, other towers faint in the mist. No direct sunlight and no patch of sun. The same man in the teal henley shirt holds up a dripping white shirt and looks worried. The same woman in the yellow kurta holds a red bucket of wet clothes and looks up. A drying rack full of wet clothes in front of them.
2. Scene: the front door of a flat, seen from inside the corridor, warm light coming from the flat. An older man in a maroon woollen cap and muffler and a mustard sleeveless sweater has just opened the door and stares. The same woman in the yellow kurta stands at the door with a red bucket of clothes. The same man in the teal shirt stands behind her carrying a pile of clothes taller than his head.
3. Scene: a sunny apartment balcony with washing hung on lines along both sides and overhead. The same older man sits in a green folding chair in the shade of the clothes, arms crossed, a pair of socks on his cap. The same man in the teal shirt peeks from behind a towel. The same woman in the yellow kurta pegs up a shirt. The same ginger tabby cat sleeps in the one patch of sun on the floor.
4. End card: a close-up of the same older man whispering behind his hand, a wooden clothes peg on his cap, washing in the sun behind him. Keep the top half of the picture plain.

## What happens next

A scheduled run stops here. In a live chat: make each picture as a free still, show Rajat
the storyboard (CONTENT_RULES.md lesson 15), then build the reel with `reel.py` as
CONTENT_RULES.md section 11, item 4 says.
