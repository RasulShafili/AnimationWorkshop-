# Ranked Zero — "What If You Were Ranked Zero at a School for Heroes?"

Status 2026-12-22: SCRIPT v1 only (lines.py, 1,307 words, ~9:00, check_script 0 FAIL). Not built, no audio.
Backlog context: research/backlog/ (PREMISES #1, OUTLINE_1, CAST_BIBLE, README).
Voice: narrator = Kokoro am_fenrir; cast dialogue = ElevenLabs, ~700 characters total (budget 3,000).
Comment moment: Rosie's dinner question `c02_r1` at ~1:31 = the pinned comment.
Pinned comment: "Your power switches off every hero near you — even your sister mid-flight. Tell the school, or hide it forever?"

## Hook questions — where each is answered
| Q | asked | answered | % |
|---|---|---|---|
| Who lifts Ben up to the eye of the fire? | `c01_n3` | `c07_n9` | 83 |
| Does Rosie find out why she fell? | `c02_n13` | `c05_r1` | 55 |
| What did Vale's beep find? | `c03_n10` | `c06_n3` | 61 |
| Where do Blaze's red flames lead? | `c04_n7` | `c07_n1` | 73 |

## Build notes for the next phase
- The 3 m circle must stay visually honest: fliers drop exactly at its edge, flames die at its edge. Rosie's climax dive:
  she swoops low and grabs Ben on the UPswing, her glow dies on contact, both keep rising (ballistic arc) — no flying inside the circle.
- Omar's kit grows on screen in order: backpack (c02/c03) -> + ladder (c03_n5) -> wheels (c05_n2) -> fridge-size (c06_n9) -> bouncy castle (c07_n12).
- Heart object: tiny arm cast with SORRY in green crayon (c02 flashback, c06 shoebox, c08 ankle band beside it).
- Blaze's fire in c08 stays candle-size while Ben stands 2 m away (consistent with the rule).
- Fact line c07_n2: Carr Fire fire whirl, Redding, California, July 2018, winds ~230 km/h (NWS EF3 rating) — source in the description.

## Build progress — rzK
- [x] rz_cast.py: cast registered on top of island is_cast (in memory, no shared file edited)
- [x] capes (per-frame cloth), Omar earlobe glow, Blaze variants, Vale scanner, goat form
- [x] rz_moves.py: single moves (walk…sofa…phone, clap, shoebox, ankle band)
- [x] rz_moves.py: flight + fall + fireball + sneeze + twins + kit + scanner
- [x] two-person actions (swoop-grab, wrist catch, bouncy castle, finale catch-hug, little hug-drop)
- [x] sheets: cast_*.png, cast_lineup.png, moves_*.png
- [x] motion QA harness rankzero/moves_qa/rzk_qa.py = 0 hits
- [x] visual check of every sheet at 100 %, fixes, re-check
- [x] assets/CAST_REPORT.md

## Build progress — rzA
- [x] rz_core.py: camera, academy palette, violet skies, hero decor kit, bake/cache/check API
- [x] campus: academy (gate), courtyard, arena, behind_gym
- [x] school: main_hall, hallway, cape_room, cape_door, cafeteria, chem_lab, gym, office, assembly
- [x] home: dinner, upstairs, ben_room, living_room, home_street, flashback
- [x] stadium: wide night/red, ground, high, landing + crowd layers
- [x] numeric check of all marks = 0 errors
- [x] every plate looked at at full size, fixed
- [x] sheets assets/sets_sheet_*.png + rzA summary

## Build log
- rzB: QA replaced tubular spirals with tapered flame sheets, darkened the eye, corrected kit type and cape framing. Cam projection includes off-axis shift. Stop fast trails and throws at first crossing. Eight strips reviewed, repeated tile bytes and projection checks passed. Shot integration pending.
- rzB: Photo, TV and phone accept clipped live scene callbacks. Hand-drawn green SORRY glyphs. Board values are caller strings. Prop travel and drawing are separate except cape and note.
- rzB: Reuse island speed_lines and drawing helpers. Tiny sneeze is droplets, leave dialogue to bubble layer. Kit stages 0–3, travel in cm, two castle layers allow landings.
- rzB: Project the floor ring with optional set horizon. Clip vertical effects in the action plane, ground and wall at their floor depth. Wind scales the whole 40 m column to 2x. Rewind retracts upward with forward spin.
- rzA 2026-12-22: sets import lib_anime (la_core/la_props/la_nature) read-only; the film palette, skies and all hero sets live in rz_sets*.py. One lens rule: scale on the floor is (y - yv) / eye px per metre in every plate.
- rzA 2026-12-22: finished lib_anime sets were not reused as plates (other palette and lens); only their props/nature painters are imported, all rooms are new.
- rzA 2026-12-22: Rosie's shut door leaf (`rosie_shut`) is the only layer ON by default; everything a shot moves (people, bus, capes, cart, vending machine, KIT plate, ajar/open doors) is OFF.
- rzA 2026-12-22: violet instead of blue everywhere, so only Ben reads as blue. Home nights use a warm lamp grade, stadium :red has its floodlights out.
- rzA 2026-12-22: stands named `exit*` are off-frame on purpose. `courtyard` bus hides the students, so they are two plates.
- rzB: Use Cairo local seconds and pixels/metre like island. Ground contact anchors for floor props. Separate projected ground radius and upright power cutoff. No audio or script changes.
- rzK: new people, hair and costumes are registered in memory on island is_cast; no shared file edited. Read assets/CAST_REPORT.md for the API.
- rzK: Rosie is 1.24 (island height) and keeps her island pigtails, not the bible's puff buns, so she stays the same girl. Twins look alike on purpose; shirts "I" and "II" tell them apart.
- rzK: goat girl wears a horn headband + the goat's bell and collar, so girl and goat read as one person. Vale is a woman. Teacher is bald without a moustache, to differ from Blaze's dad.
- rzK: Ben's "hands in pockets" became hands at his sides (no-low-hands rule). Props come from rz_fx.
- rzK: capes are a pure function of pose, velocity and time, so any frame renders alone; between hanging and streaming up they swing round the back.
- rzK: vending machine is held on its side by a twin at each end. In the hugs both faces turn a little to us so no face is hidden. Blaze keeps one hand on his head during the wrist catch.
- rzK: motion QA has its own single-process runner (moves_qa/run_all.sh). It must load its config by path: `import motionqa_cfg` finds island's.

## Build progress — rzB:
- [x] rzB: Field, fire and vortex
- [x] rzB: Other powers
- [x] rzB: Kit and props
- [x] rzB: Render, inspect, correct and document

## lead 2026-12-22
- OWNER APPROVED the story and the voice-over. VO DONE: 99/99 lines (ElevenLabs, narrator Eric, Blaze = Liam, Vale = Alice), 490 s,
  checked against the script by transcription. Files vo16/*.wav, vo_durations.txt, voices_eleven.py. "narrator = Kokoro" above is obsolete.
- film.toml created from island's; timeline = out/global.json. Rebuild: PATH=tools/whisper-venv/bin first, then `fk . timeline real`.
- rzB FX kit done (out/fx/FX_REPORT.md). Next after rzK + rzA: shot builders c01-c04 and c05-c08, then an independent visual QA round.

## rzA summary (sets, 2026-12-22)
50 plates 2400x1350 in `assets/sets_*.png`, sheets `assets/sets_sheet_{campus,school,class0,home,stadium}.png`, walk overlays `out/sets_walk/`. `rz_sets.py --check` = OK (29 mark sets, 233 stands, 0 errors).

**API** (`import rz_sets as RS`, docstring has details): `bake(key, blur)`, `layers(key)`, `paint(key, cast, on, hide)` (depth-sorted), `marks(key)`, `walk(key)`, `stand(key, name)` -> x, y, hs, ppm, `seat(key, name)`, `ppm(key, y)`, `hs_at(key, y)`, `circle_pts(key, x, y, r=3.0)` = the 3 m circle in true perspective.
Key = `name[:tod][+variant][+with<layer>][+no<layer>]`. CLI: `python3 rz_sets.py [group|key ...] [--walk] [--sheet | --sheetonly] [--check]`.

| script | set keys | layers (OFF unless noted) |
|---|---|---|
| c01, c07 stadium | `stadium:night`, `stadium:red` | crowd / fleeing / runners |
| c07 feet and dying flames | `stadium_ground:red` | crowd / fleeing / runners |
| c07 20 m up, catch | `stadium_high:red`, `:night` | crowd / fleeing / runners |
| c07 bouncy castle | `stadium_landing:red`, `:night` (`castle` mark = args for rz_fx.castle) | crowd / fleeing / runners |
| academy exterior | `academy`, `:dusk` | bus |
| courtyard, poster, flight loops, bus selfie | `courtyard` | students, bus |
| ranking board | `main_hall`, `+board`, `:night+board` (rects title, r1..r8 with _rank/_icon/_name/_score, footer) | - |
| hallway saves, glitch screen, KIT locker | `hallway` (rects window1..3, screen), `+corridor` | kit |
| Class Zero laundry | `cape_room` | rack, cart, capes, ajar |
| laundry door / c08 SAFETY SWITCH | `cape_door`, `cape_door+switch` | - |
| cafeteria, lab, gym, behind the gym | `cafeteria`, `chem_lab`, `gym`, `behind_gym` | gym: vending |
| training arena, live test / empty night | `arena`, `arena:night` | crowd, capes |
| Vale's office | `office`, `:dusk` (rects map, dots, photo1..14) | - |
| assembly | `assembly` (seats), `assembly+stage` (stage_stand) | audience |
| home | `home_dinner:night`, `ben_room:night`, `+gap`, `home_living`, `+tv`, `home_street` day/dusk/night, `flashback` | street: door_open |
| upstairs hallway | `home_hall:night`; open door = `+norosie_shut+withrosie_open` | rosie_shut (ON), rosie_open |

**Limits**
- A full panic plate needs both `+withfleeing` (stands) and `+withrunners` (grass).
- Board rows, screens, TV, map dots and photos are blank: shots draw them in the rects. Fire, smoke, ice and sparkle come from rz_fx.
- Only the tods listed above were checked by eye; other combinations may bake but are unreviewed.
- Crowd layers are still images; a moving crowd needs a small per-frame offset of the layer.
- `runners` and `students` are one layer each: cast standing between them is not depth-sorted person by person.
- `cape_room` shelves look empty without `+withcapes`.
- `stadium_ground` stands are for shoes and shins only (hs about 1650 px).
- Any edit of an rz_sets*/rz_core file invalidates the cache; stadium plates take about 13 s each to rebuild.

## Build progress — rzC1
- [x] wiring: cast.py, sets.py, shots.py (placeholders), motionqa_cfg.py, audio_cfg.py, rz_kit.py, tools_c1/sheet.py
- [x] rz_climax.py climax frame (c01 + c07_n5) tested, flag research/.rz_is_wired set
- [x] shots_c01.py (sheets looked at, QA 0 hits)
- [x] shots_c02.py (flashback) (drafted, sheets looked at, QA 0 hits)
- [x] shots_c03.py (drafted, sheets looked at, QA 0 hits)
- [x] shots_c04.py (drafted, sheets looked at, QA 0 hits)
- [x] render, motion QA 0 hits, 4 frames of every shot looked at

## rzC1 build log
- rzC1: wiring contract = docstring of rz_kit.py. k.at(y, fn) queues people by floor depth; the plate's furniture and visible movables are put back over them. C2: `import rz_climax as CX`, beat `B(CX.STAGE, *CX.CAM_WIDE or *CX.CAM_BEN, "c07_climax…", "wide")`, painter `CX.frame(k)`.
- rzC1: Ben walks RIGHT toward the tornado, everybody else runs LEFT. Tornado stands at (4.2 m, z 31 m), true 40 m; Blaze is drawn 1.55x and Rosie 1.35x true size there so they read.
- rzC1: far runners are cached sprites of S0-S11 (motion QA does not see them), moving at the gait's own speed.
- rzC1: film.toml sfx_dir -> ../../sfx_library/island (categories live there).

## Build progress — rzC2
- [x] rz_kit_c2.py (photos, TV, folded cape, glow, live audience)
- [x] shots_c05.py
- [x] shots_c06.py
- [x] shots_c07.py
- [x] shots_c08.py
- [x] render, motion QA 0 hits, 4 frames of every shot looked at

## rzC2 build log
- rzC2: Omar leaves c05_n4 to the LEFT, away from Ben and from Rosie's corner, so he never crosses the circle. Hero Day is at night, so the sofa, TV and front-door shots use night plates.
- rzC1: rz_fx.tornado got embers=1. (size of the flying drops; .4 in the film, they read as balls close up).
- rzC1: KT.ring is clipped at the foot of the back wall (WALL_Y per set): the 3 m circle lies on the floor only, never on lockers or walls. Affects c05-c08 too (better, no change needed).
- rzC1: shots.py wraps ifnlib.bubble for this film: the tail ends on the cheek below the eye (core aims at eye height). film.toml bubble_left = c02_r2_01.
- rzC1: KT.text / KT.rrect take hex or an (r, g, b) tuple.
- rzC1 c02: little Ben runs, the hug is stretched in slow time until the word "fell", then real time. The circle bites for the first time there. Cast insert draws SORRY stroke by stroke behind the crayon.
- rzC1 c02: calendar insert = day tiles 3..30, today 10, nine days, red ring on 19 = Hero Day.
- rzC1 c03: day leaf MON..FRI top right in the first shot of each day (only text that is not in the lines). Pip's two windows stay broken on Monday only. Omar's EXCUSES notebook is my addition ("he'll need a lot more").
- rzC1 c03: Ben walks between the twins in FRONT of the lifted machine (z 6.6; the machine is at z 7.4) and is past twin II when it falls.
- rzC1 c04: at night Ben stands at (.5 m, z 3.1), 3.2 m from the fire lane: the fire works, and he still sees it all. c04_n9 ends on the street at night, not in the hallway (it was daytime there).
- rzC1: board after c04: ROSIE 1, TWIN I 2, TWIN II 3, BLAZE 40 (5,570, same as c06), PIP 57, GOAT GIRL 203, OMAR 410, BEN RANK 0.
- rzC1: WARNING `fk render --shots X` also renders every other shot that has no valid frames (it only forces X). I render with tools_c2/render.py through tools_c1/render_mine.sh (lock taken line by line).
- rzC1: 640 px look at 4 frames of all 120 shots done by two subagents (CLAUDE.md token rule) on out/c1/p; their A/B findings fixed, except those in the weak list.
- rzC1 c04: Ben and the cape cart enter only in c04_n3 (stage key without `withcapes` before that): while he is not there Blaze's hand may burn; from n3 on nothing of his catches fire.
- rzC1 c03: the ladder is drawn by shots_c03.tall_ladder (kit stage 1 alone shows only a stub). C2 can import it for kit scenes of c05.
- rzC1 c02: Omar steps over the line and his lobes go out by the true distance (< 2.97 m); "shh" gesture on "the only one who knows".
- rzC1 tools: tools_c1/sheet.py (--page N = 640 px pages), tools_c1/qa.py (same rules and hits as `fk qa`, no painting), tools_c1/words.py (words spoken in every shot).
- rzC1: the red ankle band is on Ben in every Hero Day shot of c01 (request of rzC2): `k.wear = {"BEN": dict(band="r")}`, a new optional field read by KT.finish (nothing changes without it).
- rzC1: c01_panic_run (request of rzC2): the runners in front of the lens now start behind Ben and stay outside his 3 m.
- rzC1: shots.py empties the paint queues after every frame (closures kept about 6 MB per frame alive, long shots ended in MemoryError). Bubble tail: cheek or hair is decided once per line, cheek tip .62 R below the eyes. **c05-c08 dialogue shots rendered before 08:27 still show the older, slightly higher tail.**
- rzC1 c03: ice melts back to the 3 m circle in .55 s as Ben walks in; his pencil lies at the bench end (the plate's own pencil is painted over by bench_pencil) and he takes it in the picture. Twins really pull (shear about the floor). Kids keep their order through n6_04, n7_01 and n7_02. Vale carries the scanner through the gate. Her shadow in the door pane runs right to left (seen from inside).
- rzC1 c04: nape() fills the back of Blaze's head with hair, in c04_n6_01 only.
- rzC1: waivers HEAD_EDGE / EDGE_CUT for c03_chocolate and c03_nobody_knows: Ben walks out of the frame.
- rzC1 c02: Omar stays inside the circle with dark lobes in c02_omar_knows (he jumped back over the line on the cut before); in c02_tape he kneels outside the line again and they glow.

### rzC1: what is weak (honest list)
- c02_n11_03 (flashback): little Ben is nearer than 3 m for a moment while Rosie still floats. Kept on purpose: the power bites for the first time at the hug.
- c02_n7_04 > o1: Omar is inside the circle, on the next cut he kneels outside it with the tape; the step back is not shown.
- c02_n10_03: Rosie leaves the frame in the last .5 s, only her trail and the cheering kids stay.
- c01: the stands are thin (red plate with little crowd); the running mass is on the grass. Runners right of the tornado also run left, past the fire.
- c01_n3_02: Blaze's scream is a small open mouth; the kit draws none bigger. Hands and eyes carry it.
- c04_n5 all_laugh: the seated plate crowd does not laugh, only the two rows of live kids in front do.
- c04_n7 > n8: "bigger, redder" ends on a huge ball, the next one is smaller: at full size it would cut into Ben's 3 m.
- c04_n9_02: he walks past a lit door on his way home.
- c03_n0a: the kit is a backpack outside and a wide case in the open close-up.
- Speech bubbles have their final size from the first word, so for about 1 s they look half empty (core behaviour).
- c02_lunch_alone is calm: about 2.6 s with only a camera move.
- Checking was done on 4 frames per shot plus motion QA (every 2nd frame), not on the running video.

**rzC1 DONE** (wiring, climax frame, c01-c04: 120 shots, frames 0-8077 rendered, motion QA 0 hits with the waivers written in the shots files, 4 frames of every shot looked at, changed shots looked at again).

## rzC2 build log (2)
- rzC2: RENDER: `fk render --shots X` only FORCES X; it also renders every other shot that has no frames yet (all of C1's half). I use `tools_c2/render.py <ids>` instead: same frame writer, same shotkeys.json, only the listed shots (`--probe` = crash test, 7 small frames per shot, no files). Run it under the same flock.
- rzC2: the core side drift (60 px/s) pushed people out of close frames; my chapters keep 12 px/s of it (`Chap.move`), INSERTS none.
- rzC2: Rosie "stands up" in the assembly by hovering out of row 3; the teacher drops at the edge of Ben's circle; Omar's photos are generated snapshots of real sets.
- rzC2: c07_n5 = c01_climax_wide and c01_climax_ben, painted by the c01 painters on the c01 clock with the c01 camera and drift. Two differences on purpose: Ben wears the red ankle band (put on in c06), and between them stands a new high shot of the whole field ("flood") instead of c01_panic_run, where runners cross Ben's circle.
- rzC2: c07_n10 "ball" is one screen arc (a true-perspective path leaves the frame above the camera). Elsewhere the metres are true.
- rzC2: Rosie's glow lives inside the circle for the last 3 m of the swoop and dies on contact, because the line says "her power dies the second she touches you" (and the approved move does it so).
- rzC2: after the fire the plates are night plates: empty stands while they fall, full stands again for "fifty thousand people, total silence" (they came back).
- rzC2: California 2018 is a TV archive picture seen from Ben's sofa; the reading says "OVER 200 KM/H", no exact number.
- rzC2: c08: BEN's row turns through numbers and ends on a star, NEW RANK; Rosie's pink cape covers the door sign until "Safety switch" is spoken. Shoebox moment is on the living-room sofa. Ben stands up from his seat to catch Rosie; June and Omar stay at the table.
- rzC2: motion QA pass: fixed cape held at the ribs (c05), Vale out of Omar's spotlight frame, Ben whole at the end of the scanner push-in, kids and Blaze turn and walk away instead of sliding, Rosie's slow walk into her room is foot-locked (c06), Blaze's arms wide of his face, breathing at the edge of the circle (c07), Ben out of the candle close-up, June sits down in .3 s instead of one frame (c08).
- rzC2: Omar's kit has ONE place on the landing plate from "below" to the silence (-5.35 m, 11.4 m deep): it no longer vanishes when the castle is up, and he no longer jumps between shots.
- rzC2: waivers (reason beside each shot): HEAD_EDGE / EDGE_CUT only for pans, tilts, entrances and exits through the frame edge and for backs of heads in the foreground; ELBOW / ARM_DIR for Rosie upside down in the loop and June's arm held away from both faces; POP c06_closes (the door shuts in front of Rosie); LOOKALIKE for the c02 lunch crowd in c08; SEAT_MISSING c08_june (on her way down to the bench).
- rzC2: tools_c2/render_lines.sh takes the render lock line by line. tools_c1/qa.py cannot do c06_n7 (it stubs the plate surface): use `fk qa` there.

- rzC2: cafe close shots of c08 keep the table's front layer (near=False removed): June and Omar sit BEHIND their table, the front bench covers the ring.

### rzC2: what is weak (honest list)
- c07_asks: in the last second the fire ball's glow lies over Blaze's hair and face.
- c07_turn: she dives out of the picture; the last ~0.2 s show only smoke and fire.
- c07_cant_stop: the fire ribbons round Blaze read as a tilted curtain of small flames, not yet as a column.
- c07_kit scene (below, cord, unfolds): large plain night grass; the grading is calm but a bit empty next to the fire shots.
- c08 stops / catch / air / down: the ring line still crosses the thin FAR bench (it is part of the plate).
- c08_lunch: at the very wide c02 angle Ben, June and Omar are small; Rosie's trail carries the shot.
- c07_n5 differs from the cold open until rzC1 adds the ankle band there (see requests).

**rzC2 DONE** (c05-c08: 123 shots rendered, motion QA 0 hits with the waivers above, 4 rendered frames of every shot looked at).

## Requests for rzC1
- rzC2: Ben wears the red ankle band from c06 to the end of c07, so the cold open (c01, and `CX.frame`) should show it too: `band="r"` in the `over` of every BEN pose there. My c07 shots add it already.
- rzC2: `c01_panic_run`: runners pass between the lens and Ben, closer than 3 m, and cover him.
- rzC2: KIT BUG fixed (rz_kit.py `ring`, one number: clip height 9000 -> 3e4). Since 07:05 the ring was INVISIBLE on every set without a WALL_Y entry (stadium, street, courtyard, assembly, air): the clip box ended at y = -1000. Sets with an entry are unchanged. **rzC1: please re-render your ring shots on those sets (cold open c01 and any street / courtyard / assembly shot rendered between 07:05 and 07:25).**

## Build progress — rzF3
- [x] rzF3 inspect originals
- [x] rzF3 patch and draft
- [x] rzF3 render and motionqa
- [ ] rzF3 verify cuts and report

## Build progress — rzF2
- [x] rzF2 inspect originals and share helpers
- [ ] rzF2 repair and render c05/c06/c08
- [ ] rzF2 motion QA, frames, cuts and report

## Build log
- rzF3: use only shots_c07 and out/rzF3. Lock direct batch writes to 23 IDs against pre-edit registry boundaries. Share the high-angle fire footprint and a 13942 contact clock through the ascent. Use rzF2 crowd and sofa helpers when ready.
- rzF2: use shots_c06.masked_crowd(k, amp=...) for stadium and C6.sofa_ben as already called by c07 (floor correction automatic). No shared kit changes planned.
- rzF2: C6.masked_crowd restores the clean projected stage after both crowd passes. C6.floor_pose keeps the hips and hand targets while lowering ankles/shadow. C6.sofa_ben uses right cushion so the coffee table clears the ankle. c07_n4_01 needs a fresh render by rzF3. Tested draft 11465/11900/11980/15956.
- rzF2: #7/23–25 restore pins, longer stamping sleeve, redraw lamp stem and hydrant after walk, opaque silhouette to sill. #8/9/26 redraw chairs at correct depth, reverse the row map including near row and raise motto. #10–13/27 walk past jamb, vector door with thickness, complete note at first close frame, moving shoe shadows and rotating star formation. Direct renderer compares registry bounds to pre-edit snapshot (no out/d/shots.json here).
- rzF2: revert n6 entry to original (draft starts too far inside with a shortened walk). Keep the empty doorway in n5. Serial QA uses the existing motionqa_run worker and analyser with map instead of a multiprocessing pool. No new waivers.
- rzF3: #1 draw lit hall and open leaf before runner. #2/4 use one flame skirt and high field. #3 use one time ramp and one pulse. #5/6 use C6 helpers and shift camera. #14–18 animate aisle sections, split column around Blaze, use Pip head and gust phase, place flier at exact 3 m, clear cape gap. #19 time stretch. #20 fold, unroll then inflate. #28 change foreground runner to S1. #29 moving gradient plus wisps. #30/31 cheer pose and two face-side filmkit offsets. No shared changes. Use serial map for motionqa because even --workers 1 forks.
- rzF2: #21 lock Blaze palm to projected x=Ben−3m at identical depth and clip candle to powered side. #22/36 additive rz_moves.finale(clearance=0., arm_in_front=True) used only by c08 finale (grep all shots). Raise approach 65 cm, taper to original contact, keep both arms behind Ben. #31 use filmkit per-shot bubble offset. #32 shift June 30 cm along bench and relax arm. #33–35 grip at wristband, withdraw both hands, keep c02 tray through question. Include affected c08 reaction, catch, landing and question shots.
- rzF3: draft corrections widened the sofa and long fall, kept the tilted landing field under Omar, lifted Ben’s bubble above Blaze, replaced hard breakup strips with an alpha ramp. Review samples listed by node out/rzF3/review.js.
- rzF2 IMPORTANT rzF3: stride 1 reported SEAT_TORSO. Refresh c07_n4_01 after reloading C6.sofa_ben. Corrected cushion depth to front edge (3.57 m) and bed edge (4.025 m), floor just forward of each. Reframing n5 exit to keep jamb on screen for HEAD_EDGE.
- rzF2: full-size review 8607–8709 and street/window cuts confirms sleeve and lamp depth. Trim window to inside the flower box after seeing flowers under the shadow at 9619. Recheck after rendering.
- rzF2: first #21 rig measurement found +0.0355 px from the rounded rig height. Use K.height/PPM exactly. Move candle camera up, widen and lower n5 purpose to include Ben, reuse June's separated lunch placement in the following wide.
- rzF3: full pass under one flock finished 23 shots 1568 frames. Serial stride 1 zero hits. Review 114 full JPEGs in chronological order including both sides of cuts.
- rzF3: full review moved gust start onto lip, switched to S5 and S10 to avoid repeating green cape, masked tower, flags and tent, skipped thin aisle strips, refreshed sofa per rzF2.

- rzF2: full review confirms the stage is clear but found the same crowd overlap on speakers, flags and the tent. Apply rzF3’s projected stand_crowd clips locally to the four c06_n9 shots only. Preserve c07 calls. Door nameplate is readable, with simpler star detailing than the following plate. June’s note reads correctly from frame 11573.
- rzF2: reviewed 4 full frames each and cut neighbors through c06, including refreshed exit, bed and sofa. Ankle and shadow now on rug. Keep original reverse TV shot at 12077 despite its more centered pose. Recheck stadium after clipping.
- rzF2: resumed with prior c08 render active. Keep training observers at fixed world positions in candle, thanks and annoyed after seeing an empty background at 15519. Refresh those three cuts and c06_n9 under the same lock. Skip other completed c08 shots using render8.log.
- rzF2: review 9618–9688, 15795–16077 confirms window, spacing, relaxed arm, grip and withdrawal. The unsupported insert looked suspended once both hands left. Add the coffee tabletop and contact shadow in kept.
- rzF2: checked 16078–16378. Keep the time jump at 16157 (Ben up, June shifts), tray holds and shoes clear heads. Raise catch camera 42 plate pixels to unclip hair at 16256. Move dialogue anchor slightly up and left to separate it from Ben’s hair at 16354.
- rzF2: checked hold, descent, floor contact and final question through 16693. Ben’s hair briefly hides part of Rosie’s face as she comes down. Leave the overlap because their heads touch during the hug. Removed the temporary renderer skip after the resumed batch.
- rzF2: stride 1 c08 flags June elbow at 15911–13 and partial head at 16210–25. Sweep hand down on a wider arc and move the purpose camera right, keeping June inside.

## Build progress — rzG1
- [x] rzG1 inspected original frames for 1,4,5,17–28 including 13330
- [x] rzG1 MUST 1,4
- [x] rzG1 poses and action 5,17–23
- [x] rzG1 details 24–28
- [x] rzG1 motion QA, cuts, full frames, report
## Build log
- rzG1 use shot-local changes and locked direct batches. October 10 to 19 is the reveal countdown, October 31 is Hero Day. Use existing lift argument across hug and fall.

## Build progress — rzG2
- [x] rzG2 2 ladder and downstream continuity
- [x] rzG2 3 June
- [x] rzG2 6–10,29 gym and lab
- [x] rzG2 11–16,30 arena and house
- [x] rzG2 motionqa, frame/cut review and report
## Build log
- rzG2 Resume from render.log. Keep five completed renders. Use shared lock and serial renderer for all remaining runs. Widen phew because the wave clips the top at 4689.
- rzG2 Complete. All 15 findings in out/REPORT_rzG2.md. Stride 1 zero hits across 1206 frames and again on the final 102 crowd frames. Full-size samples and cuts reviewed.
- rzG2 12 retain the seven close-up students in the wide shot too. Keep the first two seating rows clear behind them.
- rzG2 At 7650/7651 the new mid layer hid the lane fence. Restore front layers behind Blaze in both revised night shots.
- rzG2 QA EDGE_CUT 5455. Widen chocolate and remove obsolete HEAD_EDGE waiver for stationary Ben.
- rzG2 Full size review 5458–5553 showed S7 and S2 shoes on machine. Move both outward and sort machine in front. Re-render and repeat QA for both.
- rzG2 12 remove clipped floating HA, vary lean and raise one arm per laugher. Start seated crowd neutral while S6 laughs first.
- rzG2 Follow independent findings only. Preserve bounds and audio. Inspect downstream kit uses before selecting renders.
- rzF2: frames 15518–15661 show the rail disappearing in front of the observers and S9 shoes directly behind the candle. Restore the training front layers throughout n2 and move S9 along the fence in all four angles. Repeat n2 render and stride 1 QA after current QA exits.
- rzG1 widened hug to clear hair. Lower Blaze knees, reach left, vary runner depth, move foreground runner left, raise academy trajectories.
- rzG2 2 use the plain pack plus strapped yellow ladder. c05, c07 and locker have no second ladder. 3 keep June’s blue and gold, pleat fabric below a clasp. Later June has no cape prop.
- rzG1 5/28 lower fist, extend finger, remove 29 repeated kneeling draws from tick loop. 20 move entrant right. 21 keep folded cloth, scallop cape edge and position dialogue by shot. 22/24 widen selfish shot, offset balloon, use sideboard wall sample and smaller cup. 23 mirror plaster only. 26 cyan wake, 27 opaque lobed cloud contracts as one (both old shots use same transparent painter).
- rzG2 6–10,29 separate Omar’s arms, tie tissue and puff to Pip, glow on ice, keep Ben at the side until n7_02, reuse scattered bars and keep S7/S2. Optional rz_moves.twins_lift floor_spill defaults False. Only n6_03 opts in. n6_01/02 are pre-drop, n6_04 settled.
- rzG2 11–13 use hand-anchored smoke, restage seated arena with the original random seed and laughing faces, use arena plate on TV.
- rzG1 draft corrections: #19 is climax_ben (disable near runners there only, restore panic_run). Paint high field behind tornado. Anchor cyan trail to returned ankle, place trophy right of flowers and lift Blaze balloon above flight.
- rzG2 14–16,30 use a neighbour numbered 16. Repaint local night mid layers without additive lamp flares. Restrict new flame, light and trail to n7_01 and n7_05.
- rzG1 direct batches complete for 1,4,17,18,19,c01 #25 and 5. out/rzG1/review.txt lists adjacent, four in-shot and adjacent frame per ID. Use check.py for serial stride 1.
- rzG1 resumed from pause. Keep the nine unfinished draft fixes. Pan down from 32 units higher in n11_04 because the raised hover clipped hair at 3290. Recheck this shot separately.
- rzG1 at 2520 the finger was beside the smile and brushed the glasses. Shift grip right by .034 body heights and shorten finger to .068.
- rzG1 #19 also affects c07_n5_03 via _again("climax_ben"). Include its stale frames. Resume batch terminated with 143 after r1, repeat n1_01 in full.
- rzG1 #20 at 1273 the shadow still crossed the desk side, so move S6 another .68 m right and stop short of the group. #21 shorten seams by three samples to stay inside the scallops.
- rzG1 #24 connect small trophy bowl to stem locally after spotting a gap at 2982. Leave shared trophy unchanged.
- rzG1 resume.log confirms all nine completed including n1_01. QA found BUBBLE_FLIP at 1705. Pin high left of Blaze while keeping the cloth path clear. Retry interrupted lock queue.
- rzG1 #21 extra frames 1723–24 show tip occlusion. Reduce arc from .45 to .19 m, retaining throw endpoints and timing.
- rzG1 completed all 15 findings. Reviewed full frames and cuts in out/rzG1/review.txt plus 1705,1723,1724. Stride 1 clean for 19 shots and final cape retest. See out/REPORT_rzG1.md.

## PAUSED by the owner 2026-12-22 ~09:45 (lead) — how to resume
- READY: c05-c08 (rzF2, rzF3 + lead check; motion QA ok), sound out/audio.wav (219 cues).
- OPEN: c01-c04 fix round. rzG1 (c01,c02) and rzG2 (c03,c04) were stopped in mid-work; all four files compile. The code for findings is largely written, but only frames 131-181, 389-502, 615-694, 2464-2603, 3223-3350, 3548-3595, 4019-4123, 4962-5192, 5644-5699, 13288-13339 were rendered after it.
- RESUME: `for j in rzG1 rzG2`: relaunch `tools/cxrelay.sh research/job_$j.txt $j` in a systemd scope (they read NOTES + checklist and go on; Codex .codex free after 10:07, seat3/seat4 had credit, seat1/seat2 out of credits until ~15:15). If no credit: finish by hand from research/rz_findings_c01_c04.txt.
- THEN: `python3 out/lead/stale.py 0 1 c01,c02,c03,c04` (and c05-c08 again: c07_n7_02 flashback changed) → `out/lead/r.py <ids>` under flock → motion QA c01-c04 → look at the changed shots → `fk . assemble` → master check (island/tools_d/check_master.sh as model) → package + thumbnails (film hero, power on an in-world sign) → show the owner. No publishing without the owner's word.

- LEAD 2026-12-22 10:40: the owner freed the RAM. Up to 4 render/QA processes per helper are allowed now (one shot per process, ulimit -v 1500000 each). rzG2: out/rzG2/run already does this with its own lock out/.render_rzG2.lock. rzG1: use the same pattern with out/.render_rzG1.lock. Never render the same shot in two processes.

## LEAD 2026-12-22 ~11:30: fix round closed
- rzG1 + rzG2 done (30/30 findings, reports out/REPORT_rzG*.md). Stale check of all chapters (out/lead/stale3.py, 3 frames per shot, 6 processes): 12 stale shots re-rendered. Motion QA stride 1: c01-c04 complete + every changed c05-c07 shot = 0 hits (out/lead/qa).
- Lead fix: Blaze's cape in the eye of the fire stood up like a board; _panic_pose now sets _vel=(-1.6,.2) (c01_n3_02, n3_03, c07_n6_01).
- Known, left: Omar's rolling kit in c05 has a small grey ladder, the backpack kit in c03 a tall yellow one.
- Now: `python3 out/lead/asm.py` (fk assemble with more ffmpeg threads) → out/final.mp4; thumbnails job rzT (Codex) → out/thumbs; package text is in ~/Desktop/YouTube_uzun_videolar/rankzero. Then master check, copy mp4 + thumbs, show the owner. NO publishing without the owner's word.
- LEAD 11:20: final.mp4 (556.5 s, -14.2 LUFS, no freezes/black/silence) + 3 thumbnails delivered to YouTube_uzun_videolar/rankzero. Waiting for the owner.

- 2026-12-22 FINAL thumbnails: thumbnail_1.png = "my powers?!" fire stops at the bubble (main), thumbnail_2.png = "my powers?!" with Blaze (A/B). Upload JPGs: research/thumbs_dec22/rz_up_1.jpg, rz_up_2.jpg. Owner approved the film 2026-12-22 ("paylaş"). SCHEDULED on YouTube for 2026-12-23 22:00 Baku: youtu.be/O_ipmvlMQGU, 2-thumb A/B set, end screen last 8 s.
- 2026-12-23: V4 thumbnail approved by the owner, set in Studio, old A/B test removed (research/thumbs_v4/rankzero.png).
