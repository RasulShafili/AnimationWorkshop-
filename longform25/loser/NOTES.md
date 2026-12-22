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
- Ben wears the blue fight kit in c01 and c07_n1 through c07_n13 (including the scoreboard catch and reset), full blue gloves against purple Kip in c03_n7, and his hoodie in c08 and elsewhere. Krusher wears his robe only for c07_n1, then black and gold trunks. Override with outfit="fight" or "hoodie", gloves=True/False, or robe=True/False for Krusher.

## Bugs found

## Build log
- loD: Latest handoff confirmed D2–D5 complete from logs and solo review record. D6 archive passed unzip -t for all six files. Desktop placement still blocked by automatic approval review.
- loD: Continuation verified 124 strips on disk, both zero-hit logs, ffprobe and byte matches for video and prompt. Desktop copy again rejected by approval system. D6 remains open. Created and tested out/d/loser.zip for transfer.
- loD: ffprobe and full ffmpeg decode confirmed 17314 frames, -14.2 LUFS, -1.2 dBTP, zero black or freeze events. D6 six files ready under out/d/package. Desktop copy and mkdir escalation both rejected with “approval request failed”. Desktop delivery pending.
- loD: QA A 120 shots 4280 frames and B 128 shots 4430 frames both zero at stride 2. Audio 10 thump pairs, crowd bed reduced per lead, no pour cues. Premaster speech/bed/effects RMS -21.56/-39.11/-42.74 dBFS.
- loD: Render checkpoints resumed twice after SIGTERM. render6 completed the last 521 frames and verified the full sequence. Regenerated 124 strips and spot-checked revised contact frames including f8718, f9205, f15992 and final f17310. Split final motion check into c01–04 and c05–08 for command runtime.
- loD: Solo review complete through 123. Moved Mom’s glue hand out from torso, kept cropped relatives out of tight shots, widened Omar goal and timed his kick, uncrossed Krusher’s boots and locked Ben’s answer bubble right. Added precise cues for bingo, kicks, sneeze, bubble and ending.
- loD: Reviewed 083–099. Shifted bubble hold away from the bin, separated walkers and uncropped promo portraits. Near posts now painted before spectators in both arena wides. Brighter cable break and reframed cheek impact.
- loD: Reviewed 065–082. Tightened Dad egg pass, added birthday cloth to cover masked legs, moved bird clear of Ben’s eye and corrected his gaze, kept bird in same hand across dialogue. Raised dinner table to window sill and moved bubble wand off Pim’s eye. Inherited fullqa.log now confirms 248 shots zero hits before latest fixes.
- loD: Reviewed 051–064. Added bingo card, adjusted cane and wedding framing, lowered Pim with collapsing bench. Stadium lineup and net framing, Kap and Ben planted nearer the penalty spot with strike timed to release. Bench rail intentionally hides shins.
- loD: Reviewed 030–050. Prior bus passenger and palm changes need verification. Reframed night dog, adjusted frisbee return and petting, Tank cake grip and spectators in cafeteria and gym. Fixed Pim throwing from wrong hand and ripples crossing grass and trash bin. Recheck after render.
- loD: Reviewed 019–029. Closed gaps at paper fingertips, moved splash rings onto pool, shifted Ben off kitchen chair, kept key visible during lift.
- loD: Reviewed 000–018. Raised Ben in OTS, switched cake to crushed at impact, moved bird clear of faucet, tightened handoff and return, moved Mom off chair. Recheck after render. Added four original score phrases and EXACT cue overrides.
- loD: D2 prior full stride 2 had three hits. fk qa --changed --stride 1 --workers 1 cleared all 224 frames of those three (out/d/recheck.log). Rerender pending D3.
- loD: Taking over solo. Fixed tools_d/sheets.py to use filmkit zero-padded frame names and fail on missing frames. Earlier sheets could mix old and new renders.
cx: Final serial audit in out/cx/audit.txt. 69 shots, median 2.13 s, 4580 full HD frames checked at stride 1, zero hits with the scripted slide exception. Reviewed 640 px strips and native crops of the rescue grip, tap and cupcake. Both pulls hold within 0.001 px. Confirmed Ben 5 → 0 at the watch reset and 0 → 1 on the thump. Imported c01 camera and fighter animation with individually fitted spectators. Pending c02, the rematch uses the c01 backyard lead-in and a Lily close-up.
cx: Resumed with cxlo8 and cxlo9. Checked the stage-5 and stage-0 fight kit, explicitly kept the hoodie for the lake memory. Adjusted grip, palm, cube clearance, stairs, opponents after the goal, the cake and smiles. Full resolution MotionQA and image writes share one loop. Only cx_slide waives SLIDE_NO_STEPS because the script explicitly requires a skid without strides.
cx: Serial QA uses motionqa.install, begin, end and analyse on filmkit frames. Rendering via filmkit.core.render_frame avoids the CLI process pool and shared key writes. Initial strips showed the anchor in front of the news desk, cropped car grip, slow jump exit and hidden stool. Changed occlusion, camera and timing.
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

