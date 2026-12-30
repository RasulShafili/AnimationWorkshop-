Ready for Claude to render. The 12 shot IDs and both joins are in research/openings/dec30/BUILD_lend.md.
Edited longform25/lend/shots_c01.py, shots_c02.py, shots_c03.py and ld_things.py.
Created lend/recut.json. No existing recut to back up.
Created research/openings/dec30/lend_after.jpg, BUILD_lend.md and research/durable/ob_lend.md plus this report.
The comparison uses midpoints except the new baker frame at 75% to show the ring.
Example for the lead after rebuilding the listed frames from the workspace root
    cd longform25
    export FK_WORKERS=2
    python3 pipeline/recut.py lend
Ran single-process Python from longform25 with ulimit -v 1500000, importing pipeline/draft.py and using core.render_frame and draft.job.
Reviewed native-resolution detail crops at first, quarter, middle, three-quarter and last plus eight-frame strips for each shot. Did not inspect every full frame edge to edge at 1:1.
Inspected 1295/1401, 1409/1410, 1757/1806, 3900/3910 and the comparison sheet. Used ffmpeg for detail crops and Pillow for sheets.
Ran the recut.py word predicate independently against registry timestamps, all six edges clear. Ran git diff --check for lend.
No fk, whole-film render, recut execution, audio audition or automated motion QA. The lead still needs to check mixed joins and final playback.
