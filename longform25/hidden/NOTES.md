# hidden — "What If You Were the Strongest but Pretended to Be Weak?"
Started 2026-12-16. Topic = owner pick from long_outliers scan (Kokishin vfAHO6LwIlc 191k, 16x median).

## Hook research (2026-12-16, subagent watched first 75 s of 4 hits; files in session scratchpad/hooks)
- Miko 1000-lb weights 7.9M: flash-forward climax at 0:00, visible unexplained object (1000 LB band), "Three weeks earlier" at 0:26, premise 0:20, 5 cuts/10 s.
- Ifverse reaction 10x 4.7M: impossible act shown first (fly, falling cup), friend asks "How?", premise 0:27.
- IFNation bunker 3.1M: kid under pressure at sec 1, premise 0:28, "At first, it's amazing".
- Kokishin (our topic) 191k: opens on weakness, no mystery in sec 0 — weakest hook of the four.
- Rules: show the result before the cause; stack loops (1–2 s, 5–8 s, 15–20 s); a loop can be purely visual; close one loop while opening the next; every loop must close in the video.
## Owner rule (2026-12-16): hook = viewer SEES the unknown first, then ~4 spoken questions, then wants to know.
Approved hook: handprint in truck grille → Q1 who / Q2 why hunted / Q3 palm mark / premise 0:20 / Q4 the past → promise "who tells them".
Our older hooks (nevermiss, luck, language) said the power in the first sentence and answered everything by 0:15 → no open question
for the middle (matches Studio data: intro OK, middle retention weak). New: loops close late (Kane c06, past c06, patch c07, name c08).
## Script v1 2026-12-16: lines.py, 109 lines, 1,318 words ≈ 8:05. Third-person narration. Awaiting owner OK.

## 2026-12-16 night — VO + BUILD v1 (owner asleep: "hər şeyi hazırla, heç nə soruşma")
- VO: voices_eleven.py, 109 lines (Brian N, Sarah MOM, Eric KANE, Daniel NEWS, Charlie COACH, WIV Ben/Maya/Omar/Rosie, Tyler = WIV Tommy voice).
  7,725 chars (Starter plan). timeline.py: whisper retry w/o prompt when words < 80 %, tail words cut; short dialogue padded to 1.75 s; 9:18.
- Engine: hdcore (copy of nmcore), hd_cast (hood/raincoat flags, sleeve heart patch|hole|new, Kane/Guard suits), hd_sets (new rainy street with
  bus stop on the RIGHT of the crossing, city night, cafeteria filled, news, mall elevator, parade+crane+river, Maya corkboard room, Kane lab,
  sepia bridge, football stadium), shots_hd (~170 shots), naudio_hd (sfx_library/hidden = links + Freesound drone/stomp/alarm/siren/laugh).
- Titan = true scale only in far shots (people FAR=.13); close shots show fist / chest pod only.
- Inserts all use camera (1200,675,1.0) and draw full-frame.
- Short: short/lines.py + short/voices.py + short_hd.py (Except Ben: "everybody is exactly as strong as they look").
- Package texts in ~/Desktop/YouTube_uzun_videolar/hidden.
- v1 rendered 9:18 (out/final_v1.mp4). Subagent full-film QA → ~55 items; fixed in v2 (backups *_v1.py):
  heart continuity automatic (heart_state: patch → hole from c04_n8 (+ c01_m1 flash-forward) → new from c08_n5; none on little Ben),
  flat recessed handprints (no glove), truck without driver (asset driver smiled), arm-wrestling seated on chairs at a small table,
  Maya seated, bus lift palm under the front bumper on the road, elevator car with passengers + scared crowd (hands on head),
  folded beam half-sunk, Titan rebuilt (joints, visor, goalpost held up, punch reaches Ben via fist_to, real sit), pod close-ups
  (Tyler seated, hinged hatch, lifted by the collar), medium jump shot, 50-yard line centred, Omar with a visible card + SCOREBOARD door,
  police with badges + cuffs (hands at chest), news screen lowered (headers not cut), anchor in a plum blazer, Kane behind a low podium,
  phone shows rain/truck/blur clip, bridge rail in front of the car + splash, Dad in the car, cage visible, barbecue with grill + family,
  lapel pin inserts, new heart bigger + needle, kitchen calendar DEC, 3 WEEKS EARLIER moved up, under-table jar insert redrawn.

