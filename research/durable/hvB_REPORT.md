# hvB · Heavier · Claude handoff
38 c03 shots and 27 c04 shots in shots_c03.py and shots_c04.py.
Existing chapter loader picks them up. Word cues use the final line timings.
hv_places.ambulance gained background=True. c04_n7 draws the pavement separately.

Example from workspace root, with at least 1500 MB available
    export FK_WORKERS=2; ulimit -v 1500000; cd longform25/heavier
    ../pipeline/fk . qa --shots c03 c04 --stride 1 --workers 1
    ../pipeline/fk . render --shots c03 c04 --workers 2

c03 prior run logged stride 1 clean, four views each, strips and 2815 rendered frames.
Resumed run rechecked the saved 38-shot midpoint sheet. No c03 rerender.
c04 stride 1 by prefix, 27 shots, zero hits. Four samples per shot beside lines.
Ten short strips of eight adjacent frames. Rechecked fall and beam after fixes.
Six-shot rerun passed with 629 QA samples including boundaries.
Waivers in chapter files cover Brock impact, storm skid, morning reset,
hand and shoe inserts and the intentional fall out of frame.

Review notes
- c03_n6 grandmother chain reads small in the storm.
- c04_n3 hedge landing is a wide view. The team overlaps during the tumble.
- c04_n4 Ben's hand rests on Omar's near shoulder. Faces stay clear.
- c04_n11 ends at the parked doors. No separate exterior exit or latch action.
- Audio, playback with voices, full-film checks and assembly remain with lead.
c04 render completed in 230 s with 2 workers. Reviewed all five fk sheet pages from 2266 rendered frames. Scoped QA before render. Shared pending queue left for lead.
