# dypa · Room Nine
Ready in longform25/daisy
- dy_placesA.py registers 14 stages. PLACES_A.md lists angles, crops, marks, seats, states, live controls and shot examples.
- assets/placesA_room9.jpg, placesA_room9_old.jpg, placesA_corridor.jpg and placesA_tower_in.jpg. I looked at all four and corrected overlaps, light, chairs and sightlines.
- research/durable/dypa.md tracks decisions. No chapter, shared engine, cast, audio or other film edited.

Three-line example
```python
from dy_kit import S
import dy_placesA as A
shot=S('dy_room9_close+last','pair',lambda f:A.class_sit(f,'fear',skip=['REMY']),live=dict(crane=lambda f:f.p))
```

Use +morning, +day, +dawn, +last, +new. The kit adds live once. Bare bake gives the static shell.
Ben and Remy occupy r3c1 and r3c2. New uses NEWGIRL, REMY, BEN across c1–3. Old uses the 20 OLD children plus CROW7 and PLUM7, leaving eight desks free.
The reverse, door, side, isolated row and desk perspectives are separate keys. For the opening door choose dy_room9_back, view door.
Slide affects occupied seats only. For c07_n5 skip BEN and REMY to slide 28 chairs. Tower stairs and floor are independent. Shelf follows fall.

Checks run under ulimit -v 1500000 with FK_WORKERS=2
- Python3 in-memory Cairo / filmkit Scene checks, sheet renders, SL.camera bounds and seat floors, stage ownership, 0/.5/1 slide coordinates, pencil reveal and new seating.
- python3 kit_test.py qa 7 8 and python3 kit_test.py qa 15 passed after repairs. Old laugh used to lift children off their chairs. Shoulder movement now keeps hips down.
- Isolated kit_test and motionqa stride 1 rerun with 36 frames of sample 15 and eight frames apiece of seven set tests. Zero hits. Synthetic shots were isolated from same-name chapter actions in memory.
- core.render_frame midpoints of c01_n1_01, c01_n6_04, c06_n5_01 and c07_n5_02 checked visually. Eight-frame motion samples of the latter three passed.

Open for lead
- Actual c01_n1_01 flagged CROW elbow pointing up and a reach 0.29 heights against facing during door bend. Cast or shot owner to check. No waivers added.
- shots_c07a.py passed clock=(2,55) at review time. The set honours this. Its +last default is 3:55 per lead. Confirm story time with chapter owner.
- The close and row angles cull off-plate actors. For a count use the wide front or back view. Remove Remy explicitly after departure.
- No full chapter fk qa --pending, fk sheet or cut-to-cut pass. This assignment covers sets only. Full shot outputs belong to chapter builders. Cast and chapters were changing during review.
