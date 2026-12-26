# Lunchchef c04–05 | lcC
Built longform25/lunchchef/shots_c04.py (43 cuts) and shots_c05.py (38 cuts).
Filmkit loads these automatically. No shared module edits. Progress in research/durable/lcC.md.
Cuts follow the aligned line words. The two Vance shots share a word-driven reveal and voice envelope.
c05_b2 FLOOR camera (740,635,3.18), Ben left at (740,1040), eyes down. Ring lock 3.03 s.

## Commands from workspace root
    ulimit -v 1500000; export FK_WORKERS=1; F=longform25/lunchchef; FK=longform25/pipeline/fk
    "$FK" "$F" qa --shots c04 c05 --stride 1 --workers 1 && free -m
    "$FK" "$F" render --shots c04 c05 --workers 1 && "$FK" "$F" sheet --shots c04 c05 -n 3

## Checks
Ran fk qa by chapter, line and corrected shot. All 81 covered at stride 1, zero outstanding hits.
c05 full invocation terminated by signal 15. Per-line reruns covered 15 lines and two shot fixes.
Waivers in code cover inset screens, queue beyond paving, printed portrait, background similarities and bus driver.
Used serial draft.job, three-frame line sheets, eight-frame strips for movement, then fk render and sheet.
c04 rendered 3,383 frames. Re-rendered c04_v1 for bubble clearance and checked again.
c05 rendered 3,438 frames. Inspected all seven rendered sheets plus all eight for c04.
Final registry check found 6,821 valid JPEGs by render.frame_ok and zero unmatched word tuples against out/words.json.
Rechecked and rerendered the newspaper after centering both column headings.

## Limitations for lead review
c04_n1_02 repeats a simplified paused phone feed. The uniformed policeman keeps his cap on.
c04_n4_03 shows the handshake. No torn pastry. The hedge retracts quickly.
c04_n5_03 Bell smiles more clearly than Gus. The bakery tray has a sandwich.
c04_n6_04 shows the invitation at the table, no pen race.
c04_g1 uses a sliding oven tray. Grubb gestures without gripping the tray.
c04_n8_05 counting is a hand beat. No nine pins. Plan on the table, no LIVE lamp in v1.
c04_n10_03 the pot stays on the worktop. No literal measuring gesture.
Two newspaper callbacks at c04_n7_02, RANK ZERO and LAST PLACE.
c05_o1 no letter insert. Omar holds the maker. Ben's turn is conveyed by cutting to the worktop.
c05_n4 first tear and fork release are subtle. c05_n5_02 two standing friends represent the team.
c05_n7_03 uses Gus at the wheel instead of a road POV. Bridge jam appears on a dusk cut.
c05_n8_03 simplified patient behind glass with a raised thumb, no medic.
c05_n10_01 Bell's finger withdraws from the seated ring. c05_n11 uses the empty pot without a reflection.
No assembled playback, audio, adjacent-chapter approval or verification of later shared edits.
