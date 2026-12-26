# Lunchchef c10 and c09 for Claude
- Files in longform25/lunchchef are shots_c10.py (48 actions) and shots_c09.py (28). No shared code edits.
- Log in research/durable/lcE.md. Filmkit discovers CUTS automatically.
- Use from the workspace root, one command at a time
```
ulimit -v 1500000; export FK_WORKERS=1
longform25/pipeline/fk longform25/lunchchef qa --shots c10 c09 --stride 1 --workers 1
longform25/pipeline/fk longform25/lunchchef sheet --shots c10 c09 -n 3
```
- Real timeline word cues with filmkit minimum shot lengths. The c10_b2 lift and settling grip use sad/best.
- Reviewed three stills per action and seven adjacent frames for fast movements.
- One-worker stride 1 by line, then retries for five shots and Bell. Zero remaining hits.
- Chapter exceptions cover the 13 summer prints, Vance on three screens, Rosie's reaction hold and the step after Ben exits. Ladder uses AIR.
- Amber flashbacks intentionally warn against c09's lamp default.
- Weakest c09 beats are n6 (already seated), n7 (same cast models as teens in the tooth memory), n8 (cut to standing). The lid changes state on a cut within the action.
- c10_n1 uses the stadium board for Sunday. n4 implies the drop between shots. n5 cuts from offering the wooden spoon to Rosie's tasting spoon. n8 exits by the truck.
- c10_b1 and v1 span several cuts. The speaking faces follow the voice envelope without bubbles. Single-shot dialogue has bubbles.
- No audio, assembly, package or other chapters. No check of final mixed playback.
- Ran fk render --shots c10 and c09 separately with --workers 1. A terminal reported 143 while its render kept running. My overlapping retry repeated 41 c10 shots. Its terminal interrupt did not stop the queue and PID stop approval failed. Both queues logged completion before c09 started.
- Looked at all 13 rendered three-frame sheets. Adjusted cupboard handle, ladder screen, Bell neighbor and applause timing. Eight shots rechecked at stride 1 with no hits, rendered again and reviewed on two sheets. Regenerated chapter sheets.
- Verified render.frames_present and shot_fields against shotkeys for all 76 shots. c09 has 2,701 frames and c10 has 3,594. Largest frame 433,424 bytes.
- QA used chapter-specific line batches to avoid other helpers' pending renders. No full-film pending QA, stale pixel comparison or continuous playback.
