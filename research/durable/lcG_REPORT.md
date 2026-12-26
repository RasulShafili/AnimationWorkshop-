# lcG — Lunchchef c13, Room at the wall
Rendered. Authoring file longform25/lunchchef/shots_c13.py.
35 shots covering c13_n1 through c13_n11. Filmkit discovers CUTS automatically.
All cut cues use the words aligned to each line. Motion clocks are local seconds.
No changes to shared lc_*.py, engine, voice, timeline or other chapters.

## Use from repo root
    ulimit -v 1500000; export FK_WORKERS=1 OPENBLAS_NUM_THREADS=1
    longform25/pipeline/fk longform25/lunchchef qa --shots c13 --stride 1 --workers 1
    longform25/pipeline/fk longform25/lunchchef render --shots c13 --workers 1

## Review
Read the owner registry and VISUAL_QA. Serial Filmkit render_frame plus PIL sheets in /tmp.
Inspected all rough shots and revised sheets at 12%, 50%, 92% with their spoken words.
Inspected six-frame strips around quick motions, including box turn, sandwich and sit.
Waivers in chapter for bus reverse angle (4) and Ben clipped inside hatch (15).
Easter eggs are ISLAND DINER and RANK 0 on a school notice.

## Limits for lead review
3–4. The wedding is a short door reveal, held hands and Walter's invitation. No clapping close-up.
6–7. Grandma's scale is exaggerated for the reveal. Check her eating gesture.
18–23. The handoff cuts at contact. Sandwich set-down happens on the cut.
26. Two foreground pupils lift forks. Background pupils use the library eating cycle.
27. The cut leaves Ben walking past the mop, before the door.
33–35. The boy scoots with his seat. Ben guides the second chair and sits.
No sound, assembly, package, upload or full-film verification.
Rendered with one worker in 440 s. 3,043 JPEGs in longform25/lunchchef/out/frames.
Ran fk sheet --shots c13 -n 3 and inspected all six new sheets under out/sheets.
Use c13_n1_01, n3_03, n4_04, n6_02, n9_01, n10_02. Other older sheets may exist.
QA scope is c13 only because the shared pending list spans other builders' chapters.
Post-render full QA exited 143. Retried in five c13 batches at stride 1.
All 35 shots passed with 0 hits after the two documented waivers. No c13 pending.
Checked all 3,043 JPEG headers and dimensions (1920 x 1080) and sampled pictures by eye.
No continuous playback review. The bench reunion and scarf nod are subtle.
