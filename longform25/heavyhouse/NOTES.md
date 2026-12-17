# heavyhouse — "What If Your House Had 100x Gravity?" — script notes (v1, 2026-12-17)

**Count:** 111 lines, 1,296 words (≈ 7:57 of narration at 163 wpm → ≈ 8:00–8:30 with pauses). Longest line: 22 words.
Dialogue ≈ 18 % of words (the third-person film-scene format allows more than the recipe's 12 %; same as `hidden`).

## Structure (word-% → time at 163 wpm)
| ch | beat | starts |
|---|---|---|
| c01 | HOOK: apple sinks into the tiles, Mom doesn't blink; premise `c01_n1` (0:04); 4 questions; ending promise `c01_n6` | 0 % |
| c02 | "Two months earlier" — heavy-house jokes; heart object planted (door frame, `c02_n7`); Omar refuses (`c02_o1`) | 7 % / 0:32 |
| c03 | outside = light: gym roof hop; Maya moves in next door, flies over fence; Maya pinned to the sofa, stairs | 20 % / 1:35 |
| c04 | TURN: Ben twists Grandpa's "DON'T" knob for Maya, it snaps, dial climbs; stranger harm (Mr. Park's car) | 37 % / 2:57 |
| c05 | basement machine; Ben lies to Dad; street bends (lamp posts), Maya's porch, news; Voss evicts the family | 43 % / 3:27 |
| c06 | Dad finds the knob (lie exposed, family wave); Ben alone at the tape (low point); planes curve; 4 M live | 57 % / 4:33 |
| c07 | CLIMAX: Ben + Dad walk in at 800; Dad holds the stairs; Grandpa's recorder; Rosie completes the lever | 69 % / 5:28 |
| c08 | "Now…" resolution; door-frame marks (+Maya); "We did."; mirror apple bounces, Mom blinks; final question | 90 % / 7:08 |

Decisive line: `c07_b2` BEN "Bye, Grandpa." (87 %, gives up Grandpa's machine). Sibling completes the act: `c07_n10`/`c07_r1`.
Heart object: door frame "GROW STRONG. STAY TOGETHER." `c02_n7` → `c06_n3b` → `c07_g3` → `c08_n5`/`c08_n6`.
Mirror: `c01` apple sinks / Mom doesn't blink → `c08_n7` apple bounces, Maya catches, Mom blinks.
Callbacks: Omar's legs, Ben's red ears, Mr. Park's car, Rosie's puff buns, the knob, "Somebody…" (Rosie c05 → c07).

## Hook questions — where each is answered
| Q | asked | answered | % of film |
|---|---|---|---|
| Q2 Who broke the dial? | `c01_n3` | `c04_n4` (Ben's knob snaps) | 39 % |
| Q1 Why is the basement locked for 30 years? | `c01_n2` | `c05_n2` + `c05_d1` (Grandpa's machine, Dad's promise) | 45–46 % |
| Q3 Why can't the strongest man walk down his own stairs? | `c01_n4` | `c07_n5`–`c07_n6` (he has to hold them up) | 75–76 % |
| Q4 What did Grandpa leave with Ben's name? | `c01_n5` | `c07_n7` → `c07_g1`/`c07_g2` (recorder; why he built it: the storm) | 78–81 % |
| Promise: dial hits 1,000, someone turns it off | `c01_n6` | `c07_n11` | 88 % |

Loop chain: Q2 closes as the sinking street opens · Q1 closes as Voss opens · Q3 closes as the recorder opens · Q4 closes as the lever opens.

## Build notes
- Sets: kitchen (dial wall), living room + sofa, hallway door frame, stairs, basement machine, school gym + roof, street (Ben's
  house + Maya's house + fence + lamp posts + Mr. Park's driveway), motel room, city skyline/shop-window TV.
- Dial readings in order: 100, 101, 103, 140, 200, 300, 600, 800, 900, 950, 990, 1,000, then 1.
- Flash-forwards in c01 (cracked dial, Dad on the stairs, recorder "BEN", bent street) must be reused exactly in c04/c07.
- New side characters: MR. PARK (neighbour), DR. HELEN VOSS (pressure, not a villain; ends up with Grandpa's notebooks), COACH, NEWS.
- Maya stays innocent: blushing, cookies, pencil mark on the door frame. No romance scenes.
- Hero lines ≤5 words until the climax (`c07_b1` is the first longer-feeling one, 4 words).

## Claude review 2026-12-17
- Script by hesab3 approved by Claude with one change: premise line c01_n1 moved after the first two questions (mystery first,
  premise ≈ 0:12) per Hook rule v2; c01_n2 "So why" → "Why". 111 lines, 1,299 words. Original saved in scratchpad heavy_lines_v0.py.
- NEXT: owner approves script → VO (ElevenLabs voices like hidden) → filmkit build (job B) + motionqa gate.
- 2026-12-17 01:50 VO DONE: voices_eleven.py (Brian N, Sarah MOM, Chris DAD, Bill GRANDPA, Roger PARK, Alice VOSS, Daniel NEWS,
  Charlie COACH, WIV Ben/Maya/Omar/Rosie), 8,361 chars, 543 s raw VO. Whisper check (scratchpad vocheck.py, audio via ffmpeg
  because av lib lacks metadata_errors): only c03_b2 doubled word + c06_n3 → regenerated, now clean.
  NEXT: wait for filmkit (job B) → timeline → sets/cast/shots via filmkit + motionqa gate.
- 2026-12-17 ~02:10: filmkit (job B) DONE + merged into cartoon-longform SKILL. Build phase 1 → hesab2 (research/job_heavy_build1.txt:
  filmkit setup, timeline real, cast, all shots registered, c02-c03 painted, acting2.py shared poses, qa 0, strips) — flag
  research/.done_heavy_build1. Assets for c01/c04-c08 → hesab3 (job_assets_heavy.txt, flag .done_assets_heavy), pending owner review.
- 2026-12-17 ASSET JOB F done (Claude): new library assets for this film, pending owner review in assetlib/APPROVED.md
  (sheets assetlib/review/heavy_*.png, gallery "heavy" section). Sets in assetlib/city (ben_street, motel_room,
  city_night_tv) + machines/basement_room use world 2400x1350 floor 1120 via city/_setkit.place.
- 02:20 hesab2 hit its 5-h limit (resets 05:20) mid phase 1: done = filmkit setup, timeline real, hh_cast/hh_sets/hh_kit,
  shots_hh (registry) + shots_c02/c03, ifn/acting2.py, strips c02-c03 (out/strips). qa state unknown. c02-c03 strips → Claude QA subagent.
  Continuation: hesab3 after job G (package) — phase 1 rest + c01/c04-c08 with the new assets.

## Build phase 2 (hesab3, started 2026-12-17) — progress log (job text: research/job_heavy_build1.txt + phase-2 brief)
- [x] hh_sets: new stages hallway/_night (door_frame_marks, marks scaled to film heights FRAME_MARKS), basement
  (basement_room), motel, city, street_morning/day/dusk/night/calm (ben_street STREET_STATES). Animated shots redraw
  the asset sets per frame over the plate.
- [x] A fixes c02/c03 (19 items, done ~05:20): door-frame painters (frame_marks/words/unpainted), Mom climbs (heavy_walk on
  the treads), set_down 3-phase (slide → forward → lower, draw order swaps), cereal fist on the box, two-seat sofa =
  hh_kit.sofa_draw/sofa_sit (assetlib sofa 3/4 view squeezed to 1.78 m + ghost seat for the sitter, MQ seat "sofa2"),
  box held out to the side, hands on knees / chest, spoon in fist, milk rod from the spout, spoon head thud, hail
  pellets + dents, chairs .86 m + 9 stacks, palm on the tyre, cookies via heavy_fx.sunk ("living_carpet"), y3 reframed,
  air_shadow, gym ready stance, lawn props. motionqa_cfg.py filled (was the skeleton importing `cast`).
  Dev sheet tool: heavyhouse/devsheet.py out.jpg shot@q1,q2 … (live frames, ~0.1 s/frame).
- [x] B paint c01, c04–c08 (done ~05:45): painters in shots_c01.py, shots_c04.py (c04+c05), shots_c06.py, shots_c07.py
  (c07+c08); shared helpers hh_scenes.py (dial_close/knob_close/dial_wall, basement + machine_state + lever_grip,
  street, suitcase, plane/curved_trail, robot, apple + sunk_apple, in_bed, headphones, tears, flashlight).
  New stages: kitchen_crush (no fridge), bedroom_night, motel_out, porch_night, yard_night, street_day5; the dial is
  baked on the kitchen wall (kitchen_dial at DIAL_XY). Registry rewritten for c01/c04–c08 (extra beats + cues).
  Flash-forwards reuse the later painters (dial_crisis, holding, recorder_ins, planes, dial_1000) + FLASHFWD tint.
  Every frame-checked by contact sheets (devsheet.py), no placeholders left.
- [x] C render/qa/strips/audio/assemble/short (final pass 2026-12-17 ~10:50)
- 02:31 both helpers hit 5-h limits (hesab2 → 05:20, hesab3 → 05:30). research/relay_heavy2.sh keeps re-running job_heavy_build2
  as a continuation on whichever account has quota (log research/relay_heavy2.log, done flag research/.done_heavy_build2_full).
- C in progress (05:50): full render running (`fk … render`, log /tmp/hh/render.log); audio_cfg.py filled (CUES per
  action, BED per stage, sfx_dir = sfx_library/hidden reused, 3 music-box phrases c06/c07/c08 in film.toml); Short:
  short/lines.py + short/voices.py (ElevenLabs Brian, VO DONE in short/vo16, s2_o1 = film c02_o1) + short_hh.py
  (EDIT/PAUSES/overlay), film.toml [modules] short = "short_hh". NEXT: qa → fix → strips → audio → assemble → short.
- 05:52 PAUSED by owner ("prosesləri hələlik dayandır, mən deyəndə başlayarsan"). hesab2 run 1 worked 05:22-05:52 then killed. Resume = setsid nohup research/relay_heavy2.sh (continuation reads the checklist above).
- 08:25 RESUMED (relay run on hesab?): qa 100 → 44 hits. Fixed: k.dur (hh_kit.Ctx: p/u span when a split line shares
  one action — painters used k.shot.duration → walks stopped early = WALK_IN_PLACE; all shots now use k.dur);
  pocket_pose near-frontal (ELBOW); A2.heavy_walk arms hang apart (HANDS_LOW) + A2.prone palms under shoulders
  (FACE_COVER); lever: BENX/ROSX 2060/2250, fixed facings, cameras 1950-2010; Voss steps out from behind the van to
  VOSS_X 1150 (c05_v1 cam 990); duck_under = crouch walk; yard cams 1400; motel Mom/Dad elbows; frozen bed/curb/laugh.
- 08:55 qa 0 hits (motionqa WAIVE now filters every check; filmkit render.bubble_left added; A2.hop_x so hop shadows follow).
- 08:36 render running (93 shots / 9,426 frames, --workers 2, log /tmp/hh/render.log). Lever climax: they drag the lever
  past .3, it clunks down alone, hands fly off (no rubber arms). NEXT after render: strips.py c01..c08 → subagent QA,
  `fk heavyhouse audio`, `assemble`, `short`.
- 09:20 render done (351 s); 35 strips regenerated (c01-c08) → subagent visual QA running; audio → assemble → short chained (log /tmp/hh/post.log).
- 09:30 audio + assemble (out/final.mp4) + short (out/SHORT - Except Ben (100x Gravity House).mp4) DONE on the 08:36 render.
  Strip QA (subagent) found 27 visual errors → FIX LIST (tick as done, then re-render changed, re-strip, audio/assemble/short):
  [x] edge cuts: c01_n1_02 push-in crops Dad/Ben; c01_n4_01 + c07_d2/d3/b1 Ben cut at top on the stairs; c03_n4_03 Dad left;
      c06_d1 Ben left; c08_n5 Ben right; c03_n5_01 Ben drifts out left
  [x] overlaps: c05_n2_01/02 Ben+Dad; c05_n7_02 worker+Voss; c05_v1 Mom+Dad; c06_n2_01 Dad walks through Mom; c07_n4_01/02
      Ben+Dad; c07_n10/r1/b2/n11 Rosie+Ben heads at the lever; c07_n12_02 Maya/Omar/Park bunched
  [x] teleports: c03_n9_02 Maya stand→seated; c07_n2_01 Dad jumps 280 px; c03_n12_02 sofa floats (hands off); c05_n7 Voss pops
  [x] picture≠line: c03_n3 hop not shown; c03_n5_02 Maya hidden behind truck; c06_n2_01 Rosie+headphones missing;
      c07_n4_01 squashed fridge out of frame; c07_n5_01 Dad not shown pushing under the stairs
  [x] c05_n3 close-up: Ben's legs drawn as thin white streaks
- 10:30 FIX LIST done (devsheet-checked): cams (stairs 1.4 zoom, yoga, motel, hallway, fridge, lever, voss_out, set_down),
  c01 house_100g gentle push; Ben stops at 1130 in basement_reveal; Mom by Rosie's bed in dad_leaves; Voss hidden by the
  van until x<1480, worker stops at 860; fridge at 760 + spread walkers; Dad pushes from p .3 (dad_holds); BENX/ROSX
  2000/2280; spring_back crowd spread; Maya arrives clear of the truck; gym_hop crouch + ease-in + dust, ball later;
  sofa_drop walk-up + squat; set_down Ben drawn over the sofa, hands visible; pocket weight ticks beside hips.
  c07_n2_01 "Dad jumps": traced x per frame = continuous (floor moves back in depth while ducking) → no change.
  NEXT: render → qa → strips → audio → assemble → short.
- 10:50 PHASE 2 DONE. Strip re-QA (subagent) on the 34 fixed shots: all fixed except Ben's hair at the top of the stair
  shots → cameras raised (dad_stairs_ff/dad_i_hold/dad_go 585 z1.32, stairs_creak 570 z1.18, gym_hop y 750).
  QA waivers added (motionqa_cfg): SEAT_TORSO for Rosie sitting up in the motel bed, EDGE_CUT dad_leaves (he walks out).
  Lever: BENX/ROSX 2035/2255, Ben rides +60 px with the grip. NO_DRIFT set in shots_hh.move (dad_leaves, new_marks, voss_out).
  Final: render → qa 0 hits → strips c01–c08 → audio → assemble out/final.mp4 (9:28, 1920x1080, -14.2 LUFS, peak -1.3)
  → Short out/SHORT - Except Ben (100x Gravity House).mp4 (43 s, 1080x1920, -14.2 LUFS). Small leftovers seen by QA (not
  fixed): Voss's bubble over Dad's head in c05_v1; Rosie/Ben heads almost touch at c07_n11_02 frame 1.
  NEXT: owner watches final.mp4 + Short → thumbnail/package (not published).

## Fix round 3 (2026-12-17, job research/job_heavy_fix3.txt) — checklist
- [x] 1 stair hold (A2.back_brace new pose; shots_c07 flight_over/under_shade redraw the stringer band over Dad; Dad walks in on the floor from the left in stairs_creak; cams z1.0 wides): Dad bent UNDER the flight (flight drawn over him), back on a mid tread; c07_n5/d2/n6/b1/d3 + c01_n4 FF; c07_n4_02 Dad from the floor
- [x] 2 (climb_down: backwards like a ladder, feet/hands IK on nosing_y) c07_n7_01 Ben crawl on the tread line, clear of Dad's head
- [x] 3 (lead_in 2.5→3.7: global.json/words.json shifted +1.2 s, 4 beats apple_drop/apple_close/mom_calm/rosie_floor, per-line min_seconds in shots_hh) c01_r1_01 apple close insert (crater/chips/thud) + Mom calm face beat
- [x] 4 (maya_on_step = stopped crawl at maya_rest_x, crawl speed .6) Maya crawl-climb c03_n11_02 + c03_y3_01 (two bent legs, knees on steps)
- [x] 5 (back_of_head fake back view, open_door, walker_away; 2 cuts) c07_n3 over-the-shoulder Maya+Omar, Ben+Dad walk in the door
- [x] 6 bubbles (filmkit render.bubble_avoid: side+lift decided once per shot on a mid-dialogue ref frame, off other heads; pins c03_o1/c05_d1/c05_r1/c05_v1 removed)
- [x] 7 knob = SC.knob_prop (dark knurled + white tick) in hand/motel   - [x] 8 c06_b1 knob at chest
- [x] 9 motel plate suitcases=0, motel_cases() 4 family colours in the back lane (Dad walks in front)
- [x] 10 yard stage uses assetlib suburban_house (12 / front_gable 14)   - [x] 11 car_depth 1.15   - [x] 12 pocket_pose far hand at side + glance acting
- [x] 13 coach_shout wide with Ben on the parapet   - [x] 14 dial_950 cutaway in c07_g3 (cue 'pull'); dial_990 counter = base → 0990
- [x] 15 (breakfast_one, voss_notebooks acting + close cut, ben_listens cut, springy tall buns + pose change) static: c08_n1_02 breakfast under dial; c08_n3 Voss acting; c07_g1 cut to Ben's face; c08_n4 Rosie buns
- [x] 16 (Dad + DAD mark, gaming face_yaw .62, cams carry_sofa/ben_thinks/fridge_squash, thought cloud lower) c08_n5 Dad in shot; c02_n10 boys face TV; edge cuts c03_n12_01, c04_n2 thought bubble, c07_n4_01 dial; c07_n3 Maya lookalike
- [x] GATE (11:16): full render 176 shots / 17,072 f (timeline +1.2 s) + fix pass (brace elbows flipped in A2.back_brace,
  camera prop anchor = hand, ben_listens breathes, stair shots in NO_DRIFT, pins c06_b1 right / c05_d2 unpinned,
  waivers POP+EDGE_CUT maya_rec = door entry / OTS foreground) → qa 0 hits → strips of the severe shots looked at
  full size → audio → assemble out/final.mp4 (9:29, -14.2 LUFS) → Short (43 s, 1080x1920).
  NEXT: owner watches final.mp4 + Short → thumbnail/package (not published).

## Fix round 4 (2026-12-17, job research/job_heavy_fix4.txt) — checklist
- [x] 1 (A2.stair_crawl_down: head first, hands `lead`=2 treads below on the LOWER tread, knees on the upper, toes one
  tread up, tread-locked contacts, 1 s/tread; test sheet ifn/test_out/acting2_stairs.jpg; shots_c07.crawl_down snaps
  each contact onto its sagging tread top) c07_n7_01 real crawl   - [x] 2 (flight_over(spare=Dad rig): even-odd hole
  round Dad's head in the redrawn stringer band, also in ben_crawls_down) c07_n5_01 Dad head visible
- [x] 3 (filmkit core._bubble_clear rewritten: candidates other side / straight above the speaker / pushed, head margin
  1.3 R, score = heads covered ×100 + sitting right above another head ×8 + tail length; c06_b1_01 unpinned; motionqa
  BUBBLE_OVER_HEAD S2 from the recorded bubble box) c07_r1_01 → right above Rosie, c06_b1_01 → left of Ben
- [x] 4 (hh_cast rosie_buns "tall": round puffs rooted inside the head under the cap, spring st) c08_n4
- [x] 5 (maya_on_step: ankles near (-.25, 0) / far (-.07, -.085) = far knee a step higher; root_y +.035) c03_n11_02/y3_01
- [x] 6 (dial_950 counter reaches 0950 by 20 % of c07_g3_01 → ~3.7 s readable) dial 950
- [x] GATE (16:00): render (32 shots changed, most = new bubble spots) → qa full film 0 hits (after: _bubble_ref also
  counts heads of extras drawn with draw_char → c07_v2 bubble off the WORKER; waivers FLOATING ben_crawls_down = toes on the
  tread above, BUBBLE_FLIP ben_confess = clamped box centre, no visible flip; flight_over spare only during Dad's walk-in,
  braced shots keep the head under the stringer as in round 3) → strips of changed shots (subagent: no defects; c07_n5_01 +
  c07_n7_01 checked full size by Claude) → assemble out/final.mp4 (9:29, -14.2 LUFS, TP -1.2) → Short (43 s, 1080x1920).
  Left as is (not in the list): c06_b1_01 Mom cut by the right edge (camera framing); Maya's bent-leg shoe a little above the step.
  NEXT: owner watches final.mp4 + Short → thumbnail/package (not published).
- 16:04 v2 (after fix rounds 3+4) copied to ~/Desktop/YouTube_uzun_videolar/heavyhouse with package_draft texts; AWAITING OWNER REVIEW. Known minors: Mom half cut in c06_b1_01, Maya's folded-leg shoe a bit above the step.
