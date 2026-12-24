# Lead's notes for midnight (MUST for whoever owns the chapter)
GENERAL (what builders got wrong the first time in heavier)
- Feelings: BIG face (40-55 % of the height), strong expression from KIT.md's table, nothing else moving. Wide-open neutral eyes are wrong almost everywhere.
- "Arm around" = behind the neck, hand on the FAR shoulder, heads close.
- December behind every window. No thick black ring round a thumb. Nobody stands in the road.
- Not three shots in a row with the same framing. 63 shots play in the kitchen: change side, height and size, use fridge, floor, garden door.
- Every wide has a clear centre; figures at least 45 % of the height unless the smallness is the point.
- Ben is LEFT and Omar RIGHT in every two-shot where they face each other.
## c01 c02
- c01_n1: by second 1.5 the viewer sees Ben in a towel with cereal AND the stranger with the cards. c01_b1: Ben bored, half-closed lids. c01_o1 is the first laugh: hold Omar's face.
- c01_n4: the 12:00 picture of the thumbnail, exact, about 1.5 s; then the real handshake at breakfast. Omar's smile that hides something must be readable at 320 px.
- c02_n2: today's towel is the joke: cut on "towel".
- c02_n9: milk: fast, funny, both laughing, then c02_o1.
## c03 c04
- c03_n2: one continuous path, viewer can follow the ball: sign, bin, bus stop, four faces. Sound and hit on the same frame.
- c03_n8: laughing half of the thumbnail, exact.
- c04_n6 to c04_o1 is the lie: Omar's hope (large), Ben's forced smile (mouth smiles, eyes do not), cards fall, Omar's joy. Hold the last picture of c04_n8: Ben alone smiling, smile dies.
## c05 c06 c08
- c05_n3: he could stop it and does not: hand starts, sinks, 4 s, silence. c05_n4: only the light of the phone moves on Omar's face.
- c05_o3: the most important close-up of the chapter. No tears running like a tap: wet eyes, one tear.
- c06: each day different at one glance; no text label needed except a small day number on Rosie's phone. Day 20: he stands there 4 s, small, snow falls on him, then he rings again.
- c06_n8: the viewer sees that he writes but NOT what.
- c08_b1: joke, quick. c08_n2: both understand at the same moment. c08_n8: the words on the hand readable for 1.5 s. Last picture warm: the photo and Omar's laugh from the phone.
## c07
- Time is exact: 23:57 at n1, 23:58 at n4, 23:59:50 at the start of n6, zero at the start of n8. COUNTDOWN (measured in the voices, this overrides "ten real seconds" elsewhere): from "Ten." to zero the voices need 14.5 s, so the panel follows the SPOKEN numbers: :50 at the word Ten, :51 at Nine, :57 at Three, :58 at Two, :59 at One, 00:00 about 0.6 s after One ends; between Nine and Three six even steps of about 1.7 s (time gets slow for him; the watch, the crowd and the ticks use the same function countdown(t)).
- c07_b1, b2: quiet, faces 45-55 %, long shots.
- c07_n7: 3 s nothing but two faces and the clock. c07_n8: UNPAIR small and quiet; the warm colour leaves his look, not the room.
- c07_n9: thumbnail right half, exact, 4 s of stillness.
- c07_n10 to n12: we must understand without sound: poster gives the name; he starts the perfect smile; sees his hand; reads; lets the smile go; asks honestly. The words on the hand fill a third of the picture.
- c07_o4 and n14: a real big laugh, both, then the floor.
## After the lead looked at the kit
- The kit is good: use it. NEVER put q.thumbnail_left/right (the painted PNG) into the film: always the live versions q.promise_left/right.
- A helper (mnfix1) is improving palm, laughs, UNPAIR and the stranger's face in mn_kit.py / cast.py at the same time: call the functions, do not copy the drawings; `fk . stale` at the end shows which of your shots need a new render.
- Kit faces are a start: in the large feeling shots add brows, tilt of the head, breath, a swallow.

