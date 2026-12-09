# invisible — "What If You Were Invisible to Your Own Family?" (IFNation house format)
Started 2026-12-09. The owner chose the topic. Length 12.5 min (2,037 words), 106 lines. Hero LEO in the BLUE hoodie.
Story rules, cast, places and facts are in the docstring of `lines.py`.
Beats: gets bigger 26 %, turn 43 %, low point 66 %, climax 72 %, decisive line 80 %. Dialogue is 7 % of the words.

## Codex helper (new 2026-12-09)
Codex (`codex exec`, rules in ../../AGENTS.md) does the engine and render work. I keep the story and the final QA.
- Job 1 (running): ifnlib v2 = faces and bodies at the IFNation level, plus held props (phone, box, cup, book). Output and
  report go to `../ifn/v2/`. The v1 backup is `../ifn/ifnlib_v1_backup.py`.
- Job 2 (after job 1 is checked): motion = walk, run, sit down and stand up, pick up, hand-off, turn, jump.
Check the Codex limit after each job (see memory codex-helper).

## NEXT
The owner approves the script → `pipeline/newfilm.sh grandma invisible` → copy gcore/gprops → `voices.py invisible all`
in the background → sets (Codex) → shots → QA → render → audio → package.

## Session 1 progress (2026-12-09)
- The owner APPROVED the script ("ssenari yaxşıdır, davam et"). `newfilm.sh grandma invisible` was run, gcore/gprops/gaudio
  were copied, vo/refs were copied, and `voices.py invisible all` is running (log vo/run.log; count with `ls vo/*.wav | wc -l`).
- Codex job 1 is done (ifnlib v2: faces, held props). Round 2 (arms not chicken-winged, bigger phone at chin height,
  open laugh mouth, bigger eyes, thicker sleeves) is running.
- Planned Codex job 3 = NEW master sets in `isets.py` (new palette; grandma already used the rlib kitchen):
  1 Park kitchen + dinner table for 4 + fridge with Mia's drawing (day and night); 2 living room with piano, stairs,
    chandelier, couch, TV; 3 Leo's room in 3 states (his room → white guest room → "Mister Maple's Room" museum with
    rope barriers); 4 Maple Street front lawn by day (house facade, news vans, T-shirt stand, crowd layer);
  5 the same street at night for the climax (8,000 crowd, giant countdown screen, lights, news van with a roof).
  Reuse rlib for school: hallway, classroom; Theo's porch = street_night.
- ifnlib upgraded by Codex and checked by me: v2 = faces, thicker sleeves, open laugh mouth, holds 'phone' / 'phone_out' /
  'box' / 'cup' / 'book'; v3 = motion functions walk / run (front + profile), sit_down / stand_up (chair seat .27 H),
  pick_up / put_down (squat), hand_off, turn, jump, wave, point, hug, cry_shake, laugh_bounce, feet_lock. Demos in
  ../ifn/v3/out. gcore.py still has to be wired to the new motion functions when the shots are built.
- Codex job 3 (sets in isets.py) is running → check out/sets1.jpg.
- Codex job 3 is DONE: isets.py has 9 sets (contact sheet out/sets1.jpg, checked by me, OK).
- Codex job 4 is running: the film CAST in gcore, BISCUIT the dog in gprops, the ifnlib motion functions wired into gcore,
  shots ish_a.py = c01–c03 on the fake timeline, plus sheets. Staging rules: the family never looks at Leo, Biscuit always does,
  and screens never show Leo. Codex usage after job 3: 35 % of the 5 h window, 6 % of the week.
- Shots c01–c03 (ish_a.py, 106 shots) were built by Codex and fixed in 3 rounds after my review: black heads (not skin-coloured),
  reserved family colours (red Mom, green Dad, purple Mia, blue Leo, orange Theo; extras never wear these), gorilla, hedge.
  All of it is checked. Codex is now doing ish_b.py = c04–c06, plus the shot-18 couch fix. c07–c10 come after the 5 h window
  resets (21:13). Codex was at 56 % of the 5 h window and 9 % of the week before ish_b.
- ish_b.py (c04–c06, 63 shots) is checked and OK. Small fixes for later: shot 111 (Leo is far from the ladder when Graves
  falls; he should be at the ladder's foot), and the door study (150–151) should clearly show two men CARRYING the door.
  Codex was at 67 % of the 5 h window → paused until 21:13. Then: ish_c.py = c07–c10 + these fixes.

## STATE at the end of session 1 (2026-12-09 ~21:50, PC shut down at the owner's request)
- Voices: 106/106 done. Bad takes swapped from vo/alt (dad1 r2, dad2 r1, mom10 r1). c02_mom2 text changed to "Ha! Very funny."
  and regenerated. Remaining check flags are false (short lines, "Mr." vs Mister, digits).
- REAL timeline is built: 656.8 s = 10:57 (out/global.json). Do NOT run `timeline.py fake` again.
- Shots: ish_a (c01–c03), ish_b (c04–c06), ish_c (c07–c10) = 249 shots, all re-anchored on the real timeline
  (shortest 1.21 s). Sheets: out/ish_c0X_final.jpg and out/ish_c10_final.jpg. I checked them all.
- FIX FIRST next session (Codex, then a sheet re-check):
  1. c08 INTERIOR shots (park_living: 189, 192–194, 196, 198, 210–223) are in DAY grade with a daylight window, but it is
     midnight → night grade, a dark window with the street lights / crowd glow outside, warm lamps on.
  2. c08 the host stands in front of the countdown digits (185, 188) → move him beside the screen.
- THEN: `python3 gcore.py render` (SP=6 workers → out/frames) → audio (gaudio.py: beds + SFX cues for this film: piano note,
  floating spoon whoosh, crowd, ladder fall/impact, phone ding, countdown beeps, crowd chant "Leo") → assemble → package
  (title, description with the 4 fact sources, Gemini thumbnail prompt per thumbnail-style) in ~/Desktop/YouTube_uzun_videolar/invisible.
- Codex at the end: 11 % of the 5 h window, 12 % of the week. Its session has all the context: `codex exec -c sandbox_mode='"workspace-write"' resume --last ...`

## FINISHED 2026-12-09 ~23:30 (session 2)
- Codex fixed c08: interior night grade, and the host is moved off the countdown digits. I checked the sheet.
- gaudio.py was rewritten for this film (cues and moods; music stops at "hands" and turns warm from Mia's line). The grandma version is kept as gaudio_grandma.py.
- Full render: 19,703 frames. final.mp4 is 10:57, −14.4 LUFS, peak −3.0, no freezes or black frames (0.5 s of quiet only at 0:00).
- Package: ~/Desktop/YouTube_uzun_videolar/invisible (mp4, title_and_description with chapters + fact sources, srt,
  Gemini thumbnail prompts A/B/C + style_reference.png). NOTHING POSTED.
- Not done: the thumbnail outlier scan (thumbnail-style step 1) was skipped to save tokens.
