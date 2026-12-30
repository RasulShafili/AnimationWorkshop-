Ready for Claude’s render. All six opening changes and cut A implemented.
Changed longform25/lunchchef/shots_c01.py, shots_c02.py, shots_c03.py and recut.json.
Saved recut_old.json. No shot timing, script or recording edits.
Review files in research/openings/dec30 are BUILD_lunchchef.md and lunchchef_after.jpg.
Progress is in research/durable/ob_lunchchef.md.
Example for reading the cut from workspace root
    import json
    cut = json.load(open("longform25/lunchchef/recut.json"))
    print(cut["blocks"], cut["picture"])
Ran single-process python3 with pipeline/draft.py job() from longform25 under ulimit -v 1500000.
Viewed five samples and an eight-frame strip per shot at native 400×225 draft size.
Checked first retained frame 27, outside ball position, mop and plate occlusion, recipe match, hand contact and fridge support.
The c02_1 chapter shutter starts with the previous stadium image. A redundant forced-shot retry hit the memory limit during the shutter. Normal drafts succeeded.
Ran registry word-edge assertions matching pipeline/recut.py and git diff --check on the shot files.
Used PIL for the comparison sheet and inspected it. Worm before uses midpoint and after uses frame 27.
No approved edits missing. No full-resolution playback, every-frame motion QA, audio audition, fk, recut.py or film render.
