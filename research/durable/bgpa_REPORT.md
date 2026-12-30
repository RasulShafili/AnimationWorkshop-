# bgpa delivery

Ready in longform25/bodyguard
- bg_placesA.py registers bg_cafe, bg_hall, bg_boiler, bg_class and bg_gym.
- PLACES_A.md lists marks, floors, camera names, variants, options and examples.
- assets/placesA_{cafe,hall,boiler,class,gym}.jpg are the five inspected sheets.
- Checklist and decisions in research/durable/bgpa.md.

Raw Filmkit Scene example on bg_cafe+sun
    import bg_placesA as P
    P.live(s, mood='freeze', target=(1970,805))
    s.seat('BEN','table','round_l',eat=False)

bg_kit queues live automatically. SIDE supplies furniture with tables=False.
Seat long-table pairs on ben_seat and greta_seat. Round seats are round_l and round_r.
Café uses film KID0..29. Stable targets keep the cache hot.
Hall open sweeps 0 to 1. Use entry_l/r until the centre clears.
Boiler keys +0..+3 match kit WALL. +3 tiny view isolates Otis's line.

Ran single-process Python with ulimit -v 1500000, FK_WORKERS=2 and PYTHONPATH=../pipeline.
Used SL.paint, SL.cast_layer, M.draw and PIL for sheets with bg_people Ben and Greta.
Inspected all sheets, retested seat contact, winter windows, live foreground furniture and hall clearance.
Verified bg_kit import, all camera names, seat floor data, 30 unique IDs, fill/empty, table filters and eight eat phases.
SL.check returned [] for four Cam sets. Classroom uses the library's older projection.
40-frame warm live-layer means were 1.8 ms café freeze and 3.0 ms hall opening here.
Initial cache misses can take about a second. These are not whole-frame render times.

Limits
- Hall separation translates cached poses with a lean. No individual footstep cycles.
- Café action uses sampled poses. Changing gaze targets can cause cache misses.
- Shot-specific props, camera moves, dialogue, ball handoff and actor blocking remain with chapter authors.
- Set-only assignment. No chapter render, fk motion QA or film-wide sheet pass.
- No missing requested set or mood known.
