# tensec c01–c04 ready for Claude
Edited longform25/tensec/shots_c01.py through shots_c04.py. All cuts and cue strings retained.
Progress in research/durable/tfix1.md. Reviewed research/night_dec30/look/tfix1.jpg (15 rows, 45 frames).

- Done c01_n4_a1 and c01_r1_a1. Same checked cloth reaches the bench.
- Done c02_n3_a2. Rosie holds the jar below her mouth and moves the cap right.
- Done c02_n6_a3. Night three cheek and forearms rest on the desktop.
- Done c03_n2_a4, c03_n3_a1 and c03_n4_a2. Omar and Ben share k=1.
- Done c03_n5_a1. Upright stays closed.
- Done c03_n6_a1 and a2. Two columns, street photo, headline, hands, push, scissors cutting all four edges and lifting clipping.
- Done c03_n7_a4. Mechanic turns three bolts in the hub with two ticks each.
- Done c03_n8_a2. Warm kitchen memory, two buns, spoon and blue pyjamas. Child rigs scaled to approximate six and nine.
- Done c04_n2_a1. Short forearms stay below the crowd.
- Done c04_n5_a1. Town clock reads 20:40.
- Done c04_n5_a2. Distant van starts rolling on the pier behind Ben and bear.

## Review example
    cd /home/rasul/Desktop/Animations
    ulimit -v 1500000
    python3 -c "from PIL import Image; p=Image.open('research/night_dec30/look/tfix1.jpg'); print(p.size); p.verify()"

Ran Python under ulimit -v 1500000 with core.render_frame for serial drafts and PIL for the sheet.
Inspected enlarged originals, adjacent cuts, three revised frames per shot and the assembled sheet.
Ran filmkit.__main__.main for fk qa --shots with numbered IDs, --stride 1 --workers 1 --out /tmp/tfixqa.
Used an in-memory serial jobs.run iterator to avoid forks. All 1,379 frames passed after waivers.
Added one FEET_OFF_FLOOR waiver for c04_n5_02. Bell sits in the van beyond the street walk zone.
Pending list empty. Ran git diff --check and inspected cue changes.
No listed fixes outstanding. Full-speed playback and audio sync unverified. No film render, audio or package.
