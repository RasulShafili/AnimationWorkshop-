# bg1 • Bodyguard hook
Ready for lead render. Only production change is longform25/bodyguard/shots_c01.py.
Progress and decisions in research/durable/bg1.md. No shared kit or other chapter changes.
25 shots across all ten c01 lines. Real global.json and words.json were present.
14 shots start before 30 s (13 internal cuts). Opening pair first, boot track and tilt in one cut.
Filmkit protects dialogue and enforces 48 frames, so the bench lands on “you”.
Same bench, no raised seat. Fork drops on “what”. Meal and alarm remain in the cafe.
Night starts at 46.23 s with a 3.27 s establishing view. Final face under the kit frost.

## Three-line check from repo root
    ulimit -v 1500000
    export FK_WORKERS=2 PYTHONPATH=/tmp/bg1serial
    longform25/pipeline/fk longform25/bodyguard qa --shots c01 --stride 1 --workers 1 --out /tmp/bg1lead

## What ran
The temporary /tmp/bg1serial/sitecustomize.py runs filmkit.jobs.run inline, no pool.
Ran fk qa --shots in line/shot groups at stride 1. Zero remaining hits after fixes and reruns.
HEAD_EDGE waived on boot tilt, whip to Brock and room pan as faces pass the edge.
SEAT_MISSING waived on whisper and domino row. A.chair under each sitter isn't detected.
Used serial core.render_frame via /tmp/bg1check.py and /tmp/bg1strip.py with PYTHONPATH=longform25/pipeline.
Stock draft.py uses four workers. Stock fk sheet requires rendered frames.
Reviewed all 25 three-frame rows against VISUAL_QA and owner registry, plus 18 six-frame strips.
Inspected frame zero at 320 px. Temporary JPGs /tmp/bg1-*.jpg include revised rows.
Used /tmp/bg1meter.py and FFmpeg for a silent half-size 6 fps preview only.
Ran python3 tools/camera_meter.py bg1 /tmp/bg1meter.mp4 0 30.
Final meter 29% strong, 58% gentle, 14% nearly still (rounded, 139 valid comparisons).

## Limits for lead review
The table masks the bench tilt. The boy's bounce carries the gag.
The alarm shadow is stylized. Background diners are frozen during dialogue.
The cafeteria and parade suggest 400 via representative groups, not 400 individual rigs.
The retreat changes lantern hands on the cut from the ice insert for forward clearance.
No full render, sound, playback, assembly or packaging. Final resolution and c02 handoff unverified.
