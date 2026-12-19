# learnall — "What If You Could Learn Anything Instantly?" — script notes (v2 2026-12-19; v1 = lines_v1.py)

**Count (v2):** 120 lines, 1,439 words, est. 10:01 (check_script.py). Dialogue 14 % of words.
Gate: `python3 longform25/story/check_script.py longform25/learnall` → **0 FAIL, 6 WARN** (5 "fact-card?" = the
skill-bar percentages, story objects; 1 list-of-3 in the parkour line, kept for rhythm).
v2 changes: Maya only a friend (red-ears/crush lines cut); 6 action beats: c02 parkour after the cat (`c02_n10a/b`),
c03 karate catch of Kyle's kick (`c03_n3a–c`), c03 gym rope catch (`c03_n3d/e`), c03 cube behind the back + 7 balls
(`c03_n8a`), c05 crashing news drone landed on his palm (`c05_n6a/b`). New extras: KYLE (no lines), FRESHMAN, DRONE. Research: `research/topics_next.md` §3.

## Structure (word-% → time)
| ch | beat | starts |
|---|---|---|
| c01 | HOOK: blindfolded concerto, bar "PIANO 100%", Mrs. Kim's glasses slide; 5 questions; premise `c01_n4` (0:15); promise `c01_n7` | 0 % |
| c02 | "Two weeks earlier" — HOUSE: failed lesson, Dad's unfinished page planted (`c02_n3`), Dad's Sunday call ignored, cookbook = first bar, plumbing, 12 bars + the grey one; Omar refuses (`c02_o1`) | 7 % / 0:39 |
| c03 | SCHOOL: every textbook, maths teacher, half-court, chess; 50 bars; Maya's slow guitar ("slower, but it's mine"); "Then it gets bigger." → closes the c01 recital loop | 22 % / 2:04 |
| c04 | CITY / TURN: Young Pianist Prize — Ben copies Lily, she loses the scholarship (stranger harm); Omar's soccer spot (friend wave) | 36 % / 3:13 |
| c05 | River: the boy who couldn't swim saves a girl (30 M views) → WORLD: hospitals, airlines, 900 bars; Planet Genius invite; Ben deletes Dad's text | 47 % / 4:14 |
| c06 | Family wave: Rosie's bike ("I want it with you"); Dad's page gives no bar; Mom tells the recital story; empty bar gets its name DAD (low point) | 58 % / 5:15 |
| c07 | CLIMAX: Planet Genius, 2 billion live; Dad in row 3 (Rosie emailed him); blindfold down, Dad's song with wrong notes; page ends; Rosie drags Dad on stage; four hands; DAD 1 % | 73 % / 6:32 |
| c08 | "Now…" resolution: Lily, Omar, Rosie's bike, Maya's guitar, Sunday calls; MIRROR: no blindfold, wrong notes, DAD 3 %, everybody claps; final question | 89 % / 8:01 |

