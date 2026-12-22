# lib_anime — reusable set library (libA)

Job libA (2026-12-21): a durable SET LIBRARY every future film can import. Look = island's approved style
(bright IFNation flat vector + dramatic anime skies and light). Never edit island/loser/other film files.

## Build progress — libA
- [x] read AGENTS.md, story-longform, cartoon-longform (sets/props/QA parts), island is_sets*/is_nature/is_cast, owner error lists
- [x] la_core.py (engine: layers, grades, bake, key parse p/c/empty, fronts, MARKS/WALK, sheet, overlay)
- [x] la_nature.py (copied island nature kit: anime sky, cumulus, rays, sea, sand, palms, bushes, rocks)
- [x] la_props.py (room shell with perspective ceiling/floor, windows with tod views, furniture, street kit, bus, shelter, bike)
- [x] sets 1-4 school: classroom(+board), hallway(+lockers), cafeteria, school_front(+close, bus layer) — looked at full size, fixed
- [ ] sets 5-8 home: kitchen, living_room, bedroom, front_yard
- [ ] sets 9-10, 14, 15 city: city_street, park_lake, supermarket, rooftop
- [ ] sets 11-13 venues: stadium, hospital_room, news_studio
- [ ] sets 16-20 wild: forest_path, mountain_cliff, reef, space_station, castle_hall
- [x] sets_lib.py public API (one function per set + bake/marks/walk/layers/seat helpers)
- [ ] sheets/*.png (≤1600 px) + seated/standing QA figures; full-size look at every plate
- [ ] README.md (API)

## Decisions
- Copied (not imported) island's is_sets core + is_nature into lib_anime so the library never breaks when a film
  folder changes. Only dependency: `longform25/ifn/ifnlib.py` (colour helpers, rrect/ell).
- Real one-point perspective: one camera for all sets (see the 'Library camera' line below). The ceiling plane above
  the back wall is drawn in perspective (lights, vents), so walls are never impossibly tall.
- Furniture is cast-fitted: island measured house-rig seat_top = .149-.184 Hs (BEN .164). Library seat = .30 m
  (.175 × 1.71 m), table/desk .62 m, counter .86 m, bed .34 m. MARKS carry seat_h (m), seat_hs (px height of a
  1.71 m sitter at that seat floor) and seat_floors.
- Desks/tables/counters that a sitter sits BEHIND are in depth-sorted `fronts` layers (base y), so a shot draws
  people with feet behind the base first, then the front, then the rest (owner: sitter in front of a table reads as ON it).
- `+empty` = no baked people and no loose hand props; animated things (fish, flames, screens content) are separate
  movable layers.
- Library camera: horizon YV = 560 (eye 2.22 m), FOC 1088, F = z 4.32 m. Rooms are 3D boxes (back wall + side walls +
  ceiling with lights/vents/pennants) — the ceiling is real perspective, so wide plates show it; shots crop.
- Flags are school/club flags (field + emblem), never a national flag (first draft looked Dutch).
- QA fixes so far: poster over the board, cabinet in front of a door, extras standing on bikes / in front of a table,
  server drawn after the counter, banner text overflow, pennants hidden behind the wall layer, floating bench back.
