# language — "What If You Were Born Understanding Every Language?" (started 2026-12-14)
Topic chosen by owner from long_outliers scan (Rudy Finch "Speak Every Language" 434k/50x, Ponder "Understand Every Language" 180k/64x).
Rules: next-video-plan (7–8 min ≈ 1,250 words, change every 60–90 s, Short with Except Ben), quality-program (dialogue-heavy, assetlib only),
STORY_STUDY §10 beat map. Codex weekly 93 % (stops 97 %, resets 2026-12-19) → Claude builds most of it.
PHASE 1 (topic/title/outline/thumb) — proposed, awaiting owner.
PHASE 1 approved (plan as proposed, narrator-led). PHASE 2 script v1 written: lines.py (1,230 w, ~7:30, dialogue 10.9 %) — awaiting owner.
Owner 2026-12-14: "tired of 100 views — make it get watched". Plan: title "What If You Understood Every Language… Even Animals?"
+ YouTube Test & compare (3 thumbs/titles), first 3 s flash-forward (whale + talking dog), talking-dog Short.
Owner: thumbnails use girls → AMELIE added (c03 plant 'blue hoodie is cute' in French, c09 payoff); thumb A = Amélie whispering.
Thumb A: Amélie with HEART-SHAPED EYES (owner 2026-12-14). Script v1 APPROVED. Next: storyboard.

## STATE 2026-12-14 ~15:45 (end of script session) — owner DEADLINE: film ready TOMORROW (2026-12-15)
- Script v1 APPROVED (lines.py, 100 lines, 1,268 w, ~7:50, dialogue 11 %). VOICES dict added (foreign/animal lines voiced in English,
  bubble shows original language small). Voices RUNNING: `pipeline/voices.py language all` (log language/vo_run.log, vo/batch.log,
  ~2–3 h). Do not start another heavy job until it ends (rule: two heavy jobs never together).
- Codex weekly 94 % (stops at 97 %, resets 2026-12-19 15:14) → Codex only builds new library assets: assetlib job 17_harbor_airport
  (whale adult+calf, fishing boat with bell, pier/sea/tide/net, airport hall set, Greek letter) then 18_fixsofa. driver.sh runs them.
- Seated fix 16 DONE + checked (full torso, hands on knees, seat fitted). Use interact.py sit_on for every sitter.
- CLAUDE (me) builds storyboard + film on the ifn engine + assetlib. Reuse library: zoo = nature fence/grass/rocks + prairie dogs
  (draw small, real anatomy: upright, short tail); restaurant = shop_front + dining_table; embassy = dining_table + chairs; school stage
  = classroom/bleachers + curtain; porch = house front + steps; hospital = simple room (bed missing in lib → draw simple, check).
- Title: "What If You Understood Every Language… Even Animals?" (Test & compare with "What If You Were Born Understanding Every Language?").
- Thumbs (Gemini prompts, thumbnail-style skill): A = Amélie whispering behind her hand to a friend, HEART-SHAPED EYES (owner),
  blushing; Ben smug with pink rim glow; text "she didn't know I speak FRENCH" (FRENCH yellow). B = Biscuit talking, shocked mom,
  "he understood the DOG". C = whale + Ben in boat, "the whale asked ME".
- First 3 s: flash-forward glimpses (whale surfacing, Biscuit "MAILMAN") before c01, then airport.
- Short: talking-dog/Amélie scene, opens + closes "In this town, everybody… Except Ben." (short.py).
NEXT SESSION: read this + story-longform §5b/§10/§11 + luck/storyboard.py pattern → write language/storyboard.py → out/storyboard.jpg
→ owner check-in → build chapters → QA (full size first 60 s) → audio → assemble → Short → thumbs prompts → package.

## 2026-12-14 ~17:00 STORYBOARD v1 (Claude-built, no Codex)
- language/lcast_l.py (cast, extends luck.lcast in place so assetlib.interact sees MIA/LEO/AMELIE…), lsets_l.py (sets: airport =
  Codex job-17 airport_hall when present, classroom_fr, living, cafeteria, zoo + prairie_dog, hospital, mall/trattoria, embassy, stage +
  moon_costume, porch night + cake, harbor via assetlib harbor), storyboard.py → out/storyboard.jpg (17 panels, 0 autoqa), big panels out/sb/.
