# money — "What If Your Money Doubled Every Day?" (IFNation house format)
Started 2026-12-10. Owner: 1 video/day now, slow + detailed, quality first ("heç nəyə tələsmə").
Script v3 (film scenes + emotions + Lily crush) in `lines.py` — owner rejected v2 as "AI word pile, too neutral".
World rules, numbers, cast, places, facts: `lines.py` docstring. Recurring cast from mayor (Owen BLUE, Kai ORANGE, Rosie PINK, Mom RED).
Beats: premise 0:22, gets bigger 27 %, turn (helicopter → prices) 42 %, Kai 53 %, Mom 61 %, Rosie buried 69 %, low point 75 %,
climax 79 %, "I don't want it." 88 %, resolution 93 %, mirror = Rosie's own cat bank, two pennies.
## NEXT
Owner reads/approves the script (may change) → then storyboard phase (one keyframe per scene, one sheet) BEFORE building.
- 2026-12-10: Owner APPROVED script v3 ("əla"). Defaults taken: length ~10 min as written (option A), Lily = YELLOW-GREEN hoodie.
## NEXT (new session): storyboard phase
One keyframe per scene (17 scenes, EMO line above each in lines.py) on ONE sheet → owner check → then voices + Codex build.
Faces must show the emotions (cry, shout, laughing-crying, shaking hands, hugs) — check ifnlib emo set covers them first.

## Session storyboard (2026-12-10)
- ifnlib: new emotions blush / laughcry / scared / shame (additive; backup ifn/ifnlib_pre_money_backup.py).
- `storyboard.py` → out/storyboard.jpg (18 keyframes: c07 = a crash + b hug), per-panel camera CAM, bubbles in screen space.
  Sets are rough placeholders (composition/emotion check only); Codex builds real sets later.
- Known weak spots (v1): poses still stiff (no real digging/shouting/hugging acting), c16 cast too small, sets plain.
- NEXT: owner feedback on the storyboard → v2 → voices + Codex build.
- ENGINE SPRINT step 1 DONE (2026-12-10): ifn/acting.py (30 poses + 5 contact helpers), test sheet ifn/out/acting_test.jpg;
  storyboard v2 uses it (out/storyboard.jpg). Owner: "işi sənə buraxıram, nə lazımdırsa et" (full autonomy for the sprint).
## NEXT (new session) — engine sprint step 2: SET KIT
Reusable detailed sets in the IFNation look (bright, clean, full of props, day/dusk/night variants) as ifn/sets_kit.py:
kitchen, bedroom, bakery+lemonade stand, bank, bike shop, grocery checkout, street/Main St, warehouse+penny mountain,
garage, studio, car interior. Test: re-render storyboard v3 with kit sets. Then step 3 camera grammar (shot types,
push-in, reaction cuts), step 4 emotion transitions + props in hands (hammer, cash, cup, necklace), step 5 auto-QA.
Weak spots still in v2: c16 cast too small (needs closer camera), c06 car is a toy, c02 Mom sits on nothing.
## Sprint step 2 (2026-12-10 15:25): SET KIT delegated to Codex
Task: ifn/codex_setkit_task.txt → ifn/sets_kit.py (draw_set/MARKS/bake, 12 sets × day/dusk/night), test sheet
ifn/out/sets_kit_test.jpg, storyboard v3 (old sheet kept as out/storyboard_v2.jpg). Log/report: ifn/codex/.
NEXT: check report + both sheets myself (one subagent max for QA) → fix → step 3 camera grammar.
- 2026-12-10 ~16:00 owner went to sleep: "nə lazımdırsa məndən soruşmadan edərsən" → continue sprint steps 2→5 autonomously,
  keep Codex 5 h window < 70 %, weekly ≈ +14 %/day max; set-kit fix round 2 running (ifn/codex_setkit_fix1.txt).
## Sprint state 2026-12-10 ~19:40 (owner asleep, autonomous)
Steps 2–5 done: storyboard v4 (out/storyboard.jpg, kit sets, c16 restaged by me, auto-QA 0 issues),
camera/emotion/autoqa modules + 8-s demo ifn/out/sprint_demo.mp4. Codex: 5 h 12 %, week 31 %.
c09 now: detailed helicopter + layered crowd (kit: helicopter(), crowd_layers(), black heads).
NEXT: owner looks at storyboard v4 + sprint_demo.mp4 → if no frame is "flat", engine closed → voices + Codex build of
the money film using sets_kit/camera/emotion, autoqa on every frame.

## Build phase started 2026-12-10 ~20:30 (owner: "davam et" = storyboard v4 + sprint demo accepted, engine CLOSED)
- VOICES map set in lines.py (Lily = zia.wav, Dex = brock.wav, Pratt = mom.wav fx old, Anchor = news.wav); refs in vo/refs.
  `pipeline/voices.py money all` running in background → vo/run.log, vo/queue.log, report vo/check.txt.
- Codex job build1 (codex_build1.txt → codex_build1.log): mcore.py + timeline.py (fake) + mcast.py + glasses_test +
  msh_a.py c01–c04 with ifn modules, autoqa on all frames, sheets out/c0{1..4}_sheet.jpg, report out/report_build1.txt,
  done flag out/.build1_done.