loC2: c05 kid football: players use lo_kit_c2.KID builds (1.34–1.52 m), Kap plays in a maroon kit (K2.kap_kit; his cast look is a boxer). Front-facing sitters get K2.front_rail plus K2.knees_front, or the stand wall is repainted over the legs with cover_with_set. Reason: lo_cast draws front-sit legs straight.
loC2: in the cast, back view keeps the screen-side l/r reach. Symmetric arm targets are used so the arms never cross.

loC2: c06 staging. Mom gives a BACK hug: she stands behind Ben and her forearms are drawn over his chest. Ben faces us with his arms straight out (scarecrow), so his scared face is never hidden. The Rosie and Ben dialogue (c06_r1, c06_b1) is a clean two-shot in front of the birthday table, because bubble tails crossed Mom's and Dad's faces in the family framing. The bird, feather and bubble sit on K2.open_palm and K2.index_finger overlays (the cast "palms" flag reads as a fist). In c05 Omar's kneel is framed from the thighs up, so his head drops to Ben's chest height. The kneel pose seen in full reads as standing.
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

- loC1: 2026-12-20 19:30 resumed. lo_action: HITS/THUMPS/SLOWMO fractions may be NEGATIVE = -seconds from the shot start (cuts that start on a word). lo_kit_c1.py = C1 helpers: word cue(), dog/cat/bench/kettle/hot dogs/napkin flag/limbo bar/close-up hands/sign/math pad, rewind + memory tint, THUMPW (thump fires ON the spoken word: action → (word, n, delay); thump(k, rig) + thump_cam in move()). c01 staging = Codex c07 ring geometry (Ben 1100, Krusher 1270, floor 660, scale .60); fist clock spans the whole cold open and lands .45 s into c01_n5. Rosie's watch in the cold open = x10,000,000 (same as c07 rows/inserts). Seated crowds on arena+seats: row0 only (row1 heads covered Rosie).

