# mnB – Midnight c03 and c04
Rendered 54 shots and 3823 frames. Checked nine fk sheets and fk stale (zero stale or missing).
Files in longform25/midnight are shots_c03.py and shots_c04.py. No shared edits.
The loader picks up mb57 through mb110. Timing uses filmkit line cues and Frame.said.
Run from the workspace root, one command at a time.

    export FK_WORKERS=2
    ulimit -v 1500000; longform25/pipeline/fk longform25/midnight qa --shots c03 c04 --stride 1
    ulimit -v 1500000; longform25/pipeline/fk longform25/midnight sheet --shots c03 c04

Inspected four samples per shot with line text, plus selected six-frame strips.
57 needed a forced rerender because the first ROLL cached a placeholder before c02 was ready.
Eight frames of the new transition show the phone, coin and street.
One waiver covers the deliberate jump to Mom in the retelling montage.
Lead review priorities
- 61–63 The snowball splits into four at the shelter. Check impact sounds separately.
- 68–72 Small chess action. The score ticks and tipping king carry the punch line.
- 74 Omar offers a pretzel. Ben does not take it.
- 81–82 Omar's expression changes subtly. Small lip bite and head dip.
- 90 A finger traces the written direction in place of a lip sketch.
- 101 Ben lowers the phone toward his side. Part of it remains visible to the viewer.
- 103 The forced mouth uses the kit expression. No precise phonemes or separate roof insert.
- 107–109 Three retellings. The dog faces Omar, with no distinct sit animation.
No audio, assembly, packaging or end-to-end viewing. Other chapters outside scope.

Commands run with FK_WORKERS=2 and ulimit -v 1500000
- fk longform25/midnight qa --shots c03 / c04 --stride 1 and targeted checks
- fk longform25/midnight render --shots c03 c04 --workers 2
- fk longform25/midnight stale --shots c03 c04 --workers 1
- fk longform25/midnight sheet --shots c03 c04
- preview.py, inline Python filmkit/PIL sampling, ffmpeg strips, free -m
Scope also includes research/durable/mnB.md and this report. Intermediate JPGs and logs under /tmp.
Final combined qa --shots c03 c04 --stride 1 passed, 3825 frames including two neighbours, 0 hits. Used --shots because --pending included all eight chapters.
