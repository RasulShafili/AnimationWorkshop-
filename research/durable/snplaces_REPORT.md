# Say No places handoff

Ready in longform25/sayno
- sn_places.py registers sn_kitchen, sn_bakery, sn_front, sn_studio, sn_town, sn_gym, sn_chess, sn_zoo, sn_engine.
- sn_places_test.py exercises real Filmkit Scene ordering, actor marks, seats, camera views and live states.
- PLACES.md lists cues and options. assets/place_{kitchen,bakery,front,studio,town,gym,chess,zoo,engine}.jpg are the nine review sheets.

For a Filmkit Scene s with stage sn_kitchen:night at c06_n9
```python
import sn_places as P
P.live(s, boxes=400)
s.seat("ROSIE", "sofa", "stairs")
```
Import before stage lookup. Use the chapter's usual flush. SL.bake alone supplies static scenery.
The lead must import the module in the film and call live in the shots. No edits to sets.py or chapters.

Checks run from longform25/sayno with FK_WORKERS=2, OPENBLAS_NUM_THREADS=1, PYTHONPATH=../pipeline and ulimit -v 1500000
- python3 -u sn_places_test.py kitchen bakery front studio
- python3 -u sn_places_test.py town gym chess zoo engine
- All nine SL.check results empty. All named cameras returned positive zoom.
- Inspected all 42 sampled views. Adjusted ceiling clearance, lamp path, storefront spill, running lanes and steering wheel.
- Used library find, inspected source, sampled Cairo timings and checked JPG dimensions and sizes.
- Tests use a temporary set cache and one Python process at a time.

Limits
- Set review only. No final voice timing, chapter motion QA, fk sheets or full film render.
- Tested samples, not every integer count or animation instant. At rolls=900 the first 80 are on shelves.
- Static walk zones exclude fixed furniture. Stage around the live piles as described in PLACES.md.
- Review actors are stand-ins. The lead supplies speaking rigs, the catch, Pike's exercise and final camera movement.
- The truck is a front insert. No moving road. The optional clerk is clipped behind the blind, without a hand pull.
