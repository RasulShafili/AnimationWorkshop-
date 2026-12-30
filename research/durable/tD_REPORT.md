# tD – tensec c07
Ready for lead review. 23 lines, 60 registered shots in longform25/tensec/shots_c07.py.
Other workspace files written by me are research/durable/tD.md and this report.
No shared kit edits. filmkit discovers the chapter automatically.
Three-line example from the workspace root
```sh
export OPENBLAS_NUM_THREADS=1 FK_WORKERS=2
ulimit -v 1500000
longform25/pipeline/fk longform25/tensec qa --workers 1 --stride 1 --shots c07_n7_05 c07_n10_03 --out /tmp/lead_tD
```
Final global.json word alignment drives path, reversals, midnight and count anchors.
pos(t) is hub x on the side elevation. angle(t) includes hill length. Return x1380, Rosie cabin 0.
Tested monotonicity at 101 samples per segment and the number function on every spoken count of both runs.
Motion checks used fk qa --shots in chapter batches, --workers 1 --stride 1, isolated output under /tmp.
All 60 shots passed stride one with documented exceptions, including targeted reruns after fixes.
WAIVE comments cover tracking, intentional grip crops, cabin or ledge footing, rescue skid,
the second clap insert across shot boundaries, and two checked angles of the spinning sign.
Used single-process Python filmkit.core.render_frame and PIL, following draft.py without its worker pool.
Reviewed 3 samples per shot beside the line, 672 px mid-late samples and 46 six-frame strips.
JPGs under /tmp/tdf*, tdbig*, tds*. Later fixes in tdfix*, tdz*, tde*, tdface*.
Used ffmpeg for viewing smaller copies. No rendered frame sequence, audio, assembly or package.
Review priorities
- c07_o1 hub insert precedes dialogue because filmkit reserves the entire spoken warning for Omar.
- c07_n4 runners use slow-motion pacing to match the slowly advancing rim.
- c07_n7 and n10 track by scrolling the street. Close views use local camera offsets.
  Wide views show the route. Countdown pacing follows narration and is not real time.
- c07_n11 uses five departing figures and progressively cleared windows. Upper exits are implied.
- c07_n16 Ida is tiny through the tower windows. The next stair shot makes her arrival clearer.
- Overhead kit bubbles sometimes point to hair. No continuous playback or review against final audio.
- QA covers the chapter with the shared files present during checks. Later concurrent edits are unverified.
