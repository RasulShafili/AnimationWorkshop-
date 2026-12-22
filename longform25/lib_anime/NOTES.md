# lib_anime — reusable set library (libA)

Job libA (2026-12-21): a durable SET LIBRARY every future film can import. Look = island's approved style
(bright IFNation flat vector + dramatic anime skies and light). Never edit island/loser/other film files.

## Build progress — libA
- [x] read AGENTS.md, story-longform, cartoon-longform (sets/props/QA parts), island is_sets*/is_nature/is_cast, owner error lists
- [x] la_core.py (engine: layers, grades, bake, key parse p/c/empty, fronts, MARKS/WALK, sheet, overlay)
- [x] la_nature.py (copied island nature kit: anime sky, cumulus, rays, sea, sand, palms, bushes, rocks)
- [x] la_props.py (room shell with perspective ceiling/floor, windows with tod views, furniture, street kit, bus, shelter, bike)
- [x] sets 1-4 school: classroom(+board), hallway(+lockers), cafeteria, school_front(+close, bus layer) — looked at full size, fixed
- [x] 2026-12-22 (sets helper): all 20 planned places + 19 ports from rankzero. New engine sets_engine.py, new sets_lib.py API, sheets, README.md, catalog.html

## Engine change (2026-12-22)
- `sets_engine.py` = rankzero's rz_core copied and extended: a camera per set, marks in metres, clouds as an own layer, 6 colour themes,
  disk cache. libA's three home sets were bare and were replaced. The old per-set functions and `plate()` of sets_lib are gone: use `SL.bake(key)`.
- la_core / la_props / la_nature stay UNTOUCHED: the frozen film rankzero imports them. Fix things in sets_engine (example: `R.bush` replaces K.bush3).
- Night lamps: `glow()` uses screen blending and a shared budget. Additive pools burnt white floors out (hospital, lab, classroom, market).
- Lamp-lit rooms: add the name to `S.NATIVE` and call `R.home_grade(L, tod)`; other sets get la_core's cold night grade.
- `S.K.room` paints its ceiling into the sky layer. A set that also sets `L.sky_fn` loses it (castle bug; in space_station it became the glass roof).
- `L.post` closures run later: bind loop / reused variables as default arguments (campfire was drawn at the sign).
- LOOK at every optional layer once; the sheets only show the variants listed in NAMES.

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
- Library camera of the 4 old school sets: horizon YV = 560 (eye 2.22 m), FOC 1088, F = z 4.32 m. Rooms are 3D boxes (back wall + side walls +
  ceiling with lights/vents/pennants) — the ceiling is real perspective, so wide plates show it; shots crop.
- Flags are school/club flags (field + emblem), never a national flag (first draft looked Dutch).
- QA fixes so far: poster over the board, cabinet in front of a door, extras standing on bikes / in front of a table,
  server drawn after the counter, banner text overflow, pennants hidden behind the wall layer, floating bench back.

## Independent review (2026-12-22, helper review)
- Findings and fixes: research/durable/review_findings.md; report: review_REPORT.md. Tool: review_qa.py. Status: la_status.py / la_status.json.
- Lesson: a rendered sheet is not a reviewed sheet. The 44 extra moves had pictures nobody had opened, and two of them were wrong.
- Lesson: look at a wide build (TANK), a teen and a small child (LBEN): fixed elbow points fit only the build they were made on.
- Extras: same id = same person forever, so hair is never changed there. For a speaking woman read extras.status_note in la_index.json.

## Proof film (2026-12-22, helper proof)
- `longform25/proof_test` was made only from this library. Errors found and fixed: research/durable/proof.md.
- New: K.add, EMOS/check_emo, A.Rise, A.pair(over=), pair chair_grab. Changed looks: soles of chair sitters, people on beds, "surprise" face,
  second chair of hospital_room. A shot of `lastplace` rendered again can therefore differ slightly from its old picture.
- lastplace uses the moods relief, tired, worried, surprised, which do not exist: those faces are neutral. List of shots: proof_REPORT.md.
