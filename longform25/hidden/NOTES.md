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
