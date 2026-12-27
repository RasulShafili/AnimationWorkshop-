# grplA handoff
Ready for lead integration in longform25/gullrock
- gr_prison.py registers gr_cell, gr_hall, gr_yard, gr_corridor and gr_rock.
- PLACES_A.md gives five usage lines per set and a camera and state index.
- gr_prison_review.py renders assets/placesA_{cell,hall,yard,corridor,rock}.jpg.
- research/durable/grplA.md records decisions.

Example for a scene already on gr_hall:day
```python
import gr_prison as P
P.live(s, mood="line", days=3, hide=[211], scarf=True)
s.on("WARDEN", "idle", "warden")
```
Import before resolving cameras. Call live even when nothing moves.
Use P.windows and P.bars for the return window. Do not overlay gr_things.bars.
Use hide=[2] for Finch. The same gap framing works for hall and yard.

Checks run from gullrock, one process at a time
- ulimit -v 1500000 followed by FK_WORKERS=2 PYTHONPATH=../pipeline python3 gr_prison_review.py NAME for each place.
- Inspected all five JPGs after corrections, 34 panels, width 1600, each under 4 MB.
- Inline python3 tested live dispatch, walk and cameras for each panel, unique 212 spots, matching gap crops and monotonic wall rotation.
- Ben and Arthur tested on beds and breakfast benches. Standing pairs demonstrate scale. Their costumes and poses are not shot continuity.

Limits
- No sets.py or shots.py at check time. No film render, fk motion QA or shot sheets. No loader edits in this assignment.
- Sampled wall motion in stills only. Final hand grips, climbing, props and actor blocking belong to shots.
- High and low cameras are crops. Cell variants change the scenery. Walk polygons and seats are shared across variants, so follow the exceptions in PLACES_A.
- Rear crowd and distant readers are simplified. Non-story names and background chalk numbers are invented. Check readable board inserts against the story.
- Stair door slides. Laundry door stays shut. Close gull is perched. No individual crumb animation.
