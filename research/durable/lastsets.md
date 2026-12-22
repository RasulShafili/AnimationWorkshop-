# lastsets — progress (hero sets of longform25/lastplace)
Unit = code + sheet looked at + test. Files: lastplace/lp_*.py, lastplace/assets/, "Sets" in lastplace/NOTES.md.
## Checklist (shots)
- [x] read rules, story, library APIs
- [x] lp_world.py: clock (stop/go), scene painter (layers, stop grade, snap), hanging things; works for library sets too
- [x] lp_crowd.py: frozen crowd in rows, moving <-> frozen, carried person
- [x] track (51: day 38, dusk 7, stop 6)
- [x] arena (30: night 15, stop 14, dusk 1) roof whole / cracked / broken / open
- [x] arena exterior (extra view, no dedicated storyboard row)
- [x] arena_stand (23: stop 22, night 1)
- [→ lpplaces] square (17: stop 16, day 1)
- [→ lpplaces] hill (15: day 12, stop 2, dusk 1)
- [→ lpplaces] hall (14: night 7, stop 5, day 2)
- [→ lpplaces] street (11: stop 8, night 3)
- [x] sickroom 10 = hospital_room, cafeteria 2, classroom+board 1: library, only stop / theme check
- [→ lpplaces] aerial 3, warehouse 3 (fire), bank 3, pool 2, balcony 2, tower 1
- [x] NOTES "Sets", test, REPORT
## LEAD 12:55 — READ: the owner APPROVED the story, voices are made. To go faster a second helper (lpplaces) builds square, hill, hall, street+tram, aerial, warehouse, bank, pool, balcony, tower in lp_places*.py, and a third (lpkit) props/states in lp_kit.py. YOU do only: lp_world.py and lp_crowd.py FIRST (the others import them; put a 10-line usage example at the top), then track, arena, arena_stand, sickroom/cafeteria/classroom stop check.
## Decisions
- Film sets register in the library engine (names lp_*), so SL.* helpers, Motion QA marks and cache work.
- Stop colour = library stop_grade (violet-grey), so frozen people, props and plates match.
- Snap = ring .3 s; the coloured and the violet picture share one WORLD clock (LP.Clock), so frozen <-> moving cannot jump.
- Carried person = library carry_heavy / carry_under (CR.carry), not a new move.
- Sheets: python3 lp_sheets.py <name[:cells]>; one python at a time (memory rule), so single cells are re-rendered.
- Arena reviewed twice. Fixed coach, railing depth, empty wings, clipped crack, glass landing and 200 rescue places. Open = +withhole, glass absent.
- Stand reviewed twice. Extended side seats, brought broken panel into frame. Ben carries violet Omar.
- Reviewed hospital_room:night, cafeteria:day and classroom:day+board in colour and stop. Use A.on_seat and A.seat_y.
- Exterior reviewed twice. Removed double night tint, grounded poles, teal club flags.
- Registration now imports lp_places. Checked 188 rows, 29 set/time keys and 19 layouts. Fixed stale crowd sprite reuse, shared glass during snap, grass depths and pair spacing.
