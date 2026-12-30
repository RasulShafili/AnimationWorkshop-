# Bodyguard fxB — ready for selective rerender
Changed longform25/bodyguard/shots_c04.py, shots_c05.py, shots_c08.py. No bg_things.py change needed.
Logs are research/durable/fxB.md and research/durable/fxB_REPORT.md.
16 affected shot IDs, including continuity and reaction cuts
c04_z1_01 c04_z2_01 c04_n6_02 c04_n6_03 c04_o1_01 c04_n7_01 c04_n8_03
c05_n1_03 c05_n3_02
c08_n2_03 c08_n7_03 c08_b1_01 c08_n8_01 c08_n8_02 c08_n9_01 c08_n9_02

- Done c08_n8_a2 — guided Otis's elbow outward below the sandwich through contact.
- Done c08_n9_a1 — guided Ben's elbow below the apple up and back.
- Done c04_n6_a3 — maintained the averted look from a2 and turned Ben during Otis's opening words.
- Done c04_n8_a3 — interpolated hand and elbow together through the bite, peak coordinate step 2.6 plate pixels.
- Done c05_n3_a2 — quarter and dime travel separately to the bills. Dime emerges on return.
- Done c08_n8_a1 — kept Ben's elbow waist-side throughout the handover.
- Done c08_n2_a3 — fixed both elbow targets outside the hands.
- Done c05_n1_a3 — sampled Brock's varsity sleeve colour from bg_people.py.
- Excluded c08_n1_a1 — clock assigned to another helper.
- Done c04_n7_a1 — raised the opening view and followed Otis down the aisle.
- Done c04_z1_a1 — shortened the tail above the pupil's eye.
- Done c05_n3_a2 seating — lowered Toby's hips onto the rug with the original ankle targets.
- Done c08_n7_a3 — repeated the covered box and knit motif behind the sleeves through b1, n8 and n9.
- Done c04_z2_a1 — cheek tail on the right. Zadie looks left after the last spoken word.
- Done c08_n2/n5/n8/n9 arm sweep — checked all eight shots. Also guided Greta's elbows into her seat.

Checks from repo root, example
    export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
    ulimit -v 1500000
    longform25/pipeline/fk longform25/bodyguard qa --workers 1 --stride 1 --out /tmp/fxbcheck --shots c08_n8 c08_n9

Ran draft.py from source in memory with serial map and one 1200px column to avoid its four workers and 2400px output.
Inspected drafts, core.render_frame 8-frame motion strips and 12-frame arm sweeps. Traced joint deltas.
Ran fk qa as above in batches covering all 16 IDs. No new findings. No new waivers.
Clean runs for c08, c05 and c04_n7. c04_n8 returned only KID POP and SEAT_MISSING cache hits.
c04_z1/z2 and c04_n6/o1 returned 141 hits including 16 adjacent c04_b1 KID CUT_SIZE and one o1 KID4 BUBBLE_OVER_HEAD.
Rechecked those five shots with original gaze and bubble code in memory. All 141 sorted warning lines matched.
No film render, audio, package or full-film playback. Final encoded cuts and school clock remain unverified here.
