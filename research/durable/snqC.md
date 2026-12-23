# snqC · sayno c05, c06 · visual QA and fix round
- [x] read references, frames are fresh (stale 0 of 54)
- [x] look at every shot of c05 (before)
- [x] look at every shot of c06 (before)
- [x] findings numbered in snqC_findings.md
- [x] fix, render, QA, look: c05
- [x] fix, render, QA, look: c06
- [x] report
## Decisions
- New module longform25/sayno/sn_inserts.py: hush (hand over mouth), palm, phone, door, limousine, coat_stand, tide_chart, dream.
- insert_shake got sky= (old default). c05 code fixed; backup of both chapters in /tmp/snqC/*_before.py
- c06 code fixed, preview looked at; next: QA both chapters, render changed shots (all but o1/c06 n1_01.. see report)
- 09:55 rendering all changed shots in 10 chunks: /tmp/snqC/render.sh, log /tmp/snqC/render.log; then fk stale + sheets
- 10:05 batch 1 rendering (chunk 6 of 10), then batch 2 (c05 n1_02 n3_02 n6_01 n6_02 n9_01), batch 3 (c06 n1_03 n5_01); after that stale + qa + look
- DONE: QA stride 1 0 hits on 54 shots, stale 0, report written
