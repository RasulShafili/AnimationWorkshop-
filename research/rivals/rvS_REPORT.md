# rvS: what the rival hits do in the story (2026-12-23)

## 0. Read this first: the data has a big hole
- YouTube blocked the download program ("not a bot", HTTP 429). Media exist for 3 films, not 150. Metadata: 197 films, **all hits**.
- Words: 40 films = 39 hits + 1 flop (38 full captions saved earlier, 1 local speech-to-text, 1 from `refs_watch`).
- So **hit against flop is NOT possible for heatmaps, openings and story shape**. "X % of hits do this" is a description, not
  proof: flops may do it too. Blind coding also had no point (1 flop). No flop story was studied (25 were asked).
- Hit against flop is only possible for titles / premises (6,473 videos, 245 channels) and film length.
- After the first 429 I fetched no captions. The 12 full stories I read were already on disk; 27 more I read in parts
  (first minute, 5 slices, ending). `s5_words.py` crashes (PyAV version); `rvS_words.py` does the same job and works.
- To close the hole: wait until YouTube lets us in again, run `s2b_meta.py` and `s4_media.py` for flops first, then `rvS_open.py`.

## 1. Solid numbers (n >= 30)
**Heatmaps, 175 hits, 0 flops**
- The first 1 % has level 0.72, the second 1 % 0.28, the third 0.20. From 5-10 % it is 0.14, in the middle 0.08.
- After the first 5 % the curve sinks slowly, there is no second cliff. The middle 50 % of films keep 18-32 % of the start
  level during 5-20 %. (The heatmap shows replays too; it is not a retention curve.)
- The last 3 % is a bit higher than the part before it (median 1.34x). People do look at the end.
- **Warning: the sharp peaks are probably not story.** In 105 of 175 films the top peak is one lonely 1 % bin. 107 sit at 40-70 % of
  the film (chance: about 63). They are near a chapter start more often than a random spot (41 % against 29 %). What is
  said there is often nothing special. It looks like ad breaks. I cannot prove it. Do not build rules on "peak at 57 %".

**Openings, 39 hits**
- Premise clear: median 13 s (middle half 5-29 s), 22 of 39 within 15 s. First problem: median 15 s, 32 of 39 within 35 s.
- Speaks to "you" 36 of 39. Starts inside a scene 30 (77 %). A joke in the first minute 34 (87 %). A concrete number 34 (87 %).
- Real stakes 20 (51 %). A spoken question 16 (41 %). Starts later in the story, then goes back 14 (36 %). Promise of what will come 12 (31 %).
- Words in the first minute: median 149 (middle half 122-163).

**Story shape, 39 hits** (my coding, `storyshape.csv`)
- One named side person changes the outcome: 34 (87 %). Ends with a question to the viewer: 30 (77 %).
- Ends on a small human moment, not on the big win: 27 (69 %). A close person pays the price: 23 (59 %). Real facts inside: 23 (59 %).
- Rescue of a person or animal: 17 (44 %). Hero gives up the prize, power or way home for someone: 11 (28 %). A last hint that it is not over: 10 (26 %).
- Chapters (157 hits with 5 or more): median 54 s long. The second chapter starts at 44 s.
- Length: hits 10.4 min, flops 10.2 min (220 / 200). **Length makes no difference.** 9-10 min is fine.

**Premises: hit rate against other videos of the same channels** (base 15.4 % hits, 21.9 % flops)
- Better: raised by wolves / lions / animals **+9.9 points** (179 videos, flops only 11 %); gravity / weights +8.3 (84); stronger / faster +4.9 (187);
  infinite IQ +3.9 (374, flops only 13 %); school +3.9 (236); last human +3.5 (147); reborn +3.4 (385); family +3.3 (395).
- Worse: crush -1.7 (1,119); zombie / alien -2.2 (218); mind reading / secrets -3.5 (363); "every day it grows" -3.6 (291, flops 26 %).
- I tested 22 groups. Only "animals" is clearly above chance (z 3.0) and even that is borderline after 22 tests. The rest are hints.

## 2. Noise and small numbers
- No opening feature predicts how well viewers stay: premise second +0.08, problem second +0.07, words per minute +0.02
  (correlation with the 5-20 % level, n = 35).
