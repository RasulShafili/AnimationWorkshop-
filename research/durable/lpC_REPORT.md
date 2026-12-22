# Last Place c05 and c06 • 51 shots rendered and reviewed
Chapter actions are self-registering. For example, from longform25/lastplace
    ulimit -v 1500000; export FK_WORKERS=2; ../pipeline/fk . render --shots c06_n10
    ../pipeline/fk . qa --shots c06_n10 --stride 1
    ../pipeline/fk . sheet --shots c06_n10

Changed shots_c05.py, shots_c06.py, lp_kit.py (optional trolley state "single"), NOTES.md, research/durable/lpC.md and this report.
Checks use filmkit preview stills, render --shots, qa --stride 1 and sheet. Review JPGs live under out/sheets.
c05 complete, 26 shots. c06 complete, 25 shots.
No dialogue, timecodes, sound or music changed. No assembly or packaging.

Review notes
- c05_n2 splits the bin and recovery out for timing. Two deliberate prone elbow exceptions.
- c05_n3 Omar's expression carries the joke. His eyes are closed for much of the celebration.
- c05_n4 two very fast exchanges share a matched baton cut. School teammates wear identical red.
- c05_n5 raised balcony and bent elbows, frozen relay. Omar and both runners share a tight composition.
- c05_o1/o2 body stillness intentional. Omar exits frame left in n8.
- c06_n1 Ben touches the man's cheek. His head stays frozen to respect stop time.
- c06_n2 helmet number 17 is a local choice. It is small in the exterior wide.
- c06_n4 turn toward warehouse shown from the side. No graphic injury.
- c06_n7 Rosie walks toward the right exit. No door animation.
- c06_n8 uses the visible eye in profile. The tray is pulled in between cuts.
- Numeric exceptions are explained near WAIVE in each chapter.
- c06_n10 Mom offers shoes, no transfer shown. Omar grips just before “takes” and the banner overlaps “it” and the beginning of c07 narration. Filmkit protects 48 frames per shot.
- Some older capitalized cue phrases use fallback fractions in filmkit. Four samples per shot do not verify every word or intermediate frame.
Continuation checked stills with fk . frames, rerendered c06_n10 with --workers 2 --no-overview, read the four-frame sheet and ran stride 1 QA (270 frames clean).
Rechecked pending c06_n1_01 through 03, n8_02 and d2_01 (438 frames clean). No pending c05/c06 at handoff.
All 51 shot_fields match shotkeys.json. No full pixel comparison after concurrent shared edits. Other chapters' pending queue left to their authors.
