# Weakest cast handoff to Claude

Ready in longform25/weakest
- we_people.py registers 99 actors with K.CAST and heights. Includes the belt, chain, freckles, towel, yawn and hug.
- we_things.py supplies the recurring pictures and special actors, props, band, cable, fall, rescue, chair and ladder actions.
- CAST.md documents signatures, line IDs, live-layer switches and anchors. 28 assets/cast_*.jpg sheets show the checks.
- research/durable/kcast.md records the decisions.

Example inside a kit paint function
```python
from we_kit import P, T
f.put(985, lambda c: T.row(c,['OMAR','MAYOR',*P.BAND],1160,985,f.T,1,1,f.step(),755,2220))
f.put(1010, lambda c: T.ting(c,1450,1010,f.t,-1,.87,beat=f.step()%1,scarf=True,mic=True))
```

Use the matching kit cameras for DOOR, REVEAL, TING, BALLOON, CATCH and ROPE.
Pass scarf=True on direct Ben calls from c04. Use tool=False for Omar after c05_n6.
Set table=False in T.wrestle on the pizza set and live pile=False with T.through or seated T.pip.
T.carry_ladder(travel=True) drives the walk. Default uses the caller's moving midpoint.
The river and tug are separate setups. The tug shows a visible file. T.falling draws all 50.
The kit drives the crowd and cabin clock. There is no built-in 500-actor crowd composite.

Checks run with ulimit -v 1500000, one Python at a time
- python3 -m py_compile we_people.py we_things.py and inline Cairo/PIL draws, A.check and M.rig_issues.
- Both facings, 99 actors and 95 pullers across three phases. 768 clean rig checks, both grips on cable.
- Two-step planted foot assertions and 32 walk samples each direction with both ladder carriers.
- Nine phase samples per facing in the pose sweep. Also 50 falls at 11 phases per direction with zero rig warnings.
- Reviewed large stills and strips, including we_street tyre contact, we_square and we_home doors, hall, balloon window and we_table pads.
- Corrected the truck lettering, hand and tool contacts, chair, elbows, trumpet valves, cape overlap, posture and supports.
- Every cast JPG is below 4 MB and at most 1600 px wide.

Open verification
- longform25/pipeline/fk longform25/weakest qa --pending --stride 1 exited 0 with no pending shots.
- longform25/pipeline/fk longform25/weakest sheet initially hit the starter c01_b1. After the registry update it wrote 28 pages in out/sheets.
- First page inspected and all 668 sampled frame areas checked for content. All were missing. No rendered film motion or cut QA was possible.
- No chapter, engine, VO or other film edits. The lead still needs to check final staging, contact through cuts, sound sync and crowd occlusion in rendered shots.