- loC1: 19:30-21:00 shots c01-c04 built from the lines.py comments, cut on real word cues (≈120 shots). Decisions: the party yard IS the Hendersons' yard (Lily's family next door) so the toothpaste lands in its paddling pool; c02 memories (egg race at 5, musical chairs at 10, Omar's GO BEN! sign) get a warm vignette (K1.memory_frame) and kid builds (K1.kid); the RPS / thumb-war beats are full-frame hand inserts; c03 limbo walkers pass the bar IN DEPTH (bar depth y 1165; Sticks = root_y .3 + lean .7 fold); Ben falls 'like a tree' = rigid rotation about his heels (MV.ch rot) into Kap's one-arm catch; Pim sits on a LOW bench (K1.bench seat_h .26 m, her front-sit hip) drawn per frame at (1650, 1090) on the lake so it can crack in c04_n5 (plate bench untouched); the street ripple (c04_n7) runs at 3.2 m/s (lo_fx default 9 m/s crossed the frame in .3 s) and starts with the ripple shot; wedding guests sit in profile, front row only (back-view seated read as standing and hid the couple); bride = extra in white + skirt + veil clipped off her face; Kip's nose tap = his lead glove driven to Ben's nose point. Thumps fire ON the narrator's word via K1.THUMPW (c02 n7/n11, c03 n1/n8) or after the loss (surrender, limbo bar, Kap catch, Pim's bingo). Losses with a thump but no watch insert: hot dogs, limbo, boxing (script shows the watch only at x100, x1,000, x1,000,000).
- loC1: shared kit fix: lo_kit.extra() accepts a build dict (kid builds). lo_action: negative HITS/THUMPS fractions = seconds.
- loC1: 20:30-21:10 QA round on the final strips. Fixed: c01_rosie (Rosie drawn over her neighbours), c01_screen (counter box covers the plate LIVE dot), c02_dog_sits (Ben stops 235 px right, camera 1520: dog's head clear), c03_bus_carry (arm straight up, bus on the palm), c03_tap (Ben drops his guard and leans in so Kip's glove reaches his face), c04_flick (cat on the bench drawn before Ben; pebble .06 m), c04_knit (frame includes her face instead of cutting at the chin), c04_stone (stone on the near open palm, not floating), c04_bride (looks into the lens = at you; frosting on veil, not on her eyes). Checked and kept: c02_dog_bored dog leaving (scripted), c02_dad_gently mug, c04_wedding wide (couple partly behind guests, 0.9 s, close-ups follow).
## Build progress — C1
- [x] W wiring cast.py / motionqa_cfg.py / sets.py / shots.py / lo_kit.py / lo_action.py + flag research/.lo_wired
- [x] S1 shots_c01.py cold open written (16 shots; first draft strip out/c1/c01.png checked, fixes in) — c07_n3 reuses CUTS c01_n1[0] = c01_wide
- [x] S2 shots_c02.py written (45 shots), 2 strip passes + fixes (out/c1/c02*.png); final check in Q
- [x] S3 shots_c03.py (31 shots, 2 strip passes + fixes)
- [x] S4 shots_c04.py (28 shots, 2 strip passes + fixes)
- [x] Q0 20:00 strips out/c1/qa (current code) — c01 checked by me 20:30: Rosie hidden by neighbours → drawn in front (seat_row front=); counter box moved to x 948 to cover the plate LIVE dot
- [x] Q1 c02–c04 strips QA (subagent: ~70 items, verified 21 shots myself at 640 px) + fixes (v1–v3 strips in out/c1)
- [x] R render c01–c04 serially (tools_c1/render_qa.py, frames in out/frames): 120 shots, 8508 frames at stride 1, 0 render errors; 1 hit (c02_n3_02 HEAD_EDGE after the dog fix) → camera 1565, re-rendered c02_n3: 0 hits. motionqa = 0 hits, no waivers added.
- [x] Q 640 px strips of every shot (out/c1/qa, re-checks v1–v4) checked and fixed. C1 DONE 2026-12-20 21:20. Still open, for Codex/lead: hands, level lifts and arm skin (see Requests).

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
(16:25 lead: C2 = only c05 + c06; c07/c08 belong to Codex.) Tools: tools_b/c2_proof.py (serial 640 px strips → out/c2),
tools_b/c2_qa.py (serial motion QA, no pool).
- [x] P0 read rules/kit/report cx_lo3; research/.lo_wired exists
- [x] P1 shots_c05.py (penalty final, Omar leaves) + lo_kit_c2.py helpers — strips of all 23 shots checked, fixed; motionqa 0 hits
- [x] P2 shots_c06.py (36 shots on real word cues: paper house, back-hug scarecrow, eggs → ceiling, birthday + glass bird crack, steel tent + family window + feather, lake bubbles, bubble 100 on a fingertip, TV promo)
- [x] P3 strips at 640 px of every c05 and c06 shot (2 frames each, out/c2/final_*.jpg). An independent QA subagent found about 35 issues. All HIGH and most MED are fixed and re-checked. Serial motionqa on c05 and c06 gives 59 shots, 2127 frames, 0 hits, 0 render errors. Only waiver: EDGE_CUT on c06_crack (macro of the palm).
- C2 DONE 2026-12-20. Left over (LOW, cosmetic): the c05_n7_01 scoreboard still reads 0:0. The stand banners stay lit in the dark c05_n7_02. The feather palm still reads as a dark fist. The LIVE dot on the promo overlaps the L (lo_fx).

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
cx: The c01_wide audience gave SEAT_MISSING for EXTRA6 and EXTRA8 in the c07 replay. For cx_wind I scale by (floor-seat_y)/(I.SEAT_HEIGHT*H(who)) and spread hands to ±.19. Please check the original. c08_l1 and c08_n5_01 automatically inherit c02_l1 and c02_n1 first cameras once available. Rerender those two when c02 lands.
loC2: lo_cast._leg_shape is called without sit=, so front-facing seated legs draw straight with no knee ellipse (lo_cast.py:786). C2 works around this with K2.knees_front.
cx: Please expose the cold-open punch and c02 picnic framing in CUTS/ACT. c07_n3 and c08 will import those camera beats. No shared files changed.

