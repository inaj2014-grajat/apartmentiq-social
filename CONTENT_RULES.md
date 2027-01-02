# ApartmentIQ Instagram: content rules

What Rajat has approved and rejected, in his words where he gave them. Read all of it before
writing a post. Where this file and a skill disagree, this file wins. Where Rajat says something
new, his word wins, and the lesson is added here in the same run.

After this file, read `PLAYBOOK.md`: it explains the thinking behind these rules, so the same call
can be made on a case the rules do not cover.

## 1. Rulings (Rajat, 2026-11-27)

| Question | Ruling |
|---|---|
| Real app or website screens in posts | **Never, with two exceptions, in reels: the society view** (Rajat, 2026-12-29) **and the sun moving inside a flat** (Rajat, 2027-01-01). How: section 12. |
| Naming a real society or builder with its numbers | **Not yet.** Raise it again after a month of posts. |
| Who approves | Rajat approves every post himself in Notion. |

From the first film brief (2026-11-25): "photo realistic, state of the art graphics.. dont use images from the apartmentiq website.. consider the audiance as retail custmers looking for buying or renting.. the video should start with enaging hook and should be able to retain the audiance throughout".

- **Posts are funny, relatable stories from normal daily life, and pictures are not repeated from post to post.** Rajat, 2026-11-28. How: lessons 12 and 13.
- **An approved post goes into the Buffer queue as soon as a run finds it approved, not on its publish day.** Rajat, 2026-12-01: "Going forward make sure that the posts are uploaded to buffer as and when you find them approved in notion". How: section 8.
- **Every post is a reel. No new carousels.** Rajat, 2026-12-20, on being told the Sunday draft run still made carousels for Tuesday and Saturday: "Change them to reels as per latest agreed format." How: lesson 30 and section 11.
- **The cast appears in carousels and single posts too, not only in reels, and they talk.** Rajat, 2026-11-28: "i want these charectors to be used in carousals and posts as well", then "nice.. we will keep it to thi theme.. and i want charectors to interact (dog and cat to talk in as well)". How: section 7.

## 2. What the product may claim (read from the live site, 2026-11-27)

- "See the sun your flat actually gets."
- 3D sunlight analysis for modelled societies in Noida, Gurugram, Greater Noida, Greater Noida West, Ghaziabad and Yamuna Expressway. Nowhere else. (Coverage re-read from the live homepage, 2026-12-31; before that, Noida and Gurugram only.)
- Hour by hour, season by season, for your exact flat.
- Free while in pre-launch. Most reports ready within 48 hours.
- Works for new, resale and rented flats.
- The Sun Score is the hours of direct sun a flat gets on 21 December.
- The model leaves out trees, temporary structures and buildings not yet sanctioned.

Not live, so never claimed: heat, wind, noise, privacy, view, Vastu, valuation, any score other than sun.
If the site changes, this section is re-read from the site before the next draft.

## 3. Numbers

Every number comes from `ig-kit/sun_facts.py` and is listed in the post's `sources`. A sun angle or a
shadow length is a fact about the sky over flat ground. It is never presented as a flat's sun hours.

## 4. Lessons from Rajat's reviews

