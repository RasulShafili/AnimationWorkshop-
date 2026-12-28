# heplA handoff
Ready in longform25/healer
- he_inside.py registers 13 stage keys in four families.
- he_inside_test.py and assets/placesA_{ward,corridor,room,canteen}.jpg cover 24 panels.
- PLACES_A.md gives the five-line index, options, marks and depth order.
- Progress and decisions in research/durable/heplA.md.

Three lines for an existing Scene s on he_ward:night+show, before flush
    import he_inside as P
    s.on("BEN", "idle", "left")
    P.live(s, patients=4, puppets=True)

Import in the stage loader before baking. Use the same BEDS framing on he_ward for 0,6,1,0.
Keep an identical small push across the four shots. Occupancy lives in P.live.
Use cast={1:"BEN"} for the one patient. The show puppets are optional background socks.

Ran from healer with FK_WORKERS=2 and ulimit -v 1500000
- PYTHONPATH=../pipeline python3 he_inside_test.py NAME for ward, corridor, room, canteen
- Inline Python checked different live pixels at two times for rain, show, room, corridor and pot.
- Reviewed all JPGs with image viewer and ffmpeg scaled previews. Largest under 1 MB.
- SL.check, walk presence and all camera lookups passed on every tested key.
- Fixed scale, curtain overlap, rail posts, quilt depth, seat direction and window repetition.

Scope and remaining checks
- No edits to sets.py, chapter shots, cast or film config. Lead wires import, live and camera.
- Library stand-ins only. Final plasters, gowns, fish puppet, hand contacts and performances belong to cast/shots.
- No chapter motion QA or fk sheet for this set-only assignment. No finished shots rendered.
- Check stair footfalls, seat transitions, named patient proportions and final crops in shot QA.
- The school hallway and cafeteria layouts did not fit. Used custom hospital elevations and shared props.
