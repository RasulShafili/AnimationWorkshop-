# drplA handoff
Both stages are ready for shot integration. Import before stage resolution in each worker.
Three lines for a dr_pier Scene before the caller flushes it

    import dr_harbour as H
    H.live(s, "c07_n9", ladder=True)
    s.on("ROSIE", "idle", "rosie", d=-1)

Created in longform25/drawn
- dr_harbour.py registers dr_harbour and dr_pier and uses the cast helper's dr_ink.
- PLACES_A.md gives framing, depth, seat, walk and transition instructions.
- dr_harbour_test.py renders two library stand-ins at each change.
- assets/placesA_harbour.jpg and placesA_pier.jpg show 22 frames each.
- assets/placesA_harbour_detail.jpg and placesA_pier_detail.jpg show the storm.
- assets/placesA_beats.jpg shows six inserts including cat ticket seller and flood.
Progress and report live in research/durable/drplA.md and drplA_REPORT.md.

Ran from drawn with FK_WORKERS=2 and one Python at a time
    ulimit -v 1500000
    PYTHONPATH=../pipeline python3 -c 'import dr_harbour_test as t;t.beats();t.review("harbour");t.review("pier")'
Also checked all 109 IDs, opening storm equivalence, camera bounds, SL bake, seats, walk data and nominal brow grips.
Visually checked both sheets, large storm frames and inserts. Fixed water crossing the skyline,
head and ladder ordering, chimney tangencies and gallery rail placement.
The lead's added direction led to bridge spray, travelling foam, the waving cat and light across the coil.

Limits
- No edits to sets.py, shots or cast. Lead must import this module and call live.
- High looks up from the same camera. It is a reframing, not a second perspective.
- Crowd is representative. Shot actors supply close reactions and foreground umbrella handling.
- The tide and timing between lines are staging choices. Animate overrides within lines.
- Stand-ins only. No final actor, seat contact, climb, pen, rescue, voice or full film checks.
- This was a set assignment. No pending-shot fk QA or film sheet run.
