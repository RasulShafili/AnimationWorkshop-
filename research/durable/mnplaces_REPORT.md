Midnight locations ready for shot integration

Created longform25/midnight/mn_places.py, mn_places_test.py, PLACES.md and assets/places_*.jpg (12 sheets).
Progress and decisions in research/durable/mnplaces.md. No changes to other films or shared code.

Three-line action example for mn_hall:night+face with the face camera and a Scene s
    import mn_places as P
    s.seat("BEN", "sofa", "left")
    P.live(s, time="00:00:00", mic_on=False, rain=True)
Import before stage lookup in every worker. Add Omar on right and let Filmkit flush.
Use P.door(14), P.door(20, closed=True) or P.door(31, inside=True).
Use supermarket or mn_checkout. mn_phone+list and mn_list both work.
Use P.live(s) for phone framing and recorded Ben, and pass time explicitly for countdowns.

Ran from longform25/midnight
export FK_WORKERS=2 PYTHONPATH=../pipeline; ulimit -v 1500000; python3 mn_places_test.py
Exit 0 with actual film configuration. 43 full-size Scene cases and 124 reduced direct porch draws.
SL.check passed for registered test bases. Used SL.find for ordinary settings.
Viewed all sheets with ffmpeg resizing. Checked seats, foreground occlusion, faces, clock and poster.
Checked file sizes with wc -c. Largest JPG under 0.8 MB. Maximum width 1536.
The final test runner puts generated caches in a temporary folder. Early tests used normal library caching.

Limits
Stand-ins for Omar and other cast. Cached crowd reactions are still poses. Reverse has 80, stage has foreground heads.
Cake on day one, umbrella on even days, scarf on other odd days. Props rest on the step.
The towel is a frontal wrap over a covered torso. List uses three columns of seven dated entries.
Dog, thrown snowball, chair pull, gallery swipes, lying pose and quilt overlap remain shot or kit work.
No finished shots available for stride-1 Motion QA or fk sheet. No audio, animation continuity or render timing verified.
