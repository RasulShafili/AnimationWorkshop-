# backpack — "What If Your Backpack Got 10 Pounds Heavier Every Day?" (IFNation house format, HYBRID look)
Started 2026-12-12. Owner picked topic 3 from the outlier scan (1,000-Pound Weights 7.3M/100x; Backpack Heavier 233k/38x).
Look: hybrid = 3D Blender sets (longform3d/hybrid, Colab render) + 2D IFN cast billboards (approved 2026-12-12).
Script v1 in lines.py (13 chapters, 65 lines, ~1,250 words ≈ 7.4 min). Hero BEN = BLUE hoodie; Lily red, Jay green+glasses. Number only in-world (scales).
NEXT: owner reads/approves script → voices + storyboard (sets list: bedroom/bathroom, street+bus, stairs+piano, school field,
TV studio, mall glass elevator, gym, kitchen, garage, river bridge + bus).
- 2026-12-12: owner said "saxla" — script v1 PAUSED (not yet approved), owner switched to fixing the youtuber video first.
## 2026-12-12 ~15:45 owner APPROVED script v1 → production (hybrid-lite)
- Plan: 3D only for HOME (bedroom/bathroom/kitchen/garage) + RIVER BRIDGE (hook/climax), built once as a reusable library in
  longform3d/hybrid/lib; all other scenes 2D (sets_kit + new bsets). Estimate given to owner: ~1 day, storyboard today.
- Voices running: pipeline/voices.py . all → vo/run.log (refs doctor/host/principal copied in a few seconds after start —
  check DAD/HOST/COLE lines in vo/check.txt; regenerate if failed).
- Codex parallel: storyboard (codex_storyboard.txt → flag out/.storyboard_done, report out/report_storyboard.txt) and
  sets3d (codex_sets3d.txt → flag out/.sets3d_done, report out3d/report_sets3d.txt, stills out3d/stills, demos out3d/demo_*.mp4).
NEXT: check cast_test + storyboard + 3D stills/demos myself → one fix round → show owner storyboard + 3D demo.
- ~16:00 PC ran out of RAM (7 GB: Chatterbox + Blender + 2 Codex) → all killed. Storyboard v1 + cast_test existed (reviewed:
  good base); 3D stills reviewed (grainy, empty, bus through railing wrong). RULE: never run Chatterbox and Blender together.
- Now: voices resumed (vo/run2.log); sbfix (codex_sbfix.txt, flag out/.storyboard_done) running; chain_s3.sh waits for voices
  to end, then runs sets3d2 (codex_sets3d2.txt = continue + my 3D fixes, flag out/.sets3d_done).