- Opening type: small scene where the power already works, 18 hits (hold 0.19); trouble or setup, 17 (0.24); big danger from later,
  4 (0.32). The danger openings look better here, but 4 films prove nothing.
- Within the same channel, openings: not testable.

**The 30 clearest WIDE bumps** (lonely bins removed; half of them sit at 46-76 % of the film; sorted by chapter names and descriptions,
few with words, no pictures, so this is an estimate):
- Hunted, locked in, or a clock runs out for someone: 8. A secret comes out / somebody says the truth: 7. The power turns bad, the bill arrives: 7.
- Real-fact chapter: 2. Romance, close together: 1. Cannot tell: 5.

## 3. The shape most hits share
1. The power works in a small daily scene (a fly, stairs, a sandwich). People react. Then one rule with a limit.
2. A ladder with a unit you can see: days, a dial, ages, money, pillows on a bed. The film is counted, not only told.
3. World: usually home, school, public fame, one big place. 4-6 places are enough. The ladder grows, not the travel.
4. Turn at about 40-50 %: the power hurts someone close, in one small picture (broken wrist, empty seat).
5. Big scene at 70-85 %: the power is **not enough** or is the wrong tool. A friend, a rival or one small skill decides.
6. End: a small touch, a hug, a joke. Then a question, sometimes a hint of another person with the same secret.
- Simple explainers hit too ("two people restart humanity", "last man"): no hero change, only years and numbers.
- Two almost equal films about a boy in a future zoo both hit (586k and 610k, three weeks apart, different channels).

## 4. Our five films, honestly
Times are estimates from the word count (sayno measured from its audio).
| film | premise said | fun with the power starts | first scene |
|---|---|---|---|
| hidden | 19 s | 60 s | truck accident, then rewind |
| loser | 16 s | 129 s | stadium punch, then rewind |
| island | 21 s | 100 s | volcano, then rewind |
| rankzero | 7-18 s | 71 s (hiding it), 117 s (saves) | fire tornado, then rewind |
| sayno | 9 s half, **118 s** the rule | **99 s** | friend drowning, then rewind |
**What we do as well as the hits:** price paid by a close person, a named friend who decides, warm ending, end question, short lines,
number details, about 9-10 minutes. Our plot logic is tighter than in many of them.

**What they do and we do not**
1. **They show the power being fun at once.** 18 of 39 start there. We start 5 of 5 with a disaster, go back at about 30 s, and then
   tell normal life for up to 70 s more. The title's promise waits until 60-129 s. This is our biggest difference.
2. **Their first minute is lighter.** We are serious for 30 s; the jokes come after the rewind.
3. **Their ladder is on screen all the time.** Only `loser` has a counter that runs through the whole film. Island's days come and go.
4. **We use one skeleton five times**: disaster, "weeks earlier", amazing, turn, two costs, low point, back to the first frame, mirror.
   A returning viewer feels it. Only 14 of 39 hits rewind at all.
5. **They stop for a real fact** in 23 of 39. We have one or two short ones in island and rankzero. That is enough if the fact changes the plot.
6. **They leave a door open** (10 of 39). Of ours only `loser` does it well.
- Honest limit: our own Studio data says the first 30 s are good and the middle is weak. The link between our late fun and the loss
  in the first 2 minutes is my best guess, not proven.

**Problem with `sayno` (built, not posted):** the owner should know this before it goes out.
- A hit of 2026-11-02 (`dH9ORC3_qtA`, 265k) has the same rules: only questions count, orders do nothing, a yes without an end never stops,
  the best friend asks never to be asked, a crowd is caught by one careless question, the end is about a real yes.
  Even the number 412 is in both. Our harbour, No Book and sister ending are our own. I did not find copied lines.
- The title was already changed to "What If Everyone Said YES to You...": good. "Nobody Could Say NO" has one 1.47M hit and 15 near-copies, 14 of them under 1,000 views.
- Cheap changes: another number than 412 (it is in 5 more rival films too, it looks like a machine-made number); keep the thumbnail away from the sports-car deal.

