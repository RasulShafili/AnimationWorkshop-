# Gull Rock storm places
All five keys registered by gr_storm.py. Read PLACES_C.md for marks, depth, seats, camera, weather and variants.
Import in every worker before resolving keys. Uses local gr_people and gr_things plus the shared library.

```python
import gr_storm as P
stage = 'gr_sea+storm'
P.live(s, boat='ferry', x=1990, height=26, ride=dict(scale=.47,tail=12), beam=True)
```

Set the shot stage before creating s. Call live once per frame before flush. Beam starts c10_n11.
The swan seats two, the rower grips the oar, the ferry tows twelve occupied doors.
The long wall has 50 braced crowd members. Use last=1 for the full breaker.
Test sheets use two or more film people to check scale, including deliberate stand-ins for solo scenes.
For c04 keep Arthur's chair empty. Finch returns alone. Deck and raft figures suggest the crowd without counting 211.
Crew callbacks handle shot-specific acting, hand contact, props and wardrobe.
Scarf runs behind the boat. Stage Finch's grip and Elsie's handheld lamp in the shot.

## Verification
From longform25/gullrock with FK_WORKERS=2 and ulimit -v 1500000, one process at a time.
Ran PYTHONPATH=../pipeline python3 gr_storm_test.py NAME for sea, seawall, flood, elsie, hill.
Ran PYTHONPATH=../pipeline python3 -c 'import gr_storm_test as g; g.elevated()'.
Inspected all six assets/placesC_*.jpg sheets. Corrected swimmer depth, wall clipping, ladder support,
scarf depth, dining angle, hill ground and ferry framing. Elevated tests use Scene.flush at three times per case.
SL.check passed all five. Verified 50 hold marks and 484 wave-centre samples with phase and wind.
No chapter files or film loader edited. No finished shots available for fk motion QA or chapter sheets.
No full-speed playback, lip sync, final hand contacts, chapter staging or camera moves verified.
Only sets, vehicles and layers delivered. Lead still needs to wire the import and calls into shots.
