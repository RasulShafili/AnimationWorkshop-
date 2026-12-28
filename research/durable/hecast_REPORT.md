# hecast delivery
Ready for chapter integration in longform25/healer.
Created he_people.py, he_things.py, CAST.md and 13 assets/cast_*.jpg sheets.
Progress and decisions in research/durable/hecast.md.
15 named looks including young Rosie, runner factory, three small set aliases.
Casts, spoons, wardrobe, plasters, gloves, kit, puppets, phone, prize, parrot,
wheelchair, laundry cart, rolling bed with seated riders and optional sparks.
TOUCH, NOTHING and HANDS use common plate framing. heal uses local 0..3 s.

Example for c05_n4
    import he_people as P, he_things as T
    p = P.pose('BEN', t, 1, line_id='c05_n4', pull=u)
    r = P.draw(c, 'BEN', x, floor, t, 1, scale, pose_data=p)

Ran python3 he_people.py and python3 he_things.py under the memory limit.
Looked at large paired facings, recurring inserts, props and riders.
Fixed cast lettering, grip overlaps, cuff seams, bite elbow and Pike's foot contact.
Checked 101 script IDs × 15 pose states and 62 motion samples with Cairo.
Rendered the three SL small sets at 2400×1350. Track uses stadium_ground.
All review sheets passed width and file size checks.
fk longform25/healer qa --pending --stride 1 returned 0 with no pending shots.
fk longform25/healer sheet stopped because out/global.json was absent.
No timeline generated or chapter files edited. No shot-level QA coverage.
No VO sync, chime, camera, crowd choreography, brake/jump transition or final composites.
Chapter owners must stage contact, align spoon strikes and set glove overrides on heals.
C06 gown follows BIBLE for the whole chapter. Confirm the at-home shots with the lead.