NEXT: when the flag exists → read report, my QA of the 4 sheets (one subagent max, ask owner first) → fix round →
build2 = c05–c10 (needs cafeteria/studio/helicopter sets from kit) → build3 c11–c17 → real timeline → render → audio → Short.

## Build1 reviewed 2026-12-10 ~20:30
- build1 done (43 shots c01–c04, autoqa 0). My sheet review: c04 good; c03 blanket fort broken (standing kids, floating pennies),
  lamp cone = cape in c01, empty wall behind Rosie cu, unreadable card c02_n2_03, too much haze/blur c02, Owen self-hug repeated.
- SCRIPT FIX (logic): doubling is 6:00 AM, so the climax is now 5:58 AM (c01_n1, c16_n1 "By five … counting down to six", c16_n4
  "Five fifty nine"); Mom = red hoodie + hospital badge (c02_n1 text). Old text: lines_pre_timefix.py.
  → after the voice batch ends: delete vo/{c01_n1,c16_n1,c16_n4,c02_n1}.wav and run `pipeline/voices.py money all` again
  (list in vo/REGEN_AFTER_BATCH.txt). Later c15/c16 sets: pre-dawn, not midnight.
- Codex fix1 running: codex_fix1.txt → codex_fix1.log, report out/report_fix1.txt, flag out/.fix1_done.
NEXT: check fix1 sheets (c01–c03 only) → build2 = c05–c10.
- fix1 checked by me (c01–c03 good: fort, 05:58, badge, crowd behind Rosie, varied poses). Leftover: Owen's kneel feet over mattress edge (sent with build2).
- build2 (c05–c10) running: codex_build2.txt → codex_build2.log, msh_b.py + msets.py (cafeteria, landlord hallway), report
  out/report_build2.txt, flag out/.build2_done. NEXT: my sheet check c05–c10 → fix2 → build3 c11–c17.
- build2 done 20:47 (78 shots c05–c10). My review → fix2 (codex_fix2.txt): car interior broken, giant pig in garage, noodle arm
  c06, floating pickle jar, beer-mug "jug" → pitcher, tiny necklace, host looked like Dex, helicopter on the sign, Germany boxes,
  basket/backpacks/phone. Flag out/.fix2_done. Voices 25/95 at 20:50 (~2 h left).
NEXT: check fix2 sheets → build3 c11–c17 (warehouse night/pre-dawn, bike shop fight, grocery, main street crowd, climax).
- fix2 checked 20:58: car/pig/pitcher/host OK. Leftovers (c06 kneel, c08 Owen on sofa + risers, c06 Mom in car) folded into build3.
- build3 (c11–c17) running: codex_build3.txt → codex_build3.log, msh_c.py, flag out/.build3_done, report out/report_build3.txt.
NEXT: check c11–c17 sheets (c16 climax most carefully, match c01) → fix3 → when voices done: regen 4 lines, timeline real, render.
- build3 done 21:10 (92 shots c11–c17). c11–c13 good. fix3 (codex_fix3.txt): floating sit on pile, tiny climax hug, pig-hit shot,
  clone crowd, firemen coats + sleeve, buried cars, pan-washing tray over face, beer-mug jug in c04/c17, haze c17. Flag out/.fix3_done.
NEXT: check c14–c17 sheets → voices done? → regen 4 lines → timeline real → render.
- fix3 checked 21:20: c14/c16/c17 good (climax hug close, pig hit, crowd varied, firemen, pan washing). Minor leftover: haze in
  c17_n1_02 + c17_n6/rosie4 (lighten at render). ALL VISUALS c01–c17 DONE on fake timing.
- Auto-chain running: wait voices.py → delete 4 changed wavs → voices.py money all again (log vo/regen.log).
NEXT: voices done → check vo/check.txt BAD lines → timeline.py real → full render → audio mix → Short.
## Voices + finish (2026-12-10 22:40)
- Voices final: 90 ok + picks: c17_lily6=alt r1, c05_dex1=alt r2, c10_owen4=new take owen4_try0 ("No."); c04_lily1/c16_anchor1 BAD = Whisper false positives.
- timeline.py patched (wave+numpy, no scipy) → real: 95 lines, 613.8 s (10:14). Run with tools/whisper-venv python.
- Codex finish job: codex_finish.txt → codex_finish.log (cut ≥1.6 s fit, haze, QA, render, maudio.py, package to
  ~/Desktop/YouTube_uzun_videolar/money, Short). Flag out/.finish_done.
NEXT: my QA of overview_real.jpg + watch key moments (c01, c07, c16) → owner.
## FINISHED 2026-12-10 22:55
- Film 10:14 (-16 LUFS) + Short 44 s; package copied to ~/Desktop/YouTube_uzun_videolar/money (Codex sandbox can't write Desktop).
- thumbnail_prompt.txt rewritten in the NEW style ("it DOUBLED again?!", pink rim, shocked Mom w/ calculator); old one in out/.
- My QA: overview_real.jpg looks consistent. Owner review next (full playback/listening not done by anyone yet).
