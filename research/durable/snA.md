# snA progress (chapters c01, c02 of sayno)
- [x] read docs
- [x] shots_c01.py
- [x] shots_c02.py
- [x] qa 0 hits
- [x] render
- [x] report
## Decisions
- c01_n1 has 4 beats (added a chest close-up on "the water is up to his chest"), c01_n3 has 3 (unused lifebelts on "they could help him").
- sn_harbour_crowd.py: PX_MAX 900 + float32 in _tint: close views of the crowd needed more than 1.5 GB (2608 px sprites). Same picture.
- [x] shots_c01.py: all 14 shots drawn and looked at as stills; QA running next
- sn_kit.book: label 1 cm to the left, the rubber band hid the K of NO BOOK.
- [x] shots_c02.py written, all 27 shots drawn; fixing framings (r1, 412 page, Mum on chair)
- [x] motion QA c01 + c02 at stride 2: 0 hits (waived: TEXT_OUT tilted ticket, ARM_DIR he pats his other arm)
- [x] c01 + c02 rendered; last-fix shots (c01_n2, c01_n5, c02_r1, n3_03, n4_03, o1, n6_01, n7_03, n8_03, n9_01) rerendered, `stale` = 0 of 41
- [x] motion QA stride 1 on every shot changed after the render: 0 hits
- [x] snA_REPORT.md final
