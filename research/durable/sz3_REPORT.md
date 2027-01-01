# sz3 · Whitepan c04 and c05
All 13 findings in svB for these chapters addressed across 15 shots.
Changed longform25/scared/{shots_c04.py,shots_c05.py,sc_placesB.py,sc_things.py}.
Handoff files in research/durable are sz3.md, sz3_changed.txt and sz3_REPORT.md.
The list uses registry IDs for fk. In chapter source, suffix _01 corresponds to _a1.

Three-line check from the workspace root
    ulimit -v 1500000
    export OPENBLAS_NUM_THREADS=1 FK_WORKERS=1
    longform25/pipeline/fk longform25/scared qa --stride 1 --shots $(cat research/durable/sz3_changed.txt)

c04 · Milo lifts the loop. Juno reacts to the warning and supports the cushion.
Milo stands lower in the collapse close-up. All three frown.
The pulled chair has four feet, seat depth and shadows. Playback stays on the table through both inserts.
c05 · Same standing mayor behind the lit lectern across views. The aisle audience has visible faces.
Moving the bed uses +movingbed before the boards appear. The sleeping pose has a foreground quilt.
The brothers hold the string through the cut. Milo reaches his doorway and turns the torch off.
New walkers seen through the boards replace the repeated street tableau.
Shared insert options hands=True and table=True are opt-in. Existing defaults preserved.

Ran the equivalent QA in chapter batches with --workers 1 and --out /tmp/sz3motion.
c04 7 shots / 855 sampled frames including cut neighbours. Fixed the elbow and rechecked c04_n2_03 clean.
c05 8 shots / 685 including neighbours. Fixed bubble clearance and eyeline and rechecked c05_b2_01 clean.
Zero outstanding hits. No new waivers. No single combined pass.
Inspected 1440px JPGs /tmp/sz3c*.jpg from /tmp/sz3.py via draft.core.render_frame.
Each includes a 960px frame, early/late views and six consecutive frames. Ran git diff --check.
No film render, audio check, playback, full-film QA or post-render sheet. Existing frames predate repairs.
Milo ends in the doorway. The walk does not continue to his mattress.
