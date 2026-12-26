# lcplC handoff
Ready in longform25/lunchchef
- lc_final.py registers lc_stadium, lc_station, lc_train, lc_bus and their live layers.
- PLACES_C.md covers cameras, marks, seat names, depth, walk paths and live options.
- lc_final_test.py and assets/placesC_{stadium,station,train,bus}.jpg contain 34 review panels.
- Progress in research/durable/lcplC.md.

Example for a Scene on lc_stadium, importing before stage lookup
    import lc_people, lc_final as C
    C.live(s, view="mic", phones=.005, cry=1, screen="19:51")
    s.on("BEN", "idle", "mic")

Ran from lunchchef with ulimit -v 1500000 and FK_WORKERS=2
    PYTHONPATH=../pipeline python3 lc_final_test.py stadium
    PYTHONPATH=../pipeline python3 lc_final_test.py station
    PYTHONPATH=../pipeline python3 lc_final_test.py train
    PYTHONPATH=../pipeline python3 lc_final_test.py bus
All passed SL.check, walk/mark availability, camera lookup, bake and Scene draws.
Inspected JPGs and corrected glow, microphone clearance, supports, departure end,
driver grip, window crops and costumes. Reviewed added angles and parked bus.
Each sheet is 1600 px wide and under 4 MB.

Limits
- Test harness substitutes render config in its process. No film.toml at check time.
- No production shots, fk motion QA, audio, timing or full-film render verified.
- The named leads, close phone/spoon actions, oar, blue steam and final screen feed belong to shot staging.
- Distant crowd is a pattern. Row inserts use seated extras. Stair travel needs a stepped actor move.
- Walk polygons cover alternate views together. Follow the view-specific lanes in PLACES_C.md.
- Sunrise clock 07:12 is an example. The story only fixes the evening times.
