# luck — "What If Your Luck Doubled Every Day?"
2026-12-13 phase 1 DONE: owner picked topic + 2.5D ("detallı və az xətalı"), asked for longer than 8 min + better hook.
Outline v2 approved ("hə, ssenarini yaz"). Script v1 = lines.py (84 lines, 1,452 words, ~9.2 min, dialogue 7 %).
Hook = day-30 street: truck / piano / lightning miss Ben, ice cream; promise "give it away" ending.
Facts to source in description: four-leaf clover ~1 in 5,000; 10 heads in a row ~1 in 1,024; Powerball jackpot 1 in 292.2M;
US lightning strike ~1 in a million per year (NWS ~1 in 1.22M).
NEXT: owner reads script → voices (cartoon-longform) → storyboard/keyframes check-in → build (2.5D, longform25 pipeline).
Owner error lists to put into every Codex prompt: detail-and-realism, invisible (glasses/tails), youtuber (first 60 s full, motion strips), arms/hands.
- Voices started 2026-12-13 (vo/run.log, pid vo/run.pid); first take c01_n1 OK. Refs copied from backpack; VANCE = brock.wav.
- SHORT = new series template "Except Ben" (owner approved 2026-12-13, from Huss Reels guide): short/lines.py (7 lines, ~40 s);
  its voices auto-start after the main voices finish (short/vo/run.log). Burn in hook text + CTA (Codex forgot on backpack).
- 16:20 owner went to sleep ("sən işini görərsən") → autonomy mode. Codex storyboard job started (codex_storyboard.txt, run_job.sh,
  flag out/.storyboard_done). Codex usage at start: 5h 9 %, week 44 %. PLAN: review cast_test + storyboard myself → one fix round →
  leave storyboard for owner's morning check (build waits for his OK per daily-quality-cadence, unless clearly fine).
- 16:40 storyboard v1 done; my review → codex_sbfix.txt (hair who-is-who, suits/cardigan strings, 4-leaf clover, c01 hook drama, c03 hand in glass, c05 ticket, c06 title/light/cats, c07 dark, c10 sit+props, c11 climax readable, c13 Mom). flag out/.sbfix1_done
- 17:05 sbfix1 DONE, my check OK (hair who-is-who fixed: Dad beard+side part, Host blond quiff; c01 hook strong; c11 Lily readable
  in top cabin; c13 Mom with cake). Small note for build: c01 vehicle must read as a TRUCK (box/cab), not a car.
