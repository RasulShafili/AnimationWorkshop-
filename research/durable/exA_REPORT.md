# exA report: repair of c01, c02, c03 (enemyking), 2 Jan 2027
Status: all 25 findings of evA and the three "cheapest" pictures are repaired. Not rendered.
Files: shots_c01.py, shots_c02.py, shots_c03.py; additive in ek_placesA.py, ek_things.py. Start state: ~/.cache/exA (chapter files and ek_placesA after round 1).
Checks: dupshots 0. Motion QA on all 110 shots (stride 2): 12 hits in 8 shots; 3 were real and are fixed, 9 are waived with a reason in the
chapter file. Shots changed after that run were checked again at stride 1: 0 hits. 3 stills of all 110 shots looked at, strips for 8 fast shots.
## What changed
- c01: line and red planks now lie in front of your toes (n1, n4, n8); his hands stay at his sides (n2_a4); ruler at the crouched king (n6_a1);
  Rufus with his real arm stops short of you (n7_a1); hand on the shoulder, red runs down the coat, helmet hops off (n7_a3); stove and shelf (n7_a5).
- c02: you on the hill and at the line, line yellow (n1); four different duels (n2_a2); scarf runner lies flat (n2_a4); helmet booth (n2_a7);
  board HOW TO WIN instead of the king's splash (n3_a1); key at the garden gate (n3_a3); plain biscuit and calendar on its nail in one shot (n4);
  you lift the shoe (b1); bags and passers-by (n5_a3); Mum's neck closed (n7_a4); Mum sits on the step (n8); body under the quilt, toes up.
- c03: new low two-shot (n2_a2); tilt from heels to face (n3_a1); he tips over backwards (n3_a2); red side does not cheer (n3_a3);
  orchard with painter (n5_a5); counter (n5_a6); three fall over the base, one on top of the other (n6_a4); bed (n7); Mum higher, big face (n8);
  you at his belt (n9_a3). Chapter lace covers the whole picture at the end of c01 and at both ends of c03.
## New options (old default kept)
```python
S(BR,view,paint,live=dict(crowd=True,mood='cheer',mood_red='worried'))   # mood per side, ek_bridge views
T.biscuit(c,1430,1020,560,plain=True)                                    # biscuit with a bite instead of the "pizza"
laced(S(...),2,'in')                                                     # in shots_c01/c03: lace on the screen layer
```
Not additive: VIEW ek_bridge_redlow / _whitelow moved the painted line (3.5 m / 5.7 m). Only c01 uses these two views.
## For the lead
1. LACE BUG in ek_kit.lace_overlay: it draws in camera coordinates, so a strip of picture stays uncovered when the camera is not centred (seen in c01
   and c03). c04 to c08 probably have it too, not checked. Fix: c.save(); c.identity_matrix(); bridge(...); c.restore(). Not done by me: it changes other chapters.
2. Biscuit and calendar: other chapters still show the old drawing (ek_placesB.biscuit). To match, use plain=True there; copy crumb() from shots_c02.
3. Numbering: c03_n2 has 4 shots now, c02_n4 has 3. audio_cfg.py names neither line by chapter id (searched); listen for a king splash at c02_n3, it is a board now.
4. `fk qa --shots c01,c02` checks 0 shots and looks green. Write `--shots c01_ c02_ c03_`.
## Weak shots, honestly
- c02_n1_a3 (under the bridge), c02_n1_a4 and c02_n2_a3 (wide views): no readable person.
- c02_n3_a4: empty bed, only a camera move. c02_n8_a3: the door light shows little of Mum's reaction.
- c03_n5_a2 to a4: the same step three times (wanted as match cuts), the pictures differ little.
- c03_n6_a4: third faller covers the face of the second at the end. c02_n3_a3: the key covers part of the sleeve.
- c01_n6_a1: the front point of the crown overlaps your chin.
## Not verified
No render, no sound, no lip sync; cuts seen only as stills. Waivers rest on stills and strips, not on the moving picture.
