Gull Rock opening ready for lead render. B1–B4 in longform25/gullrock/shots_c02.py.
New longform25/gullrock/recut.json drops c02_n1 and spare hold. No existing config to back up.
See research/openings/dec30/BUILD_gullrock.md and gullrock_after.jpg. Checklist in research/durable/ob_gullrock.md.
Lead usage from repository root after normal render setup
    export FK_WORKERS=2
    longform25/pipeline/fk longform25/gullrock render --shots c02_n2_02 c02_n2_03 c02_n3_04 c02_n9_02 c02_n9_03 c02_n10_01
    python3 longform25/pipeline/recut.py longform25/gullrock
Include n9_03 for the window dissolve through “every evening”. The source cut falls before those words.
Ran sequential python3 under ulimit -v 1500000 from longform25 using imported pipeline/draft.py and draft.core.render_frame.
Generated 1920×1080 first, quarter, middle, three-quarter and last frames for each shot.
Inspected native-size details across all five samples, selected whole frames at full size, and each eight-frame motion strip.
Did not inspect every whole frame edge to edge at full size.
Checked both final rig hands against the tram edge across 75 frames. Maximum absolute center offset 5.82 world px.
Ran the recut.py word predicate independently for all four boundaries, PIL sheet assembly and git diff --check.
No fk, film render, recut execution or playback. Final motion QA, sound join and encoded output remain with lead.
