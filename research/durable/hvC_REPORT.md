# hvC — Heavier
Chapters in longform25/heavier/shots_c05.py, shots_c06.py and shots_c08.py.
Filmkit loads them automatically. No changes to the shared kit or protected files.
Progress and individual shot list in research/durable/hvC.md.

Example from longform25/heavier
    export FK_WORKERS=1 OPENBLAS_NUM_THREADS=1
    ulimit -v 1500000; ../pipeline/fk . qa --shots c06 --stride 1
    ulimit -v 1500000; ../pipeline/fk . sheet --shots c06

c05 — 19 cuts. Stride 1 checked, frozen letter lift corrected and retested.
Four-frame line sheets inspected before and after rendering. No waiver.
Omar presents his book standing. Cut to Ben seated after the gate opens.
The final shot stays on Dad's last line instead of returning to Ben.
c06 — 18 cuts. Stride 1 passed with a documented POP waiver on six cabin views.
Passenger rigs register only on sprite creation. Checked the passengers visually.
The side headlight blinks for the bus joke. Window reflection replaces the promise card.
Run and fall checked in adjacent frames. Four-frame sheets inspected before and after render.
First render shell exited 143. Its renderer continued and briefly overlapped the grouped retry.
Both finished. fk stale --shots c06 found 0 stale or missing samples.

c08 — 23 cuts. Stride 1 passed in five batches. Reviewed all four-frame sheets twice.
WAIVE in chapter covers the hand insert, perspective of airborne Ben, cached rescue
sprites and matched red uniforms / similar greens. Three closing shots retested.
Checked adjacent frames for flight, groceries, spoon, crack, chairs, zoom and eight sweeps.
Scale check marks are on the gauge post. Omar's autograph names are tiny in the close-up.
Ben is already carrying both bags on the cut. The children scoot in their seats.
The last view favors Omar and Brock together, not an isolated hand.

All three chapters rendered using fk . render --shots ... --workers 2.
fk . stale --shots c05, c06 and c08 checked 240 samples. Zero stale or missing.
Used preview.py, filmkit core.render_frame, PIL contact sheets and fk . sheet --shots ...
No audio, assembly, packaging or full-film playback. Timing checked visually against
the final line word offsets. Lead should verify sound sync, especially the crack.
Post-render QA filtered out/qa_pending.txt to the assigned chapters and ran
fk . qa --shots <pending ids> --stride 1 with FK_WORKERS=1 in ten batches.
All 60 passed with the documented waivers. Zero assigned shots remain pending.
