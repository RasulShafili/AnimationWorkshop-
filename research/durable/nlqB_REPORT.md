# nlqB report: visual QA and fixes, nolook c03 + c04
All 52 shots looked at (4 frames beside the line), 36 findings: 9 MUST, 22 SHOULD, 5 MINOR (nlqB_findings.md), plus 3 found on the way.
Result: 39 of 39 fixed. 40 shots changed and rendered into out/frames.

| # | Shot | Fixed how | Frames looked at after |
|---|---|---|---|
| 1 | c03_n4_02 | ginger fur; Ben in the pupil, shocked | 4020-4067 |
| 2, 3 | c03_n5_01, 02 | kite stays in the boy's hand; a gust passes, heads tilt up, hands shade eyes | 4136-4248 |
| 4, 5 | c03_n6_01, 02 | skirt cut at the sill; top biscuits drop into the gap | 4249-4364 |
| 6 | c03_n10_01 | new man (not the school caretaker); Max pulls the sheet and holds it | 5048-5100 |
| 7 | c03_n10_02 | new woman, turban, round table, one cable to the plug in his hand | 5104-5145 |
| 8 | c03_n10_03 | Max in front of the bed | 5170 |
| 9 | c04_n1_03 | hammer in hand, falls too; slower slide; empty roof 0.5 s -> about 0.2 s | 5928-5996 |
| 10-13 | c03_n2_02, n3_02, n3_03, n4_03 | solid puffs, kite in the leaves, hand on the tile, longer fall and camera on the two | 3499-3825, 4068-4135 |
| 14, 15 | c03_n7_01, 02 | camera rises to the clock; she keeps the shirt | 4365-4537 |
| 16, 17 | c03_n8_01, 02 | Omar shows the open case; small umbrella same family as the big one | 4538-4752 |
| 18, 19 | c03_n11_01, 02 | big clock in the picture, pupils fade; small hop instead of twisted feet | 5445-5580 |
| 20 | c03_n12_01 | screwdriver on the camera, five red lights go on along the street | 5640, 5698 |
| 21, 22 | c04_a1, n2_01 | short bubble tail; camera goes in on the shut eyes | 5997-6316 |
| 23-26 | c04_n3_01, n4_01-03 | camera sits in the hedge; hold until "drop", thud with leaves and shake; accident bigger; hands on the shin, Ben closer | 6317-6711 |
| 27, 28 | c04_n5_02, n6_01 | clip winds back to black on the screen behind him; policeman stays in | 6862-7034 |
| 29, 30 | c04_n6_02, b1, n7 | teacher instead of the biscuit lady; starts on the pencil, rises to Ben | 7035-7236 |
| 31 | c04_n8_02 | solid dust, hand on the lid | 7381-7465 |
| 32-36 | n9_01, n9_02, n10_04, c04_n5_01, n1 | pupils moved / added, hand on the heart now happens, "CAM 3", light aerial in all c04 shots | spot frames |
| new | c03_n4_02 | first frame showed the empty set (a train) for 1 frame | 4020 |
| new | c03_n6_02 | hair line across the picture near the end | 4364 |
| new | c03_n10_04 | gesture used the wrong "and" of the line, so it never showed | 5285 |

Dull shots improved: c03_n7_01, c03_n12_01, c04_n5_02, c04_n7_01.
Shared files, additive, defaults unchanged: nl_places_street.py (biscuit settle=0), nl_places_home.py (aerial_col).

## Checks
- Motion QA, stride 1, all 52 shots, 4232 frames: 0 hits, after three waivers I added with a reason in the code:
  c03_n8_01 ARM_DIR (Omar points at the case), c04_n5_02 ELBOW + POP (rewound clip on the screen), c04_n7_01 HEAD_EDGE (camera starts on the pencil).
- The builder's own older waivers in both files are still active and were not re-judged one by one; the shots were looked at.
- `fk stale`, 2 frames per shot, all 52 shots: 0 stale, 0 missing frames.
- Iron rule: no open eye or lens on Ben in the flight frames I looked at (stills, not every frame).

## How to use
    from shots_c03 import wind_shirt, spook        # shirt in a hand; a sheet pulled off somebody (up 0..1, hand = point)
    extra=dict(plate="choc_gone", settle=1.)       # street +sill: biscuits without a gap
    t0 = w(s, "and", 2.3, 1)                       # the second "and" of a line: count the repeats

## For the lead
- Sound times that moved: c04_n4_01 thud at 0.95 s (frame 6552); c03_n11_02 landing at 0.56 s (5559); c03_n12_01 five beeps from
  "cameras" on, 0.30 s apart; c03_n4_03 crash at 0.46 s (4082); c03_n10_02 ball goes dark at 0.54 s.

## Not verified / still weak
- Nothing watched as a video or with sound; stills and strips only. audio_cfg.py was not touched.
- c03_n10_01: the sheet in Max's hand still looks a little like a small ghost.
- c03_n8_02: the small umbrella is a hand's breadth above the helmet. c03_n10_02: the coffee table of the set stands in front.
- c04_n7_01: for the first second the faces are above the picture (meant).
- c04_n2_02 (changed only for the light aerial), n3_02, n8_01 and the c03 shots not named above had no finding.
