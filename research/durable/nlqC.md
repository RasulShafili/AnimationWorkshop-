# nlqC progress (QA + fix round, chapters c05 c06)
- 23:07 no earlier progress file found: started from zero
- [x] read rules / kit / storyboard
- [x] look c05
- [x] look c06
- [x] findings file written
- [x] fix c05 + QA + rendered 23:27 (final look at rendered cuts still open)
- [x] fix c06 + QA + rendered + looked at every cut
- [x] report (only the QA line of c05_n9_01 open: /tmp/nlqc/q91.log)
## Decisions
- 23:35 backups of shots_c05/c06 + nl_*.py edited: /tmp/nlqc/bak ; patch scripts there. Microphone only lowered in the +mic view (c03 uses hall)
- c05 fixes written (p5,p5b), looked at n1 r1 n3 r2 n4 n5_03 n6_03 n7_02 n8 n9_01; next: n7_01 n10_02 look, QA, render
- 00:05 c05 QA done on changed shots; rendering c05 (/tmp/nlqc/render.sh, log /tmp/nlqc/r5.log); then c06 patch
- c06 patch applied (/tmp/nlqc/p6.py) to shots_c06.py: not yet looked at / QA'd
- c06 fixes looked at, all good (p6,p6b,p6c); now QA stride 1, then /tmp/nlqc/render.sh c06
- c06 QA 0 hits (HEAD_EDGE waived for c06_rosie_boards); rendering c06 (log /tmp/nlqc/r6.log). After it: re-render c05_n7_01 (camera 30 px higher), look at c06 cuts, report
