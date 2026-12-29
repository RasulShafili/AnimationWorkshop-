# tplB handoff
Ready in longform25/tensec
- ts_placesB.py registers ts_fair, ts_stage, ts_home, ts_lake, ts_park and ts_stairs.
- PLACES_B.md lists states, views, people, seats, floor, walk zones, depths and live arguments.
- assets/placesB_{fair,stage,home,lake,park,stairs}.jpg are the reviewed two-person tests.
- Progress in research/durable/tplB.md.

Use on a fresh Scene s with stage ts_stage:night+full before the usual flush
```py
import ts_placesB as B
s.seat('BEN','sofa','front')
B.live(s,applause=1)
```
ts_kit calls live itself. SEAT uses the same front and view across the two shows.
Leave table=False for P.wrestle, door=False for P.fridge and parked props off for actor lifts.
The van and pickup use ts_things, the piano uses OB. Kitchen is the default home.
Full queues 30 seated extras plus Ben. Final queues 39 plus Ben with 260 baked standing extras.
The sheets reserve a second seat for Rosie as a scale probe, including in the dark hall.

Ran ulimit -v 1500000 with FK_WORKERS=2 and serial PYTHONPATH=../pipeline python3 stdin tests.
SL.check returned [] for 17 layouts. All four standard crops resolved.
Rendered the six sheets via Scene, live and flush with temporary cache. Inspected each and used ffmpeg crops for repairs.
Checked chair and sitter queue counts, seat equality, ts_kit imports and example construction, PIL integrity and file sizes.
Read the owner visual checks. Corrected fridge continuity, chair depth, lamps, wheel clipping, floor number and stage reverses.

Limits
- Low and high are crops with fixed perspective. The distant standing gallery and reverse heads are static.
- No full chapter render, animated contact check, fk motion QA or fk shot sheets in this set-only assignment.
- Actors, timed lifts, ticket, rescue, wheel and curtain timing remain with shot authors. No known missing set.
