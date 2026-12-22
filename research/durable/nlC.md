# nlC progress (chapters c05, c06 of nolook)
Tool: /tmp/nlc/run.py look|strip|qa (loads only my chapters; copy kept in research/durable/nlC_run.py). Tick = drawn + looked at + fixed.
- [x] read docs, storyboard, sets
## c05 (28 shots)
- [x] n1_01 mask insert - [x] n1_02 window/pine - [x] r1 - [x] r1b two->close
- [x] n3_01 hall wide - [x] n3_02 rows+Max - [x] n3_03 Rosie walks - [x] n3_04 knees - [x] r2
- [x] n4_01 eyes close - [x] n4_02 tea lady - [x] n4_03 one two - [x] n4_04 sneakers
- [x] n5_01 out over rows - [x] n5_02 aerial - [x] n5_03 laugh close - [x] n6_01 turn back - [x] n6_02 Max - [x] n6_03 eye
- [x] n7_01 fall piano - [x] n7_02 off the piano - [x] n8_01 eyes open - [x] n8_02 on the floor - [x] n8_03 girl laughs
- [x] n9_01 Max pale - [x] n9_02 leaves - [x] n10_01 Ben corridor - [x] n10_02 Rosie
- [x] qa 0 hits - [x] sheets looked
## c06 (29 shots)
- [x] n1_01 bus - [x] n1_02 class - [x] n1_03 book - [x] n2_01 Ben last row - [x] n2_02 steps/mic - [x] b1
- [x] n3_01 after the lie - [x] n3_02 faces relax - [x] n4_01 clap - [x] n4_02 pudding - [x] o1 - [x] b2 - [x] o2
- [x] n5_01 umbrella - [x] n5_02 Omar mouth - [x] n5_03 pillow - [x] r1 - [x] n6 - [x] n7_01 no flying - [x] n7_02 next night - [x] n7_03 clock - [x] n7_04 soup
- [x] n8_01 balloons - [x] n8_02 people - [x] n8_03 basket - [x] n9_01 stand - [x] n9_02 pillow gone - [x] n10_01 9:08 - [x] n10_02 rope
- [x] qa 0 hits - [x] sheets looked
- [x] report
## Decisions
- One dialogue line cannot be cut (filmkit holds the speaker until the line ends): where the storyboard has 2 rows for a line, one shot with a camera push from TWO to CLOSE.
- Extra shots against dull spots: hall from the back, "One. Two." with Ben and Rosie, Ben turning back over the rows, Ben sees that nobody flaps at HIM (c05_n10), Ben at his window (c06_n7), crowd (c06_n8), clock 9:08 (c06_n10).
- Max covers his chest lens with his hand while all eyes are shut (iron rule: no lens sees Ben); the portrait stays covered by the tea towel until the eyes open.
- MAXPALE = extra cast entry in shots_c05.py (Max with pale skin), only for c05_n9.
- Upside-down book moved from the bus to the classroom (front view shows the cover).
- c06 imports small tools from shots_c05 (one way). Do not delete the tools at the top of shots_c05.py.
- c06 corridor: no walking passers (they pushed the bubble to the wrong side); one girl at the lockers grins at Ben in o1/b2.
- Ben sits on the bed through on_the_edge(): longer legs, so the shoes stand on the floor (the set's seat left them 93 px up).
- c05_n7: he tips forward while he falls; before, he snapped from upright to lying.
- My QA tool skips the painted hall rows (speed). The real `fk . qa` gave 0 hits on all 57 shots too (stride 2); batch c05_n8..c06_n1 takes 3.7 min.
- c06_n10_02 ends with the basket .45 m up, because c07_gone starts there.
