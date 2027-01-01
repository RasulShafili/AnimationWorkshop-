# scpb REPORT: everyday rooms of scared (1 Jan 2027)
## Ready
- longform25/scared/sc_placesB.py: sc_canteen, sc_class, sc_pitch, sc_bus, sc_barber, sc_fish, sc_bedroom, sc_kitchen. 19 camera views in all.
- PLACES_B.md: index with views, marks in pixels, seats with floor line, states, live parameters, usage.
- assets/placesB_NAME.jpg (8 test sheets), placesB_near.jpg (foreground objects), placesB_hours.jpg (other hours + 3 pictures through the real filmkit Scene).
- sc_placesB_test.py (one file more than the job named): redraws the sheets, `NAME` or `NAME:0,2` large to /tmp.
- Crowd: the 24 KIDS of sc_people as cached pictures, moods polite, flat, normal, laugh, whisper, scared; they breathe, blink, tremble. If sc_people is missing, 24 own pupils step in.
## Use
    import sc_placesB as B
    B.live(s, mood="polite", plate="far3")                        # stage "sc_canteen"
    s.seat("BEN", "sofa", "far3", over=dict(emo="smile"))
## Checked
- Mark check of sets_lib: OK for all 19 views. I looked at every sheet, most of them again after fixes; canteen and bedroom once more after the last changes.
- B.live + s.seat + flush in a real Scene: canteen, bus, bedroom.
- Cost of the live parts at plate size: canteen polite 93 ms a frame, flat 75, full table 201 (two end sitters are live figures), bus 58 to 104, class 42, others under 25. First frame up to 0.8 s. Peak memory 170 MB.
## Not verified
- No film frame, no fk render, no motion QA: there were no shots yet. Loops (crowd, handles, flying hair, net, string) were only seen as single pictures, not as a clip.
- Ben stands in the sheets in the hoodie, not in the pyjamas; the sleeper lies well in the hoodie, check again with the rocket pyjamas.
- Sleeping with the head ON the desk (c02_n3) and Milo with his face in the cereal (c02_n10) are poses for the shot or the people file; the desk and the bowl are there.
- The teacher climbing out: the window opens and mark `window` is in front of it, but the climb itself was not staged.
## Limits
- Live parts are not darkened with the plate (only the quilt is). Visible with the barber chair and door and the houses behind the bus windows at night; the story has no such shot.
- The bus has 20 seats in 5 rows of 4 plus the last bench; at the normal camera the far kids are small, use view `last`.
- From `+high` people are still drawn from the front; fine for the HOLD of c04_n9, not for a close picture.
- People are not tinted by the plate at night, the kit has to do it if it wants that.