1. **Compare like with like.** First cut said "You saw the flat at 11 AM" then "You'll live in it in December". Rajat: "i dont think that 'you'll live in t in dec' in working here.. as the previous frame didnt talk about the month". Fix: both halves name a month, and both labels carry the same hour.
2. **Never repeat a shot to make the second point.** The second scene re-used the walk-in, darkened. Rajat: "the walking in 2nd frame is repetitive.. ned something else to emphasise the point of low sunlight experience". Fix: a new scene that shows living with low sun (lamp on at 11 AM, shawl, laundry indoors, a tower in the window).
3. **Say what is true, no stronger.** "The tower next door decides your sunlight" became "can take your sunlight". Prefer "can" to "decides", "will" or "always".
4. **One caption edit so far, not yet a rule:** on the first reel Rajat cut "from sanctioned drawings and RERA filings" from the caption. Do not put that phrase in a caption unless he asks for it.
5. **ApartmentIQ does not build towers, so do not say "build" after footage of one going up.** The 3 Dec reel showed a plan growing into a tower, then the line "We build the towers in 3D". Rajat: "It seems to covey that we create the neighbour tower". Fix: say what we do to the sun, not to the tower: "We trace the real sun on your exact flat", "3D sunlight analysis". (The first reel's "We build your tower in 3D" was approved, but it had no construction footage before it.)
6. **Set the story where the viewer lives, then make the point.** The 3 Dec reel first showed a drawing on a table growing into a lone tower over low houses. Rajat: "doesnt make sense.. it needs to show tower being built among already existing tower neighbourhood and then convey the message". Fix: open on existing apartment towers (the viewer's home), show the new tower going up on the plot next door, show its shadow on the neighbouring tower, then the ApartmentIQ line.
7. **Reels are a series: The Flat Hunt, in stylised 3D animation, with a cast.** Rajat, 28 Nov 2026: "i want to create a animated microseries on this theme". The first look (a miniature diorama) was withdrawn after he saw episode 1: "i am looking for a different animation style.. colorful, trendy.. and a storyline with charectords, including animals". He then picked stylised 3D from three style stills ("a") and asked for episode 1. The cast is Meera, Kabir, Dhoop the ginger cat who only sleeps in the sun, Chhaya the black dog who only sleeps in the shade, and Gutar the pigeon. Every Thursday reel is an episode unless Rajat says otherwise. The cast, the world, the prompt blocks, the fixed closing scene and the episode list are in `series/the-flat-hunt/SERIES.md`: read it before any reel work. It replaces the "Blind spot reels" topic list in the `aiq-ig-publisher` skill.
8. **Show the look before spending on it.** A style named in words and one 8 second test did not predict Rajat's reaction to the diorama: 96 credits went on a look he withdrew. Fix: for a new look, show two or three style stills first (stills cost 0 credits in Flow), then one moving test in the look he picks, then the episode. Inside an episode, make each shot's first frame as a still and check it before animating it.

9. **A hook must be clear on first read.** Episode 1 opened with "You toured the sample flat. You're buying another." Rajat, 28 Nov 2026: "very confusing". "Another" left the reader to work out which flat was meant. Fix: "The sample flat is sunny. Will yours be?" Say the two things by name ("the sample flat", "yours", "your flat") and do not make the reader decode a clever turn. Before using a hook, read it alone with no picture: if it needs a second read, rewrite it.

10. **A line of speech must make sense for the one who says it.** Meera, sitting beside her own lamp, was given "Lamp on at noon?". Rajat, 28 Nov 2026: "lamp on at noon baloon? why". She would not ask about a lamp she switched on, and the picture is an afternoon, not noon. Fix: Meera "It's daytime, Dhoop." and Dhoop "Not in here." Before using a line, ask who is speaking, to whom, and whether they would say it. A line written only to explain the picture to the viewer is a caption: put it in the caption.

11. **A new revision must be visible on the Notion page itself.** The 1 Dec carousel was redrawn with the cast and its Media URLs were updated, but the page body still showed the old slides. Rajat, 28 Nov 2026: "i dont see the latest version there with chrectors". The episode 1 page still linked the withdrawn diorama reel. Fix: on every revision, replace the page body (the slide images, or the watch link and contact sheet), say which revision it is in one line, then fetch the page and check. If a file keeps its name between revisions (`contact.jpg`), add `?v=r<revision>` to its URL in the page body so Notion does not show a stored copy.

12. **Do not repeat pictures from post to post.** Five December carousels were drawn from the same six library pictures. Rajat, 28 Nov 2026: "But it's the same images". Fix: before choosing a picture, read the Slides and Run Log of the last 12 rows and leave out every picture they used. In a live chat, make new pictures for the post (0 credits in Flow). A scheduled run cannot make pictures: it uses the least recently used picture that fits, writes `cast: new pictures needed for <topic>` in Run Log, and says so in its final message.

13. **Every post is a funny, relatable story from normal daily life.** The same five carousels were a lesson with one illustration, set mostly on site visits. Rajat, 28 Nov 2026: "And it should be stories from normal daily life", then "We are creating micro series which are funny and relatable". Fix: a carousel is a short story with the cast at home: a winter morning on the balcony, coming home from work, the washing, the cat and the dog wanting opposite things. Shape: picture beats first (setup, turn, punchline; two or three pictures), then one slide with the true, sourced fact, then what to do, then the end card. The joke belongs to the cast and the speech bubbles. The fact stays exact. A site visit appears only when the story needs one. Worked examples: `instagram/2026-12-05-what-a-sun-score-is/` and `instagram/2026-12-08-december-sunset/` (revision 2 of each). Rajat on seeing them, 28 Nov 2026: "Good. Let's update memory so that w continue to get good content". That is a yes to the shape in chat. Each post still needs Status Approved in Notion before it goes out.

14. **A flaw you can see is fixed before the post is shown. It is never shipped with a note.** The 15 Dec carousel went to Rajat with a slide whose picture did not show its words (the words said a far building's shadow can reach you; the balcony in the picture was not in shadow), and the report listed it as "the loosest picture". Rajat, 28 Nov 2026: "If you know there is a loose picture why do we have it". Fix: if the picture does not show what the words under it say, remake the picture (0 credits in a live chat) or change the words, then show the post. A report lists only what could not be fixed, and says why. In a scheduled run, which cannot make pictures, change the words to fit the best picture; if nothing fits, hold the post, title the row `HOLD: picture needed` and say so in the final message.

15. **Show the script, then the storyboard, then build.** Rajat, 7 Dec 2026: "draft content for next week. Show me script for each first. Then create storyboards. And then the content itself." Fix: for a live week, send every script first and wait; then one free still per picture or scene, laid out as a storyboard with the words under each frame, and wait; then build. Scheduled runs are not affected.

16. **Speech bubbles stay on reels even when the cast speaks aloud.** (Replaced for voiced reels by lesson 22, 9 Dec 2026.) Rajat, 7 Dec 2026, approving the episode 2 storyboard: "Yes. Add text bubbles". Every spoken line also shows as a bubble, timed to when it is spoken.

17. **A bubble that answers another sits lower than the bubble it answers.** People read top to bottom. Put the question higher, the reply lower, and never let one bubble's tail run behind another bubble. Found while placing the 21 Dec bubbles.

18. **Click Flow's credit quote by element reference, never by screen position.** 7 Dec 2026: on the episode 2 scene 2 quote, a click by position landed on "Always approve in project" because the chat panel had shifted. That set the agent setting "Confirm before generating" to Never. It was set back to Always the same minute and checked after a reload (radio `aria-checked=true`); no extra credits were spent. Fix: find the radio named exactly "Approve" in the newest quote with `find`, click that reference, then read back that only "Approve" is checked. After any slip, open Agent settings and confirm "Always" before the next clip.

19. **When a character moves during a reel scene, place the reply bubble for where they are at the end of the scene.** 7 Dec 2026, episode 2 scene 2: Dadi crouches while her bubble is on screen, and a bubble placed at her standing head ended up over her face. Pull a frame near the cut as well as at the bubble's start, and check both.

20. **Each episode ends on its own closing scene, not the shared Dhoop one.** Rajat, 7 Dec 2026, on episode 2: "The last frame of dhoop knowing the sun location doesn't fit the reel". Fix: scene 4 is a new clip that pays off this episode's story (episode 2: Dadi and Dadu in a wide patch of winter sun, Dhoop in Dadi's lap). Keep the scene 4 caption pattern: a story line ending "Now you can too.", then the APARTMENTIQ line. 24 credits more per episode.

21. **Check the people's movement frame by frame before using a clip.** Rajat, 7 Dec 2026: "Dadi's movement is abrupt and needs to be corrected." The first scene 1 clip had Dadi walk into the room and then spin round. Fix: pull the first 3 seconds at 6 frames a second and look for turns, reversals or jumps. Write prompts for one steady direction ("never turns around, no sudden turns or jumps").

22. **Voiced reels use lip-synced close-ups and subtitles, not speech bubbles.** Rajat, 9 Dec 2026, on "The parking gets sun": "1st frame meera's audio and lips are not in sync. why do we needbubbles now.. we should create frames in closeup, different views so that we know who is talking and in what context... make it a professional reel", then "I need captions". Fix: each spoken line is its own close-up of the speaker, made in Flow with the speaker saying the line. Then ElevenLabs Voice Changer turns Flow's audio into the approved voice, which keeps the lip timing. Each line is burnt in as a subtitle with the speaker's name. This replaces lesson 16 for voiced reels. Reels without voices keep bubbles.

23. **Use a voice only after Rajat has heard and approved it.** Approved voices (9 Dec 2026): Kabir, Meera and Dhoop are saved in ElevenLabs "My voices"; Chhaya is the library voice Lalita. Dadi (10 Dec 2026): the designed voice saved as "Dadi" in "My voices" (Rajat picked option 2 of 3: "dadi 2"). Dadu has no approved voice yet. Rajat on the drafts: Dhoop "needs to be heavy", "more havier"; Meera "can be slightly more girly". A first attempt used voices he had not approved. Rajat: "use the approved accents".

24. **Make voice audio only on a paid ElevenLabs plan.** Audio made on the Free plan has no commercial licence, and it never gains one later. On 9 Dec 2026 the Starter plan had lapsed, so all 8 lines of "The parking gets sun" were redone after Rajat resubscribed. Fix: before any TTS or Voice Changer run, check that the plan is paid and active. If it is not, stop and tell Rajat. Never pay or subscribe yourself.

25. **Check every spoken line in the final mix, not only in each clip.** In the mix, Kabir's "All yes" was heard as "Oh, yes". A paid Voice Changer clip also added a non-speech sound after Chhaya's line, under the end card. Fix: run speech-to-text on each clip and again on the final mix. Every line must read correctly and fall inside its subtitle window. Also compare the level after each line with the source. Fade out any sound that is not speech.

26. **The sun point must be visible at a glance.** Rajat, 9 Dec 2026, on the parking scene: "The car should be more sunny. Yes. Need more contrast". Fix: when a scene is about sun against shade, the sunlit part must be clearly brighter and warmer than the shaded part. Check the still before spending credits on video.

27. **Carousels are not being seen; turn them into reels.** Rajat, 15 Dec 2026: "not getting any views on carousals.. best to convert them to reels". Buffer, read 15 Dec (metrics of 14 Dec): carousels of 1, 5, 8 and 12 Dec had 4, 2, 4 and 0 views; reels of 27 Nov, 3 and 10 Dec had 10, 26 and 64. Seven posts, so an early signal, not proof. Done: the 15, 19 and 21 Dec carousels were rebuilt as still reels (revision 2, section 9) and went back to Pending Approval. The carousel versions are kept as `spec-r1.json` and `caption-r1.txt`. Decided 20 Dec 2026: the Sunday draft run drafts reels too, never carousels (lesson 30). Section 9, item 3 still holds for the still-card format. When reusing a carousel picture in a still reel, re-place the bubbles: they are drawn larger there, and positions that were clear on the slide can overlap or cover hair.

28. **The hook is on screen from the first frame of every reel.** Rajat, 2027-01-02, on the Sankranti reel, whose hook landed at 1.2 seconds: "The first frame should have the text". This replaces the older lesson below wherever the two differ. Words that are true only after a cut wait for the cut, but the first frame still carries a line (example: "Flat bought in March." on frame 1, then "This is December." when the picture changes). `reel.py` refuses `lines_from_s` in scene 1. The older lesson: **in the first 3 seconds the picture tells the story.** Rajat, 17 Dec 2026, on a reel with its hook in a panel above a still 3D flat: "The eyes remain on the plan in the first 3 seconds and no one will read the text. So it will be skipped". Fix on that reel (22 Dec, `instagram/2026-12-22-sun-taken-planned-tower/`): the event comes first with no words (the tower rises and the sun leaves the room by about 1 second), then the picture stops and dims, and the hook lands in the middle of the frame at about 1.4 seconds. On this reel that replaces "hook on screen from frame 1". Untested: whether it holds viewers better. Compare its 3-second hold with the first boosted reel (19% of plays reached 3 seconds).

29. **A planned tower may be claimed only with its limit.** The app loads sanctioned towers that are not built yet, but only for societies already in our data, within 1.5 km (`apartmentiq-web/lib/planned.ts`, read 17 Dec 2026). Say "Planned towers are included where we hold their sanctioned plans." Never say every planned tower is covered.

30. **Tuesday and Saturday are reels too, in the full-screen picture format.** The Sunday draft run of 20 Dec 2026 reported that it was still set to draft carousels for Tuesday and Saturday. Rajat, 20 Dec 2026: "Change them to reels as per latest agreed format." Fix: no run drafts a carousel. The format is the one he passed on 19 Dec (section 11, item 2). A scheduled run in the cloud cannot make the pictures that format needs, so it files a reel script and the reel is built in a live chat (section 11, items 3 and 4). The lint keeps a script out of Buffer. Not tested yet: a scheduled run filing a script row. The first one is due on Sunday 27 Dec 2026.

31. **Do not build a reel on something the viewer already knows.** A 3D reel compared low floors with high floors. Rajat, 20 Dec 2026: "It is understood that higher floors get more sunlight. We should focus on side." Fix: before building, ask what the viewer learns that they did not know. The reel was redone as one floor with four sides (east, north, west, south).

32. **A graph in a reel must explain itself, and must not look like part of the scene.** Rajat, 20 Dec 2026, on bars drawn beside a 3D tower: "The bar graph looks like another tower because it's too close and similar color", then "The graph should show floor number and other info. There is no legend so no one can understand". Fix: draw the graph flat, apart from the buildings, in a colour the scene does not use. Give it a title, a label and a value with its unit on every bar, and a legend or direct labels.

33. **A 3D scene needs a real neighbourhood, not plain blocks, and the music must not drop out.** Rajat, 20 Dec 2026: "There needs to be tower on other side as well. Currently it's very basic", and on the sound, "The music stops at 2-3 sec". Fix: balconies, plants, people's things and a skyline. Keep one steady music bed from start to end; the kit's "dark" mood is sparse and sounds like a stop.

34. **Hooks need to be stronger.** Rajat, 29 Dec 2026: "And hooks need to be stronger". What Buffer showed that day (metrics of 29 Dec): the six reels of 17 to 26 Dec had 107 to 127 views each, were watched for 4.0 to 9.2 seconds on average, and had no likes, comments, saves or shares. How many people left in the first 3 seconds was not available. The likely fault: our hooks describe a scene ("He takes a chair to every flat visit.") or give the answer away ("Sunny in March. No sun here in December."), so the viewer has no reason to stay. Fix, for every new reel:
   - **Something happens in the first second, before any words** (lesson 28). The kit can do it with a cut inside the scene: `picture_then` and `lines_from_s`.
   - **The hook is about the viewer's flat, money or decision**, not about the cast. The cast acts it out.
   - **It leaves one question open.** The next scene answers it. If the hook can stand as the whole message, rewrite it.
   - **Cover the picture and read it. Then cover the words and look.** Each must make someone want the other.
   - The hook gate still holds: 8 words, clear on first read, true, no fear, no shame, no mocking brokers or builders.
   - Example, March bed: "Sunny in March. No sun here in December." became "Flat bought in March. This is December."
   These are craft rules to test, not proven ones. Judge them on the 3-second hold and on sends once there are numbers.

## 5. Caption shape (approved on the first reel)

1. The hook, 125 characters or fewer.
2. One or two short paragraphs: the problem, in plain words.
3. One paragraph: what ApartmentIQ does about it.
4. "Free sun report during pre-launch." and `apartmentiq.in`.
5. "Scenes are illustrative." when the post uses AI footage. For sun-fact posts, one line saying the numbers are for flat ground and a clear sky.
6. Last paragraph: up to 10 hashtags, `#ApartmentIQ` first.

Plain English. Short sentences. No emoji. No exclamation marks.

## 6. Look

Navy, emerald, white. Inter and IBM Plex Mono. 21 December is always blue, 21 June always amber.
Calm and minimal. The renderer holds these; do not restyle a post by hand.

## 7. The cast in carousels and posts (from 2026-11-28)

The cast is Meera, Kabir, Dhoop the ginger cat, Chhaya the black dog and Gutar the pigeon (`series/the-flat-hunt/SERIES.md`). Every new carousel and single post shows them. Posts Rajat approved before this date stay as approved unless he says to redo them.

1. **Slide 1 carries a cast picture.** Give the hook slide `"image": "<name>"`. The picture sits above the hook. This holds for every pillar, including the first-Saturday "How it works" post: "drawn graphics only" there means no app or website screens, not no cast.
2. **One more picture slide in the middle**, type `scene`, where the post says what the point means for a flat. Two or three pictures in a post at most. Number slides (`compare`, `shadow`, `fact`) and the `list` slide stay as drawn. The end card does not change.
3. **Pictures come only from `ig-kit/cast/`.** `cast.json` says what each one shows and what it is for. Open the .jpg and look before using it. A scheduled run cannot make pictures: it picks from this folder. If none fits, use the nearest one and write `cast: no picture fits <topic>` in Run Log, so a new one gets made in a live chat.
4. **The picture must agree with the words.** A slide about a flat with no sun does not get a picture with a sun patch, and the other way round. `cast.json` has a `light` field for this.
5. **Say the scenes are illustrative.** Set `"ai_footage": true` in the spec and put the line "Scenes are illustrative." in the caption. The lint refuses the post otherwise.
6. **Names.** Dhoop, Chhaya, Meera and Kabir may be named in a `sub` line or the caption ("Dhoop the cat", the first time). No surnames. The hook must still make sense to someone who has never seen them.
7. **Never paint on, crop or cover a picture.** Flow's sparkle mark at its bottom right stays visible. The renderer shows the whole picture.

8. **The cast talks, the dog and the cat too.** Rajat, 2026-11-28: "i want charectors to interact (dog and cat to talk in as well)". Speech goes in speech bubbles drawn by the kit (`"say"` in the spec), in reels and on picture slides. Six words at most a line, two bubbles at most in a scene or on a slide. Who says what, and what they never say, is in `series/the-flat-hunt/SERIES.md`, section "Voices". Speech is on-screen text only: no voices in the sound unless Rajat asks.

9. **Bubble positions come from `cast.json`.** Each picture lists a tested `tip` and `box` for every character who has room to speak in it. Copy them into the slide's `say`. Do not guess positions, and do not give a line to a character the picture has no entry for.
10. **A new post starts at revision 1.** Leave `revision` out of a new spec, even though the reference post's spec carries one.

Worked example: `ig-kit/examples/carousel-with-cast/` (a copy of the 1 Dec carousel spec with two pictures and speech). Spec fields: `ig-kit/README.md`.

## 8. Queueing approved posts in Buffer (from 2026-12-01)

Rajat, 2026-12-01: "Going forward make sure that the posts are uploaded to buffer as and when you find them approved in notion". This replaces the old "schedule only rows due today" step in the `aiq-ig-publisher` skill's publish mode. Every other gate stays.

1. **What to queue.** Every row with Status exactly `Approved`, `Buffer Post ID` empty, and Publish Date today or later (IST). Earliest date first.
2. **Same gates as before, for each row.** Re-read the row in SQL mode. Lint its current Caption against its spec. Check every Media URL returns 200. Any failure: Status `Failed`, the reason in Run Log, do not queue.
3. **When it goes out.** `customScheduled`, `dueAt` = its Publish Date at 19:30:00+05:30. If the date is today and it is already past 19:20 IST, use `shareNow`. Payload exactly as in the skill (carousel: images in slide order with alt text; reel: the .mp4 only).
4. **Write the Buffer post id to the row at once**, Status stays `Approved`, Run Log "queued in Buffer for <date> 19:30 IST". Then `get_post` once: it must read `scheduled`.
5. **Buffer queue full** (free plan: 10 scheduled posts). Leave the row `Approved` with no id, Run Log "waiting: Buffer queue full", say so in the final message. The next run tries again.
6. **A queued post must still match Notion.** For every row that has a `Buffer Post ID` and Buffer status `scheduled`:
   - Status is no longer `Approved` (Changes Requested, Pending Approval, Rejected): the old version must not go out. Move the Buffer post to drafts (`edit_post` with `saveToDraft: true`). Keep the id on the row. Run Log "pulled back to Buffer draft". When the row is approved again, put the same Buffer post back on the schedule with the new caption and media. Do not create a second post.
   - Caption or Publish Date in Notion differs from Buffer: re-lint, then update the Buffer post's text or time to match Notion.
   - If Buffer or the run's permissions refuse the edit, change nothing else. Put "ACTION NEEDED" first in the final message: the post title, its date, and that Rajat must remove or fix it in Buffer before 19:30 IST on that date.
   - Unverified (2026-12-01): moving a scheduled post to drafts has not been tested yet. The test was blocked in the chat session. The first real case is the test. Read the result back.
7. **A date that has passed** with no Buffer id: Status `Failed`, Run Log "missed: approved after its date; set a new Publish Date and re-approve". Unchanged.
8. **Which runs do this.** The scheduled task "ApartmentIQ IG publish", which runs every day at 17:47 IST (Rajat, 2026-12-01: "post queued sooner. Don't want to wait for publish days", then "Run it once a day"), and any live chat where Rajat asks. The Sunday draft run still never touches Buffer. A post approved before 17:47 IST is queued that evening. One approved after 17:47 IST on its own date is missed, as before.
9. **A script is never queued** (from 2026-12-20). A row titled `SCRIPT — ...` has no video. Its spec says `"script_only": true`, so the lint in item 2 fails it with "SCRIPT ONLY". The row then goes to `Failed` with that line in Run Log, as item 2 says. Never pass `--script` to the lint in a publish run. More: section 11, item 5.

## 9. Still reels: the 0-credit fallback (from 2026-12-13)

Rajat, 2026-12-13, asking whether HyperFrames could be used "when flow credits are not available". A test reel was made with 0 Flow credits, and he said "Sure" to adding the format to the kit and these rules.

1. **What it is.** A reel whose scenes are cast pictures (`"still"`) or a drawn sun diagram (`"diagram"`), in place of Flow clips. `reel.py` builds it like any reel: captions, bubbles, music bed and the end card are the same. Spec fields: the top of `reel.py`. Worked example: `ig-kit/examples/still-reel/`.
2. **When to use it.** When a reel is due and Flow credits are not available, or when the reel is a sun fact that a diagram shows better than footage. Story episodes where the cast must walk or act still need Flow clips. Voiced reels (lesson 22) never use it.
3. **Who picks it.** Rajat, or a live chat with his go. Scheduled runs do not choose this format on their own until Rajat says they may. This still holds after 20 Dec 2026: the format he asked for then is the full-screen picture reel of section 11, not this still card.
4. **The picture is shown whole.** No zoom, no pan, no crop, nothing over Flow's mark at the picture's bottom right. The movement comes from the caption, the bubbles and the diagram. The kit stops a bubble that runs off the picture or covers the mark.
5. **Diagram numbers are re-computed.** A `noon_angle` label must read exactly as `sun_facts.py` prints it ("21 DEC · 38.0°"), or `reel.py` stops with "TYPED NUMBER". The same labels also need `sources` entries for `lint_aiq.py`, as on any post.
6. **Every other rule holds.** Hook on screen from frame 1. No picture used in the last 12 rows (lesson 12): in a live chat, make new pictures first (0 credits). The picture must show what the words say (lesson 14). Bubble positions from `cast.json`. Caption at the top. `"ai_footage": true` and "Scenes are illustrative." in the caption. Lint, look at `contact.jpg` at phone width, then the Notion row as `Pending Approval`.
7. **Why not HyperFrames in the kit.** The test reel used HyperFrames (HeyGen's open-source HTML-to-video tool). The kit draws the same scenes with Python and ffmpeg, which it already needs, so no Node or Chrome is added. HyperFrames stays an option for one-off motion graphics in a live chat.

## 10. Comments on other accounts' posts (from 2026-12-15)

Rajat, 2026-12-15: "I want you to add a comment in real estate related posts -new society etc in other Instagram accounts", then on the first drafts "make them smaller", then "i want this to be a regular actvity".

1. **Rajat approves every comment.** Queue: Notion "ApartmentIQ — Instagram Comment Queue" (`collection://43758192-6211-81f1-8c58-000b7cd1d91c`). Only a row whose Status is exactly `Approved` is posted, with the text exactly as it stands in the row.
2. **Short.** One question, about 10 words or fewer, in the post's own language (English or Hinglish). A product-mention comment (point 10) may run to two short sentences.
3. **About that post.** It asks about something the post itself says. Never the same or nearly the same comment twice.
4. **No promotion, except as point 10 allows.** No link, no product claim, no "DM us", no tags, no hashtags, no emoji, no exclamation mark. No project or builder name, price or size. Never pose as a buyer.
5. **Few.** At most 3 a run, and one comment per account in 30 days.
6. **Which posts.** Noida or Gurugram homes, 7 days old or newer. Skip posts selling an unregistered or pre-launch project ("pre-launch", "EOI", "investor price", "RERA applied"), and posts about a person, a loss or a dispute.
7. **No automation tools.** Never turn on a growth, autopilot or auto-engage feature in the browser. If Instagram shows a warning, a limit or a login check, stop and tell Rajat.

Approved examples: "Yeh December ki dhoop hai ya poore saal ki?" (a reel on sunlight), "Which floor do homes start on, above the podium?" (a launch with a podium), "Does every flat get two open sides?" (four flats per core). The limits in 5 and 6 are Claude's starting values; Rajat can change them.

8. **Name the society in the tracker.** Rajat, 2026-12-15: "jst add a clumn with socirty name in the notion comment tracker". When drafting, fill the row's `Society` field: name, sector and city, or "none" if the post names no single society. Nothing is filed in the product machine's queue automatically.
9. **Check registration before drafting.** Look up whether the project has a RERA number. If sources say "applied", "coming soon" or "EOI", skip the post (point 6), even when the post itself does not say so. Found 2026-12-15: the comment on the Sector 67A launch went up before this check, and that project has no registration yet.
10. **Some comments may say what we do.** Rajat, 2026-12-29: "Some other comments. Highlighting what we have", then "Yea" to these limits:
   - One line on what we do, always as "we" or "hum", and only after a point that is useful to that post's readers.
   - Only claims in section 2. Never suggest we have modelled the society in the post unless that has been checked.
   - At most 1 in 3 comments mentions the product. The rest stay plain questions.
   - Everything else in this section holds: no link, no "DM us", never the same comment twice, at most 3 a run, one per account in 30 days, and Rajat approves each one in Notion.

## 11. Reels with full-screen pictures, and reel scripts (from 2026-12-19 and 2026-12-20)

Rajat, 2026-12-20: "Change them to reels as per latest agreed format." He was answering a report that the Sunday draft run still made carousels for Tuesday and Saturday.

1. **Every post is a reel.** Tuesday is Sun fact. Thursday is Blind spot. Saturday is Before you buy or rent, and How it works on the first Saturday of a month. No run drafts a new carousel. Carousels already made stay as they are.

2. **The agreed format.** Read on 20 Dec 2026 from the three reels Rajat passed on 19 Dec. His words are from each row's Run Log: `instagram/2026-12-24-batra-uncle-pehle-dhoop/` ("Good to post"), `instagram/2026-12-21-dadi-found-the-sun/` revision 3 ("Ok go schedule") and `instagram/2026-12-29-batra-uncle-washing/` ("Nice. Schedule it").
   - Each scene is one new picture that fills the whole 9:16 frame, as a 1080x1920 clip in `clips/`. The Run Logs say 0 Flow credits. Which tool made the pictures is not recorded in the repo.
   - Three or four scenes, each 4 to 8.5 seconds. With the 5 second end card the three reels run 21.5, 27.5 and 23.5 seconds.
   - The caption sits at the top. On these three reels the hook is on screen from the first frame.
   - Up to two speech bubbles a scene, one answering the other. They are placed in frame pixels, with `say_px` from 36 to 46.
   - The last scene swaps (`then`) to the sourced fact or to the ApartmentIQ line.
   - The end card is a close-up picture with the standard words. A share corner pops in at 1.8 seconds: one character says "Send this to ...". Files: `end.png` and `end-share.png`; spec fields `img`, `img_pop`, `pop_at`.
   - In the two Batra Uncle reels the cast speaks short everyday Hinglish in the bubbles. The Instagram caption is in English and may quote a spoken line.
   - Every other rule holds: a funny story from daily life first and the fact after it (lesson 13), new pictures for each post (lesson 12), the picture shows what the words say (lesson 14), numbers only from `sun_facts.py` (section 3), "Scenes are illustrative." in the caption.

3. **A scheduled run files a script, not a reel.** A run in the cloud has no Flow, so it cannot make pictures, and lesson 12 rules out reusing old ones. For each date with no row it writes a script in `instagram/<publish-date>-<slug>/`: `spec.json` with `"script_only": true`, `caption.txt` and `SCRIPT.md`. The spec names each picture the reel will need (`"picture": "pictures/<name>.jpg"` on every scene and on `end`), but the run makes no picture. It lints with `--script`. The Notion row is titled `SCRIPT — <title>`, Status `Pending Approval`, Format `Reel`, Media URLs empty. Shape to copy: `ig-kit/examples/reel-script/`. A scheduled run never uses Flow, Creative Claw or any other picture or video tool, spends no credits, and does not fall back to the still card of section 9.

4. **Building a script into a reel (live chat with Rajat only).** Storyboard first (lesson 15): one free 9:16 still per scene and one for the end card, shown to Rajat with the words under each. After his yes: save each still in the post's folder under the name the spec gives it (`pictures/<name>.jpg`), add `tip`, `box` and `say_px` to each bubble and `tip` and `box` to `end.share`, read off the real picture in pixels of the 1080x1920 frame, remove `"script_only"`, build with `python3 -I ig-kit/reel.py <dir>/spec.json <dir>`, look at `contact.jpg`, `end.png` and `end-share.png`, lint without `--script`, delete `<dir>/_work/`, push. How: `ig-kit/README.md`, "Reels from full-screen pictures". Then on the same Notion row: drop `SCRIPT — ` from the title, fill Media URLs, replace the page body (lesson 11), keep Status `Pending Approval`. Never make a second row for the same date.

5. **A script is never published.** A `SCRIPT — ` row is not for approval. If one is set to Approved, the publish run's lint fails it with "SCRIPT ONLY" and the row goes to `Failed` (section 8, item 9). To recover: build the reel, then set Status back to `Pending Approval`.

6. **The kit builds this format (from 2026-12-20).** The Sunday report said two steps of the 19 Dec reels were done by hand: turning a still into a full-screen scene, and drawing the end card with its share corner on a picture. Rajat, 20 Dec 2026: "Yes", to adding both to the kit with tests. `reel.py` now does both from `"picture"` in the spec. Checked the same day: the 29 Dec reel rebuilt this way differs from the approved file by at most 1.77 on a scale of 255, averaged over a frame, across 47 frames; the end card's words sit within 1 px of the approved card. Not done yet: a new reel made this way from new pictures. Prove one in a live chat with Rajat before any run builds reels without him.

   Added 27 Dec 2026: a Flow still at 768x1376 is trimmed by 11 rows at the top to make it 9:16 (Rajat: "Yea"). That size only; no other cropping. Details: `ig-kit/README.md`, "Reels from full-screen pictures".

7. **Batra Uncle has a reference picture (from 27 Dec 2026).** `series/the-flat-hunt/look/batra_uncle.png`, with his entry at the end of `SERIES.md`. Still missing: the picture files behind the three 19 Dec reels, which are in the repo only as clips and finished end cards.

## 12. The society view in reels (from 2026-12-29)

Rajat, 2026-12-29: "And I am good with society view on reels going forward". This changes the ruling of 2026-11-27 for that screen. Rajat, 2027-01-01: "I want user to see societies", then "Show the movement in flat" (items 8 to 10).

1. **What is allowed.** The app's 3D view of a whole society: its towers, the sun and the shadows. In reels only. This is how Claude read his words; if he meant more, he will say so.
2. **What is still never shown.** The report, the request form, menus, a flat's numbers or labels, and any page of the website. The flat view: only as item 8 allows.
3. **No names.** The ruling on naming a real society or builder with its numbers has not changed. Frame the recording so that no society, builder or tower name is in it, and do not name the society in the caption.
4. **It must be real.** Record the live app. Never redraw it, and never change its sun or its shadows. The month and hour in the caption are the month and hour set in the app.
5. **It supports the story.** The cast and the daily-life moment still come first (lesson 13). The society view shows why it happened. Planned towers: lesson 29.
6. **Who can make it.** A live chat, with Rajat's browser. A scheduled run cannot record the app: it may write "society view: <month, hour, what the shadow does>" as a scene in a script.
7. **First used on 2027-01-01**, in `instagram/2027-01-05-is-your-society-here/` and `instagram/2027-01-09-front-row-back-row/`. Rajat on both: "Nice.  Push them", then "Make more". In these the societies lead and the cast is only on the end card. He asked for that by asking to see societies; a daily-life episode still follows item 5.
8. **Inside a flat.** Rajat, 2027-01-01: "Show the movement in flat". How Claude read it: a reel may show the app's rooms with the sun moving across them. Use the public sample flat. Labels, light map, room sizes, sun hours, tower, floor and society name stay out of the frame and the caption. If he meant more or less, he will say so.
9. **How to record.** Society view: `ig-kit/society_recorder.js`. Flat view: the app moves its indoor sun in 15 minute steps, so a straight recording jerks; `ig-kit/flat_sun.py` dissolves between the app's own quarter-hour frames and stops if an hour was not recorded. Save everything as one file: Chrome holds back repeat downloads.
10. **Look before choosing.** Use societies whose towers are finished in the app (fully drawn there; the real building may still be going up, section 14 item 3). One take was dropped because two blank white blocks stood in the middle of it. Credit "Map data © OpenStreetMap contributors" when the society view is shown.
11. **Indoors, expose for the sun.** Rajat, 2027-01-01, on the first bedroom take: "The sun movement in the bedroom is barely noticeable". Cause: the app's picture is exposed for a bright room, so sun and shade both came out near white, and the day was spread over 12 seconds. Fix: lower the exposure and the fill light, turn the lamps off, open on the room where the sun's edge is a hard line across the bed, and show about 2 hours in 3 seconds. Never move the sun or a shadow. Say in the caption that the room is darkened.
12. **Never show sun in the open-top view of a flat.** With the roof off, sun falls in over the walls and lights rooms that get none. Use the room views, which have a ceiling.

## 13. The film look for society reels (from 2027-01-02)

Rajat, 2027-01-02, on `instagram/2027-01-05-pick-a-tower/reel-r2.mp4`: "Better push it", then "Add this to memory for all future reels", "And skills". How Claude read it: from now on, any reel scene that shows a society uses this look instead of a plain recording. Cast stories and scenes inside a flat keep their own look. If he meant more or less, he will say so.

1. **Open in layers**, about 4 seconds: plain grey blocks, then the real towers, then roads and gardens, then the sun. The hook is readable on frame 1. Use it once in a reel, not on every scene. Never show towers rising or being built (lesson 5).
2. **One slow, continuous camera move** through the whole day, with every tower staying in view so a viewer can follow the one they picked.
3. **Finish:** haze, soft glow, warmer low sun, light grain and contrast. Clean navy behind the words, with no grey band across a pale sky.
4. **Not used:** traffic, rain, fireworks, smoke, wet ground, or anything else that is not in our model.
5. **The sun and the shadows stay the app's own** for the date and hour on screen. Compare the sun's height and direction with `sun_facts.py --time` for at least two hours on screen.
6. **Say so in the caption:** "The haze and light are styled for film; the sun's path and the shadows are not." Keep "Scenes are illustrative." and "Map data © OpenStreetMap contributors".
7. **Changes to section 12:** item 4 asked for a recording of the live app. A film render from a private copy of the app is now also allowed, on the terms above. Items 2, 3 and 10 still apply: no screens, no names. "Finished societies only" was removed on 2027-01-02 (section 14, item 3).
8. **Who can make it:** a live chat with access to Rajat's PC. The render kit is there, not here: `Downloads\marketing apartmentiq\film-kit`. A scheduled run writes the script and marks the scene "film look: <month, hours, what the shadow does>".

## 14. Cast story plus a real society, with the area named (from 2027-01-02)

Rajat, 2027-01-02: "Or maybe combine the story and base them on real societies", "And I want to name the area", then "But the tower in the reel doesn't resemble the tower from society. Is it right?" First used in `instagram/2027-01-07-dhoops-march-bed/` (revision 5), which he was shown before saying "Yes" to uploading it and adding rules 1 and 2. Rules 3 and 4 came later the same day.

1. **Name the area.** Put the sector or locality and the city on screen and in the caption, for example "SECTOR 150 · NOIDA". The ruling in section 1 on names is unchanged: no society, builder or tower name, on screen, in the caption or in this repo. An area number needs a source in the spec, such as the site plan.
2. **Match the brochure before using a society.** Compare our towers with the builder's own picture: wall colours, the colour of the lower floors, balconies, and the shape of the roof. Fix what differs in the private copy and show Rajat one still beside the builder's picture. No reel until he says yes to that still.
3. **Any society in the app may be used, built or not.** Rajat, 2027-01-02: "Any society that we have in app can be used including the ones that are not current built".
4. **If we do not have the brochure, get it.** Rajat, 2027-01-02: "And get brouchers if we don't have them". Look in the society's folder on his PC first, then the builder's own website.

How Claude applied them in the first reel (working notes, not rulings):

- **The balcony shows the same society.** The view outside the railing is rendered from a real spot in the model, on the date and at the hour in the story. Check that the model gives that spot sun, or none, as the story says. This changes the picture outside the balcony only: never the cast, the room or Flow's mark.
- **Paint must not look like shadow.** Dark lower floors read as shade on a phone. In the first reel they were drawn lighter than in the brochure. Tell Rajat when a colour is changed for this reason.
- **Getting a brochure:** the builder's own site or the RERA page comes first; a listing site only if those have none, and say so. Check that it shows the outside of these towers: many brochures have only gardens and stock pictures. Never fill in a lead form or give contact details to get one; ask Rajat instead. Save it on his PC in `Downloads\marketing apartmentiq\brochures\<society>`. It is a reference only: never put a brochure or its pictures in this repo or in a post.
- **If it is not built yet, the reel and the caption say "still being built"**, and no words suggest that people live there. Without that line, "This is a real society" would mislead.
- **Added roof rooms are for looks only.** They throw no shadow in the model, so do not take a shadow length from a picture that has them.
- **Caption:** say that the society is our own computer model in the colours of the builder's published picture. Add the film-look line, "Scenes are illustrative." and the OpenStreetMap credit.