- Known weak spots to fix in build: c03c girls read standing (seat them properly), c08a whale small/far, c08b adult whale cut at left,
  Leo's backpack not worn, c09a Mom/Dad missing on sofa, c03b mailman not shown, c02 baby very small.
- Waiting for owner OK on storyboard; voices still running (pipeline/voices.py language all).

## 2026-12-14 16:05 BUILD (owner: storyboard "ok")
- Engine: timeline.py (fake/real), lcore_l.py (Registry/render_frame/qa from luck), shots_l.py (ALL 100 lines → ~170 beats,
  one painter per location, act() adds blink/mouth/worn backpack for Leo), lsets_l.py (+news studio, lab, fact bg, porch_day).
  Sheets: `python3 lcore_l.py sheets c01 … --workers 5` → out/cNN_sheet.jpg (all 10 chapters reviewed once, fixes applied).
- Audio: laudio_l.py (CUES per action, BED per stage, calm music-box phrases only in c03/c07/c09, never first/last 60 s),
  SFX = sfx_library/language (Freesound CC0 + luck beds).
- Short: short/lines.py (7 lines, Except Ben), short_l.py EDIT uses film shot ids; voices after the main voices
  (`pipeline/voices.py language/short all`, refs copied).
- package_l.py (title/description/tags with sourced facts), gemini_thumb_prompt.txt (A/B/C for Test & compare).
NEXT: voices done → `python3 timeline.py real` → sheets all chapters (lock_picture errors?) → `render_l.py --workers 4`
→ laudio_l.py → assemble_l.py → full-size QA first 60 s + overview → short voices → short_l.py → package_l.py → Desktop.
- 17:30 voices: 100/100 generated, redo round for 13 bad lines running. Owner: STOP after voices (new task coming) —
  do NOT start timeline real/render until owner says. Resume from the NEXT line above.

## 2026-12-14 night — autonomous build (owner away)
- Voices: 107 lines OK. Flags accepted as false positives: c03_d1, c08_b2 (slow but correct), c08_n3 ("for"→"four"). c03_b1 slowed with rubberband 0.78 AFTER `post` (re-apply if post runs again).
- Real timeline 7:28 (448 s).
- lock_picture failed at c06_e1 → c06_n2 and c06_n3 are now one shot each (c06_n3 = wide classroom: kids turned + Leo in door).
- Sheet QA fixes (subagent list): scientist drawn twice (c04_n10b); Ben seated on a porch BENCH (front seated_pose read as standing); phone ad label "AD"; c07_d1 camera 1420 so the dog bubble doesn't cover Ben; harbor far town = small houses (was grey boxes); c08_n3 ear on a moored boat hull; c08_n10 cheer without Ben on the pier; sing_calf: hand off the bell, music notes, calf closer; c09_n4c new action moon_swahili ("Mimi ni mwezi!" bubble + "in Swahili" tag); c10_n2b medium framing Ben+Leo+girl; c05_n1b moved to living room (book "GREEK 1", Greek glyphs render as boxes); c09_n6 letter held between both hands; c09_n2 Marco holds a ring box, moved off the bell; FREE • WEEKENDS ONLY title at the bottom; laugh emojis skip faces; c06_n6b Ben at his own table, separate from Greek club.
- Accepted: HANDS_LOW flags on walk-cycle frames (c06_n4, c06_n10); "cut-off" bubbles on sheets = word-by-word reveal.
- Final-film QA round 2 (subagent): airport crowd_walkers now evenly spaced two lanes, y=1025 scale .42 (no stacked twins / "Mickey ear" heads; alpha fade tried and rejected = ghosts); whale spout = soft translucent plume at the blowhole; baby behind a high-chair tray; pier crowd scale .86 (reporter no longer a giant), mic at mouth; FREE • WEEKENDS ONLY at y=1045. Kept: c01_n1 cold-open flashes (approved storyboard hook), cool_walk walk-cycle HANDS_LOW.