NEXT: check out/storyboard.jpg + cast_test after sbfix → show owner; check 3D stills/demos after sets3d2.
- 16:00 sbfix checked by me (cast load growth, Dad/Host/Mom hair, c01/c04/c05/c06/c07/c11/c12 OK) → copied to ~/Desktop/YouTube_uzun_videolar/backpack/yoxlama for owner approval.
- owner: storyboard OK but bus not realistic → sbfix2 (codex_sbfix2.txt, flag out/.sbfix2_done, out/bus_test.jpg); same note added to sets3d2.
- owner AWAY (autonomous). chain_A.sh: after sbfix2 → buildA (codex_buildA.txt: pipeline + 2D chapters c03–c08, flag out/.buildA_done). 3D chapters c01,c02,c09–c13 = buildB after sets3d2.
- 16:05 bus_test checked: design OK (real type C); bridge pivot wrong (bus fully past edge) → buildB_notes.txt, also into 3D.
- chain_B.sh: buildB (codex_buildB.txt) starts when .buildA_done + .sets3d_done + out/.ok_pre_B (I create it after reviewing buildA + 3D).
- 16:20 buildA done (c03–c08); QA by subagent running. Voices 56/65.
- 16:30 subagent QA of buildA: 30 errors (pack never grows, piano through head, Lily floating, tug of war, lunch tables…) → fixA (codex_fixA.txt, flag .fixA_done). Pack visual load curve changed (day30 .25, day100 .5, day180 .7, day250 .85).
- 17:06 voices DONE 65/65; sets3d2 started late (my waiter loop's cmdline matched pgrep 'pipeline/voices.py' → deadlock 40 min; lesson: pgrep -f matches waiter loops, use pid files). fixA done 16:44.
- 17:20 re-QA fixA: 14 fixed/13 partly + new dupes → fixA2 (codex_fixA2.txt, also switches timeline to REAL voices), flag .fixA2_done. NOTE chain_B.sh is a running bash — edit of file may not affect the loop; check manually.
- chain_B killed; I start buildB manually (./run_job.sh buildB .buildB_done) after fixA2 + sets3d2 reviews.
- 2026-12-12 20:23 Codex limit 17:19→20:14; PC suspend froze 'sleep W' (monotonic) → killed sleeps 20:23, try2 of sets3d2+fixA2 running. run_job.sh now waits on wall clock (30 s loop).
- 2026-12-12 20:28 fixA2 QA (subagent): 12/21 fixed; blockers pack on wrong side c06, no principal c05, bus no lean+pack vanishes c04, identical Lily shots, toy piano, adult scale = kid scale → fixA3 started (14 items).
- 2026-12-12 20:51 sets3d2 done, reviewed (accepted, sparse bathroom/garage + splash noted in buildB_notes); buildB started parallel to fixA3.
- 2026-12-12 20:54 fixA3 QA: 6/14 fixed, rest partly; bus tiny c04, pack front c08, duplicate framings c04/c05/c06/c07 → fixA4 started (parallel to buildB).
- 2026-12-12 21:09 fixA4 QA: close to shippable (c03 clean); fixA5 (3 must + 5 should) started.
- 2026-12-12 21:19 fixA5 QA: all OK except c04_n3_02 sleeping pose; fixA6 started (+ mud continuity, low angle).
- 2026-12-12 21:23 fixA6 checked by Claude (c04 strip): sleeping pose OK. 2D c03–c08 ACCEPTED. Waiting for buildB.
- 2026-12-12 21:23 buildB hit Codex limit until 01:23 (run_job retries every 30 min). Package text written: title/description (no chapters)/tags/gemini_thumb_prompt in YouTube_uzun_videolar/backpack.
- 2026-12-13 (after /clear): buildB done 01:32 (87 cuts, 0 autoqa hits); global.json = real (403.7 s). Subagent QA of buildB sheets running; then fixB or finish (codex_finish.txt via run_job.sh finish .finish_done).
- 2026-12-13 01:45 old-session subagent QA of buildB: NOT shippable, 10 must + 6 should (splash dots, Lily floating c13, kids over Ben c11_n6, axe arm stretch, repeats…) → fixB started (codex_fixB.txt, flag .fixB_done). Then re-QA → finish (codex_finish.txt).
- 2026-12-13 ~02:05 re-QA fixB: most fixed; remaining c09 workers hammer heads/floating beam, c11_n6 contact + Lily in arms, c11 repeats, plank straps → fixB2 (flag .fixB2_done).
- 2026-12-13 02:10 re-QA fixB2: workers/straps/repeats mostly fixed; Lily catch still on lap + 2 repeats → fixB3, then chain_finish.sh runs finish (codex_finish.txt) automatically. I QA final sheet after.
- 2026-12-13 02:30 fixB3 + finish DONE: backpack_final.mp4 6:44 (-14.1 LUFS), short 45.5 s, srt; 0 autoqa hits. SFX = synthetic placeholders (sfx_library empty, no ~/.config/freesound_key, Codex sandbox has no network). Package copied to YouTube_uzun_videolar/backpack. Final visual QA by subagent running.
- 2026-12-13 02:45 final QA: film SHIP. Short fixed by Claude (short.py: band 1320 crop, hook text top, 'WOULD YOU SURVIVE?' + FULL VIDEO end card last 3 s; old = short_v1.py). FINISHED. Package YouTube_uzun_videolar/backpack. Open: real SFX need freesound key.
- 2026-12-13 14:25 owner: AI thumbnails look slop; wants the reference flat-2D neon look in our style → codex_thumb (engine-drawn thumbnails, 3 variants), flag .thumb_done.
- 14:35 thumb2 done (chest-up Ben, pack on back, per-variant sets) → copied thumb_A/B/C.png to package, shown to owner for verdict.
- 14:45 owner rejected engine thumbs ("zibil, mənasız") → wrote YouTube_uzun_videolar/backpack/thumbnail_prompt_2d.txt (flat-2D ChatGPT prompt, bus-held-by-backpack stakes). Backpack DONE; next film = new session.
