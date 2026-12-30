Wrongkid • c03 and c04 • ready for lead review
30 winter shots and 25 interview/school shots in longform25/wrongkid/shots_c03.py and shots_c04.py.
The film's existing chapter loader picks them up. No shared edits.
Progress and per-shot checks in research/durable/wB.md.

Example from workspace root
ulimit -v 1500000; export FK_WORKERS=1 OPENBLAS_NUM_THREADS=1
F=longform25/wrongkid
longform25/pipeline/fk "$F" qa --shots c04_n8_01 c04_n8_02 --stride 1 --out /tmp/wBcrash

Checked with fk qa --shots --stride 1 in groups, including saved checks from before interruption.
Changed Ben's reach at c03_n7_03 and retested all 97 frames. No outstanding hits.
See WAIVE comments for rotating bus text, phone POV, edge crossings and tile tracking.
Used python3 /tmp/wBcheck.py for scoped single-process sheets instead of whole-film sheet.
Inspected three samples beside the line for all 55, plus six adjacent frames for 36 shots.
Temporary JPGs under /tmp/wB{final,hall,end,sF,sG,sH}*.jpg.
The hall batch stopped early. The end batch covers its remaining rows.

Watch c03_n6_a2–3 for overlap during the dive. Both faces remain visible.
c04_n8_a1 reflection is small. The machine shifts out of her hands there.
The whip shows the actual fall. Ben is offscreen after leaving the canteen.
c04_n9_a3 shows the failed tug through posture. No independent can movement.
No full-speed playback, audio sync review, render, assembly or whole-film QA.
