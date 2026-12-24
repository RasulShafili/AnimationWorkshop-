Midnight • mnA • ready for lead review
Files in longform25/midnight
shots_c01.py revised, shots_c02.py created. No shared file changes.
The loader finds both chapters automatically. Example from workspace root
    export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
    ulimit -v 1500000
    longform25/pipeline/fk longform25/midnight sheet --shots c01 c02
Timing uses Filmkit line words, f.said and word cues. Three short inserts
share registry IDs with the preceding setup to fit the 48-frame picture lock.
23/24 c02_n1_03 cuts at you're. 28/29 c02_n2_02 cuts on towel.
36/37 c02_n4_04 cuts on next. Camera and scene use the same pivot.
Chapter 1 passed stride 1. Rendered with two workers and checked four JPEGs per shot.
Review points for Claude
04 uses a sock inset. 15 uses live promise_right. 19 favours the midnight clock.
27 direct glance instead of oven reflection. 28 Rosie lifts hoodie before the 29 punchline.
32 cake and cube on table. 36 truck and boxes establish moving day.
39 Rosie's hands are behind the boys. 45 classroom portrait → 46 kitchen marked NEW_TIME.
47 ear rolls free of box. 51 towel catches residual drops. 54 run ends at porch without coat peg.
55 play tiles. Short adjacent shots can slide a few frames in Filmkit's picture lock.
No sound, assembly, packaging or full playback review.
Ran fk with longform25/midnight, qa --shots c01 c02 --stride 1 --workers 1
--out /tmp/mnaqa after separate render --shots c01 and c02 --workers 2.
Final 53 shots, 3324 QA frames, zero hits, no waivers. Scoped to assigned
shots because other chapters were simultaneously in the shared pending queue.
Output in out/frames (3323 JPGs) and out/sheets (nine sheets viewed).
Used preview.py, inline Filmkit/PIL four-frame sheets and six-frame strips.
Review 24 simplified hand on towel, 49 whisper without cupped hand, 50–52
first syllable overlaps catch, 53 tally in pause. Not checked against a finished mix.
Logs research/durable/mnA.md and mnA_REPORT.md.
