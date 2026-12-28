Healer c01 and c02 | visual handoff
Edited longform25/healer/shots_c01.py and shots_c02.py only for production.
Tracking and report in research/durable/heA.md and heA_REPORT.md.
23 + 31 shots, 1,370 + 2,387 frames. All storyboard rows represented.
Timing uses filmkit line word cues and q.word from words.json plus global.json.
Extra cuts cover the shrug, yawn and Pike’s wrist. Rosie’s question uses
one continuous custom bubble across both cameras with the real mouth envelope.

Three-line example from the workspace root
ulimit -v 1500000; export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
longform25/pipeline/fk longform25/healer qa --shots c01 c02 --stride 1 --workers 1
longform25/pipeline/fk longform25/healer sheet --shots c01 c02 -n 3

Ran serial core.render_frame previews, motion QA in batches, free -m,
fk render --shots c01 / c02 --workers 1 and fk sheet -n 3.
Inspected all ten rendered sheets and sampled eight-frame action strips.
The render tree, keys and sheets are under longform25/healer/out.
Shared pending list includes other builders, so QA is by chapter and shot.
Waiver reasons are in both chapter files. Cases include tucked patients,
seated casualties, montage cuts, cart steps, Pike shouting ahead and Rosie’s footrest.

Review priorities for Claude
c01_n1 uses the shared finger on skin beside the cast. No separate thumb uncurl.
c01_n3 six beds use the wide DRUM view. The spoons are small at phone size.
c01_n4 miniature calendar years and quick gold examples. Some cuts lag words
under the pipeline minimum. c01_n6 uses Nia for the knee and an older cast wearer.
c01_n7 the casualty view favours visible foil and ambulances over crowd density.
c02_n1 pushes the cart across the forecourt. Pike’s stick disappears on the
wrist insert sequence, returns when he walks. No rolling-chair shin impact.
c02_n6 the glove rocks as a unit. c02_n8–9 Ben is propped up behind the quilt.
c02_n10 Rosie stays at the sheet. No basket exit. Hand is close to curtain.
No audio, assembly, master, playback or full-film continuity check.

Final gate: 54 shots cleared in 12 stride-1 batches, zero remaining hits
after documented exceptions. No c01/c02 pending. Verified 3,757 frame_ok
files, 54 keys present and current shot fields match. No pixel stale scan.
Rerendered c02_n7_02 and c02_n8 after adding the tripod mount and bedside
lighting. Checked the new sheet and all 300 frames in motion QA, zero hits.
Review out/sheets/c01_n1_01.jpg first. Retakes in c02_n7_02.jpg.