loC1 (for Codex/lead, lo_cast/lo_moves are not mine): (1) Ben's mitten size grows to 1.85–1.98× at stages 3–5, so clenched hands read as huge black balls/boxing gloves (c02_thump2, c02_dad_gently, c03_morning). (2) palms= draws a flat .056×.016 ellipse = a black "tray" with no fingers (c02_mom_gives, c02_hold_air). (3) lift_car / lift_bus hold the vehicle LEVEL by the front end with one hand; a one-end lift should tilt on the far wheels (c02_car_lift/keys/dad_gently, c03_bus_lift). (4) Tank/Kap/Krusher keep tan/brown skin arms while every other character, including Ben since cxlo6, has black arms. Please confirm this is intended.

## Build progress — CX (c07–c08)
- [x] cx: Inspect story, sets, kit, QA rules and word times
- [x] cx: Arena and rescue
- [x] cx: Resolution and mirror
- [x] cx: Import and verify c01 punch framing
- [ ] cx: Verify c02 camera match once shots_c02.py exists
- [x] cx: Motion QA and serial render
- [x] cx: Review strips, fix and verify
- 16:45 OWNER: stage 4–5 Ben looks FAT not strong → must look MUSCULAR (V-taper, pecs/abs, big black arms) → Codex cxlo8.
- 16:50 OWNER: Ben must not fight in the hoodie → fight outfit auto for c01/c07 ring/c03_n7 Kip boxing; Krusher robe off in ring → Codex cxlo9 (after cxlo8).
- 16:31 cxlo8 muscular stages OK (V-taper, pecs, abs, black arms); shown to owner ~/Desktop/loser_ben_ezeleli.png
- 16:35 Codex 5h limit hit (resets 18:51): cxlo8 nearly done, cxlo9 not started, cxlo7 partial (shots_c07/c08 exist). research/cx_resume_1853.sh resumes them in order; loD waits for .cx_resume_done. Helpers resume 19:00.
- 17:20 lead: audio_cfg.py written (keyword-matched CUES so all builders' actions get sound, prefix-matched BEDs); sfx_library/loser = links to ninjavalley + 9 new CC0 categories (punch, boxbell, sneeze, eggcrack, metalcreak, thump=power-gain signature, bubble, splat, squelch). loD: add EXACT entries only where the keyword match is wrong.
- 17:30 lead: gemini_thumb_prompt.txt written (A ring punch no-move x10,000,000 · B split cake-loser vs bus · C glass bird 'TOO STRONG TO HUG').
- cxlo8 complete — Ben 3–5 muscular redesign in lo_cast.py, both ben_stages sheets checked, 26 moves × 6 stages plus sitting rendered. Transition QA 0/420 hits. Film stride 12 has 56 hits and 7 render errors (shots_c05.py:235 unpacks five values into two). Ben framing c07_n6_02/n7_02/n10_03 needs shot review. No shot edits or waivers.
- 19:35 lead: C2 done (c05–c06), Codex c07–c08 done, fight outfit done (shown to owner ~/Desktop/loser_doyus_paltari.png). Review → cxlo10: bead-like stacked-ball arms on stages 4–5, shoulder over face in side view, Krusher bored face, + C2 leftovers (scoreboard 0:0, stand glow, feather fist, LIVE dot, front sitting legs). C1 (c01–c04) running on hesab2.
- cxlo10 review — Ben stages 4–5 now have continuous tapered arms, torn hoodie hems and lower profile shoulders. Front seats bend at the knee. Krusher snarls in the ring unless directed otherwise. For c05, lines.py specifies a single decisive miss but no digits, so the final board assumes Ben takes Home’s fifth penalty (4–5). Stand lettering darkens with the lamps. The c06 feather rests on four extended fingers and the LIVE dot has its own space. Full-size sheets, 300 px previews and scene proofs in out/lo_qa. Motion QA clean for c05–c06 (2,127 frames at stride 2) and cast (972 frames), plus 5,616 move samples. Extra c07–c08 pass flagged Dad cropped at right in c08_l1_01 f16673, confirmed visually and left for the shot owner. No waivers added.
- 19:45 lead: cxlo10 checked — smooth muscle arms, side shoulder clear, Krusher angry. OK.

## Build progress — loD
- [x] D0 waits cleared (cxlo5–10 inactive, .cx_resume_done) + docs read
- [x] D1 full fk render (workers 2) — done 982 s, 0 errors; 248 shots, 17314 frames all re-render (log out/loD_render.log)
- [x] D2 fk qa / motionqa = 0 hits
- [x] D3 independent strict 640 px QA of every shot (solo strips) → fixes → re-render changed shots
- [x] D4 fk audio (+ EXACT cue fixes in audio_cfg.py)
- [x] D5 fk assemble → out/final.mp4, loudness ≈ -14 LUFS, black/frozen check
- [ ] D6 package ~/Desktop/YouTube_uzun_videolar/loser
- loD: 22:xx full render 982 s 0 errors; motionqa stride 2 = 3 hits (c08_n4_02/03 Pim HEAD_EDGE, c08_l1_01 Dad EDGE_CUT). Fixed: c08 bingo cam (1075,985,4.5), wink cam (1040,935,5.2) = face close-up instead of a head peeking over the bench edge; c08 rematch skips DAD (off frame right in the inherited c02_l1 framing). QA sheets: tools_d/sheets.py (out/d/qa, 2 shots × 4 frames at 640 px from frames on disk) → 4 independent QA subagents.
- 21:45 lead: hesab3 OAuth expired mid-loD (render D1 done, D2 partial); hesab2 limited to 00:02. Remaining loD (D2–D6) handed to Codex via tools/cxrelay.sh (6 Business seats logged in: ~/.codex + seat1–6), task research/cx_loD_task.txt, log research/cxrelay_loD2.log.
- 22:10 lead: handoff before /clear — loD2 on Codex seats; next = check research/.done_loD2, independent QA subagent, show owner. Thumb prompts redone in Miko lane (also copypower/ninjavalley/heavyhouse packages: thumb_prompt_miko.txt).
- 22:35 lead: loD D2–D5 done by Codex (relay looped only because cxrelay grep matched 'usage limit' inside its own continuation text → fixed to the real ERROR line). Package copied to ~/Desktop/YouTube_uzun_videolar/loser (+ Miko thumb prompt). NEXT SESSION: independent QA (subagent, 640 px strips out/d/qa + final_sheet), listen-check audio, fix, then show owner. NOT shown to owner yet.
- 22:30 lead (new session): final.mp4 9:37, -14.2 LUFS, no black/silence; 2 Sonnet QA subagents on out/d/qa 000-061 / 062-123 running. Not shown to owner yet.

## Build progress — loE1
- [x] loE1: Read handoff and QA list. HANDS_LOW already runs in ifn/motionqa.py via autoqa.
- [x] loE1: Shared arms and vehicle contacts. loE2 use K.mv("carry_car",0,e["x"],1145,H("KRUSHER"),1,who="KRUSHER",legs=e["pose"]) after heavy_walk, then K.play_move. Camera centre on e["x"], car centre y=1145-1.39*H. Verified call present in shots_c07.
- loE1: Far axle is fixed. Projected bus wheelbase shortened for 15° tilt, car 17°. Full carry uses both palms. Keep passengers in vehicle coordinates.
- loE1: fk --shots forces those shots AND scans other changes, so use filmkit.render.batch only on selected IDs, with motionqa.begin/end at stride 1. Leave shared shotkeys to loE2.
- loE1: Use complete digits for screen and watch changes, whole lines for math. Preview and work logs under out/d/review/E1.
- [x] loE1: Shots c01–04
- loE1: 22:44 concurrent full fk render detected through changed.txt and shotkeys.json. Old and new frames mixed in c02_n3_01. Verify disk against current code before marker. First sheets 1–16 inspected, redo list out/d/review/E1/redo.
- [x] loE1: First render and 90 visual sheets inspected. Corrected Sticks and aisle CUT_JUMP and two Ben EDGE_CUT compositions. Re-run after overlapping stale full render. Fingerprint final JPEGs during second pass.
- loE1: Second pass in out/d/review/E1/final.log. Rechecked changed sheets through #62, identical strips compared against seen.md5. Overlapping full job has passed c04. Retake list E1/redo for Omar and sill alignment, run E1/check.py after retakes.
- [x] loE1: Reviewed all 90 sheets including retakes. Reframed Pim reveal, flick and wedding aftermath for feet, cat and mooring post clearance. Final stride 1 motionqa 6538 frames, zero hits. All JPEG hashes matched. Four vehicle moves, both facings, 41 samples each, max wrist error 0.000 px rounded.
- [x] loE1: Changed list and marker. out/d/review/changed_E1.txt contains 90 IDs. Assembly left to loE2.

## Build progress — loE2
- [x] Read QA B and ownership rules. Vehicle and common arm changes belong to loE1.
- [x] Local fixes A. Changed shots in out/d/review/changed_E2.txt. Used loE1 carry_car with heavy_walk and a tracking camera.
- [x] Changed render, motionqa and visual sheets B. 30 shots, 2052 frames stride 1, 0 hits (out/d/qaE2final.log). All 640 px strips inspected. Seat flag now follows the fold onto the mat, adjusted car tilt with palm targets, redrew the banner behind stairs and crowd.
- [x] Wait for research/.done_loE1_work then full render, QA and sheets C
- [x] Audio, assembly, checks and local package D
- 22:33 lead: independent QA done (out/d/review/qa_A.txt 26 items, qa_B.txt 20 items; main: HANDS_LOW everywhere, level one-end car/bus lifts, coach catch no contact, Krusher no stool, sign text). Codex loE1 (lib + c01–c04) ∥ loE2 (c05–c08, then full re-render/audio/assemble/package) via cxrelay on seat2/seat3. Next: my check of new sheets, show owner.
- loE2: Filmkit render --force overrides shot selection. Used filmkit.render.batch, two workers, for B. First 13 shots all 982 frames passed QA and sheets reviewed. Raised seated hips and eased the mat sit after first visual pass. out/d/e2b.log ran through hands before SIGTERM, remaining shots resumed in e2b2.log.
- loE2: Correction at 22:46. Session 11209 reported exit 130 but its fk --force child continued writing out/d/e2a.log. The process namespace hides it and escalation failed. Waiting for it to finish and loE1 marker before fresh --force. loE1 can use render.batch on c01–04 once the older run has passed f8507. Do not rely on disk until then.
- [x] loE2: 22:59 prior render finished (17314/17314) and marker seen. Combined clean render started in out/d/e2full.log, then fk qa, then sheets.
- loE2: 23:19 full render 937s complete. fk qa found ELBOW Omar in c08_n3_01 and 03. Added local kick balance pose and included both in changed_E2.
- loE2: 23:25 Both kicks clean at stride 1 (152 frames). Full recheck 248 shots 8710 samples 0 hits, no new waivers. Inspected all 122 changed strips (four 640 px samples per ID), including both c07 vehicle shots. Minor c03_b1_01 bubble overlap with raised flag at f4985 in loE1 scope.
- loE2: fk audio with OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MALLOC_ARENA_MAX=2 after initial allocation failure. audio_cfg.py unchanged. fk assemble, tools_d/final_sheet.py, ffprobe, ffmpeg ebur128, blackdetect and freezedetect. 1920×1080, 17,314 frames, 577.133 s, -14.2 LUFS, no black or freeze (0.5 s, -60 dB) events. Final sheet inspected. cmp matched out/final.mp4 to staged copy. No renders left running.
- [ ] loE2: Desktop delivery blocked. Sandbox read-only, escalated cp returned approval request failed. SHA-256 confirms old files still there. From longform25/loser copy only these two files when authorized by environment: cp 'out/d/package/What If You Got 10x Stronger Every Time You Lost.mp4' out/d/package/final_sheet.jpg ~/Desktop/YouTube_uzun_videolar/loser/
- 23:3x lead: OWNER watched v1 (22:27 package): 'xəta yoxdur' → APPROVED as is. loE1/loE2 Codex jobs stopped mid-way (source files may hold partial loE edits; the package mp4 is the approved v1).
