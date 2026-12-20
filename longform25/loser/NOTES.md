# loser — NOTES

Built on the shared filmkit pipeline (longform25/pipeline/filmkit, SKILL cartoon-longform "filmkit").
Film folder holds only: film.toml, lines.py, cast.py, sets.py, shots.py, audio_cfg.py, motionqa_cfg.py, vo16/, out/.

## Commands
    FK=longform25/pipeline/fk; F=longform25/loser
    $FK $F timeline fake            # draft timing before voices
    $FK $F render --fake-ok         # draft frames (incremental: only changed shots, out/changed.txt)
    $FK $F timeline real            # after vo16/<line id>.wav exist
    $FK $F render && $FK $F qa --changed && $FK $F audio && $FK $F assemble   # or: $FK $F all

## Facts / design choices

## Bugs found

## Build log
cx: Serial QA uses motionqa.install, begin, end and analyse on filmkit frames. Rendering via filmkit.render.frames_to avoids the CLI process pool and shared key writes. Initial strips showed the anchor in front of the news desk, cropped car grip, slow jump exit and hidden stool. Changed occlusion, camera and timing.
cx: Using real word cues and separate out/cx QA. The c01 and c02 modules are absent at start. I will import their beats when available and keep standalone staging for interim renders.
Codex: Cast review complete. Sticks has a flat-top and raised red headband, only Ben has curls. Mom is 1.68 m in a rust cardigan, Dad 1.83 m with rounder belly. Kap has a short crest and shaped arms, Tank softer arms, anchor a swept quiff. Krusher defaults to fight gear. Set robe=True in draw or pose for his hood-down entrance. Full-size review in out/lo_qa/line0–5, face_NAME, views_NAME, silhouettes.png (16 mains in lineup order) and krusher_robe.png. Serial check.py qa passed at 1500000 KB.
- 2026-12-20 14:30 Claude: script v2 Miko style (2nd person, cold open, prophecy, no hook questions; 1,378 w). Narrator = ERIC (owner pick). VO via voices_eleven.py. Codex cast K1–K3 done; review fixes sent (Sticks hair≠Ben, Krusher muscles + robe, Mom adult, Dad belly, Kap arms, silhouette sheet). Helpers: loA sets (hesab2), loB FX kit (hesab3); research/lo_chain.sh then runs timeline → loC1 (wiring + shots c01–c04) ∥ loC2 (shots c05–c08) → loD (render, QA, audio, package ~/Desktop/YouTube_uzun_videolar/loser).
- 2026-12-20 Claude: script v1 (lines.py) 1,344 w ≈ 9:18, check_script 0 FAIL. Topic lane from Miko's martial-arts film, story fully ours (owner: keep our style, don't copy scenes; 'surprise me with scenes'). Rule: each loss x10, one win resets; counter = Rosie's orange calculator watch (NO bars over heads). Heart object = Mom's glass bird. Codex job research/cx_lo1 builds BODY BUILDS + cast + moves (lo_cast.py/lo_moves.py). ElevenLabs: 12.5k chars left, script ≈ 8.4k.
Codex: Local build-aware rig in lo_cast.py, world heights in metres at learnall scale. Separate K1–K3 proof renders in out/lo_qa. No story or shared engine edits.
Codex: Use lo_cast.draw(c, who, x, floor, pose, t, scale). BUILD presets take metre heights and normalized widths. BODY holds individual variants. Pass build= with a preset name or dict. PIM, COACH and ANCHOR_M map to Granny Pim, Coach Ray and NEWS. Rosie has an orange calculator watch. Set pose watch to a display string or False for separate art.
Codex: lo_moves.MOVES[name](t,x,y,h,d) takes seconds, floor, main actor height and ±1 facing. Call lo_moves.play(c,m,rigs,t). For arm_wrestle_win and arm_wrestle_lose, x is table centre, h is Ben height. Ben sits on the stool and Lily stands on a riser. For cane_trip use Pim height. Lockers includes Tank by default. Lifts include the vehicle and hold at the front chassis after 1.29 seconds.
Codex: out/lo_qa/line0–5 are the full-scale lineup pages. views_NAME shows five facings and face_NAME shows expressions. Move strips show both directions. Also see walk_NAME, run_NAME and lift_bus_wide / lift_car_wide. first.png is the retained preliminary sketch.
Codex: Reviewed the move strips against the owner checklist. Fixed trouser overlap on sneakers, low hands, phone elbow, locker contact and get-up. QA covers these standalone clips, with watch values, final sets, staging, camera and shot timing left to the film lead.
Codex: Serial Motion QA via out/lo_qa/check.py qa, 30 fps stride 1. 2116 frames, 8372 rig samples, 10448 lid measurements, zero hits, no waivers. Checked planted ankle coordinates, elbow pads, shared clasp and vehicle grip within 1e-6 h. The final car door handle shift affects prop ink only.
- loB: 2026-12-20 FX + props kit lo_fx.py (22 sections, all per-frame from `age`/`t`, real sizes via `m` = px/m; test strips tools_b/strips.py -> out/fx/*.png, all checked full size). Decisions:
- loB: Watch = same colours as lo_cast._watch (case ff8524, LCD d6e8ba); fixed 10-cell 7-segment LCD, odometer roll right->left (one spin + diff); fmt(n) gives "x10".."x10,000,000", and "x1" for the reset (prefix keeps it readable as a multiplier). Insert = pink sleeve + glossy wrist/hand ball, watch_insert(c,W,H,age,frm,to,bg='arena'|'kitchen'|'park'|'sunset').
- loB: PLATES MUST BE "+empty" for everything lo_fx animates: fridge (kitchen), oak (school/park), wedding cake, steel tent, scoreboard cube + cables (arena), Krusher's car, pool splash area. The street ripple re-draws the plate's road/pavement strip itself (ripple_strip takes a cairo surface cut from the plate) — props standing on it must be shot layers (ripple_hop), not plate pixels.
- loB: Dad already wears reading glasses pushed up (lo_cast). egg_glasses(on='up') puts the egg on THOSE (no second pair); on='eyes' is only valid if the cast pair is suppressed (no flag in lo_cast yet — ask Codex if needed).
- loB: Draw order rules: cables(cube_tops(..)) BEFORE scoreboard(); punch_impact(layer='behind') BEFORE Ben, layer='front' (tiny flash) after; krusher_car BEFORE Krusher (car hangs behind him, his hand ball on the grip loop at (gx, gy)); steel_tent part='back' -> sitter on marks['mat_y'] -> part='front'; hair_wisps / cake_on_head / egg_glasses AFTER the character.
- loB: Contact limits for shots: fridge_door returns its lowest y (hand >= 1.0 m above the floor or the door enters the floor); krusher_car returns exact tyre bottom incl. swing (hand at 1.78 m -> ~0.2 m clearance, keep |swing| <= .05); fingertip_bubble/palm_feather sit on the hand ball top (hand radius = .035 * actor height); steel_knitting wants hands ~.4 m apart at lap/chest height (lower hands push the bar ends to the ground).
- loA: 2026-12-20 arena QA fixes: removed the ring steps + hand rail (hidden behind the right TV camera, rail read as a stray line over the crowd); added corner stools on the canvas (red = Ben, back-left; navy = Krusher, back-right) with seats `ben_stool`/`krusher_stool` + seat_floors (canvas y) + hs (back-depth size) — c07_n11 "sits down on his own stool"; floor gold sheen + aisle runner (floor was empty); arena+seats: dark boarding wall under the tiers so the front-row seats read (row 0 = against the wall, Rosie = gold seat row0_3).
- loA: the LED cube is a movable layer "cube" (incl. its cables): lo_fx draws its own cube, so shots must bake `arena+nocube` (or use bake_layers and skip "cube"). Same for driveway car / bus_stop bus: `+nocar` / `+nobus` style flags drop the layer.
- loA: oak exterior: tree = layer "tree", fallen leaf piles = layer "leaves" → `oak+notree` (plate for lo_fx.oak; marks props.oak_base + oak_scale) and `oak+bare+notree` (keeps piles). night_yard: tent = layer "tent" → `night_yard+notent` for lo_fx.steel_tent (marks stand.tent = tent spot).
- loA: MARKS check script (stand inside WALK floor, not in a block): fixed kids_back2 (stood in the paddling pool), driveway porch/lawn_l/behind_car (inside the car footprint), bus_stop curb (in the bin), main_street cake_side (in the chair row); lake dock deck added to WALK floor. Intentional off-floor stands: ring_* (arena/boxing_club use walk["ring"]), bingo caller (stage), news anchor/cohost (behind the desk), tent_lie, cam_l/cam_r (camera spots), dog_start (enters from off-frame).

- loA: A5 QA (independent full-size pass over all plates + own crops): fixed main_street edge shop signs clipped by the frame ("EAN CAFE"/"GROVE MA" → repainted "CAFE"/"MARKET"), gym pennants hidden behind the bleacher rail (smaller, left of the rail), news_desk light stands without feet (tripods) + floating CITY NEWS screen (ceiling rods), party_yard string lights crossing the bunting letters (raised) + fence balloons tied in mid-air (strings end in the bush), lake path ending in an oval cap short of the water (runs to a kerb at the bank), arena+seats snow-like dots (→ 22 four-point flashes). Kept on purpose: bus shelter white dot band = glass safety marking; moored rowboat on the lake (never animated); driveway car side-on (needed for the lift shot); hallway lockers ≈2.1 m (match Codex's locker move — do not resize without Codex); bingo back-row chairs behind front tables (correct depth order).
- loA: REPORT — sets (plates loser/assets/sets_<key>.png, sheets sets_sheet_{home,town,school,arena}.png; `lo_sets.bake(key)`, `bake_layers(key)`, `marks(key)`, `walk(key)`; flags `+no<layer>` drop a movable layer: party_yard/main_street cake, kitchen fridge, driveway car, bus_stop bus, cafeteria table, gym bar, oak tree/leaves, night_yard tent, arena cube):
  - `party_yard` — stand: wrestle, left, center, right, table_l, table_r, gifts, door, kids_back, kids_back2 · seats: picnic_l, picnic_r · tops: picnic, gifts · props: cake, cupcake
  - `party_yard+mirror` — stand: wrestle, left, center, right, table_l, table_r, gifts, door, kids_back, kids_back2 · seats: picnic_l, picnic_r · tops: picnic, gifts · props: cake, cupcake
  - `kitchen` — stand: sink, window, counter, stove, fridge, fridge_side, center, table_front, door_l · seats: chair_l, chair_r · tops: counter, table, sill · props: bird_sill, waffle, ceiling_egg · other: fridge_rect
  - `bathroom` — stand: sink, mirror_side, center, tub, left · tops: vanity · props: toothpaste, hole · other: mirror, hole
  - `bathroom+hole` — stand: sink, mirror_side, center, tub, left · tops: vanity · props: toothpaste, hole · other: mirror, hole
  - `driveway` — stand: car_side, porch, path, lawn_l, lawn_r, garage, behind_car, sidewalk · props: car, car_door · other: car_len
  - `hall` — stand: stairs_foot, door1, door2, center, front_door, left · props: handle1, handle2, rail_mid, shoe_rack
  - `hall+bent` — stand: stairs_foot, door1, door2, center, front_door, left · props: handle1, handle2, rail_mid, shoe_rack
  - `night_yard` — stand: tent, tent_lie, yard, window_look, fence · props: lantern, palm · other: window, window_family_floor, sleep
  - `night_yard+notent` — stand: tent, tent_lie, yard, window_look, fence · props: lantern, palm · other: window, window_family_floor, sleep
  - `bus_stop` — stand: shelter, stop_sign, wall, center, left, right, curb · seats: shelter_l, shelter_r · tops: wall · props: cat, bus, bus_front, bus_door
  - `bus_stop+nobus` — stand: shelter, stop_sign, wall, center, left, right, curb · seats: shelter_l, shelter_r · tops: wall · props: cat, bus, bus_front, bus_door
  - `school_front` — stand: door, steps, plaza, left, right, bus_drop · props: sign
  - `park` — stand: center, throw, dog, left, right, path, bench_front · seats: bench_l, bench_r · props: sky_exit, blanket
  - `park:night` — stand: center, throw, dog, left, right, path, bench_front · seats: bench_l, bench_r · props: sky_exit, blanket
  - `park:sunrise` — stand: center, throw, dog, left, right, path, bench_front · seats: bench_l, bench_r · props: sky_exit, blanket
  - `lake` — stand: bench_front, shore, center, left, right, dock · seats: bench_l, bench_r · props: cat, pebble_start, horizon, bubbles · other: horizon, water
  - `lake:dusk` — stand: bench_front, shore, center, left, right, dock · seats: bench_l, bench_r · props: cat, pebble_start, horizon, bubbles · other: horizon, water
  - `lake:night` — stand: bench_front, shore, center, left, right, dock · seats: bench_l, bench_r · props: cat, pebble_start, horizon, bubbles · other: horizon, water
  - `main_street` — stand: arch, groom, bride, cake_side, left, dog_start, stamp, bakery_door · seats: guest0l0, guest0l1, guest0l2, guest0r0, guest0r1, guest0r2, guest1l0, guest1l1, guest1l2, guest1r0, guest1r1, guest1r2 · tops: cake_table · props: cake
  - `shop_window:dusk` — stand: watch, left, right · seats: bench_l, bench_r · other: screen
  - `news_desk` — stand: anchor, cohost, front · seats: anchor · tops: desk · other: screen
  - `bingo_hall` — stand: aisle, front, caller, left · seats: t1030_0l, t1030_0r, t1030_1l, t1030_1r, t1180_0l, t1180_0r, t1180_1l, t1180_1r, t1180_2l, t1180_2r · tops: table1030_0, table1030_1, table1180_0, table1180_1, table1180_2 · props: board, cage · other: stage_top, stage_front
  - `cafeteria` — stand: left, front_l, right, counter, judge, crowd_l, crowd_r · seats: contest_l, contest_r · tops: contest · props: plate_l, plate_r, napkins · other: occluders
  - `gym` — stand: limbo_left, limbo, limbo_right, center, bleachers, left · seats: bleach_1, bleach_2 · props: bar, bar_end_l, bar_end_r
  - `boxing_club` — stand: ring_l, ring_r, ring_c, floor_l, bench_front, steps · seats: bench_l, bench_r · other: ring
  - `hallway` — stand: locker_slam, lockers, door, window, center, left, right, tank_push · other: window, lockers_x0, lockers_h, lockers_n
  - `hallway+bare` — stand: locker_slam, lockers, door, window, center, left, right, tank_push · other: window, lockers_x0, lockers_h, lockers_n
  - `oak` — stand: under_tree, center, path, school_door, left, right, bench_front · seats: bench_l, bench_r · props: crown, crown_rx, crown_ry, school_door, oak_base · other: oak_scale
  - `oak+bare` — stand: under_tree, center, path, school_door, left, right, bench_front · seats: bench_l, bench_r · props: crown, crown_rx, crown_ry, school_door, oak_base · other: oak_scale
  - `oak+notree` — stand: under_tree, center, path, school_door, left, right, bench_front · seats: bench_l, bench_r · props: crown, crown_rx, crown_ry, school_door, oak_base · other: oak_scale
  - `egg_race` — stand: lane1_start, lane2_start, lane3_start, lane4_start, lane1_finish, lane2_finish, lane3_finish, lane4_finish, table · props: finish_x, start_x · other: lanes, start_x, finish_x
  - `musical_chairs` — stand: circle_back, circle_front, left, right · seats: chair0, chair1, chair2, chair3, chair4 · props: boombox
  - `stadium` — stand: spot, spot_run, keeper, goal_l, goal_r, mid_l, mid_r · seats: rosie, rosie_l, rosie_r · props: ball_spot, goal_top, floodlights, scoreboard · other: goal_mouth
  - `stadium:night` — stand: spot, spot_run, keeper, goal_l, goal_r, mid_l, mid_r · seats: rosie, rosie_l, rosie_r · props: ball_spot, goal_top, floodlights, scoreboard · other: goal_mouth
  - `stadium:night+dark` — stand: spot, spot_run, keeper, goal_l, goal_r, mid_l, mid_r · seats: rosie, rosie_l, rosie_r · props: ball_spot, goal_top, floodlights, scoreboard · other: goal_mouth
  - `stadium:night+bench` — stand: touchline, coach, left, right · seats: bench0, bench1, bench2, bench3, bench4, bench5
  - `stadium+bench` — stand: touchline, coach, left, right · seats: bench0, bench1, bench2, bench3, bench4, bench5
  - `arena` — stand: ring_l, ring_r, ring_c, ropes_front, cam_l, cam_r, aisle, front_row_l, front_row_r · seats: front0_0, front0_1, front0_2, front0_3, front0_4, front0_5, front0_6, front0_7, front0_8, front0_9, front0_10, front0_11, front1_0, front1_1, front1_2, front1_3, front1_4, front1_5, front1_6, front1_7, front1_8, front1_9, krusher_stool, ben_stool · props: cube, cube_screen, krusher_stool, ben_stool · other: ring, rosie_seat
  - `arena+cracked` — stand: ring_l, ring_r, ring_c, ropes_front, cam_l, cam_r, aisle, front_row_l, front_row_r · seats: front0_0, front0_1, front0_2, front0_3, front0_4, front0_5, front0_6, front0_7, front0_8, front0_9, front0_10, front0_11, front1_0, front1_1, front1_2, front1_3, front1_4, front1_5, front1_6, front1_7, front1_8, front1_9, krusher_stool, ben_stool · props: cube, cube_screen, krusher_stool, ben_stool · other: ring, rosie_seat
  - `arena+seats` — stand: aisle_l, aisle_r · seats: row0_0, row0_1, row0_2, row0_3, row0_4, row0_5, row0_6, row0_7, row0_8, row0_9, row0_10, row0_11, row0_12, row0_13, row0_14, row0_15, row0_16, row1_0, row1_1, row1_2, row1_3, row1_4, row1_5, row1_6, row1_7, row1_8, row1_9, row1_10, row1_11, row1_12, row1_13 · other: rosie_seat
- loC1: 2026-12-20 WIRING done (flag research/.lo_wired). cast.py = lo_cast + runtime override KIP 1.16 m (kid-small) / KAP 1.98 m (muscular) — lo_cast had Kip 1.44 / Kap 1.37 (the script needs the SMALLER twin Kip and his GIANT brother; lo_cast.py itself untouched). motionqa_cfg: LEADS (all named cast, no EXTRA/REF), HEIGHTS = per-build px, ELBOW_BACKWARD, HEAD_EDGE, AIR/WAIVE collected from shots. sets.py = thin lo_sets adapter (flags `+no<layer>` parsed by lo_sets). shots.py = learnall registry (shots_c01..c08 CUTS/ACT/AIR/WAIVE/INSERTS/NO_NEAR, overlay, move). film.toml: workers=1, bubble_avoid, title.
- loC1: SHARED KIT for C1+C2 = lo_kit.py (copy of la_kit patterns): Ctx (k.u/k.p, k.lu/k.lp, k.su slow-mo), B(), act(), extra(k,i,…) in 6 builds, crowd(…, flinch/cheer/phones), walk_to/walk_from (foot-locked), play_move/mv (lo_moves), seated()/sit_at(stage seat)/sit_front(), sc_at(stage,y) = hs_at/430 (true metre heights: draw(scale) keeps Krusher 2.10 m, Mom 1.68 m …), hp(who,stage,y), grade (night .30, arena .16, stadium night .20), near(), paint_layer(stage, layer, dx, dy), cover_with_set, set_picture, no_rec, text, THUMP: thump(k, rig, i) + rattle(k, prop, src) driven by lo_action.THUMPS[action] (camera bump automatic), impact()/fx_camera/fx_overlay driven by lo_action.HITS, SLOWMO. Each shots module does `AX.HITS.update({...}); AX.THUMPS.update({...})`.

## Build progress — Codex cast
- [x] K1 Build rig
- [x] K2 Cast and lineup
- [x] K3 Moves and QA

## Build progress — loA sets
- [x] A0 core lo_sets.py (bake/layers/MARKS/WALK, filmkit adapter in sets.py left to lead) 
- [x] A1 home: backyard_party(+mirror), kitchen, bathroom(+hole), driveway(+car layer), hall(+bent), backyard_night
- [x] A2 town: bus_stop(+bus layer), school_front, park_lawn(day/night/sunrise), lake(day/dusk/night), main_street(wedding), shop_window, news_desk, bingo_hall
- [x] A3 school: cafeteria, gym, boxing_club, hallway(+bare), oak(+bare), egg_race, musical_chairs
- [x] A4 arena: stadium(day/night/+dark/+bench), arena(night, cube layer, +cracked, +seats) — full-size QA + fixes done
- [x] A5 full-size QA of every plate + sheets + report

## Build progress — loB fx+props
- [x] B0 lo_fx.py core helpers + palette
- [x] B1 watch (wrist + insert, digit roll), thump + rattle
- [x] B2 home FX: toothpaste jet/hole/splash, fridge door, eggs (burst/ceiling/glasses), handles/spoons, glass bird
- [x] B3 outdoor FX: frisbee, sneeze+oak+leaves, skipping stone + tap, steel knitting, bubbles (+pop, fingertip), feather, steel tent, bingo
- [x] B4 town FX: street ripple + hops, wedding cake flight + splat
- [x] B5 arena FX: scoreboard cube + cables + fall streaks + dust, crowd flashes, lower third + WATCHING counter, Krusher car carry, punch impact
- [x] B6 test strips out/fx/*.png checked full size, fixes, report

## Build progress — C1
- [x] W wiring cast.py / motionqa_cfg.py / sets.py / shots.py / lo_kit.py / lo_action.py + flag research/.lo_wired
- [ ] S1 shots_c01.py cold open (arena punch framing reusable: shots_c01.ARENA_CAM / arena_punch)
- [ ] S2 shots_c02.py
- [ ] S3 shots_c03.py
- [ ] S4 shots_c04.py
- [ ] R render c01–c04 (workers 1), motionqa 0 hits
- [ ] Q 640 px strips of EVERY shot checked, fixes

## Hook questions — where each is answered
Hook v3 (Miko style, owner 2026-12-20): no spoken questions — the loops are the cold open and the prophecy.
| Q | asked | answered | % of film |
|---|---|---|---|
| Cold open: the punch 40 million watch — how did you get there? | `c01_n1` | `c07_n3` ("And that's how you got here.") | ~77 % |
| Granny cliffhanger: the one person who isn't impressed | `c03_n10` | `c04_n4` (same secret, strongest alive) | ~38 % |
| Prophecy: you might have to win, and winning costs everything | `c01_n5` | `c07_n12` (first win, ten million → one) | ~89 % |
- 15:12 independent QA of cast+FX: 15 issues (Mom≈Ben height, car carry, punch dir, knitting HANDS_LOW, tent not seated…) → Codex cxlo3; lo_chain now also waits for cxlo3. VO whisper check: 104/104 OK. Runtime 9:37.

- 2026-12-20 Codex cast and FX QA pass. Silhouettes at 0.55 scale measure Ben 196 px, Mom 233, Dad 253 and Krusher 292. Use lo_fx.car_pose, punch_pose, knitting_pose and mat_pose, and pass head_glasses=False for Dad with egg_glasses(on="eyes"). Cast and move motionqa plus eight FX pose tests passed without waivers.

## Build progress — C2
- [ ] P0 read rules/kit/report cx_lo3; wait for research/.lo_wired
- [ ] P1 shots_c05.py (penalty final, Omar leaves) + lo_kit_c2.py helpers
- [ ] P2 shots_c06.py (paper house, scarecrow hug, eggs, glass bird crack, steel tent + feather, bubbles, TV promo)
- [ ] P3 shots_c07.py (news, car carry, cold-open reuse, cube fall/catch, Omar rescue, tap, watch 10,000,000 → 1)
- [ ] P4 shots_c08.py (glue bird, hug, rematch, bingo, mirror cupcake, thump x10)
- [ ] P5 render c05–c08 (workers 1), motionqa 0 hits
- [ ] P6 640 px strips of EVERY shot, fixes, re-check

- 2026-12-20 FX follow-up. Raised car grip (minimum tyre gap 0.46 m over ±0.10 rad), guarded punch (impact hand r for d=1, l for d=-1), clean settled watch and arena digits. Both directions passed motion QA.
- 15:21 Codex round 2 OK (car lifted 0.46 m, real punch pose, clean LCD digits) — reviewed by me. C1+C2 running on hesab3 (hesab2 limited to 19:00).
- 15:40 owner: lineup OK, but rivals must look more powerful and Ben should change body form like ninjavalley (different figures) → Codex cxlo5 (6 auto stages + reset, rival power poses/FX). loD waits for cxlo5.

## Ben and rival power pass · 2026-12-20

`lo_kit.Ctx` calls `lo_cast.set_ben_shot` once per frame. The stage follows the line across cuts, including dialogue. Filmkit's absolute word timings trigger changes within lines. Drafts without word timings use the percentages below. A direct draw accepts `stage=0..5` (highest priority), `line_id=` or `shot_id=` (end of line). The default outside a shot is 0. Ben's head radius, scale, hoodie colour and floor reference stay fixed. The slight height gain comes from posture and standing head position.

| Story beat | Counter | Stage |
|---|---|---|
| c01 cold open | climax | 5 |
| c02 through n7 | ×1 | 0 |
| c02_n8 toothpaste through r1 | ×10 | 1 |
| c02_n10 fridge through r2 | ×100 | 2 |
| c02_n11 “Thump” (35%) through Dad and n12 | ×1,000 | 3 |
| c03_n1 “Thump” (88%) through bus and frisbee | ×10,000 to ×100,000 | 4 |
| c03_n8 “Thump” (39%) through c07_n11 and the win | ×1,000,000 to ×10,000,000 | 5 |
| c07_n12 “one” (85%) through c08_n5 | ×1 | 0 |
| c08_n6 “thump” (46%) onward | ×10 | 1 |

Use `aura=True` for gold at stage 5 or red on rivals. Krusher defaults to the robe, with `robe=False` for the shorter fight outfit. The new `lo_moves.MOVES` entries are `heavy_walk`, `knuckle_crack`, `roar`, `stomp`, `flex` and `dash`. Pass `fx=True` for stomp cracks or a flex ring. Heavy walk dust and dash trails can be disabled with `fx=False`. No shot choreography was replaced.

Reviewed full-size sheets in `out/lo_qa` including the 300 px strip and seated grip check. MotionQA at 30 fps, stride 1, both directions, no waivers gave 13,800 move frames and 780 turn samples with zero hits. The audit also checks planted feet, elbow pads and grip coordinates. 25 line, cut and word-boundary assertions passed. Reproduce from the film folder with `ulimit -v 1500000` before every Python command, then `PYTHONPATH=.:out/lo_qa python3 -c 'import power; power.mapping(); power.sheets(); power.seats(); power.audit()'` and `PYTHONPATH=.:out/lo_qa python3 -c 'import power; power.views()'` in separate processes.

Filmkit QA covered 172 registered shots including placeholders. The initial stride-2 run (`out/lo_qa/film_motionqa.txt`) flagged Ben's seated height. Fixed and reran c05_n1_03 at stride 1, all 73 frames clean. Remaining shot-owner findings in the inspected c05 revision, with no waivers added here:
- c05_o1_01 failed on 38 sampled frames. `acting.hand_on_shoulder` returns one pose dictionary and `c05_omar_aim` unpacks two.
- c05_n3_02 reported three missing seat contacts for Rosie and two extras. c05_n4_01 moved Ben 50 px without a gait.
- c05_n7_01 reported low hands for Omar and c05_o2_01 flipped his bubble.

The full cast harness also passed 2,668 frames and 8,924 rig samples at stride 1 after preserving the authored run pitch. Results are in `out/lo_qa/power_cast/summary.txt`. Reproduce after the same memory limit with `PYTHONPATH=.:out/lo_qa python3 -c 'import power,check; check.out/= "power_cast"; check.qa()'`. Filmkit checks used `../pipeline/fk . qa --out out/lo_qa/film_motionqa` and `../pipeline/fk . qa --workers 1 --stride 1 --shots c05_n1_03 --out out/lo_qa/seat_motionqa`.
- 16:25 my review of ben_stages/rivals_power: tan forearms+black hands=gloves, stage-0 hood=helmet, Krusher aura clipped by box, Kip HANDS_LOW, Kap ring=hula hoop → cxlo6. Both helpers limited to 19:00 → Codex (cxlo7, after cxlo6) builds shots c07–c08; C2 now c05–c06 only.
- 2026-12-20 · Matched Ben’s exposed arms to his glossy black head, pulled the hood behind his curls, softened aura edges, raised Kip’s guard and split Kap’s flex into expanding arcs. Reviewed both sheets full size. All 180 aura boundary tests passed and MotionQA found zero hits across 13,800 move frames, 2,668 cast frames and 780 turn samples.
- 16:40 cxlo6 OK (black forearms, hood back, aura smooth, Kip guard, flex arcs) — reviewed. Sheet shown to owner: ~/Desktop/loser_ben_ve_reqibler.png

## Requests for C1
cx: Please expose the cold-open punch and c02 picnic framing in CUTS/ACT. c07_n3 and c08 will import those camera beats. No shared files changed.

## Build progress — CX (c07–c08)
- [x] cx: Inspect story, sets, kit, QA rules and word times
- [x] cx: Arena and rescue
- [x] cx: Resolution and mirror
- [ ] cx: Match C1 framing
- [ ] cx: Motion QA and serial render
- [ ] cx: Review strips, fix and verify
- 16:45 OWNER: stage 4–5 Ben looks FAT not strong → must look MUSCULAR (V-taper, pecs/abs, big black arms) → Codex cxlo8.
- 16:50 OWNER: Ben must not fight in the hoodie → fight outfit auto for c01/c07 ring/c03_n7 Kip boxing; Krusher robe off in ring → Codex cxlo9 (after cxlo8).
- 16:31 cxlo8 muscular stages OK (V-taper, pecs, abs, black arms); shown to owner ~/Desktop/loser_ben_ezeleli.png
- 16:35 Codex 5h limit hit (resets 18:51): cxlo8 nearly done, cxlo9 not started, cxlo7 partial (shots_c07/c08 exist). research/cx_resume_1853.sh resumes them in order; loD waits for .cx_resume_done. Helpers resume 19:00.
- 17:20 lead: audio_cfg.py written (keyword-matched CUES so all builders' actions get sound, prefix-matched BEDs); sfx_library/loser = links to ninjavalley + 9 new CC0 categories (punch, boxbell, sneeze, eggcrack, metalcreak, thump=power-gain signature, bubble, splat, squelch). loD: add EXACT entries only where the keyword match is wrong.
- 17:30 lead: gemini_thumb_prompt.txt written (A ring punch no-move x10,000,000 · B split cake-loser vs bus · C glass bird 'TOO STRONG TO HUG').