# After the lead looked at all 216 shots (2026-12-24 16:15). MUST unless marked. The film works well; these points make it clean. Shared drawings marked (fix2) are made by mnfix2 in mn_kit.py at the same time: do not redraw them, call them and re-render your shots at the end (`fk . stale`).
GENERAL
- HANDSHAKE and offered hand = Ben's RIGHT hand, without the watch. The watch sits on the other wrist. Now he offers the left one with the watch: c01_n4_01, c01_n4_02, c06_n4_02, c07_n9_01, n9_02, b3, c08_n2_02 (fix2 changes promise_right and handshake; check every shot).
- Fingers that point, swipe or write look like carrots, thumbs like brown balls (c02_o1_02, n10_02, n10_03, c04_n1_03, b1_01, n2_01, n4_01, n4_02, c05_n2_03, n4_01, n7_02, o2_01, c06_n6_03, n8_03, c08_n8_03, n10_03): use the new hand inserts (fix2).
- An arm with a watch leaves the picture or ends in a real hand, never in a pointed stump (c03_n4_01, n8_01, c04_n5_01, c05_n1_01).
- The feeling scenes in c05 and c07: faces 45-55 % of the height, wet eyes, brows. Many are at 35-40 % now.
- SHOULD: c05 and c07 have the same red curtain behind forty shots. For Ben's singles use a second background: the hall seen from the stage, softly blurred, warm bulbs and dark audience shapes (fix2: hall_reverse_bg). At least six shots.
## c01 c02 (mnqA)
- c02_n1_02, b1_02: the hoodie on the hook looks like a headless person: hang it limp from its hood on one hook.
- c02_n9_02: the glass of milk is tilted and would run out; upright, milk level flat.
- c02_n10_02: the second video needs its thumbnail of dark window and the title "Don't show Omar" already readable there.
- SHOULD c01_n5_01: the two boys bigger, clock still in the picture.
## c03 c04 (mnqB)
- c04_n2_03: the snowy roof is drawn over the window frame and the wall: it must be OUTSIDE, behind the glass, inside the pane.
- c04_b2: a forced smile: mouth smiles, brows up and worried, eyes slide away from Omar; a swallow. Now he looks pleased. c04_n8_04: same, and the smile dies in the last second.
- c03_n3: Ben is a small child beside the cashier: he is 17, chin at least at her shoulder; not hidden by the counter.
- SHOULD c03_n1_02 and n2_01 are the same picture: other size or angle.
## c05 c06 c08 (mnqC)
- c05_n2_03: the card says "Ask about the roof." The list says the opposite. It must read: Say "Like on the roof." (same words as c04).
- c05_n3_01: his face is cut and the middle is empty; no "0:02" on the back of the phone: both faces and the phone between them, the watch counts the three seconds.
- c06 day number (1, 2, 9, 14, 20, 31) always whole, same corner, same size; missing or cut on 1, 9, 14b, 20.
- c06_n6_03: a mitten that looks like a mitten, pressing the bell.
- c08 in bed (o1, n9_01, b2, n10_02): the arm is a thick blue snake: upper arm goes under the blanket, elbow on the pillow, forearm thin, same blue as the sleeve, hand holds the phone.
- c08_n1_01, n1_02, b1: Omar's crossed leg looks broken; he stands beside Ben, one foot on Ben's shoe, seen clearly in b1_02. The jar must not stick out between the heads.
- c08_n2_02: the hall clock 12:01 in the picture.
- c08_n5: jar with the same JAM label as before, toast looks like toast, arm of normal length.
- Last picture: hold it still and warm for its whole length.
## c07 (mnqD)
- c07_n13_02, o4, n14: a purple bar (lid of the box?) lies across Omar's arm and mouth: remove. He holds the rubber ear in front of his MOUTH and whispers into it (n13_02, o4).
- c07_n11_02: the hand bigger, all fingers in the picture or cut cleanly at the top, the four words a third of the picture; no empty chairs behind it, only blur.
- c07_n2_01: heads really bowed, everybody looks down at the shoes.
- c07_b1_02, b2_01, n6_01: larger faces, wet eyes, he fights for the words. c07_n7: the two faces nearer to each other and larger, they look at each other; clock between them.
- c07_n10_03: the perfect smile comes, stops halfway and goes: visible in three steps.
