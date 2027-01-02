# ek9 • Enemy King c08
Ready for lead review and render. All 33 shots registered in longform25/enemyking/shots_c08.py.
Progress in research/durable/ek9.md. No shared kit or other chapter edits.
The new bridge uses the lead's summer flags. Walkers pass behind the children in n7 and n9.
SHOE uses the kit on ek_newbridge per KIT and PLACES_B. The clover insert spans two shots.

## Example from workspace root
    export FK_WORKERS=2
    ulimit -v 1500000
    longform25/pipeline/fk longform25/enemyking qa --workers 1 --stride 1 --shots c08_n8 c08_b1

## Checks
Ran fk qa --shots with --workers 1 --stride 1 --out /tmp/ek9qa... in batches after a full run exited 143.
All 33 checked, zero unresolved hits after fixes. Rechecked eight c08 pending IDs, exit 0.
Other chapters' pending IDs left to lead. fk maintains out/qa_pending.txt.
n1 exceptions documented in chapter for the lace time cut, sideways shrug, boat passengers
outside the walking zone and moving with their boats, and doorway reveal behind the threshold.
python3 longform25/pipeline/dupshots.py longform25/enemyking gave 351 shots, 0 repeats.
Serial filmkit.core.render_frame via Python and PIL, ffmpeg for scaled inspection.
Inspected 3 labelled frames per shot and 8 neighbouring frames for 13 actions.
Temporary JPGs /tmp/ek9n1.jpg through ek9n9.jpg, ek9b1.jpg and ek9*_a*.jpg.
Checked VISUAL_QA, owner registry and latest lead notes.

## Watch on first full playback
n1_03 passengers are tiny at valley scale. n4_04 the blanket stays fairly rigid during the toss.
n6_03 counting is by gaze and small nods with plates already set.
n9_02 cuts forward to the boy already up and running, with both shoes tied.
No full-speed review, audio checks, film render, assembly or packaging by this helper.
