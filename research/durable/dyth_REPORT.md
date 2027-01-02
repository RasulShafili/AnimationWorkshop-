# Daisy helper handoff — dyth
Ready for Claude to use in chapter shots.
- longform25/daisy/dy_things.py implements all 32 named inserts, 17 small props, pencil, case, crow and four dust effects.
- longform25/daisy/THINGS.md maps line IDs to calls and documents parameters and anchors.
- longform25/daisy/assets/things_*.jpg contains 13 review sheets. Start with hero, motion, states and crop.
- research/durable/dyth.md tracks progress and decisions.

```python
import dy_things as T
from dy_kit import ins
fit = ins(lambda f,c: T.ins_fit(c, f.p, f.t, scene='c07'))
```

Use letters=False before c03_d1 for his, before c06_n3 for hers.
case inside='his' hides the gold. Use 'stub' on return and 'fit' for both halves.
ins_fit defaults to Ben and Plum. Use scene='c07' for Crow, old=True for childhood.
ins_snap defaults to Plum7. old=False breaks Ben's fresh red pencil at c08_n8.
To hide the window centre the wall on it with size at least 2.5 times window radius, k=1.

Checks run from longform25/daisy with FK_WORKERS=2, ulimit -v 1500000, PYTHONPATH=../pipeline.
- Used sed, grep, head, tail, cat and inline python3 with bytecode disabled for source checks, edits and tests.
- Called dy_kit.ins through a minimal frame harness with the registered cast and an empty rigs dictionary.
- All 32 rendered at ten progress points each at 480 × 270. Each plate gave ten different frames and restored the Cairo matrix.
- Rendered one additional 1920 × 1080 frame per insert. Exercised both directions of all small props and case/pencil variants.
- Inspected JPGs for break fit, readable words, matching crow, grip, cast scale, hidden window, hood drop, and crop.
- Fixed several issues including a detached ear under Daisy heights, pot clipping and premature window visibility.
- No requested callable missing. The bending close-up uses a separate curved outline with shared bite marks.
- No chapter shots or cast files assigned. No fk motion QA, full chapter sheets, sound or timing checks run.
- Final placement, camera moves, shot cuts and transitions between helpers' drawings remain unverified.
