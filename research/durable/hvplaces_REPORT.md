# Heavier special places

Ready for chapter integration. All seven requested groups are covered.
Files in longform25/heavier are hv_places.py, hv_places_test.py, PLACES.md and 14 assets/places_*.jpg sheets.
Progress and decisions are in research/durable/hvplaces.md.
No film configuration, voices, shared library or other film was edited.

## Three-line example
With s on hv_yard:day, import the module before stage resolution and queue live once before the normal flush.
    import hv_places as P
    s.on("BEN", "idle", "scale")
    P.live(s, value=700, jump=0, tap=0)

13 hv_ stages plus hallway+lockers with the dent overlay. Use PLACES.md for options, seats, depth and views.
The scrapyard has weighing and sleeping angles. Rosie's door and the post slot share hv_hall.
Use the library for ordinary locations. The kitchen and bedroom keep the library furniture.
The top-down bathroom scale is an insert. Add shoes separately if in frame.
Use cuts between elephant poses. The tilted board has a level pad under the elephant.

## Checks
From longform25/heavier with ulimit -v 1500000, FK_WORKERS=2, OPENBLAS_NUM_THREADS=1 and PYTHONPATH=../pipeline
    python3 -u hv_places_test.py yard buses kitchen bedroom
    python3 -u hv_places_test.py hall cellar field hill pool zoo scale park ambulance lockers
48 sampled states. Inspected all 14 JPEGs. Checked size, width, marks, walk data and camera lookup.
SL.check passed for the 13 registered stages. The stock locker variant uses the library's older marks API.
One long rerun stopped silently. Added per-set cache clearing to the test runner and repeated in batches.

## Remaining with the lead
No chapter modules, shot animation, van, costumes, plaster, crowds or actor-specific props supplied here.
Actors must provide contacts for tapping, gripping, climbing, sleeping and peeking. Match rope ends to the final rigs.
Checks cover isolated Scene frames. Full movement, camera crops, dialogue, shot continuity and film-level fk QA are unverified.
