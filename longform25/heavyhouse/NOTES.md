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
- [ ] A fixes c02/c03 (19 items) · [ ] B paint c01, c04–c08 · [ ] C render/qa/strips/audio/assemble/short
- 02:31 both helpers hit 5-h limits (hesab2 → 05:20, hesab3 → 05:30). research/relay_heavy2.sh keeps re-running job_heavy_build2
  as a continuation on whichever account has quota (log research/relay_heavy2.log, done flag research/.done_heavy_build2_full).
