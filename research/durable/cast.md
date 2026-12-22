# CAST job – progress (helper: cast)
- [x] 0 read rules + sources
- [x] 1 la_cast.py (named cast + extras generator), pixel test vs rankzero, sheets/cast_*.jpg
- [x] 2 la_moves.py registry + find(), sheets/moves_*.jpg
- [x] 3 la_acting.py contact / crowd / walk / dialogue, asserts
- [x] 4 test_la_cast.py, la_index.json, README_CAST.md
- [x] 5 cast_REPORT.md
## Decisions
- Engine chain of rankzero = ifn/ifnlib -> lo_cast -> is_cast -> rz_cast (in-memory hooks). la_cast merges all 3 into ONE file, no hooks, spec carried in the pose; only dependency ifn/ifnlib.
- Classic black heads, boxing kit and power stages are dropped. Loser's coach/granny are redone in the anime look.
- Capes are OFF by default except BLAZE. Library DAD = Ben's dad; rankzero's DAD = BLAZEDAD.
- UNIT 1 DONE: la_cast.py = 26 named people + unlimited extras ("X7:adult:f:police"), 25 outfits, hats/pack/scarf/headphones/shades/cape. Built by a one-off merge script, now edit la_cast.py by hand. `test_la_cast.py cast` = pixel-equal to rankzero (0 px front; 2 px AA on hood backs).
- Updraft cape: target angle capped (~40 deg back), extra flap; asserted < 62 deg for all speeds.
- UNIT 2 DONE: la_moves.py = 129 moves, find(), fit() pulls every reach back to arm length, rig_issues() = Motion QA rules on one rig. Checks: `test_la_cast.py moves0`, `moves1` (7 builds, both facings). Run knee snap of rankzero softened. From now on edit by hand.
- UNIT 3 DONE: la_acting.py = 22 pairs (15 for any two people), touch, Walk, Hold, Audience, group, Queue, inside/outside, frame, look_at, bubble_spot, check. Checks: `acting`, `pairs`. A child cannot be helped up / carry / be grabbed by a grown-up: ValueError with a hint.
- UNITS 4+5 DONE: la_index.json, README_CAST.md, cast_REPORT.md. Set seats: use A.on_seat (front edge), seat()["floor"] puts shoes on the furniture front. Nothing open; next step = first film shot built on the library, look at each new set seat once.
