hvqC second review for Claude
Changed longform25/heavier/shots_c05.py, shots_c06.py, shots_c08.py and optional arguments in hv_gorge.py.
Review files in research/durable are hvqC.md, hvqC_findings.md and hvqC_REPORT.md.
Example from longform25/heavier
    export OPENBLAS_NUM_THREADS=1 FK_WORKERS=1
    ulimit -v 1500000; ../pipeline/fk . qa --stride 1 --shots c05_n8_03
    ulimit -v 1500000; ../pipeline/fk . stale --shots c08_n10_03
Findings keyed to hvqC_findings.md. Ranges are sampled visually, endpoints included.
1 fixed 17788–17910. Spans behind shoulders, smiling Ben grips cable. Distant people small.
2 fixed 16271–16446. Footprint fills insert. Names read as signatures at phone size.
3 fixed 16536–16595. Siblings remain beside cello.
4 fixed 16596–16802. Staggered heights, adjusted grips. Still a tight tug formation.
5 fixed 8529–8604. Notebook and plaster in opening. Cut advances Omar into yard.
6 fixed 8915–9152. Shared brown writing hand on pencil, tip under words.
7 fixed 9651–9710. Ben turns toward Omar and tail ends at cheek.
8 fixed 10073–10288. Shared grip, page to wet eyes at 10256.
9 fixed 8789–8914. Omar isolated with book and dialogue.
14 not fixed 17157–17266. Kept implied arrival. Bag transfer visible at 17212.
10 fixed 10456–10828 and 10894–11088. Shared snow on roofs, hedge, curb and cars. Yellow note legible.
11 fixed 11588–11792. Weight falls below platform, cable whips, cabin jolts. Wave arrests with scared face, small in wide.
12 fixed 11396–11526. Tightening view of rust on hook before break.
13 fixed 10754–10828. Larger reflection looks toward note. Pot clear of face. Hood faintly visible through reflection.
15 fixed 10289–10400. Mark and envelope lead into bus rehearsal.
Checks
Used filmkit core.render_frame previews, temporary PIL JPG sheets, 4 frames per shot with words including endpoints,
eight-frame strips around fast beats and outer cuts, selected native frames and crops. Reviewed changed rows again.
Ran ../pipeline/fk . render --no-overview --shots with full ids in batches, FK_WORKERS=1, 39 distinct shots.
Ran ../pipeline/fk . qa --stride 1 --shots in batches on changed shots. Zero final hits with chapter waivers.
Scoped by shot during concurrent work. Final fk . qa --pending --stride 1 returned empty, exit 0.
New waivers cover outside sill, page reverse cut, hand zoom and tilted cast signatures. Existing sprite waivers retained.
Ran ../pipeline/fk . stale --shots separately for c05, c06 and c08. 60 shots, zero stale or missing samples.
Recovered from an interrupted QA batch, interrupted combined freshness check and transient preview cache error by rerunning.
Shared optional stop_wave, stopped and whip default off. Reused concurrent rear_rail. Other chapters not regression tested.
No audio, assembly, packaging or full playback. Visual spoon hop and floor crack checked. Sound timing unverified.
