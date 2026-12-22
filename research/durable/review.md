# review helper — progress
Findings: research/durable/review_findings.md. Test tool: longform25/lib_anime/review_qa.py (own pictures go to /tmp/rv).
- [x] 1 test tool: movegrid / fxset / setcast pictures
- [x] 2 sets: 39 sets, seated + standing + hand prop -> look, fix
- [x] 3 moves: 129 base + 44 extra (the extra ones only looked at in run 3, 16:45)
- [x] 4 pairs (review_qa pair ..; WIDE table for big ones)
- [x] 5 effects on real sets at 3 times
- [x] 6 objects + screens in the hands
- [x] 7 status: la_status.py + la_status.json; find() in la_moves, la_fx, la_objects, sets_lib respects it; written into all indexes
- [x] 8 all library tests, final report
## Decisions
- back sitters: M.draw(view back, sofa) sets _away (shins under the seat only, arms before the body); A.on_seat returns a Seat with .floor so seat_y is right for high stools.
- run 2 (15:57): kneel lowered for every build (knees at .04 H, toes tucked); used by get_up, help/heal pairs too.
- explicit elbows only survive when |sin yaw| <= .2 (_limit_elbow in la_cast): dance now stays under it.
- system note: independent test parts run side by side, at most 3 python at 1.5 GB each and only with > 5 GB free (no other helper was running).
