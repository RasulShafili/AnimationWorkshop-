# exA progress (repair c01 c02 c03)
Order: weight 3 first (1-6), then weight 2 (7-23), then 24-25 and three cheapest.
- [x] 1 c02_n8 a1/a2 sit
- [x] 2 c02_n7 a4 neck gap
- [x] 3 c01_n2 a4 hand
- [x] 4 c03_n3 a3 red cheer
- [x] 5 c01_n7 a1 arm from sky
- [x] 6 c03_n6 a4 statue fall
- [x] 7 c01_n7a3  - [x] 8 c03_n3a2  - [x] 9 c02_n3a1  - [x] 10 c01_n5a5/n6a1  - [x] 11 redlow line
- [x] 12 c02_n2a7 - [x] 13 c03_n8 - [x] 14 c03_n9 - [x] 15 c02_n1 - [x] 16 c02_n2a2 - [x] 17 c03_n2a1/n3a1
- [x] 18 c02_n4 - [x] 19 c02_n8a3/4 - [x] 20 c03_n7 - [x] 21 c02_n2a4 - [x] 22 c02_b1 - [x] 23 c03_n5a5
- [x] 24 c02_n5a3 - [x] 25 c03_n5a6 - [x] cheapest c02_n3a3, c01_n7a5
- [x] dupshots 0, qa 0, sheets looked at, report
## Log
- 11: redlow line at 3.5 m, whitelow at 5.7 m (ek_placesA VIEW; only c01 uses them). New live option mood_red / mood_white in ek_placesA (default = mood).
- 7-10,12-14 built and seen in stills. Backups of the start state: ~/.cache/exA.
- 15-25 + cheapest built, seen in stills. T.biscuit has plain=True (default old). c03_n2 has one more shot (a2 = low two-shot), SLIDE waiver moved to c03_n2_04.
- Decided: 11 kings's start moved behind the line; 18 calendar insert removed (1 shot, 3.8 s); 1 both feet of the boy on the floor (no foot on the step: it bent the leg).
- QA: bare `c01` prefix gives 0 shots when written c01,c02; use `--shots c01_ c02_ c03_`.
- QA: first run (110 shots, stride 2) 12 hits in 8 shots: 3 real (fixed), 9 waived with a reason. Every shot changed after it re-run at stride 1: 0 hits.
- Chapter lace: kit draws it in camera coordinates; my chapters draw it on the screen (laced()).
