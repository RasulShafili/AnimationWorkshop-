# hvfix1 · Heavier

Ready for chapter integration under longform25/heavier.
- hv_gorge.py, hv_gorge_test.py, GORGE.md and assets/gorge_{line,hands,shoes,face}.jpg
- hv_places.py, PLACES.md and assets/places_{zoo,field}.jpg
- Progress and handoff in research/durable/hvfix1.md and hvfix1_REPORT.md

Example for the chapter
```python
import hv_gorge as G
stage = G.resolve("gorge:snow+line")
def action(s): G.live(s, count=100, state="slip")
```

One perspective cable. Count adds grips from Brock to the far end, then Omar at the front.
Six background runners are outside the count. The three folded umbrellas are small in the wide.
Omar keeps his library build, fixed lean and hoodie. His left forearm is in plaster.
Grab settles already closed hands. Drive count in the shot. Lean shifts the group against the cable.
Use +hands for five pairs, +shoes with slide=0..1, +face with face=dict(emo="sad",mouth=.7).
Use hv_zoo mode="panic" with s.seat("BEN","table","low"). Field cracks follow sink.

Checks run from longform25/heavier with ulimit -v 1500000, FK_WORKERS=2 and PYTHONPATH=../pipeline:.
- python3 hv_gorge_test.py verify crowd details passed. Tested all five states separately.
- python3 hv_places_test.py zoo and python3 hv_places_test.py field passed.
- Inspected all six JPG sheets at their saved size and 320 px per frame. Also inspected slip.
- fk longform25/heavier qa --pending --stride 1 exited 0 with no pending shots.
- fk longform25/heavier sheet stopped on missing cast module. No chapter frames reviewed.
- Standalone previews use TANK for Brock until BROCK is registered before first draw.
- Final cast, camera moves, transitions and dialogue timing remain unverified.