## NEXT (owner's morning)
1. Show owner out/storyboard.jpg → on OK start build like youtuber (build1–3 chapter files + my sheet review + fix rounds, Codex).
2. Voices: check vo/check.txt when done; short voices auto-run after (short/vo/run.log).
3. SFX: real Freesound now possible (key in ~/.config/freesound_key) → skill real-sfx in the audio step.
- owner APPROVED storyboard except c11 (Ferris wheel position/scale) → codex_sbfix2.txt, flag out/.sbfix2_done
- sbfix2 done: scale OK but Lily unreadable, ladder reaches cabin → sbfix3 (split c11 into wide c11a + close c11b)
- sbfix3: split OK; sbfix4 = wide kids depth (giants), close Lily T-pose arms, firefighter floating w/o ladder, hex clover
- 19:47 owner away again ('sual vermə'): check all panels for c11-type errors (depth/scale/floating), then continue to build autonomously.
- Voices FINAL 84/84: c11_lily1 now 'Ben! Help me!'; c03_mom1 = alt r1 (Whisper 'too' vs 'Two' = false positive). Short voices 7/7 ok.
- 19:51 my full-size QA of all 14 panels: c01 mangled truck, c03 floating bear, c05 floating ticket, c06 clover on cat (→ car key), c10 Ben floating seat → folded into build1 (codex_build1.txt, flag out/.build1_done).
- 20:01 build1 done (7:41 total, too short) → added 6 lines (+~120 words: c05_n6 scientist, c08_n4/5 roof+lunch lady, c09_n2b, c10_n2b, c13_jay1) voicing vo/run3.log. fixA sent (light cones, notebook, floating card, sliding truck, Mom in bed, pigeon hits, sleeves, soccer field).
- 20:15 fixA OK (my check: truck sliding, Mom in bed, notebook insert, pigeon splats, soccer field). Timeline real 8:17. build2 (c05–c09) started. TODO: voices run3 re-taking c03_mom1 + c13_jay1 → after it ends restore c03_mom1 from vo/alt/c03_mom1_r1.wav (owner-approved choice), post, check c13_jay1, rebuild timeline real.
- 20:18 voices FINAL 90/90. c03_mom1 restored to alt r1 (voices.py 'all' re-takes flagged lines and OVERWRITES chosen takes — never rerun 'all' after picking). c13_jay1 ok (Whisper '50-50' false positive). Timeline must be rebuilt (timeline.py real) in the finish job since c03_mom1 length changed.
- 20:27 build2 done (73 shots, 0 autoqa). My review → build3 = fixes A1–A6 (Mom on Dad, clone crowd, studio audience, giant notebooks, empty room, lunch lady) + c10–c13.
- 20:50 build3 done (137 shots c05–c13, 0 autoqa). 81 CC0 SFX downloaded to sfx_library/luck. finish job started (last fixes + render + audio + package + Except-Ben Short), flag out/.finish_done.
## 2026-12-13 21:15 FINISHED
- Film 8:18 (-14.1 LUFS), Short "Except Ben" 0:41, package in ~/Desktop/YouTube_uzun_videolar/luck (+ gemini_thumb_prompt.txt).
- My final checks: final_sheet (every ~10 s) + Short tile OK; description facts fixed (clover 1 in 5,000–10,000; lightning NWS 1 in 1.2M), tags channel → whatifville.
- Not done: full real-time listening pass (Codex couldn't; owner should watch once with sound). Music only in c02 clover + c10 garage.
- 2026-12-14 ~01:30 fixD (vehicles redrawn, no vehicle shadows, goal 2 posts, many small completions) + my goal-scale fix (goalie/fans scale .79/.62→.50) re-rendered + assembled; package on Desktop updated. Astra: not available on ChatGPT-account Codex.
## NEXT SESSION (after /clear, 2026-12-14) — quality programme, luck film DONE
1. Asset library batch 1 = 24 vehicles per longform25/assetlib/SPEC.md, built by Codex (gpt-6.2-sol; Astra NOT available), review sheet ≥640 px/item with kid/adult silhouettes; my full-size QA, then show owner.
2. Background test: Codex image_generation for kitchen, classroom, main street vs code-drawn sets, side by side.
3. Story skill: dialogue-heavy scripts. 4. Free TTS improvement (no paid voice).
One Codex job at a time; check limit in ~/.codex/sessions/*.jsonl rate_limits first.

## 2026-12-14 — first approved asset
Codex 0.177.4 now allows gpt-6.3-astra (ultra effort). Box truck test (assetlib/test_astra) APPROVED by owner →
assetlib/vehicles/box_truck.py v1, sheet assetlib/approved/box_truck_v1.png, registry assetlib/APPROVED.md.
Cost: ~3 % weekly / 17 % of 5 h window. Weekly Codex resets Sat 2026-12-19 15:14; at 69 % now → remaining vehicles with `high`, not ultra.
Next: other 23 vehicles (variants of box_truck: news / ladder-fire / ambulance first).

## 2026-12-14 02:24 — overnight asset run (owner asleep, "sual vermə, özün gör", medium OK, detailed but not extreme)
assetlib/driver.sh runs jobs/01..12 (≈80 assets: truck variants, cars, buses/bikes, street, shops, living, kitchen, bedroom,
school, 10 hand props, nature, animals) with gpt-6.3-astra medium (animals high). Stops at weekly 97 %, waits if 5 h ≥ 88 %.
Log: assetlib/driver.log; sheets: assetlib/review/<job>.png; finished prompts/logs: assetlib/done_jobs/. Re-run = put job txt back in jobs/.
I QA each sheet at full size; fix jobs are added to jobs/ as 0Nb_fix_*.txt.

## 2026-12-14 11:25 — asset run status
Done + QA'd + fixed: jobs 01–14 (≈80 assets: vehicles, street, shops, living, kitchen, bedroom, school, props, nature, animals) and 13 interact.py
(cast ↔ asset: sit_on, lie_in_bed, open_door, hold, drive). Gallery: assetlib/gallery.html (python3 gen_gallery.py). QA log: assetlib/review/QA_claude.md.
Open: 16_fixsit queued (seated chars lost torso after 15_fixinteract) — waits for Codex 5 h window (~15:15). Weekly Codex 93 %, resets Sat 2026-12-19 15:14.
Owner has NOT yet approved items individually (only box_truck v1). Next after reset: cast motion library (walk/run/jump/sit-stand, both facings) + gestures.
driver.sh bug fixed: stale rate_limits after reset (resets_at < now → P=0).

## NEXT (owner 2026-12-15, after /clear): make NEW Short(s) for Luck
- Luck long video + its "Except Ben" Short were posted together; the Short got 254 views (channel is brand new, Shorts = the funnel).
- Task: cut 1+ vertical clip Shorts straight from the finished film, like language/clips_l.py
  (blurred fill + film band + quoted top text white/yellow + "full story on the channel" last 3 s, loudnorm -14).
- Source film: ~/Desktop/YouTube_uzun_videolar/luck/"What If Your Luck Doubled Every Day.mp4" (or luck/out final). Line timings: luck out/global.json.
- Pick the funniest / most shocking / crush moments (10–55 s each); put results in ~/Desktop/YouTube_uzun_videolar/luck/.
- Owner uploads them one per day with "Related video" = the Luck long video.

## 2026-12-15 — Short 2 (clip cut)
clips_luck.py → "SHORT 2 - 13 black cats (Luck).mp4" (39.9 s, film 186.5–226.4 = c06 TV show → host in ambulance), -14 LUFS,
top text "13 black cats / GAVE ME A CAR..", + short2_text.txt in the Desktop package. More candidates for later: c03 claw machine/teddy/pigeons (67.8–101.5), c05 lottery+luck tourists+scientist (138.6–186.5).
2026-12-15: Short 3 lottery (155.0–186.6, 31.6 s, opens on "We won!") cut; owner reports long video only 5 views after 1 day.
