# kplB | Little Kettle locations
Ready in longform25/weakest. Import we_kit for automatic registration and live layers.
we_placesB.py supplies we_street, we_home, we_bridge, we_roof and we_table.
PLACES_B.md contains the five-line index, state keys, marks, scale, seats and layer order.
assets/placesB_{street,home,bridge,roof,table}.jpg are review sheets.
Progress in research/durable/kplB.md.

```python
from we_kit import S, T
def duel(f): f.put(1095,lambda c:T.wrestle(c,1200,1095,f.t,table=False))
shot=S('we_table','duel',duel,live=dict(hop=lambda f:f.u(.1,.35)))
```

Use +festival or +gold for honey light, +wet_weak for the final sign.
The engine rejects :gold. Low and high views are crops of the drawn plate.
Keep live pile=False with T.through or T.pip in sit mode, which include leaves.
Use T.hello for +truck. T.truck_hello supplies a second truck.
Use T.push with draw=False for the live home door.

Ran from weakest under ulimit -v 1500000 with FK_WORKERS=2 and OPENBLAS_NUM_THREADS=1.
PYTHONPATH=../pipeline python3 we_placesB.py PLACE once per sheet and again for fixes.
Inspected all five via ffmpeg crops at 960 px. Verified 27 panels and JPG dimensions/sizes with PIL.
Fixed early crane visibility, tyre contact, door projection, flag overlap, leaf pile base and elbow pads.
Python SL.check(B.views) returned []. Checked 53 camera crops across seven layouts.
Ran Cairo smoke tests with a mock scene for duel, ROPE, DOOR(home=True) and all three REVEAL calls.
The mock required face and queue stubs. No errors after adding them.

Missing verification covers final shot timing, dialogue, full crowd, camera paths and motion QA.
No cast or shot files edited. The available c01 was a placeholder during checks.
No fk qa or fk sheet run against the shared film. Lead should run both on integrated shots.