## 5. Story rules for us (from hits only, so treat them as tests, not laws)
1. Second 0-10: the power works in a small daily scene and one person reacts. No explaining.
2. Say the premise before second 15. Say the limit before second 35.
3. The first fun use must start before second 45. If we open with danger, the rewind lands **inside** a fun use, not in normal life.
4. Use the "disaster, then weeks earlier" opening in at most 1 of 3 films.
5. One counter per film, visible in the world (a dial, a board, a jar). It changes in every chapter.
6. A new chapter picture about every 50-55 s.
7. At 40-50 % a close person pays, in one small picture.
8. Put the secret, the hunt or the clock at 60-75 %. Our quiet low point should be short, under 25 s.
9. In the climax the power is not enough. A small skill or a friend decides.
10. End small. Then one either / or question. Then, in 1 of 2 films, one last picture that opens a door.
11. One true fact per film, only if the plot needs it.

## 6. Five openings rewritten (our own ideas)
- **hidden:** "The pickle jar is winning. You groan. You go red. Your sister takes it from you and says: weak. She's right to think so. Last night you
carried a bus home, because it looked tired. You're the strongest person alive. And the only rule in this house is: nobody finds out."
- **loser:** "You lose at rock, paper, scissors. To a baby. Something in your chest goes thump. You pick up your toothbrush, and it goes through the
wall. Every time you lose, you get ten times stronger. Rosie's watch says: times one hundred. It's Monday. You have a maths test."
- **island:** "Day three on the island. The others have a fire that keeps going out. You have a doorbell. The doorbell is a crab. Your IQ
is infinite, and by day nineteen there will be hot showers. There's one person here you can't work out. She's drawing a map of the way out."
- **rankzero:** "A boy flies over your lunch table. Then he's in your soup. Nobody knows why it keeps happening. You do. Three metres around you, every power
switches off. The school scanner gave you a zero. Your sister can fly. She has just seen you, and she's coming down for a hug."
- **sayno:** "Can I have the last piece? Yes, says your sister. Then she looks at her own mouth. She has never said yes to you. Not once in fourteen
years. On the bus you ask again. By lunch you own the bus. Only one person says: never ask me anything. He's your best friend."

## 7. Twelve new topics
Checked with `rvS_clones.py` (30 search results each; a "near-same" title is more than 86 % equal). None is among our made titles or in the backlog.
| # | title | near-same | reason from the data |
|---|---|---|---|
| 1 | What If You Were 100x Heavier Than Everyone Else? | 0 | gravity / weights +8.3; the counter is the floor breaking |
| 2 | What If Your Baby Brother Was Heavier Than a Truck? | 0 | weights + family; cost and love are in one picture |
| 3 | What If Your Grandma Trained in 100x Gravity? | 0 | gravity + family; a new hero for a proven premise |
| 4 | What If You Were Raised by Your School? | 0 | "raised by" + school +3.9; similar titles have 215-392k |
| 5 | What If You Were Raised by the Monster Under Your Bed? | 3 (max 57 views) | monster-parent hits: 1.5M and 1.66M |
| 6 | What If You Had Infinite IQ but Forgot Everything at Midnight? | 1 (21 views) | infinite IQ +3.9, few flops; a clock is built in |
| 7 | What If Your Little Sister Was the Strongest Person on Earth? | 0 | stronger +4.9 + family; Rosie leads |
| 8 | What If You Were the Weakest Kid on the Strongest Planet? | 0 | gravity world + our winner lane "weak Ben" |
| 9 | What If You Were the Last Kid Who Could Read? | 0 | last human +3.5; a skill, not only being alone |
| 10 | What If You Were the Last Human at a School for Robots? | 0 | last human + school |
| 11 | What If You Were Reborn as Your Grandpa's Best Friend? | 0 | reborn + family; similar titles have 400-727k |
| 12 | What If Your Mom Was Secretly the Strongest Person Alive? | 0 | stronger + family + secret, near our best film |
**Make first: 1, 5, 6.** Few copies also can mean that nobody searches for it; suggested traffic must carry these.

Files: `openings.csv`, `storyshape.csv`, `rvS_hm2.py` (heatmaps), `rvS_open.py`, `rvS_shape.py`, `rvS_premise.py`, `rvS_clones.py`.
