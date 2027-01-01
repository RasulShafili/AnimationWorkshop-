# Whitepan shot kit
Ready in longform25/scared. Start with KIT.md and assets/kit_01.jpg through kit_17.jpg.
Changed sc_kit.py, cast.py, sets.py, shots.py, motionqa_cfg.py, KIT.md, and those 17 JPGs.
Progress and decisions are in research/durable/sckt.md. No chapter edits or QA waivers.

Three lines for a chapter file
```python
from sc_kit import *
line(globals(),'c03_n11',WALKNIGHT())
line(globals(),'c03_n12',KNOCK(12,{},['knock','three','times']))
```
Use WALKNIGHT for the walking beat only when splitting n11 into its full storyboard.
KNOCK reads the line ID for sleep or awake costume. Chapter 7 example assumes door 9.
MATCH uses centred views. mine_circle and market_circle share a projected radius.
REPLAY reverses f.on and f.walk. Supply paint= for custom seats, props or inserts.
Transition needs transition='out' then 'in'. Dialogue uses TALKBOX automatically.
The default camera moves. still=True locks it. Keep RUNAWAY short for running speed.

Checks run with ulimit -v 1500000, single Python, FK_WORKERS=2
- PYTHONPATH=../pipeline python3 from scared with film.load('.') and core.render_frame.
- Imported real sc_people, sc_things and sc_placesA/B/C. Rendered and inspected 17 JPGs at 960x540.
- Used real out/global.json for all four KNOCK lines. All 12 first frames on or after cues
  had the ball edge within 5 insert pixels of the door and a new salt ring.
- Ran motionqa.install/begin/end/analyse in process at stride 1 on each 60-frame example.
  All passed individually after fixes. A batch stopped with status 143, and the remaining spin passed alone.
- Extra preview smoke checks for OVER, PUSH, tilt, whip, still, RUN and KNOCK crowds.
- longform25/pipeline/fk longform25/scared qa --pending --stride 1 exited 0 with an empty queue.
- longform25/pipeline/fk longform25/scared sheet generated 40 pages in out/sheets.
  Inspected the first. Production frames missing. No full-film or cut-to-cut validation.
- Example checks are isolated with synthetic two-second timings apart from the real contact test.
  The cast and sets were changing during development. Check final chapters after their renders.
