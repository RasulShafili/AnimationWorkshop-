# Thumbnail test: 420 rival thumbnails, coded blind

**Short answer:** the best thumbnails show a GAP (two opposite states in one glance), and somebody in the picture reacts to it.
A number helps when it measures that gap. A calm face in the middle of madness did better than a smug face.
The thumbnail is only part of the result: topic matters a lot, and my own taste predicted almost nothing.

## How it was done, and how far to trust it
- All 420 were coded and locked (`thumbs_coded_locked.csv`) before the key was opened. Our own five were also coded before.
- 220 hits (at least 4x the channel median and 40K views), 200 flops (0.4x median or less), 133 channels.
- Base rate is 52%. But only 75 channels (333 videos, base rate 40%) have both hits and flops. The other 87 hits have no
  flop to compare with. So the **within-channel** number is the fairest one. It is a difference in points, same channel.
- "Solid" = your rule (n>=30 and 10+ points) AND p<0.05 inside channels. I tested 67 features, so about 3 would pass
  p<0.05 by pure luck. After a strict correction nothing is certain; contrast and calm are the closest (about 5% false-find rate).
- Limits: one coder; I could see the start of each title; views are not click rate; owners may have changed a thumbnail
  after a hit; hits are a bit older than flops (typical place in the channel list 17 vs 13). Contrast, reaction, calm and
  number text all still hold after I correct for that age gap.

## Solid findings
| Feature | n | Hit rate with | without | Same-channel difference |
|---|---|---|---|---|
| Contrast: two opposite states in one glance | 288 | 57% | 42% | **+26** (p 0.001) |
| Calm, deadpan hero | 63 | 68% | 50% | **+29** (p 0.002) |
| Main text is a number | 101 | 61% | 50% | **+22** (p 0.009) |
| Unusual place (prison, plane, stadium, inside a whale) | 43 | 67% | 51% | **+31** (p 0.005) |

What the combinations show (found after opening the key, so weaker proof):
- **Contrast + someone reacting:** 59% (n 169), same channel +21. Contrast without a reaction: 55%, only +4.
- **No contrast and no reaction:** 39% (n 80), same channel **-33**. This is the clearest thing to avoid.
- **Number + contrast:** 59% (n 121), +20. Number without contrast: 46% (n 54), -12. A number alone does not help.
- **Calm + contrast:** 74% (n 50), +35. Calm without contrast is only 13 videos, so it says nothing.
- "Unusual place" is a mixed bag of places, and its two random halves differ a lot (+49 and +10). Trust it least of the four.

## Probably real, but not proven
- **Someone else reacts strongly:** 56% vs 48% (n 221). Only 8 points raw, but +21 in the same channel (p 0.007).
- **Flat, simple style:** 45% vs 54% (n 66), same channel -23 (p 0.047).
- **Huge hero with no contrast:** 42% (n 65), same channel -22. A big face alone does not carry a picture.
- Then/now text ("DAY 1 / DAY 30"): 63% vs 51% (n 41), but p 0.17 in the same channel.
- Purple main colour: 61% (n 62), p 0.08. Empty plain background: 43% (n 42), p 0.09.
- Pink (n 24), brown (n 24) and green (n 31) show big gaps, but the groups are small and I tested 11 colours. Do not act on them.

## Noise: no clear effect here
- Girl/romance: 52% vs 53%. Bright or dark: no clear effect. Number of words (0, 1-2, 3-4, 5+): 50-55% everywhere.
- "Opens a question": 53% vs 44%, but I gave it to 381 of 420 pictures, so my coding was too generous to be a test.
- Head type (black ball, white ball, human), power shown, impossible thing shown: no clear effect.
- Shock, fear, happy, angry, sad: none stands out. Smug: 46% (n 100), a bit low but not proven.
- How fast you get it: 51% for score 5, 48% for score 3 or less. Most pictures here are already fast, so this says little.

## How good was my own taste? Poor
- My "want" score is close to a coin flip: 0.515 over all videos, 0.548 inside channels (0.5 = pure guess).
- want 5: 48% hits (n 42). want 4: 56% (n 244). want 3: 45% (n 111). want 2: 61% (n 23).
- My favourites did NOT do better than average. Nobody, me included, should pick a thumbnail by "I like it". Test variants.

## Topic is a big part of it
- Titles about training, gravity or weights: 75% hits (n 24). "Infinite IQ" titles: 79% (n 24). Small groups, but strong.
- DOOMPERK: its three hits are all "Infinite IQ in..." videos; its three flops are other topics, drawn just as well.
- Without those two topics, contrast still gives 53% vs 41%, and calm 61% vs 47%.
- The same idea can go both ways: Curious What If had "stuck with your crush" at 29x (elevator), and at 0.06x (cinema),
  0.37x (tent) and 0.31x (cooking contest). The four pictures look very alike.

