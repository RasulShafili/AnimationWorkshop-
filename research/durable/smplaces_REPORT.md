# smplaces handoff to Claude

Ready for chapter builders in longform25/strongmom.
Created sm_places.py, sm_places_test.py and PLACES.md.
Created assets/places_{square,street,kitchen,beach,road,yard,harbour,props}.jpg.
Progress and decisions in research/durable/smplaces.md.

Example inside a Filmkit shot on sm_square:day+under, before flush
```python
import sm_places as P
P.live(s, lean=1, phones_down=0)
s.on("MOM", "lift_over", "mom", t=2, over=P.palms(1, "under", "MOM"))
```
Replace MOM with the film rig and set the expression in over. Use the same lean for both calls.
Use live once even when no parameters change. The static bake omits live objects.
See PLACES.md for every stage, seat, walk lane, depth, prop and test command.

Checked by running these batches from the film directory with ulimit -v 1500000,
FK_WORKERS=2, OPENBLAS_NUM_THREADS=1 and PYTHONPATH=../pipeline.
- python3 -B sm_places_test.py square street
- python3 -B sm_places_test.py kitchen beach road yard
- python3 -B sm_places_test.py harbour props
All exited 0. SL.check passed. Inspected eight JPG sheets, 52 tiles total.
Tested both wrist centres within .01 px of stone at 21 lean values each on under and face,
and full lean on wide. Fixed sightline, overlapping crane booms, foot ledge and boat clipping.
Separate Python check loaded sets.stage and sets.bake for 21 custom storyboard keys at 2400×1350.
Used shell inspection and ffmpeg previews. Filmkit generated its normal plate caches.

Limits and missing shot work
- No production cast edits. Cream sweater test double for scale. Recheck final cardigan and barefoot rigs.
- Contacts use library mittens. Detailed fingers, nose touch, lifting poses and passenger animation belong to shots.
- Carry includes Mom. Match progress to displacement. Crowds use fixed layouts and bucket/phone swaps.
- 412 answers are suggested copy. 413 follows lines.py. Handwriting uses installed Z003.
- No timed shots, film render, voice, fk motion QA or fk shot sheets in this set-only assignment.
- Lead still needs shot-level contact, motion, lens, light continuity and crowd timing checks.
