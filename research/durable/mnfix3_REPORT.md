mnfix3 | Ready for the lead
Changed longform25/midnight/shots_c04.py, shots_c02.py and mn_kit.py.
Progress in research/durable/mnfix3.md. Frames, sheets and QA records in midnight/out/.
c04_b2_01 uses open eyes and raised inner brows, looks away and down,
trembles at one lip corner and swallows with a head lift after roof (223.50 s).
Compared large crops against c04_n8_04. No change to that reference.
c02_n1_02/03 and b1_01/02 use a single wall hook and folded hood.
Kept the separate thumbnail and hand-held prop as accepted.
c02_n8_03 and n9_01/02 use an upright glass. Adjusted grip and reach
to bring rim to mouth on the same lift and drop timings.
c02_n10_03 uses q.point with the existing hover timing.
No changes to cuts, IDs, c08, audio, script or configuration.

Ran fk . qa --shots … --stride 1, render --shots … and sheet --shots … per group.
Only the nine assigned shots rendered, FK_WORKERS=1. Viewed four frames each.
Combined qa --pending --stride 1 with the nine IDs covered 12 shots, 749 frames, zero hits.
stale --shots c02 c04 checked 58 of 59 with one cached, zero stale or missing.

Example from the workspace root
cd longform25/midnight && export FK_WORKERS=1 && ulimit -v 1500000
../pipeline/fk . sheet --shots c04_b2_01 c04_n8_04
../pipeline/fk . stale --shots c02 c04

No assigned picture corrections outstanding. No continuous playback,
audio sync review or final movie export in this pass.