## The 25 biggest hits and 25 worst flops at full size
Files on disk are 480x360, so that is the "full size" I saw. Sheets: `rvT_top0/1.jpg`, `rvT_bot0/1.jpg`.
Hits vs flops: contrast 17 vs 10, someone reacts 14 vs 10, impossible thing 8 vs 3, number 16 vs 14, smug 7 vs 10, romance 5 vs 8.

**What the hits do**
1. They show the RULE of the story with a measure: "0.0025 s, normal: 0.25 s" (T338), "AGE 0 / IQ infinity" (T227),
   "$600,000 -> $1" (T041), "9.6 -> 3.1" (T294), a huge gravity counter over a crushed man (T112, T137, T360).
2. The hero is in trouble or in an odd place, and you see the cause: held up by a dictator (T362), fed a banana in a glass box (T163).
3. The other person shows the cost: the car dealer cries, the doctor grabs their head, the mom runs after the bed-car.
4. They do not need to be pretty. T204, T080 and T351 are plain and dark, and T080 and T351 got my want 2. All three passed 500K views.

**What the flops do**
1. They show a mood or a pose, not a rule: "TOO EASY" (T043), "NO DAMAGE" (T196), "LIGHTS OUT" (T300), "KNOCK KNOCK" (T389).
2. The text names the topic but gives no gap: "1.2 BILLION" with a rich man in a car (T010), "50x STRONGER" (T054).
3. The hero has already won, so nothing is left to ask (T010, T043, T196).
4. But some flops do everything right (T077 "YEAR 1 / YEAR 180", T332, T334). A good thumbnail does not save a video.

## Rules for our thumbnails
1. **Two states in one glance.** Before/after, 1 vs 0, them vs him. If you cannot name both states, redraw it.
2. **One other person must react, for a visible reason.** Never contrast alone, never a big face alone.
3. **Use a number only if it measures the gap**, best as a pair ("normal 0.25 s / you 0.0025 s").
4. **Try a deadpan hero.** All five of ours are smug. Make one calm, bored version of each and test it.
5. **Draw the story's rule, not its mood.** Text such as "TOO EASY" is not enough.
6. **Leave a problem open.** Show what the power costs, or what is about to go wrong.
7. Prefer an unusual place over a plain sky or street, when the story allows it (weaker proof).
8. Stop arguing about word count, brightness or adding a girl. They made no clear difference here.
9. Choose by test (YouTube "Test & compare"), not by taste.

## Our own five (codes in `rvT_ours_coded.csv`, picture in `rvT_ours.jpg`)
All five have contrast and a reaction, which is the right base. All five also share the same smug half-closed eyes, the same
blue hoodie and a blue sky, so side by side they look like one video. I have no click data for them; this is judgement.

1. **rankzero (best).** RANK 1 screams, RANK 0 eats popcorn: clear in one glance, with a number pair. Weak point: it is
   not clear why the fire stops. **Better:** he holds the popcorn bucket INTO the fire and it pops, with a bored face.
2. **island.** Good reaction and strong topic, but very close to DOOMPERK's "infinity IQ" island picture (T073, 39x), so we
   look like a copy. Too many jokes: chair, coaster, ice cream, wheel on his head. **Better:** two tags, "100 IQ" over the
   castaway with his tiny chair and "infinity IQ" over a bored hero, with only the coaster behind. Drop ice cream and wheel.
3. **nolook.** The flying and the covered eyes are clear, but the danger is lost: the peeking baby is small and he looks
   safe. **Better:** split it. Left: all eyes shut, he flies calmly. Right: one big open baby eye, and he is falling.
4. **sayno.** NO -> YES is clear, but the hero only points, and keys plus pizza are two different jokes. "They didn't
   want to" is lost. **Better:** one crying policeman hands over his police car keys; his speech bubble says "YES!" and his
   thought bubble says "NO!!". T041 (632x) works this way: one trade, one victim. `thumbnail_2.png` is cleaner, but has no trade.
5. **lastplace (weakest).** "LAST?!" fights the picture: he sits in front of everyone, the runners look like ice, and the
   8TH sign is small. You need the title to understand it. **Better:** a finish line and two tags: the happy winner
   "1ST - 22 MPH", and our bored hero behind him "8TH - infinity MPH" with a smoking shoe.

**Do first:** redraw lastplace, then sayno. Then test a deadpan face on rankzero, because only the face would change.

Re-run the numbers: `python3 rvT_an.py`, `rvT_rob.py`, `rvT_logit.py`.