Decisive line: `c07_b2` BEN "Dad? I can't finish it." (83 %, gives up the perfect show / admits he can't). Sibling completes the act:
`c07_n9` Rosie drags Dad onto the stage (she also rescued the page from the bin, `c07_n5`, and emailed Dad, `c07_r1`).
Heart object: Dad's page "PART 2 WHEN YOU'RE READY" `c02_n3`/`c02_n4` → `c06_n2` (no chime) → `c06_b2` bin → `c07_n5` → `c08_n5` framed + PART 3.
Mirror: `c01` blindfold, perfect, "PIANO 100%" → `c08_n6`–`c08_n7` no blindfold, wrong notes, "DAD 3%", everybody claps.
Callbacks: empty third-row seat (c01 → c03_n10 → c07_n3), Omar "bad at stuff / funny", Maya "it's mine / yours",
Rosie's bike, Dad's unfinished swim lessons ↔ unfinished song, "four seconds", Omar's saved seat → Omar clapping hardest.

## Hook questions — where each is answered
| Q | asked | answered | % of film |
|---|---|---|---|
| Q4 Why won't he answer his dad? | `c01_n5` | `c06_n9` (Dad would ask about the kite he burned; he lied) | 68 % |
| Q1 Why is Ben eating breakfast on the roof, with wings? | `c01_n1` | `c06_n10` (hiding from everyone; the hook shot returns) | 70 % |
| Q3 Who was on the bus that almost fell into the river? | `c01_n3` | `c07_n2` (Rosie) | 77 % |
| Promise: the whole city will watch Ben lose every power, live | `c01_n6` | `c07_n6` | 82 % |
| Q2 Why is one bar always empty? | `c01_n2` | `c07_n13` (its name is DAD; it can only be built) | 89 % |

Loop chain: kite plant c02 → burned c06 (opens Q4) · Q4 closes into the hook shot (Q1) · Q1 closes as the storm/bus opens ·
bus loop closes when Rosie clips the hook · Q2 closes last, then the mirror.

## Build notes
- Skill-bar UI = house signature for this film: glowing bars stacked over Ben's head (red/blue/gold), label + %, soft chime on fill,
  small total counter: 1 → 12 → 50 → 900. The grey empty bar is ALWAYS at the end of the stack, no label until `c06_n6`.
- Bar readings in order: PIANO 100 % (c01) · COOKING · PLUMBING · 12 · 50 · PIANO (Lily) · SOCCER · SWIM · 900 · DAD 0 → 1 % → 3 %.
- Flash-forwards in c01 (river ring, phone DECLINE, Lily + trophy, TV stage) must reuse the later painters exactly.
- Sets: living room + Dad's upright piano, kitchen, classroom, gym, music room, school hallway, soccer field, city concert hall
  (stage + backstage hallway), river pier + lifeguard sign, pool (flashback), park path, TV studio "PLANET GENIUS", Dad's city flat.
- New side characters: MRS. KIM, LILY (red bow), COACH, HOST (silver suit), NEWS, little girl in yellow raincoat, her mom.
- Maya = a friend only (curious, filming, guitar lessons); no crush/blush/red ears (owner 2026-12-19). Dad never a villain: divorce, not abandonment.
- Hero lines ≤5 words until the climax (`c07_b1` "I don't know this one." is the first 5-word turn).
- Kid-safety: river rescue shows the girl fine at once; surgeon = training dummy only.

## Open points for the owner
- Length est. 8:58 (heavyhouse est. similar) — trim c02/c06 by ~80 words if 8:00 is wanted.
- Ages 12 / 9 (skill rule 10–13); heavyhouse used 17 — change if the cast should stay teenage.
- Claude 2026-12-17: ages set to house cast (Ben/Omar/Maya 17, Rosie 14), not the skill's 10-13.

## Build progress (part A — script/skeleton/VO/sets/FX; part B = cast rig/moves in la_cast.py + la_moves.py)
- [x] A0 script polish v2 (lines_v1.py saved; more action beats, Maya = friend; check_script 0 FAIL; hook table updated)
- [x] A1 filmkit skeleton (newfilm.sh la_tmp → moved in; film.toml workers=2, no short)
- [x] A2 VO ElevenLabs (voices_eleven.py; ≤ 11k chars; whisper sample; fk timeline real)
- [x] A3 sets (la_sets.py + sets.py; WALK polygons; sheets assets/sets_*.png checked full size)
- [ ] A4 skill-bar FX kit la_fx.py + test strip

## Build progress — part B (cast + moves; Claude helper B, 2026-12-19)
- [x] B1 la_cast.py — 18 characters (BEN ROSIE OMAR MAYA MOM DAD KIM LILY COACH HOST KYLE FRESHMAN GIRL GIRL_MOM TEACHER
      PILOT ANCHOR_M ANCHOR_F) + extra(i); face sheets out/la_cast/faces_<WHO>.png (5 facings × 11 emotions), lineup.png
- [ ] B2 la_moves.py + tools_b/test_moves.py (strips out/moves/, both facings, motionqa 0 ELBOW_BACKWARD / LID_OFFSET)

## Build log — part B
- B1: la_cast copies the ninjavalley rig fixes (elbow limiter = ben_body._limit_elbow as ifnlib.ELBOW_FIX; lids,
  glasses, blindfold placed with ifnlib.eye_geom + motionqa.lid; far arm reaching forward redrawn in front of the torso;
  rig["arms"] recorded for contact checks). New emos "focused" / "confident" (lids), pose keys blindfold (0..1),
  glasses_dy (Kim's glasses slide down the nose). Speaker map SPEAKS_AS = {KIM: "MRS. KIM", ANCHOR_*: "NEWS"}.
- B1 decisions: Mom 1.68 m, Dad 1.83, Kim 1.55, Lily 1.50, Kyle 1.86, freshman 1.45, girl 1.08. Blindfold = dark red satin
  (black vanished on the black head). Glasses frames gold/tortoise (black frames were invisible). Body overlays clipped to
  the torso (Dad's pocket and Kyle's K floated beside the body in profile). Kyle's hair darker + lower (read as a gold crown).
  News anchor drawn in two versions: part A uses ANCHOR_M or ANCHOR_F to MATCH THE NEWS VOICE GENDER.
  learnall/cast.py (skeleton stub) and motionqa_cfg.py are not touched by B: wire them to la_cast when shots are built
  (LEADS = la_cast.LEADS, HEIGHTS = la_cast.HEIGHT, ELBOW_BACKWARD = True).

## Build log
- Codex fix4: Zoo follow-up in shots_c06.py and la_sets_city.py. One curl encloses the keeper waist clear of the fence. Single-worker tools_c/zoo_check.py traced all 609 frames across c06_n6, n7, n7b. 219 default only, 100 curl only, 290 ditch without elephant. fk qa --changed --workers 1 --stride 1 clean. Reviewed keeper_all.jpg and updated c06_n7_01.jpg from the decoded master, original saved as c06_n7_01_before.jpg. tools_c/zoo_finish.sh replaced only the zoo video between keyframes via FFmpeg. Identical audio hashes and timing, 566.485 s, -14.22 LUFS, -0.99 dBTP. Both out/fix4_package files match via cmp.
- Codex fix4: Captured originals in research/cx_cp4. Removed baked storm rain and added timed depth layers, including the TV views. Reframed train race and wave. Replaced the second pet shape with one color-changing chameleon and the extra trunk with one articulated keeper lift. Matched one sharp bench to both sitters and moved the wing landing beside it. Dad answers outside the open pickup door. Preserved the packaged master as out/fix4_original.mp4 for exact AAC reuse.
- Codex fix4: The initial fk render --force --shots ran all 189 shots and continued after interruption, briefly overlapping other jobs. Inspection caught overwritten frames before packaging. After it exited, tools_c/fix4.py render ran the explicit 58-shot list with Filmkit render.batch, two workers and fresh byte comparisons of every midpoint. out/changed.txt lists 5,211 frames. Pinned c07_b2_01 and c07_d1_01 bubbles left after two flips. fk qa --changed --workers 2 --stride 1 on this code returned 0 hits with no new waivers. Reviewed eight native comparison strips, landing, lift, and six grids in research/cx_cp4. The 45 consecutive full-screen rain samples passed the position check.
- Codex fix4: Final rerun fk qa --changed --workers 2 --stride 1 clean (58 shots, 5211 frames, 0 hits, 0 errors). tools_c/fix4_finish.sh assembled with FFmpeg and compared all AAC packet hashes, PTS, DTS and durations via ffprobe. 16994 video frames, 566.485 s, -14.2 LUFS, -1.0 dBTP, no blackdetect or 3 s freeze hits. Inspected 1600x720 sheet. Package destination mounted read-only and escalation requests failed. Verified both named replacements under out/fix4_package with cmp. Desktop package still original.
Codex: MOVE FIXES after independent strip review. Supersedes the earlier red truck note. Giant uses the same 5.30 × 1.84 m orange pickup as zoo+ditch, supported under the bed at fixed points. The move begins with the pickup already cradled low. Use truck=False in the ditch plate and people=False on giant_lift if supplying separate extras. Ben is 3× his normal height. Omar and Maya are normal size.
Codex: Use phone (call), phone_decline (thumb crosses to red and screen goes dark) or dad_answer (Dad raises handset immediately). The camera side of the case appears once at the ear. Phone screen text still belongs to the dedicated insert. The new underwater_dog move is underwater_swim(...,dog=True). The near arm secures the puppy while the other strokes. Surface swim takes y at water level. For bus_roof, y is roof contact and draw_bus=False lets the shot supply the full bus. For roof_plain and sit_eating_cereal use the same school_roof:sunrise plate, scaled to 359 px per Ben height, with an extended facade. Use draw_roof=False with a separate plate and align the hip to the parapet at y − .27 h.
Codex: Reworked run and speed_run, glide and landing, swim strokes and kicks, gill and fin placement, kid cradle, chest-height hug entry, dangling cereal poses and roof scramble. la_cast.py handles face and hair counter-rotation and anatomy shared by gill moves. tools_b/test_moves.py follows travel and frames full vehicles. Preview backgrounds outside the roof are isolated test environments. Existing piano-era moves left alone.
Codex: Inspected all 32 targeted strips at 1024 × 288, both facings, and close-ups of phone, calf and neck, swimming, puppy, cradle and crawl. Automated OK only covers the recorded checks. Ran serially in learnall with `ulimit -v 2500000; python3 tools_b/test_moves.py --both --novideo phone phone_decline dad_answer run speed_run underwater_swim underwater_dog swim catch_kid giant_lift transform_gills flight dad_hug sit_eating_cereal roof_plain bus_roof` and `ulimit -v 2500000; python3 tools_b/test_moves.py --powers --both --novideo`. Targeted report_partial.txt 32/32 including surface swim. Overlapping report_powers.txt 78/78. No waivers. Inline checks verified strip integrity, 14 airborne run frames and 15 sprint frames per facing, 66° sustained flight, fixed lift grip span and stationary bus hand contacts. Final staging and transitions remain shot work.
Codex: A3 completed for What If You Could Copy Any Power? The stage index below supersedes the piano plan. The skeleton room remains available. Only active POWERS plates are on the sheets. Single-process render, 1590 px sheets, 2400 × 1350 plates. Commands from learnall were `ulimit -v 2500000; python3 la_sets.py home school town city`, with group reruns, `ulimit -v 2500000; python3 tools_b/test_forms.py` and `ulimit -v 2500000; python3 tools_b/test_moves.py --powers --both --novideo`.
Codex: Reviewed each master at full size plus forms and strip. Fire and Final have mouth glow and hand embers. Speed dust is grey-tan with soft edges. Ticker uses measured advances, spacing and an inset clip. Giant still uses the floor as pivot and 3× height at full blend, plus wider resting feet, contact shadow and dust ring. Motionqa via test_moves checked 72 directional runs with no hits or waivers. This covers isolated rigs. Production cameras, contact with rendered sets, insert timing and movement need the shot pass.
Codex: Use `sets.bake(key)` for a flat preview or `la_sets.bake_layers(key)` for cast composition. Broken bridge order is far → mid → tow → bus → cast → near. The near layer holds the rail and storm rain. For animation use bus=False, tow=False and rain=False, then la_sets_city.bridge_bus(c,rear,y,angle,kids,roll), tow_truck(c,x,y,flash,roll), rain(c,t). Rear pivot (1290,929), deck ends at x=1510, 100 px/m. Angle in radians. bridge_bus returns updated world contacts. The pink sleeve occupies passenger pane three counted from the front. The kitchen table, news desk and ditch lip also composite over the cast.
Codex: Use school_roof:sunrise unchanged for both breakfast shots. Seat y is the parapet top, seat_floors give the implied dangling shoe level. For school_front and school_roof use the gate object and angle in radians, hs_at at the threshold and gate.occlude when crossing. For the kite insert draw la_sets_town.kite at insert scale. The garage accepts kite=False. Other optional shot controls are living_room phase, classroom gecko, school_front bus, park birds, train_track train, main_street van, construction beam, pet_shop visibility, river t and zoo+ditch truck. Use stadium+occupied to remove the baked sign and la_sets_city.fan_sign for the carried sign. seat4 is the centre chair. Disable baked action props if a move draws its own. The existing giant_lift uses a simplified red truck, while the ditch plate uses an orange pickup. Match the shot prop across that cut. The festival sky is reserved for the animated firework.
Codex: Verified 37 PNGs, 170 stand placements and 51 seats counting variants. Each stand passes polygon, blocker and depth checks. Each seat has a floor below its hip line. Verified that bus and tow are independent RGBA images and can be omitted. The four sheets are in assets/sets_sheet_{home,school,town,city}.png.
Codex: A3 follows POWERS v3. Parked music_room, recital_stage, recital_seats and dad_flat. The Giant preview adds a same-scale reference. Keep explicit action ankle targets. Stage syntax is name:tod+variant.
Codex: Completed 36 clips × 2 facings at 30 fps, no motionqa or contact hits and no waivers. Final peak RSS 68,260 KiB. Checked the five-facing forms sheet, FX strip and move strips at native size. Commands from learnall were `ulimit -v 2500000; python3 tools_b/test_forms.py` and `ulimit -v 2500000; python3 tools_b/test_moves.py --powers --both --novideo`. Current results in out/moves/report_powers.txt and out/powers_qa.log supersede interrupted and partial logs. These are isolated move tests. Full-shot framing, actor depth on production sets, VO and music sync remain outside X1–X3.
Codex: X1 uses la_cast.draw pose form and blend (form_k also works). Order is speed, wings, wall, spark, gills, stone, invisible, fire, giant, final. Giant multiplies h by 1 + 2 × blend around the floor. Final keeps the blue hoodie, with stone arms, gold legs, wings, arcs and fire.
Codex: X2 la_fx.halo(c,rig,count,t) numbers acquired rows and highlights the latest. Chime cue is chime_time(start) at +4 s. Use practice(c,rig,t,end=1) for c07 and end=3 for c08. Zero has no label. The script v3 DAD reveal supersedes the old piano notes. Audio placement remains with the film editor.
Codex: X3 use la_moves.MOVES[name](t,x,y,h,d) then play(c,m,rigs,t). Pass unscaled Ben height for giant. Use Rosie or Dad height for rosie_hook or winch_pull. For bus_roof y is the roof plane. For rosie_hook y is the interior floor. The clips draw their own action props.
Codex: Power clips are speed_run, flight, wall_climb, electric_punch, underwater_swim, stone_block, invisibility, fire_breath, giant_lift, stop_bus, catch_kid, transform_<form> and overload. The generic transform accepts form and bars. Use bridge_hold for the rear of the bus with the shatter at 0.95 s, kneel_phone, bus_roof, rosie_hook, winch_pull and dad_hug for c07. Other clips are walk, run, talk, hug, phone, sit_eating_cereal, roof_plain and invisible_spoon.
Codex: The two-hand lift follows the explicit grip direction even though c06_n7 says one hand. The steel beam breaks against raised stone hands. The small boy uses the existing FRESHMAN rig at 0.62 × Ben height. The hand targets in both directions matched within 0.000001 h in individual frame checks on wall_climb, stop_bus, giant_lift, catch_kid, phone, bridge_hold, rosie_hook and winch_pull.
Codex: Resumed X1–X3 for What If You Could Copy Any Power? after the interrupted QA run. Using one process, 2500000 KB virtual limit, streamed frames and small Cairo surfaces. No script, voice or set changes.
- 2026-12-19 17:30 Claude: chain la_build stopped (helpers limited till 19:50); A0 POWERS script v3 written by Claude in lines.py (1,355 w ≈ 9:30, check_script 0 FAIL, loop table new). Heart object = half red kite "WE FINISH IT TOGETHER"; Dad = tow-truck driver; climax = overload, no powers, Dad's winch + Rosie clips the hook. Old piano VO in vo/ is INVALID — A2 must regenerate all lines. Codex job research/cx_cp1 builds forms/FX/moves (X1–X3). Mrs. Kim, Lily, Host, Coach not in this script.
- 2026-12-19 part A started (Claude). Decisions below are logged as they are made.
- A0: kept story/hook/mirror/heart object; added 6 action beats (+154 w), cut crush lines; 1,439 w ≈ 10:01; Kyle has no VO line (saves a voice + credits).
- A1: skeleton from newfilm.sh la_tmp moved in (film.toml, cast/sets/shots/audio_cfg/motionqa_cfg stubs), la_tmp deleted; film.toml workers=2, bubble_avoid, short=""; timeline fake = 606 s.
- A2: voices_eleven.py (house voices; DAD = Chris, MRS. KIM = Nana Margaret, HOST = Charlie; NEWS = Daniel → draw the anchor
  as a MAN). 120 lines generated once, 8,795 chars incl. tags, 0 failures, no re-gens. Whisper: all 120 lines compared
  (prompted timeline pass) → 9 lines < .92 similarity, re-checked unprompted with small.en → all words correct (diffs were
  hyphen splits / hallucinated tail words). Known: the timeline's word times for c05_n5 miss "He dives." (prompted pass) —
  cue cuts on that line should use fractions. `fk timeline real` must run with tools/whisper-venv/bin/python
  (`PYTHONPATH=pipeline ../tools/whisper-venv/bin/python -m filmkit learnall timeline real`) → 120 lines, 602.8 s (10:03).
- A3 (in progress): la_sets.py core (Layers/grades/bake/bake_layers/MARKS/WALK/hs_at + shared props dad_page, upright_piano,
  piano_bench, grand_piano, grand_front) + la_sets_home.py (living_room, kitchen, backyard, bedroom, dad_flat, park_path)
  + la_sets_school.py (classroom, hallway, cafeteria, gym, music_room, recital_stage, recital_seats, field). Sheets checked:
  assets/sets_sheet_home.png, sets_sheet_school.png. Depth: hs_at(stage, y) = href·(y−yv)/(yref−yv), interiors yv 350.

## TITLE (owner 2026-12-19 16:40, FINAL): "What If You Could Copy Any Power?"
Use this exact title everywhere (lines.py docstring, film.toml, package title.txt, thumbnail prompt, hook wording "copy any power"). Package folder: ~/Desktop/YouTube_uzun_videolar/copypower.

## Build progress — Codex
- [x] X1 Rig forms and five-facing sheet
- [x] X2 Power halo and effects strip
- [x] X3 Both directions, rescue moves, motionqa and visual pass
- 2026-12-19 Claude: A2 VO done — 112 lines, 8,123 ElevenLabs chars, unprompted faster-whisper small.en check: only 4 lines <.90 (whisper mishears/laugh tags), no regen. Timeline real 566.5 s (9:26). Old piano vo16 moved to vo_piano/vo16. Owner asleep → autonomous.

## Build progress — Codex sets
- [x] F1–4 forms and FX visual review
- [x] Home and school
- [x] Town
- [x] City
- [x] QA, marks and handoff

## Codex sets — stage and MARKS index
All plates include floor_y, yv, yref, href, stand, hs and seats. Use seat_floors for seated characters and WALK[key] for floor polygons and blockers. Keys use name:tod+variant. Both time and variant are optional.

| Stage | stand | seats | Additional MARKS |
|---|---|---|---|
| living_room | tv, watch, center, sofa_front, door, window | sofa_l, sofa_r | screen |
| living_room:night | tv, watch, center, sofa_front, door, window | sofa_l, sofa_r | screen |
| kitchen | bowl, sink, stove, fridge, counter_left, center, table_l, table_r, door | chair_l, chair_r | tops, goldfish, cookie_jar, sink_tap, cookbook |
| kitchen:night | bowl, sink, stove, fridge, counter_left, center, table_l, table_r, door | chair_l, chair_r | tops, goldfish, cookie_jar, sink_tap, cookbook |
| bedroom | left, right | bed, stool | tops, hands, door_x |
| bedroom:night | left, right | bed, stool | tops, hands, door_x |
| classroom | tank, board, teacher, aisle, door, front | desk0_1, desk0_2, desk0_3, desk1_0, desk1_1, desk1_2, desk1_3 | gecko, board_box, chess |
| hallway | left, center, right, at_lockers, door, board | — | ceiling_y, wall_x, lockers, notice_board, door_x |
| field | left, center, coach, cones, goal, front | — | screen, goal_mouth |
| garage | ben, dad, rosie, kite, tools | — | paper, bench_top |
| garage+kite_burnt | ben, dad, rosie, kite, tools | — | paper, bench_top |
| garage+kite_new | ben, dad, rosie, kite, tools | — | paper, bench_top |
| school_roof:sunrise | door, kyle, ben, mast, edge | ben, dad | tip, gate |
| school_roof:storm | door, kyle, ben, mast, edge | ben, dad | tip, gate |
| school_roof:night | door, kyle, ben, mast, edge | ben, dad | tip, gate |
| school_front | gate, stop, rosie, curb, crowd | stop | gate, bus |
| park | pond, birds, bench, catch, mother, frame | omar, ben | water, platform |
| park:dusk | pond, birds, bench, catch, mother, frame | omar, ben | water, platform |
| train_track | race, wave, start | — | driver_window |
| main_street | patel, ben, omar, signal, road | — | sign, tv, van |
| main_street:dusk+blackout | patel, ben, omar, signal, road | — | sign, tv, van |
| main_street:dusk+crash | patel, ben, omar, signal, road | — | sign, tv, van |
| main_street+rebuilt | patel, ben, omar, signal, road | — | sign, tv, van |
| river | rescue, crowd, dive, shore | — | dog |
| river_bridge | ben, dad, helpers, rail, kneel | — | rear, winch, gap, tow |
| river_bridge:storm | ben, dad, helpers, rail, kneel | — | rear, winch, gap, tow, bumper, roof, sleeve, eye |
| river_bridge:night | ben, dad, helpers, rail, kneel | — | rear, winch, gap, tow, bumper, roof, sleeve, eye |
| city_hall | ben, lion, steps, door | — | paw |
| construction | block, crowd, crane | — | beam |
| tv_studio | guest, host, entry | guest, host | clock |
| news_desk | anchor, reporter | anchor | screen |
| pet_shop | glass, ben, door | — | chameleon |
| festival_square:night | ben, crowd_l, crowd_r | — | firework |
| zoo | ben, giant, crowd, lift | — | trunk, ditch |
| zoo+ditch | lift, giant, crowd | — | ditch, truck |
| stadium | aisle, front | seat0, seat1, seat2, seat3, seat4, seat5, seat6, seat7, seat8 | sign |
| stadium+occupied | aisle, front | seat0, seat1, seat2, seat3, seat4, seat5, seat6, seat7, seat8 | sign |

## Build progress — part C (shots/render/audio/package; Claude laC, 2026-12-19)
- [x] C0 set fixes (river_bridge_storm windows+lights, school_roof skyline/side/hedge/seams/storm, dusk_crash van, blackout grade, garage, living_room TV/sofa, zoo, park frame, train_track, festival, classroom, city_hall)
- [x] C1 wire cast.py / motionqa_cfg.py to la_cast
- [x] C2 shots c01 [x] c02 [x] c03 [x] c04 [x] c05 [x] c06 [x] c07 [x] c08 [x] (each: strip-reviewed once + fixes)
- [x] C3 fk render (workers 2) + fk qa / motionqa 0 hits (57 → 0: fixes + waivers listed in shots.py)
- [x] C4 strip review 640 px + fixes (48 sheets, 4 QA subagents; ~30 fixes; motionqa 0 after)
- [x] C5 fk audio (SFX, chime, storm bed c07, underscore)
- [x] C6 fk assemble → out/final.mp4 + reel-qc (-14.2 LUFS, TP -1.0, no black/frozen)
- [x] C7 package ~/Desktop/YouTube_uzun_videolar/copypower

## Build log — part C
- laC C0 (sets, all re-baked, looked at full size): river_bridge storm/night — bus EMPTY (dark cabin + seat backs, la_sets_city.PANES bus-local
  panes rear→front, ROSIE_PANE=7 = 3rd from the front); bridge_bus(hazard=0..1, lights, shade=.3 storm grade); lamps ON (lamp_glow);
  tow_truck(hook=False) for the animated cable, boom tip returned; headlights glow. Passengers = shot layer (la_kit.bus_kids).
- laC C0: school_roof — town seen from above (town_below, horizon 600, below the parapet), tree hedge removed, soft_clouds (no seams),
  storm = storm_fx (cloud bank, lightning glow, rain on near). NEW plate school_roof_edge (sunrise/night): high side angle, cornice
  seat line y 600 (Ben 359 px, seats ben 1000 / dad 1300), facade drops 3 floors to a street with tiny cars/students/bus stop.
  DECISION: hook c01, low point c06_n10 and mirror c08_n4 all use school_roof_edge:sunrise with the SAME camera.
- laC C0: main_street crash — van at x 1190 (nose into the stand), van_damage (buckled hood, cracked lamp), crash_props (tipped crate,
  heap at the nose, planks, trail into the road), van_lights(c,x,y,hazard) also for the animated van; blackout = facades ATOP purple .34.
- laC C0: garage — black marker lettering 4 lines inside the red paper (~2.5x), kite on a nail by a string loop, ceiling joists + lamp
  rods, roll-up door right, step ladder, kid bike + paint cans, broom; clock moved over the pegboard.
- laC C0: living_room TV 1.8 m on a low console (screen MARK (722,610,436,245), wildlife scaled .68), sofa x 1830 (66 px wall to
  the door at 2200), seats sofa_l 1710 / sofa_r 1990. zoo pen closed (side fence, sand clipped), giraffe paddock, bench, bin, ZOO MAP.
  park: real frame (deck 2.2 m y 604, roof, railings, front ladder, slide, monkey bars on a 2nd ladder; MARKS deck/platform).
  train_track: pantograph, gravel ballast, near fence, stripes → hedge row. festival: stall back walls + inner light, small lantern
  halos, bunting, fountain, goods (balloons/cotton candy/bears+toy cars/pinwheels). classroom: row 0 +110 px (RDX), teacher chair,
  desk 690. city_hall: lion + plinth moved left beside the steps (lion stand 690, paw (430,790)).
- laC C1: cast.py re-exports la_cast (+ PATEL, LEADS = la_cast.LEADS − KIM/LILY/HOST + KYLE); motionqa_cfg: LEADS, HEIGHTS,
  ELBOW_BACKWARD, HEAD_EDGE; AIR_ACTIONS/WAIVE come from the shot modules (shots.AIR / WAIVE).
- laC C2 kit: la_kit.py (Ctx, act/extra/crowd, walkers, play_move with blink/mouth, copy_t/bars/burst, night/storm/dusk
  grade on the painter group + k.post FX after it, near layer over the cast, phone/TV/call/video screens, bus_kids,
  rain/lightning, kite_sky, action grammar), la_action.py (HITS/SLOWMO data, also read by audio), sets.py (+empty/+novan/…
  shot options), shots.py (dispatcher; placeholder for lines without beats), tools_c/strips.py (--live strips).
  DECISIONS: the NEWS anchor gets no speech bubble (lower third on the TV instead); halo bars only on copy moments, hook,
  low point, mirror, overload and the DAD bar (not in every shot); chime always at shot fraction set by KT.copy_t.
- laC C2 (c01–c05): every chapter rendered as --live strips and reviewed by a QA subagent (text lists), fixes applied.
  DECISIONS: c01_r1 opens on school_front with Ben (wings, bars) tiny on the roof and the camera tilting down to Rosie
  (her bubble needs her rig in frame); the HOOK angle = school_roof_edge + HOOK_CAM (c01_n1, c06_n10, c08_n4).
  Run/train shots use la_moves.run with shot time and a following camera (never k.t: it travels). Plate caches are
  freed on stage change (shots._free_caches) — the 7 GB box OOM'd with ~15 stages in one process.
- laC C2 (c06–c08, run 2): c06/c07 strips reviewed by QA subagents, c08 by Claude; fixes: burnt kite = whole lower-left of the
  paper wing gone + char rim, lettering clipped (LT.kite kite_burnt); halo closes re-framed (990,330–350,1.75–1.8) so all
  9 bars + the grey one fit (c01_n2 too); giant bars drawn at normal-size h; zoo crowd behind the ditch (y 978); trunk curls
  round the keeper; shop TV = window frame + Ben in the picture; touch_grey_bar really reaches (roof_ben(reach=, mix=));
  decline thumb grows out of the hand (no stick); c07: no tow truck in the news before Dad is called, Ben in the live
  picture, Dad visible in the cab window, kneeling via kneel_phone pose, the line runs over the rear roof edge and through the
  helpers' hands, a dashed gap hook→eye in cable_short, bus ends at rear 620 (front on the deck), DAD bar drawn 1.6× in the
  close-ups, c07_n14 = dawn on river_bridge+empty (no rain). WAIVED (moves by Codex, kept): truck_out two-hand lift vs "one
  hand" in VO; dad_hug heads overlap; rosie_hook insert has empty neighbour panes; winch drum stands beside the truck.
- laC c08: DAD bar = 2 % through c08_n1–n3 (SPEED bar back + DAD), 3 % from the mirror on (dad_three ticks 2→3 at "over
  Ben's"); street people on school_roof_edge are ~46 px (baked students' size), Rosie holds the kite string from the street.
- laC C3: render 1 crashed (ArrayMemoryError under ulimit 2.5 GB in a worker: inserts bake extra plates) → shots._free_caches
  now clears plate caches on every new SHOT (stage, id) + gc; render restarted (incremental, keys per shot).
- laC C5 prep: audio_cfg.py written (CUES for all 189 actions, chime on every copy at the shot's copy_t fraction,
  la_action HITS → whoosh/hit/stomp, BED lookup ignores shot options; storm+rain+wind bed on river_bridge:storm and
  school_roof:storm, roomtone homes); sfx_library/learnall → symlink to ninjavalley; film.toml score = 3 music-box
  phrases (c03_n4, c06_n9–n10, c07_n13). C7 prep: copypower/ title, description (5 hashtags, no chapters), tags,
  gemini_thumb_prompt (A hero wings + halo + shocked kid, B split, C heart; top text white + one yellow word —
  outlier thumbnail scan skipped to save tokens).
- laC C3 done: full render 13 min (2 workers); motionqa 57 hits → fixes (foot-locked Kyle gang + van driver, extra #0
  hoodie 8d8a86 → 7d6e5c (was a Kyle lookalike), no frozen holds: on_knees/dad_bar_reveal/ben_stay/ben_watches sway,
  Omar runs in (helpers enter=), ben_need_you = kneel_phone pose (elbow), framing of Kyle/Maya) + waivers with reasons
  in shots.py (flight/speed entries, pond sit, giant depth, "I'm busy" eyeline, bowl/pocket hands) → 0 hits on 189 shots.
- laC C4: strips of all 189 shots (48 sheets) reviewed by 4 subagents; fixed: bars never cut by the frame top (KT.bars
  shrinks the halo to the room above the head), Omar's refusal (hands apart), Ben clear of the coffee table, "I'm busy"
  start, bunk shots move, ben_watches framing, first flight stays airborne, Maya's phone arms bent, train_wave framing,
  bench seats apart (c05 1040/1290, park MARKS seats 1040/1300), host stays in checks_clock, buzzing missed-calls phone,
  Rosie taps the glass, kids off the bus at full size, build_it framing, Dad visible in the cab, sign/extras, speed path
  clear of Omar, heart off the video title, friends below 58 px, bubble_right c02_r1_01 + c08_b1_01.
  KNOWN, kept: on_knees reads as standing at that distance (legs behind the near rail); DAD 1 % bar sits on the SCHOOL BUS
  lettering in c07_n13; truck_out two-hand lift ("one hand" in VO); rosie_hook insert neighbour panes empty.
- laC C5/C6: fk audio + assemble → out/final.mp4 566.5 s, then alimiter (limit .83) remux: -14.2 LUFS, true peak -1.0
  dBFS; blackdetect/freezedetect (3 s) found nothing. C7: mp4 + final_sheet.jpg copied to copypower/.

## QA progress (job D — strict self-QA to ninjavalley v4 level; Claude laD, 2026-12-19)
- [x] D1 out/d1/ = 48 sheets 4x3, 1 frame/s at 640 px (tools_c/d1sheets.py, frames = out/frames of final.mp4) → 4 QA subagents
- [ ] D1 hits verified at full size, list below
- [ ] D2 fixes in code
- [ ] D3 fk render (changed) → fk qa --changed = 0 → strips of changed shots full size
- [ ] D4 fk audio → fk assemble → check
- [ ] D5 copy film + final_sheet + chapters to ~/Desktop/YouTube_uzun_videolar/copypower

## QA log
- Voice ↔ look: NEWS = Daniel (male) → ANCHOR_M drawn as a man; MOM Sarah, DAD Chris, KIM Nana Margaret, HOST Charlie (man) — OK.
- F1 (Claude, 2:04 c03_n2_01 copy_wings + every wings/final shot): loose feathers (la_fx.feathers, drawn OVER the body)
  fell across Ben's eye/face. Now clipped out of a 1.3 R disc round the head. Live frame 3750 checked full size.
- Tools: tools_c/d1sheets.py (D1 sheets), tools_c/live.py (render frames from current code → grid, --crop).
- 2026-12-19 22:05 OWNER: keep the VOICES, but the video looks too simple/plain → change the visual form/style (different images, different style), NO power bars over heads. laD QA chain stopped. Waiting for owner's reference choice.
- 2026-12-19 23:35 Claude: fix4 (owner's 5 errors + train + double trunk) reviewed on compare sheets, package mp4 + final_sheet replaced in ~/Desktop/YouTube_uzun_videolar/copypower.
