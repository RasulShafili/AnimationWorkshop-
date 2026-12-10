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
