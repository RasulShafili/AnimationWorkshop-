# dypc handoff
Ready for chapter staging. All seven sets register through dy_kit.
Created longform25/daisy/dy_placesC.py, PLACES_C.md and assets/placesC_{canteen,home,empty,hall,hill,remy,bus}.jpg.
Progress and report are research/durable/dypc.md and research/durable/dypc_REPORT.md.

```python
from dy_kit import *
def scrub(f): f.on('PLUM','pot','talk')
shot = S('dy_canteen+evening','hatch',scrub,live=dict(inside=True,steam=.3))
```

Use the kit's live pass. Bare plates omit the swinging pencil, pot, single case, drawings, curtain, iron leaves and wheel.
For c06_n3 use pencil view, near=1, turn=1, swing=0, focus=1, letters=True. Keep letters off earlier.
For c06_n9 use inside=None on dy_empty. For c08_n5 use dy_empty+c08.
The bus driver needs table pose. Remy's bell is at (1370,719). All other controls are in PLACES_C.md.

Checks run with ulimit -v 1500000, FK_WORKERS=2 and one python3 -B at a time.
Ran R._build on 18 stage strings, four live samples each, SL.check on 14 registered keys, bounds on 91 view entries and kit.owner for every registered key.
All passed. Constructed all seven example S objects. Checked JPEG headers, dimensions and sizes.
Rendered in memory with lib_anime moves and Daisy cast registrations, then inspected the seven sheets myself.
Corrected pot occlusion, table crop, pencil focus and knot, fridge framing, museum spacing, shadow and clocks, roof clearance, bus seat supports and wheel contact.
The glass piano reflection is a clipped walking Ben. Set reflection to an x position while he passes.
The bus is stationary. Only wheel, vibration and straps animate. The gate climb, prop transfers, hand reaches and camera movement belong to shots.
No chapter files, final frames, audio or videos edited. No chapter motion QA, full Scene render or continuity check. Sheets are staging tests, not final acting.
