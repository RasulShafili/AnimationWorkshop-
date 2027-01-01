# sz1 · scared · chapters 1 and 2
Ready for lead review. All 12 assigned findings addressed in 12 shots.
Files in longform25/scared
- shots_c01.py and shots_c02.py
- sc_placesA.py accepts plate_number and a hidden interior plate.
- sc_placesC.py accepts a sleeper callback for the mine cutaway.
- sc_things.py accepts an optional breakfast pose.
- sc_kit.py accepts KNOCK inset for panel contact and a brighter ring.
Existing shared defaults retained. No new QA waivers.
Files in research/durable are sz1.md, sz1_changed.txt and sz1_REPORT.md.

11/12 · Six fenced pits, oblique roofs, moonlight, tiny back view, one long shadow.
1 · 21, 34, 58, 76, 90, 113, then red 7. Retimed pan to include the last door.
15/16 · Recoiling neighbours, one pointing arm, close-up lowers hand on “stop”.
20/23 · Panel contact and white ring. No brass plate inside.
2/9 · Both brothers at breakfast. Milo nods onto a sleeve, cheek touching cereal.
8 · Pullback keeps rocket pyjamas and orange striped quilt above the mine.
18 · Four cars in wide reveal, distant dentist, P sign visible from the start.
25 · Rolling ball passes under the lifted net and behind the keeper.

Recheck from workspace root
    ulimit -v 1500000; export OPENBLAS_NUM_THREADS=1 FK_WORKERS=2
    ids=$(cat research/durable/sz1_changed.txt)
    longform25/pipeline/fk longform25/scared qa --shots $ids --stride 1 --workers 1 --out /tmp/sz1/motionqa

Ran per-unit QA and combined QA. Exit 0, 1177 frame samples, 0 hits.
Used single-process Python filmkit.core.render_frame and PIL for fresh JPGs.
Looked at all 12 large previews, timeline samples and six adjacent frames per shot.
Temporary review files in /tmp/sz1 include shot-ID JPGs and strip0.jpg through strip3.jpg.
Used fresh previews because fk sheet reads the existing render. Pending list includes other work.
No film render, audio, playback, package or review of other chapters. Lead render still needed.
