# snA REPORT: chapters c01 and c02 of sayno (FINAL, 2026-12-23)

## Ready
- `longform25/sayno/shots_c01.py` (14 shots, 958 frames) and `shots_c02.py` (27 shots, 1883 frames), all rendered in `sayno/out/frames`.
- Motion QA: all 41 shots at stride 2, 0 hits after 2 waivers; shots changed later again at stride 1, 0 hits.
- `fk . stale --shots c01 c02`: 0 of 41 stale (it samples 4 frames a shot).
- I looked at 4 rendered frames of every shot, and at 6-frame strips of bus doors, bag, crisp, chair tip, milk.
- Waivers: TEXT_OUT c01_pockets (tilted CINEMA ticket, word is inside, seen at full size); ARM_DIR c02_armband (he pats the band on his other arm).

## Use
```
cd longform25/sayno
../pipeline/fk . qa --shots c01 --stride 2
../pipeline/fk . render --shots c01 c02 --workers 2
```

## Shared files I edited (please know, other chapters use them)
- `sn_harbour_crowd.py`: sprites capped at 900 px, `_tint` in float32. Close crowd views needed over 1.5 GB. Very close faces in the crowd may be slightly softer.
- `sn_kit.py` `book()`: label about 1 cm to the left and narrower, the rubber band hid the K of NO BOOK.
- Both change the picture for everybody (no switch). I did not recheck other chapters' shots with them.

## Not verified
- Nobody has watched it as moving video with sound; I saw stills and strips only.
- My sheets do not print the spoken words; I compared picture and line from the timings in words.json.
- No sounds were made for these chapters.

## Different from the storyboard
- Added shots: c01_chest ("up to his chest"), c01_belts_unused ("they could help him").
- c02_n4: cover first, then page 412, to follow the spoken words.
- c02_n7_01: Mia only looks out of the window, no drawing on the glass.
- c02_n6_03: Omar is already on the rock, he does not climb out of the boat; Ben sits beside him.
- Page turn only between c02_n7_03 and c02_n8_01. c02 opens with a .3 s fade from sun cream.

## Weak shots, honestly
- c02_r1: "No." is alone on the cream for the first frames; its tail ends at Rosie's hair, not her mouth.
- c02_n7_02: only Ben tips, the chair is part of the set and stays still.
- c02_n3_01: every team jersey shows "1".
- c02_n2: the bus stands on the paving, not on a road.
- c01_n2_02: the NO. 7 sign of the boat is cut by the picture edge during the push-in.
- c02_n6_01: the HIGH TIDE sign exists only in this shot (drawn in shots_c02.py). If c03-c07 show the same wall, it is missing there.

## Missing
- Nothing from my list. Sound, assembly and packaging were not my job. Nothing committed.
