# snextra handoff
Ready in longform25/sayno. The kit owner still needs to route these at the end of sets.py.
```python
import sn_extra as E
OWN.update({k.split(":")[0]: v.split(":")[0] for k,v in E.ROUTES.items()})
LIVE.update({v.split(":")[0]: E.live for v in E.ROUTES.values()})
```
Tested those mappings in memory. The distinct keys leave the kit's fallback painters intact.
- bus:day → sn_extra_bus:day (4). Right-facing seats, driver, pedal and scrolling town. Speed in px/s, zero at c02_n2.
- field:day → sn_extra_field:day (7). Eleven marks plus hero, spectators, bench, goal. Pass score=(0,9) at c05_n4.
- cinema:night → sn_extra_cinema:night (1). Animated projection, rear views, two friends and Kevin staged in the test.
- sn_extra_moves.py registers sn_tread, sn_band, sn_pushup and sn_pole on import.
- EXTRA.md has options, contact conventions and depth. See sn_extra_test.py for actual Scene calls.
- assets/extra_{bus,field,cinema,water,push,pole}.jpg are reviewed 1536×864 proofs.
Ran PYTHONPATH=../pipeline python3 sn_extra_test.py NAME for all six under ulimit -v 1500000.
Checked SL.check, cameras, walk metadata, moving views and contact sheets. Pike wrist and ankle drift under 1e-6 px at 61 samples per facing.
Ran ../pipeline/fk . qa --pending --stride 1. Empty queue, no film shots tested. No film sheet generated.
No kit or chapter edits. Chapter actions, camera motion, final voices and whole-shot motion QA remain outside this handoff.
Harbour already has its own Omar. Use only one drawing path. Tests use simplified water and mat, without storm grading or rescue choreography.
