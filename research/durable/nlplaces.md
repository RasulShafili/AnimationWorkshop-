# nlplaces progress (all places except festival/lawn/tower_air of longform25/nolook)
Order = value. A unit = code + sheet looked at full size + check.
- [x] read docs
- [x] core nl_places.py (keys, Scene, marks, framings)
- [x] 1 roofs night/dawn + LOOK
- [x] 2 street day/dusk/night/rain, clock hands + LOOK
- [x] 3 garden day/dusk/night + above + pinetop
- [x] 4 alder night/day + alder_room day
- [x] 5a hall with audience states
- [x] 5b class2, bus, max_room
- [x] 5c school_roof, corridor, cafeteria, rosie_room, ben_room
- [x] test file, report nlplaces_REPORT.md
## Decisions
- Own live painter (nl_places_core.Scene, same idea as lastplace LP.Scene, copied not imported). Day colours + graded(tod) = one colour path for all hours.
- Teal night with honey windows (storyboard palette); library places keep the library night and are recoloured only where the shot needs it.
- Files: nl_places.py (import this), _core, _roofs, _street, _home (garden, alder), _school (hall, class2, bus, school_roof), _rooms; review: nl_places_review.py.
- `dawn` = sunrise, `rain` = storm. +tower / +vane / +sill are close views of street; +clouds / +train of roofs.
- S.lt / S.dk were graded twice at night: graded() now patches hexmix and nested calls replace each other.
- alder_room is an own set. Rooms (room=True) get lamp-warm nights.
- 5c: corridor = library hallway, cafeteria = library cafeteria (+hatch own close view). Library rooftop is a big-city terrace with sofa and laundry: school_roof is an own set with our town behind. rosie_room / ben_room own (pine top and moon must live in the window).
- Hall: eyes=shut cannot be broken by few except ("one", share): iron rule. Pupils of class2 come from a deck, nobody twice.
- DONE: see nlplaces_REPORT.md
