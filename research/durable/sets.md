# sets — progress (job: finish longform25/lib_anime set library)
Order: living_room, bedroom, kitchen, front_yard, city_street, stadium, hospital_room, laboratory, gym, assembly_hall, rooftop,
supermarket, news_studio, park_lake, forest_path, beach, castle_hall, mountain_cliff, space_station, reef; then catalog.html.
Unit = code + figure sheet looked at + test.
- [x] read engine, notes, registry
- [x] QA tool (standing + seated figure, framings, variants) 
## Decisions
- The 3 old home plates (libA) are bare (giant empty ceiling, plants cutting furniture). Replaced by ports of rankzero sets.
- Engine = rz_core copied to lib_anime/sets_engine.py (a Cam per set, marks in world metres, depth-sorted paint, numeric --check).
- Themes: +p1..p3 recolour a set at bake time (colour map in la_core.I.C); signs text replaceable. Old key grammar kept.
- Sources: home/lab/gym/assembly/stadium = rankzero; park/street/news = loser; beach/forest/roof = island; rest new.
- [x] sets_engine.py, sets_lib.py (API), sets_qa.py (figure sheets) 
- [x] living_room (+tv), kitchen (new) — looked at, OK
- [x] bedroom, house_street, front_yard (new), dining_room, upstairs_hall, kids_room — looked at, OK
- [x] ports: stadium(+high/landing), arena, gym, laboratory, assembly_hall(+stage), office, corridor, main hall
- [x] stadium, arena, gym, laboratory — looked at (day/night), lilac removed outside theme p1
- [x] assembly_hall(+stage), office, grand_lobby, school_corridor, dining_hall, castle_school, campus_yard, gym_backyard, stadium_landing/high — looked at
- [x] old school sets: black-head extras replaced by optional `people` layer; looked at
- [x] city_street, supermarket, rooftop — looked at, fixed
- [x] sets_venue.py: hospital_room (lying mark tested), news_studio
- [x] night lights: engine glow() (screen blend, shared budget); 12 night interiors viewed, no burn-out
- [x] sets_nature.py: park_lake, forest_path, beach, mountain_cliff, reef — day, dusk, night looked at
- [x] sets_fantasy.py: castle_hall, space_station — day, night/red looked at
- [x] full sheets for all sets (loop log /tmp/claude_sets/sheets.log), look at each
- [x] README.md, NOTES.md, catalog.html (sets_catalog.py), test_sets.py, sets_REPORT.md. JOB DONE; open points are in the report.
