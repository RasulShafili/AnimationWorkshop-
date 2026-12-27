# grplB handoff to Claude

Ready for shot integration in longform25/gullrock
- gr_town.py registers gr_home, gr_tram, gr_night, gr_pier and gr_station.
- PLACES_B.md has controls, depth, marks, seats, cameras and the state index.
- gr_town_test.py and assets/placesB_{home,tram,night,pier,station}.jpg cover 48 two-person panels.
- research/durable/grplB.md records decisions. No shared library or other film edits.

Three-line example for a Scene s on gr_home+door
    import gr_town as town
    camera = town.camera(s.stage, "table")
    town.live(s, sun=.96, minutes=401, toast=1, jam=True)

Import before resolving keys and dispatch live once per shot, including static shots.
Use gr_home+high with sun for the full tabletop insert. Use :day+open for the finale.
gr_tram+hole masks the nose outside. Cut to +inside to see the stopped cab and bag.
+aisle gives the child a view under the seats. +repaired is clear for the later story.
Use gr_pier+cell for the red dot, rain=.12 for first drops, :storm+cell for night.

Checks run in gullrock with ulimit -v 1500000, FK_WORKERS=2 and PYTHONPATH=../pipeline
- python3 gr_town_test.py NAME for each of home tram night pier station, sequentially.
- python3 -c 'from gr_town_test import verify;verify()' passed 21 layouts and 38 distinct plate keys.
- SL.check, camera bounds, seat floors, walk data and full in-memory sets_engine builds checked.
- Reviewed each sheet visually, including revised panels with gr_people and gr_things.
- Used ffmpeg for smaller review copies and checked sizes with ls and PIL.

Still for shot integration
- This delivers sets. No shots or central sets dispatcher were assigned. No chapter shots existed at verification.
- No fk chapter motion QA, chapter sheets, full video render or audio timing checks run.
- Scale actors demonstrate placement. Shot owners supply contact poses, passengers, crowd, costume states and camera movement.
- Kitchen side views share the two seat coordinates. Use named close cameras on each side.
- High variants are dedicated insert compositions. The cell view is a separate pier plate, not a prison-module camera.
