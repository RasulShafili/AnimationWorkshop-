# Wrongkid shot kit

Ready for chapter builders in longform25/wrongkid.
Changed wk_kit.py, cast.py, sets.py, shots.py, motionqa_cfg.py, KIT.md.
Added assets/kit_01.jpg through kit_23.jpg, research/durable/wkit.md and this report.
The QA config retains the sister checks and has no kit waivers.

```python
from wk_kit import *
G=globals()
line(G,'c01_n1',ANVIL(),S('wk_kitchen','medium',lambda f:f.on('BEN')),cues=['family'])
```

KIT.md lists all cameras, callbacks, 21 independent examples and the seven returning pictures.
Use ANVIL() with no paint for the matching inserts. It reads the chapter for birthday vs Monday.
Use transition='out' then 'in' for the knitted edge, or paired draw callbacks for matched shapes.
Chapter-specific props and actual edit points are for the builders.
All four real helper modules loaded. Missing modules alone trigger fallbacks.

Checks run with FK_WORKERS=2 and ulimit -v 1500000, single-process Python.
Copied sister scaffolding, inspected source and used PYTHONPATH=../pipeline python3 from wrongkid.
Used film.load, core.render_frame, motionqa.install/begin/end/analyse and camera endpoint checks.
Inspected the 21 example JPGs individually at 960 x 540. Also rendered the two cuts above
through core.registry on the actual c01_n1 timing and checked kit_22 and kit_23.
Fixed tile travel, roof clearance, whip framing, arm placement and kitchen seat blocking.
Final isolated stride-one run on all 21 examples, 36 frames each, 756 total. Zero hits.
Compared outgoing and incoming wipe frames pixel for pixel. Identical.
longform25/pipeline/fk longform25/wrongkid qa --pending --stride 1 exited 0 with an empty queue.

Limits
Only the generated c01 sample existed at handoff. shots.py ignores it. No real chapter cuts tested.
Existing fk sheet out/sheets/c01_n1_01.jpg had missing frames. Used kit JPGs for visual review.
No full-film motion pass, dialogue sync, chapter match cuts or continuity verification.
A separate living-room sofa trial flagged WK_GGPA in the wall photo as FEET_OFF_FLOOR.
Check that portrait with the indoor set owner if flagged in real shots. No check was disabled.
The kitchen chair example is the tested seating example. No other film was edited.
