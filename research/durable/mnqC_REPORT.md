mnqC review for Claude | midnight c05, c06, c08
Source changes in longform25/midnight/shots_c05.py, shots_c06.py, shots_c08.py.
Logs in research/durable/mnqC.md, mnqC_findings.md and mnqC_REPORT.md.
Three-line check from workspace root
export FK_WORKERS=1 OPENBLAS_NUM_THREADS=1
ulimit -v 1500000
longform25/pipeline/fk longform25/midnight qa --workers 1 --stride 1 --shots c05 c06 c08

Findings against original ranges. Checks include four samples per shot, including endpoints.
01 fixed 7507–7588 7808–7916 | matched thumbs and roof quotation. Both cards slide together.
02 fixed 7589–7807 | both faces and family case. Seconds advance on watch, tiny at phone size.
03 fixed 7917–7964 8018–8065 8230–8656 | closer expressions and one tear. Three Ben singles use mnfix2 reverse.
04 fixed 7507–7588 7808–7916 8066–8153 8731–8812 | new fingers, marker traces back then lifts.
05 checked 7198 7218 7235 | full bleed forearm exits cleanly. Kept original. Roll depends on c04.
06 fixed 9343–10184 10330–10377 | all six dates locked to same corner of Rosie's playback.
07 fixed 9493–9588 | rig l offers, r retains watch. Raised start after HANDS_LOW.
08 fixed 9911–10184 | 10016–10136 wide hold (121 frames), knitted mitten covers bell at 10155.
09 fixed 9037–9211 10185–10329 | Rosie sits then raises phone. Tears build after blink. No knee contact.
10 fixed 8881–8940 9212–9342 10460–10645 | phone taps, delete selection, pen moves over blank palm. No ink reveal.
11 fixed 14056–14441 | shared shoe, JAM moved to far right. Both reach, Ben's arm nearer.
12 fixed 14442–14522 | right-hand clasp, 12:01 replay clock above both faces.
13 fixed 14906–15067 15951–16011 16160–16297 16353–16407 | elbow rests on pillow. Family case faces viewer when Ben sees screen. Phone stays in hand.
14 fixed 15068–15249 | crust, JAM label, rigged pass. Hand contacts jar from left.
15 fixed 15903–15950 16408–16455 | dial fingertip, print grip and warm hold.
16 fixed 15387–15506 16012–16159 | dog clears both shoes. Sleepy glance only, no explicit calendar check.
17 fixed 14670–14846 | day contrast over towel and clock clearance through push.
18 fixed 8374–8474 | phone rotates edge-on in return. Inspected 8417–8424.

Remaining compromises
c05_o2_02 has no party hat. Box held from side in n7. c06 day 31 turns in place.
c06 gallery has door change only. No simultaneous 31-hand animation.
c06_n3_01 FEET_OFF_FLOOR waiver for upper tread. Inspected 9150–9175. Existing cut and crop waivers remain.
Checks and scope
49 distinct shots rendered (12 + 17 + 20) to longform25/midnight/out/frames. c06_n4_02 rendered again after QA.
Ran fk . render --no-overview --shots with full IDs and FK_WORKERS=1, fk . qa --shots and --pending --stride 1.
Last pending pass 103 frames, 0 hits. Pending file empty at handoff. fk . stale --shots by chapter, 0 stale or missing.
Used temporary Python/PIL sheets and filmkit previews. Checked all 68 rows, boundary pairs, fast eight-frame samples.
Full-size spot checks 7235, 10450 and 15433. No continuous playback or exhaustive check of every motion peak.
Call Omar legible from 15839 through 15902. All 48 JPEGs 16408–16455 byte-identical by design.
No audio, assembly, packaging, shared kit edits or other-film edits. Phone laughter still belongs to sound.
