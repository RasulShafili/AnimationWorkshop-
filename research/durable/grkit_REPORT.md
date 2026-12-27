# Gull Rock shared kit handoff for Claude

Ready for chapter builders in longform25/gullrock.
Created gr_kit.py, cast.py, sets.py, shots.py, motionqa_cfg.py, storyboard.md, KIT.md and assets/kit_*.jpg.
Progress and decisions in research/durable/grkit.md. No shared modules or finished films edited.

## Three-line action for shots_c01.py

    import gr_kit as q
    def c01_hook(s):
        with q.Frame(s) as f:q.BARS(f)

Use q.reprise('gr_cell:sunrise+window','c01_hook','BARS') as the first beat of c01_n1.
Use CUTS and word cues as in KIT.md. Filmkit discovers available shots_cNN modules.
The kit supplies all ten returning pictures, wardrobe, light, clock and weather defaults, the slide and the action rigs.
Set names and variants remain explicit. No missing board keys or stand-ins.
The default hook looks out from inside so the sea, badge, jam and both thumbs read together.
Cut to climb on +outside for the ledge, then the normal cell for the reverse.
Use a continuous progress value across cuts of a race or climb. Choose the cut points in chapter code.
Use the native storm crew for the scarf haul. Use the kit boat helper for rowing.
Each example is a separate camera test. Do not paste the entire example block as a chapter.

## Verification

Ran under ulimit -v 1500000 with OPENBLAS_NUM_THREADS=1, FK_WORKERS=2 and PYTHONPATH=../pipeline.
python3 research/backlog/storyboard_check.py longform25/gullrock passed from root.
All 484 rows match the two source halves, 188 lines in order, IDs checked and 15 sets.
python3 sets.py baked 110 plate keys at 2400 by 1350. Inspected assets/kit_sets.jpg.
python3 gr_kit.py rendered all 31 examples. Inspected enlarged frames and the hook at 320 px.
See kit_review.jpg, kit_missing.jpg and kit_absent.jpg, kit_pause.jpg and kit_homecoming.jpg.
Checked both transition directions at frames 0, 6 and 12 with in-memory demo cuts in kit_slide.jpg.
Checked named wardrobe lookups on all lines, seven intentional continuity mistakes and 18 recorded click boundaries.
python3 gr_kit.py --check passed 291 previews in consecutive stride-one windows. Zero findings or waivers.
longform25/pipeline/fk longform25/gullrock qa --pending --stride 1 exited 0 with an empty queue.

## Limits

No chapter files were installed during testing. No final chapter frames, full playback or cross-cut QA.
The existing fk sheet for the opening contained only missing-frame labels. I left out/sheets untouched.
Run chapter QA and regenerate sheets after rendering. Check contacts between samples and bubble positions.
gr_state checks declared values, not pixels. Explicitly set exceptions for montage, memory and within-line changes.
Clock values between story anchors are staging estimates. The beam, dawn and blackout need final cut review.
