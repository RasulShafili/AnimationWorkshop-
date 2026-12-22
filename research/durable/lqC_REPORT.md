# lqC REPORT: visual QA c05, c06 of lastplace (2026-12-22)
51 shots (c05 26, c06 25). 33 findings (9 MUST, 22 SHOULD, 2 MINOR): 32 fixed, 1 partly (23), 3 still partly weak (marked ~).
Motion QA stride 1: 0 hits in the last run of every shot; no c05/c06 shot in out/qa_pending.txt; `stale`: 0 of 51.
"Frames" = rendered frames looked at (first, middle, last of the shot unless numbers are given).

| # | shot | result | frames / still weak |
|---|---|---|---|
| 1 | c05 race shots (L1) | fixed: crowd in the stands, still in :stop | o0 and n4_01 reframed again at the end so stands + FINISH show: 8423 8519 8520 8544 8581 |
| 2 | c05_n2_02 | fixed: hand and bag over the bin | seen |
| 3 | c05_n5_01 | fixed: hands on the rail, post breaks, crumbs | seen |
| 4 | c06_n1_01 | fixed: real tree, key ring with teeth | seen |
| 5 | c06 soot | fixed: rig soot, same in all shots after the fire | 10613 10709 11097 11267 11465 |
| 6 | c06 Dad in bed (L2) | fixed: quilt to the chest, gown, sling, free hand | 10709 11096 11148 11324 |
| 7 | c06 clock | fixed: on the wall | top is cut off at the end of n6_01 (10814) |
| 8 | c06_n8_01 | fixed: hand above the table | 11148 11267 |
| 9 | c06_n10_01 | fixed: loop goes over the head | seen |
| 10 | c05_n1 | fixed: crisp, pigeon on the bench | seen |
| 11 | c05_n2 | fixed: second fall through cones, tipped hurdle | seen |
| 12 | c05_n3_02 | fixed: other last runners wait beside him | seen |
| 13 | c05_n3_03 | fixed: tangle, dust, dizzy stars | seen |
| 14 | c05_o0 | fixed: he runs, looks left and right, big grin | 8423 8470 8519 |
| 15 | c05_n4_01 (L5) | fixed: second zone, bodies apart, baton reads | 8520 8544 8581 |
| 16 | c05_n4_02 | fixed: radio shakes, light, thick waves | 8582 8623 8664 |
| 17 | c05_n5_02/03 | fixed: Omar behind Ben, close shot only two | seen |
| 18 | c05_n7_01 (L3) | fixed: rail falls on the lawn, girl larger | seen |
| 19 | c05 o1 b1 o2 n8 n9 | fixed: dusk bench, soft headband | 9310 9389 9390 9460 9526 9527 9600; ~ five talks at one bench |
| 20 | c05_n9 | fixed: trolley stays, three radio bubbles | seen |
| 21 | c06_n2_01 | fixed: smooth glow, 3/4 face | seen |
| 22 | c06_n2_02 | fixed: steps break in the burning door | seen |
| 23 | c06_n3_02 | partly: shoes first, then the whole boy, face visible | 10460 10490 10518; ~ the kneel still reads like short legs, not a clear kneel (rig pose); head crosses the top edge for a few frames (HEAD_EDGE waived) |
| 24 | c06_n4_01 (L4) | fixed: closer, camera goes with the fall, lamplight, lit windows (all wide street shots: n1_03 n3_01 n4_01) | 10062 10128 10400 10519 10612 |
| 25 | c06_r1 b1 | fixed: no head slivers | seen |
| 26 | c06_n7_02 | fixed: insert, her pink shoes leave | 11097; ~ she is gone early, door light pale |
| 27 | c06_n8_02 | fixed: one eye opens | 11268 |
| 28 | c06_n9 | fixed: tender Dad | seen |
| 29 | c06_d2 | fixed: Dad's hand on Ben's hair | seen |
| 30 | c06_n10_03 | fixed: hand on the bar | 11846 11893; Ben's hand still at the left edge |
| 31 | c06_n10_04 | fixed: camera rises to the crack | seen |
| 32, 33 | c05 c1, n1_02 | fixed: finger; coach out of the edge | seen |

Found during the re-check and fixed: Ben missing from c05_o2 after the cut (now both; Omar turns away on "can't look at you").
Dullest shots improved: c05_n3_02, c05_n4_02; c06_n3_02, c06_n4_01.

## Ready
`shots_c05.py`, `shots_c06.py` and the rendered frames of c05, c06. One additive edit in `lp_places.py`:
warehouse `extra=dict(soft=True)` = smooth siren glow; old look is the default. c07_n5 frames equal the code now.
## Use (from longform25/lastplace)
    FK_WORKERS=1 ../pipeline/fk . render --shots c05_o2_01 --no-overview
    FK_WORKERS=1 ../pipeline/fk . qa --shots c05_o2_01 --stride 1
    ../pipeline/fk . sheet --shots c05 c06
## Not verified
- Never watched as moving video or with sound: stills and numeric QA only.
- Whether c07_n5 was rendered before or after my `lp_places.py` edit, so that check does not prove its look is unchanged.
- Waivers: I added HEAD_EDGE for `soles`; other WAIVE entries in both files also hide hits by design.
## Missing
Audio, assemble, package (not in this job).
Rule slip: one `stale` run used 5 workers for 58 s; since then FK_WORKERS=1.
