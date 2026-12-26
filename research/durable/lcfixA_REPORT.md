# lcfixA | School set corrections

Ready for chapter staging in longform25/lunchchef.
Changed lc_school.py, lc_school_test.py and PLACES_A.md.
Refreshed assets/placesA_{kitchen,cafeteria,field}.jpg and added assets/placesA_views.jpg.
Progress and report live in research/durable/lcfixA{,_REPORT}.md.

Kitchen hatch shows live diners or a dark empty hall. Both sides have steel shutters.
Stove uses right for the cook. Pass steam=False for cold food or Ben’s own effect.
Sack retains the sleeping seat. Sink has foam and towers. Table and corner share the angled walls.
Hall has a clear serving lane, centred sign, mixed rows and an optional server(c,t) callback.
Use +low for dancers, +six for reactions, +gallery for the whole hall.
These inserts supply their own furniture. Use the master for named wall seats.

Example for a Scene s on lc_cafeteria+gallery
    import lc_school as P
    P.live(s, crowd=False, shutter=1)
    s.flush()

Checks run from lunchchef, one process at a time
    ulimit -v 1500000
    export FK_WORKERS=2 PYTHONPATH=../pipeline
    python3 lc_school_test.py kitchen
    python3 lc_school_test.py cafeteria
    python3 lc_school_test.py views
    python3 lc_school_test.py field
40 cases passed. Inspected all four JPGs via ffmpeg scale=640:-1, 320 px per panel.
Checked the snow banks, untouched aerial, empty master and gallery, shutters and seven moods.
Checked K.CAST tones and compared Cairo layer pixels at 0.1 and 0.7 seconds.
Hatch dance, low dance, six hum and gallery eat changed. Six still stayed fixed.

Limits
Server tested with a teen stand-in. Chapter draws costumed Ben and coloured steam.
No chapter shots, voice, gate or shared files changed. No full-film render or shot Motion QA.
Sample frames do not verify every pose, moving actor drift, camera crop or lighting combination.
