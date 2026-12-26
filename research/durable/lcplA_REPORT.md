# lcplA handoff to Claude

Ready in longform25/lunchchef
- lc_school.py registers lc_kitchen, lc_cafeteria, lc_gate and lc_field.
- PLACES_A.md covers variants, depth, marks, seats, camera and options.
- lc_school_test.py and assets/placesA_{kitchen,cafeteria,gate,field}.jpg.
- Checklist and decisions in research/durable/lcplA.md.

Example for a Scene s on lc_cafeteria+withsnow, imported before resolving the key
    import lc_school as P
    P.live(s, count=600, mood='dance')
    s.flush()

Ran with ulimit -v 1500000, FK_WORKERS=2 and PYTHONPATH=../pipeline
- python3 lc_school_test.py kitchen, cafeteria, gate and field in separate runs.
- SL.check, walk/marks lookup, camera crops, bake and Scene.flush with library stand-ins.
- Inspected all 32 panels including corrected drifts, sack, signs, seat contact and river.
- Compared live pixels at 0 and .42 s. Steam, dance, swans, gate line and fog changed. Still matched.
- Used ffmpeg for inspection crops and checked file sizes. Each JPG under 1 MB.

Integration left to the lead
- Import lc_school in sets.py and queue live once. No edits outside assigned scope.
- No production shot QA or fk sheets. sets.py and shots.py were absent at check.
- Tests use a local render config stub. Final cast, camera motion, actor contacts and grading remain unverified.
- Kitchen angles use recomposed bays and foreground props. High views crop elevated masters.
- Aerial is for an empty field. Test actors on that panel are scale stand-ins only.
- Supply named cast, signature steam, held objects, football and departing bus per shot.