## 2026-12-16 evening — v2 packaged, OWNER REVIEW: "xəta çoxdur" → NEXT SESSION = motion/logic QA + fixes (v3)
Package copied to ~/Desktop/YouTube_uzun_videolar/hidden (film v2 9:18, Short 43 s, texts, thumb prompts, final_sheet.jpg).
Owner's complaints (2026-12-16):
1. Walk cycles that don't travel (walking in place) and the background never pans → characters must move across the set
   (x = x0 + v*p) and/or camera pans with them (shots_hd move()). Candidates: c03_n7_01 hoodies (Ben walking at fixed x 1200),
   c02_n7 backpack (Omar walking, Ben carry_pose = walking at fixed x), hallway extras mood="walk" (students() never move),
   c05_n5_03 omar_finds (Omar walking at fixed 1100), mall_wide / school_wide extras, c04_n1 hired.
2. Logic/placement errors everywhere — a full MOTION strip QA (6 frames per shot) is needed, not middle frames only.
3. Rope: the strand/knot marks are drawn at RX±8 vertical while the bent rope runs from (RX+40,120) to (RX,bottom) → draw marks ON the rope line.
A motion-QA subagent was started at the end of this session (results may be lost by /clear): re-run it first —
prompt idea: motion strips for all ~176 shots (walking in place, frozen shots, pops, continuity between cuts, depth order, rope marks,
hands not on props, picture vs line), output list with code-level fixes; then fix, render v3 (rm -rf out/frames; ./build.sh), re-copy package.
Owner: weekly limit resets 2026-12-17.

## 2026-12-16 late — v3 session
- out/strips/strip_NN.jpg = 6-frame motion strips for all 176 shots (scratchpad strips.py); motion-QA subagent re-run on them.
- Walk fixes done: walk_dx()/kdx() = foot-locked distance from ifnlib gait "travel"; students(mood="walk") travel in a back lane
  (floor-45, h*.9, wrap); hoodies/school_wide Ben travels; backpack + hired = camera follows (move() follow dict); omar_finds walks in 650→1100 then stops.
- Rope strand marks now sit on the bent rope line.
- 2 QA subagents → ~70 items total. Written as codex_v3_fixes.txt (38 items) + codex_v3_fixes2.txt (25 more). Codex round 1 running
  (codex_v3.log → out/.codex_v3_done), round 2 queued after it (codex_v3b.log → out/.codex_v3b_done). Backups: *_v2walk.py / *_v2.py.
  qa_grid.py = render any frames from current code into a grid.
  NEXT: when both done → check Codex reports, motion-strip QA of changed shots (subagent), rm -rf out/frames; ./build.sh; copy package.
- 2026-12-16 ~23:xx: Codex rounds 1+2 DONE (reports in codex_v3.log / codex_v3b.log, all items "fixed", sampled checks only).
  v2 film kept as out/final_v2.mp4. Full v3 render started (out/build_v3.log). NEXT: strips.py on new frames → QA subagent → fixes → package.
- v3 render #1 (out/final_v3a.mp4 after rename) QA'd by subagent: ~145 shots OK, 9 severe + 10 minor left → codex_v3_fixes3.txt,
  Codex round 3 running (codex_v3c.log → out/.codex_v3c_done, writes out/changed_v3c.txt). Background chain then deletes those
  shots' frames and runs ./build.sh (out/build_v3c.log). NEXT: re-strip only changed shots → quick QA → copy package.
- Round-3 QA (subagent on 53 changed shots): all fixes OK except Rosie crossing → I rewrote crossing(): Rosie walks L→R on the
  crosswalk 1150→1400→1580→1640 (back to the truck), Ben at the bus stop 2080 in rain_wide. Also land_crack drops in tucked from
  above; curtains = Mom beside window, one hand. Final rebuild running (out/build_v3d.log). Backups shots_hd_v3b/v3c.py.
  Known minor leftovers (not fixed): rosie_kneel legs slant (c03_n5_01), gym extras cut at frame edges (c01_t1_01, c01_n4_03),
  Ben's hand at side of Tyler's neck/hood (c07_n9_01).
- 2026-12-16 23:49: v3 FINAL copied to ~/Desktop/YouTube_uzun_videolar/hidden (film 9:18, Short, final_sheet.jpg). Awaiting owner review.
- 2026-12-17 08:31 v3e via filmkit (incremental, 7 shots/607 frames in 19 s): Rosie cower → hands_on_head (FACE_COVER x5), cousins arm-wrestle seated on chairs (cafeteria pattern). Package updated.
