# Weakest shot kit handoff
Ready in longform25/weakest. See KIT.md for 24 runnable example tuples.
```python
from we_kit import *
line(globals(),'c01_n3',DOOR())
line(globals(),'c07_n12',TING(),ROPE(rescue=True),cues=['Five hundred'])
```
Changed we_kit.py, cast.py, sets.py, shots.py, motionqa_cfg.py and KIT.md.
Created assets/kit_01.jpg through kit_24.jpg, kit_review0/1.jpg, kit_bridges.jpg,
kit_fr_*.jpg and kit_c01_n2.jpg. Progress in research/durable/kkit.md.
Six recurring pictures, eight chapter washes, seven transition bridges, camera moves,
crowd, insert and memory helpers. Real we_people, we_things, we_placesA/B loaded.
Use transition='out' and transition='in' on adjacent chapter ends.
The loader ignores only the exact two demo cuts in the starter c01 file.
Actual chapter files are discovered by filmkit.chapters. No chapter files edited.
BEATS reads out/words.json within global.json line boundaries.
c02 uses note, c06 has three aligned Ding tokens. c07 has seven strikes.
First arrests the cable, six lift it. No stroke on the mention in n15.
Use step(f.T) for T.pull, travel(f.T) for eased displacement and lift(f.T,k)
for the cabin in its own scale. Supply the starting offset for each view.
ROPE frames the front of each team. The rest extend offscreen.
Use separate chapter shots for the full crowds, falls, and cabin docking.
Use the n13 rescue profile after Big Kettle joins.
Checks run with ulimit -v 1500000, one Python at a time.
Python Filmkit core.render_frame rendered all 24 examples at 1080p, saved at 960 wide.
Inspected each example and the transition sheet. Checked grip, door, ladder,
truck reveal, readable sign under dialogue, balloon hair and roller continuity.
motionqa.analyse at stride 1 on seven consecutive frames per example, 168 total, zero hits.
Checked 16 timing samples per lifting beat against A.lift and travel.
longform25/pipeline/fk longform25/weakest qa --pending --stride 1 returned 0, queue empty.
fk sheet --shots c01_n3 initially failed on demo c01_b1. After the guard, core.registry loaded.
Used filmkit.sheet.main on example previews in assets and inspected kit_c01_n2.jpg.
No production frames or real chapters available for full-film QA at handoff.
No audio playback, completed sequence timing check, or full chapter render.
