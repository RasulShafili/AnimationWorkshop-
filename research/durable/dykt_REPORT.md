# dykt report: shot kit of daisy
Ready: longform25/daisy/dy_kit.py, cast.py, sets.py, shots.py, motionqa_cfg.py, KIT.md, assets/kit_01..22.jpg + kit_sheet.jpg.
Extra file (not in the job list): kit_test.py, tries single samples without touching the film.

## Use
```python
from dy_kit import *
line(globals(),'c04_n7',ins(lambda f,c:T.ins_sleeve(c,f.p,f.t)),HAND('BEN',up=(.1,.5,.55),scratch=(.6,.9)),cues=['and it does'])
line(globals(),'c03_n14',HAND('CROW',up=1))
```
Everything else is in KIT.md. Try a sample: `python3 kit_test.py 7`, motion QA of it: `python3 kit_test.py qa 7`.

## What is there
- The whole scared vocabulary, without Whitepan. New: HAND, NOSE2NOSE, LEAN, DOMINO, BALLRIDE, MIRROR, RACK, CROSS, GROW, OTS (over the shoulder),
  sponge transition, a light per chapter, automatic camera move on every shot without pan=, still=True breathes after 1.5 s.
- All five helper modules (people, things, places A/B/C) are really used. Stand-ins only step in while a file is missing.
- A shot longer than 5 s is cut by filmkit; the kit lets the pieces run on as one picture. Without this HAND and GROW would start again.
- Bubbles on drawn inserts now look for the real head position (the older kit was 240 px off there).

## Checked
- All 22 samples rendered with the real cast and places and looked at; HAND also as a strip over time; elbow path measured for six people, no jump.
- Motion QA at stride 1 over up to 36 frames per sample, two-second test clock: results:
- Real timeline (out/global.json): sponge transition c01 to c02, GROW over two pieces, HAND on a spoken word.

  Clean: 19 of 22 (1-4, 6, 7, 9-14, 16-22). Open hits, none of them in a kit file:
  5 = the worker painted by dy_placesB stands off the walk zone of dy_front and pops (FEET_OFF_FLOOR, POP). For dypb.
  8 = the sample's own framing cuts Ben at the right edge of view 'medium' (HEAD_EDGE). Use 'wide' or skip=['BEN'].
  15 = dy_room9_old: pupils sit .09 of their height off the chair in class_sit (SEAT_MISSING). For dypa.
## Not verified, missing
- No chapter has been built with it yet, no full render, no cut-to-cut QA.
- HAND shows people from the chest up. Crow on the tiny chair with his knees at his ears (wide, c03_n13) is a dy_people pose, not part of HAND.
- BALLRIDE and MIRROR draw their own city, school and crowd; they do not copy the states of dy_air and dy_road. Compare the tower look at the cut.
- GROW: the young man is Crow's head on a 1.84 m body in brown, made in the kit, not a dy_people character.
- HAND changes the picture when dy_people changes Crow's head again (size adapts by itself). Look at kit_01, 03, 05 once more after dyct is done.
- RACK, soften and soft_layer cost extra time per frame; not measured on a full render.
