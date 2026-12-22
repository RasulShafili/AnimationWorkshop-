# nlplaces REPORT (2026-12-22): all places of "No Look" except festival, lawn, tower_air
All 5 groups are built. Code: `longform25/nolook/nl_places*.py`, import only `nl_places`. Sheets: `assets/places_*.jpg`.

## Use
    import nl_places as NP
    sc = NP.Scene("rosie_room:night")            # one per shot, keep it between frames
    sc.draw(c, t, movers=[NP.man("rosie_room:night", "bed", "sofa", "ROSIE", t)], extra=dict(box=1.))
Storyboard keys work as they are. `NP.camera(key, "two")` = named framing, `NP.framings(key)` = list, `NP.marks(key)["note"]` = extras of that place.
Review: `python3 nl_places_review.py hall:0,3` (only those pictures, to /tmp/nlp_hall.jpg). Test: `python3 nl_places_test.py` (16 s).

## Ready
| key | hours | variants | main extras |
|---|---|---|---|
| roofs | night, dawn | +clouds +train | scroll, speed, rise, dark (windows go out), train, clock |
| street | day dusk night rain | +tower +vane +sill | clock (h, m), dark, plate, turn, bag, open, inside |
| garden | day dusk night | +above +top | swing and pine move by themselves |
| alder | night, day | - | ridge, aerial, hedge, bedroom window marks |
| alder_room | day | - | leg |
| hall | day | +mic +rows +air | eyes: open shut one laugh flap clap gasp...; few, covered, lid, words |
| class2 | day | +desk | eyes, kids, faces (+desk) |
| bus | day | - | speed (0 = stands) |
| max_room | night, day | - | on (one number or list of six), feed, rec, pins |
| school_roof | dawn day dusk | +below (front from the playground) | ladder |
| corridor | day | library hallway | clock (h, m) = hanging clock, may run |
| cafeteria | day | library cafeteria | steam |
| hatch | day | extra key, not in the storyboard | gravy, splat: use it for the dinner lady MED (c02_n6) |
| rosie_room, ben_room | night, dusk | ben_room +pillow | box, lamp / mask, needles |

- c02_n1 "curtains open in a small house": use `street:dawn+sill` with extra open=0..1 (curtains), inside, plate=None (the biscuits come later in the story).
- Iron rule: in the hall, while `eyes="shut"`, `few` can only open eyes with `("one", share)`. The other places do not check who is looking: that stays with the shot.

## Checked
- Test: 39 of 39 keys draw, every mark, seat and framing resolves. SL.check: no hits on own sets (library sets were not run through it).
- I looked at every sheet and fixed what I saw. Sheets show most, not all, named framings.
- Speed at 1920 px: 0.04-0.06 s a frame (rosie_room, school_roof, max_room, bus, class2, roofs); hall +rows about 0.12.

## Not verified
- No real shot, chapter QA or motion QA has run on these places. Only single pictures were looked at, not motion.
- Not looked at: hall at dusk or night, corridor and cafeteria at other hours, bus at night.
- Hall: a new eye state costs about 4 s on its first frame, and its sprite cache reaches its 110 MB limit.

## Know this
- Hall +rows has 360 drawn seats, not 400; the frame is full.
- Bus riders' legs are hidden by closed seat bases. In class2 the children always sit with their backs to us, except +desk with faces=True.
- Library plates are cached in `lib_anime/cache/nl_*`. After changing a static painter or the core, delete that place's `nl_<name>*` files.
- `+pillow` uses `nl_kit.mask`; the review pictures use `cast.py`. If those change, re-run the test.

## Missing
Nothing from the job list. The film folder's other files were not touched.
