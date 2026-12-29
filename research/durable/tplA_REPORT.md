# tplA delivery for Claude

Ready in longform25/tensec
- ts_placesA.py registers ts_street, ts_wheel and ts_tower. One live wheel serves all three.
- PLACES_A.md has the five-line index, marks, camera names, controls and contact positions.
- assets/placesA_street.jpg, assets/placesA_wheel.jpg and assets/placesA_tower.jpg show 34 test panels.
- Progress and decisions in research/durable/tplA.md.

```python
from ts_kit import S
S('ts_street:night+side','wide',lambda f:None,'wide',live=dict(roll=lambda f:400+980*f.p,rosie=0))
S('ts_tower:night+ledge','ledge',lambda f:f.on('BEN','right'),live=dict(door=lambda f:f.p))
```

Choices
- Sister native registration and house drawing adapted locally. No imports from finished films.
- +side and +whole for true distant scale. Bare keys keep foreground actor scale.
- Street roll is hub x. Wheel roll is displacement. For continuous turns pin rosie=0. True follows the nearest crown.
- Forty riders use a solo Rosie, eighteen pairs and a trio. Background riders are simplified.

Checks run
- head, sed, grep, git status, ls and inline python3 with ulimit -v 1500000 and one process.
- SL.find, SL.bake, A.layer, M.draw, A.on_seat and live with the film cast. Reviewed each JPG at 1280 wide after revisions.
- Corrected floating rooftop marks, cabin clearance, lake visibility, gate, storefronts, seat placement and wheel occlusion of clock.
- SL.check returned no issues for 23 layouts. Resolved 176 camera entries. Tested 20 hinges at each of 41 angles.
- Ran three kit WHEEL live variants and constructed both S examples.

Limits
- Set tests only. No shot files assigned. No fk chapter motion QA, rendered film or edit continuity check.
- Contact animation, shoe, disembarking and the grip remain with the shot authors. The stairs repeat one numbered flight.
- Checked representative light and state combinations. No exhaustive cross-product or camera movement review.
