Wrongkid opening ready for Claude's render.
Edited longform25/wrongkid/shots_c01.py and shots_c02.py. Added recut.json beside them.
Created research/openings/dec30/BUILD_wrongkid.md and wrongkid_after.jpg.
Progress in research/durable/ob_wrongkid.md and handoff in research/durable/ob_wrongkid_REPORT.md.
All B1–B4 and A1–A3 included. No old cut file existed.
Lead example from workspace root, after updating the six shots in BUILD
    cd longform25
    python3 pipeline/recut.py wrongkid --preview
    python3 pipeline/recut.py wrongkid
Ran single-process Python from longform25 with ulimit -v 1500000, FK_WORKERS=2 and OPENBLAS_NUM_THREADS=1.
Imported pipeline/draft.py in a temporary sampler for native core.render_frame and job() join previews.
Reviewed first, quarter, middle, three-quarter and last at 1920×1080 and eight-frame strips for six shots.
Checked 27 lunch transfer samples against wrist positions. The box travels freely between release and catch.
Checked the before/after JPG, cut stills, git diff --check and standalone recut.py word test on registry timings.
All eight internal edges clear. Removes 230 frames. Keeps source numbering, voice files and original timing.
Rosie's buns hide the clock face. A small part of its red rim remains.
No fk, full render, recut execution, audio audition or exhaustive frame QA. Lead still needs to render and verify the master.
