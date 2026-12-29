# Bellwater shot kit handoff
Ready in longform25/tensec. Files are ts_kit.py, cast.py, sets.py, shots.py, motionqa_cfg.py, KIT.md,
assets/kit_0.jpg to kit_5.jpg and assets/kit_bridge4.jpg and kit_bridge7.jpg.
Progress lives in research/durable/tkit.md. No edits to chapters, voices, script or shared engine.

## Example for a chapter file
```python
from ts_kit import *
G=globals()
line(G,'c02_n3',JAM())
```

## Ready
Sister line/S/V/ins/F syntax, automatic live sets, timed moves and crowds.
Camera push, whip, tilt, track, shake, parallax, eight light washes and memory frame.
Pair transition='out' with transition='in' across chapters. Both sides use the line ID.
CLAP, COUNT, POCKETS, JAM, WHEEL, WATCH and SEAT return shots. See KIT.md for arguments.
Both stage shows use B's front chair. WHEEL uses A's bakery roof and varies installed cabin count.
All four film modules resolved to real implementations.

## Checks performed
Python py_compile, filmkit imports, core.render_frame, motionqa.begin/end/analyse and PIL review sheets.
Rendered 24 documented examples individually with filmkit and reviewed at 800 by 450 per view.
Tested 24 camera paths at every frame of a three-second sample and inspected seven transition pairs.
Checked and corrected foreground clearance, wheel construction, seated arms and walking behind table.
Both c07_n3 shots also rendered in memory at preview size against the real timeline.
Direct stride-one checks sampled ten frames of seven fair shots and the first front-row pose.
Full audience tests on three adjacent frames per show passed with static backgrounds loaded first.

## Open
Cold rendering of the final gallery during QA records painted extras through the active camera.
This produced FEET_OFF_FLOOR on X1040 and others. Warm plate test passed. No waivers added.
fk . qa --pending --stride 1 returned 0 with no pending shots. No full chapter motion pass.
fk . sheet --shots c01_n1 stopped on c01_b1 in the starter chapter, outside kit scope.
No finished chapter sheet, audio sync, all-frame crowd review or final video verified.
