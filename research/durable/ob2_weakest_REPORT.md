Ready for lead review — c01_n5_02 only, 82 frames at 30 fps.
longform25/weakest/shots_c01.py enables the detail and frightened faces.
longform25/weakest/we_placesA.py draws the curved steel span, pulley and broken tail.
Updated research/openings/dec30/BUILD_weakest.md and weakest_after.jpg.
Checklist and decisions in research/durable/ob2_weakest.md.

Preview example from workspace root, with the existing timeline
    ulimit -v 1500000; export FK_WORKERS=2 PYTHONPATH=longform25/pipeline
    d=$(mktemp -d); cp longform25/weakest/out/global.json "$d/"
    python3 -B -c 'import sys; from filmkit import film; film.load("longform25/weakest",sys.argv[1]); from filmkit import core; core.render_frame(1157).save(sys.argv[1]+"/end.jpg",quality=94)' "$d"

Ran sed, grep, cp, Python filmkit core.render_frame with a temporary timeline, and Pillow sheet assembly.
Inspected 1920×1080 frames 1076, 1094, 1110, 1126, 1140, 1157 and reviewed the updated sheet.
Checked cuts against 1075 and 1158. The cabin finishes about one third wide.
The previous angle and climax wide views use an orange rescue rope and a dark drive line.
Only this angle adds the frayed stub at the cabin. The next angle cuts to an upright car and vertical cable.
No fk, writes to out/, master rebuild, audio check, continuous playback or automated motion QA.
The existing master still needs a render to include this change.
