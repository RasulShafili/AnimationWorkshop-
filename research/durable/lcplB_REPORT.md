# lcplB handoff
Ready in longform25/lunchchef
- lc_town.py registers lc_omar, lc_home, lc_town, lc_bridge, lc_church, lc_hill, lc_bath, lc_door and lc_stairs.
- PLACES_B.md lists marks, live options, layers and framing for each.
- lc_town_test.py and assets/placesB_{omar,home,town,bridge,church,hill,bath,door,stairs}.jpg
- Progress in research/durable/lcplB.md.

Example for a Scene on lc_omar:night, with import at worker startup
```python
import lc_town as B
s.on("BEN", "idle", "center")
B.live(s, party=True, prints=2)
```
Call s.flush() after all actors and live layers are queued. Use live once per scene.

Ran from lunchchef
```
ulimit -v 1500000
export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
PYTHONPATH=../pipeline python3 lc_town_test.py
```
Exit 0 with current film.toml. 27 scenes across nine sets. SL.check, camera lookup, bake and Scene.flush.
Inspected all nine sheets and used ffmpeg crops to check fixes. Files under 4 MB, sheets 1120 px wide.
Checked lettering, five countdown values, tracks, dark hall bags, bench and fridge contact, doorway and stair geometry.
The c01 calendar uses the Monday week of Nov 2 through Sunday Dec 20. Use poster framing.
The 2D low views are lower crops of each stage. They do not change perspective.
No shot modules present at handoff. No chapter Motion QA or fk sheet run.
Still to verify in shots: hand contact, ring transfer, walking and falls, dynamic timing, mirror pose and final cast.
Use marks and avoid walking across live furniture. Walk polygons do not change with table or hedge options.
Actors, food, lunch box, hand props, foreground snowfall and camera drift belong to shots.
