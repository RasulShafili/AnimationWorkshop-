# Lunchchef c03 and c06 | lcB
Files: longform25/lunchchef/shots_c03.py and shots_c06.py. No shared edits.
52 + 26 actions in storyboard order. Filmkit discovers CUTS automatically.
Example from the project root
    export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1; ulimit -v 1500000
    longform25/pipeline/fk longform25/lunchchef qa --shots c03 c06 --stride 1 --workers 1
    longform25/pipeline/fk longform25/lunchchef render --shots c03 c06 --workers 1
Timing uses Filmkit line words with phrase cues, including offsets for eating.
First review: all 234 draft stills. First stride-one QA found 44 hits and an invalid steam call.
The steam call was fixed. Exceptions and their reasons are in each chapter.
Weak spots to review
- c03_9 sleep reads through eyelids and steam. No full cheek collapse or fork drop.
- c03_16 Rosie runs with four timed slams, without four separate handle grips.
- c03_23 crooked WASP lid. No cupboard close.
- c03_43 Dex clears the seat without a literal chair pull.
- c03_50–51 Ben and Dex outside, then two panes. No reflected caller.
- c06_6 POV sleeve and tape instead of a full-body departure.
- c06_9 direct face cut instead of spoon reflection.
- c06_23–24 cut between hospital and queue. No key handoff.
No audio, assembly, upload or package.

Rendered 5,939 frames with one worker, c03 and c06 only. Checked all 13 rendered pages from
    longform25/pipeline/fk longform25/lunchchef sheet --shots c03 c06 -n 3
Also reviewed corrected 3-frame drafts and eight adjacent frames on 16 faster beats.
No continuous playback or audio review. The words for c06_n7 include a trailing “Thank” absent from lines.py.
Other limitations
- Omar's football rests on the table. His bubble clears the distant pupil's face but sits above his hairline.
- c03_45 uses the available Grandma portrait for the recipe. It may imply the same grandmother as Dex.
- c06_14 shows the finished soup. c06_17 holds the tray through the shot.
- Dialogue and meal timing follow Filmkit minimum durations. Short reaction beats straddle cuts.
- No explicit older-film cameos. The carpet textbook runs to Chapter 88.

Post-render combined QA exited 143 before results. Retried by line prefix (e.g. c03_n1_).
All 25 scoped fk qa --stride 1 --workers 1 runs passed with documented waivers.
78 shots cleared. The shared pending queue was left to other helpers for their chapters.
Checked visual and registry checklists. Full motion and voice sync were not played back.
Logs /tmp/lcBparts.log and /tmp/lcBrender.log are local temporary files.
