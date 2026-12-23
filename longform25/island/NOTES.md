# island — "What If You Had Infinite IQ on a Deserted Island?"
Started 2026-12-21. Topic from the outlier scan (research/outliers_2026-12-21.txt): "Infinite IQ in X" cluster; the Deserted Island hit had 2.3M views = 55× its channel median. Owner picked it.
Studio data 2026-12-21: hidden lost 70 % of viewers in the first 2 min → shipwreck by 1:10, island by 1:30, a new invention every 10–15 s in c03.
## Build log
- isF2 — Delivered out/REPORT_isF2.md, 51 shots, 3702 decoded 1920×1080 frames, 356 before/after pairs across chapters 6–8. Follow-up recheck (13 shots) and miaqa (2 shots) passed with no hits or render errors. No assembly or audio work.
- isF2 — At native size Mia curl line was still too high on first pass. Scale to .91 of local floor scale and hold the page farther right. mia.log supersedes the first two n4b renders. Recheck with miaqa.
isF1 — Complete. 13 findings addressed. All 28 shots and 1725 fresh 1080p JPEGs verified, including final lake replacement. 117 sample pairs. Final motion QA including eight neighbors passed 2190 frames at stride 1 with no hits or errors. Evidence in out/REPORT_isF1.md. No audio or assembly.
- isF2 — Use the actual cast no_shadow pose switch for airborne shots. Board from farther along the shore clear of the bailing chair. air.log supersedes the 3 boat rows, home render is still queued.
- isF2 — finalqa finished all 51 shots at stride 2, 1862 records, zero hits. Render lock is still processing later groups. Check each log under out/isF2 before resuming.
isF1 — All 28 original batch rows completed. Dam comparison revealed the abutments masked the rising lake. Widened the upstream bays only in c04_n3_03. Four drafts verified below-crest water. Final lake.log and lakeqa required.
- isF2 — Native crop at 11657 showed residual edge on first foam draft. Start mask at x1108 past the first x1100 sample. surf.log supersedes beach.log.
- isF2 — Tightened the second chalk view for a clear cut when writing resets to the left and adjusted boarding perspective so Ben reaches deck scale earlier. Final gate is out/isF2/finalqa, earlier mq1–4 are draft tuning.
isF1 — Session wrappers for c34 and c34b exited before lock acquisition. c34c fallback checks all earlier completion logs inside the lock. Confirm 11 combined chapter 3–4 rows before signoff.
isF1 — c5.log has all 17 completions. The interrupted wrapper left its original worker running through the end. Reviewed 4+ samples per coaster shot. Waiting on c34 or recovery c34b for 11 IDs.
isF1 — Original worker retained lock and continued after wrapper status 143. Recovery queues check the completed log under lock before drawing. c05 through n9_02 verified by eye.
- isF2 — First QA flagged HEAD_EDGE for Park in count/step and Ben in hit/rock. Reframed, queued rerenders. isF2/ids lists 51 shots. Use wc -l on group logs against wc -w on corresponding .ids before resuming. The lock can outlive a terminal exit 143. Classroom uses sideways planted steps with Ben at the left desk, rescue wide uses the same sunrise far layer, both map inserts suppress near foliage.
isF1 — First locked c5 command ended with status 143 in c05_n7_01 after nine completed shots. Resuming from the start of that shot via c5b.
isF1 — Motion QA completed for 28 IDs, stride 1, 1725 frames, zero hits. Review ongoing in out/isF1. Use c5.log and c34.log to resume only unfinished IDs. Do not repeat pre.py as it snapshots the originals.
- isF2 — Inspected the crossing at 15-frame intervals plus 13523, 13530 and 13712. All four direct render rows completed after the terminal returned 143. Reblocked the countdown crowd around the baked board. Use the tilted deck transform for both jumps and keep Kai bailing until the fold completes. Put riders behind crew. Use low logs and offset sign for the empty square, plus a shared crown tabletop and overhead map.
isF1 — Green night plate with only bed masked dry. Extended cup base to y1086 after native draft showed rear post down to y1080. Rechecked timber, rain, canopy, speech, day-count and both dam ends. Queued chapter 3–4 batch.
isF1 — Split projector from screen, retained the dance setup and wheel spline. Plain city behind a sparse trestle, foreground machine and sign. Chapter 5 batch submitted.
- isF2 — Put the middle impact at (1030,771), cap raft travel at x620 and start the launch at x1540. Keep the second volley on the same targets.
- isF2 — Round 2. Preserve registry timing, use shot-local staging and locked direct renders.
isF1 — Round 2 started. Preserve timings and previous fixes. Use direct locked batches and native JPEG comparisons.
isE2 — Complete. 70 shots, 4774 frames verified, 280 visual pairs. Final motion QA clean with no added waivers. All six batches logged, including all six c6final rows. Evidence and commands in out/REPORT_isE2.md. No audio, assembly, packaging or cache-key edits.
isE1 — DONE. All 25 findings addressed in c03–05. Final 3 replacements verified, 39 shots / 2502 fresh 1080p frames with original boundaries. 156 before-after comparisons. Zero hits or errors on stride 1, no new waivers. See out/REPORT_isE1.md and out/isE1/verified.txt. No audio or assembly.
isE2 — c78.log finished 53 shots. Home comparison exposed edge crops on smile and crooked. Reframed them, passed homeqa at stride 1 and queued homefinal. c6final writer continued logging after the terminal reported 143, verify its six completion rows and frames.
isE2 — Beach QA clean 336 samples. Widened Again to include Omar and placed Tank’s bubble on the right. Matched zip riders to the moving deck. landingqa clean at stride 1. c78.log through c07, then locked c6final, beachfinal and zipfinal batches.
isE2 — mq6.txt and mq78.txt clean across 70 shots, 2402 samples. Native pixel review showed a bubble tail hit an extra and a child intersected the crate on the right. Restaged shore kids and raft and anchored the launch deck. Nine c07 shots pending beachqa and rerender.
isE1 — Updated code passed stride-1 QA for all 2502 frames, 39 shots (out/isE1/verified.txt). isE1/ids3 final 3 shots queued behind c78. Last steps after /tmp/isE1/r3 completes are proof.py and native.py for ids3, verify.py, report.py, final visual checks.
isE1 — IMPORTANT isE2: beach_surf(k) updated at 06:35 local. Native crop 9409 showed plate line begins behind the palm. Now fades beyond rocks and before right palm. Please rerender c06_n1_01/02/03 using current helper. Lead please include those if E2 already done. isE1 redoing c05_n10_03 + dance rows (separate matching extras).
isE2 — Chapters 7 and 8 motion QA clean, 53 shots and 1819 samples, no waivers. Rechecking chapter 6 after seat and tabletop correction. Draft report rows in out/isE2/findings.md subject to final-frame review.
isE1 — c03/c04 17 shots rendered and checked. c05 started under lock. Four-sample comparisons in out/isE1, originals above revisions.
isE2 — 17 c06 shots written. 68 before-after samples checked. Added a plank tabletop under crown, matched gait across the cut and lowered Ben another 6 px. c6final.log queued for n3 and n5. Chapter 7–8 recheck mq78.log running.
isE2 — First motion pass mq.txt had 22 hits. Reframed step, short, too, steer, solve, ladder and stay. Delayed scale growth until the deck jump descends. Third rider lands between Kai and Mia. Checking retune.log before final QA. 70 shot IDs and 4774 frames. Original start, stop and action verified.
isE1 — Stride-1 recheck out/isE1/recheck.txt clean on all 15 affected shots (950 frames), no waivers. First run clean on remaining 24 shots. Lead render at 743/1202, both writer jobs still queued.
isE1 — First stride-1 QA flagged turned-view elbows and Tank near the edge. Restaged Ben and dancers facing forward, opened coaster framing, requested recheck. No waivers.
isE2 — c06 and c78 render sessions queued separately with flock. See out/isE2/c06.log and c78.log for completed IDs. Draft 2 reviewed, corrected folding-shot dispatch, oar slope, map placement, sofa and chalk spacing. Motion QA initially out/isE2/mq, rerun after last changes.
isE2 — Drafts saved in out/isE2. Same 16 + 16 callbacks for departure and rescue. Replaced duplicate bow with the folding hull and a hand-driven bamboo section. Adopted isE1 beach_surf. Original 4 samples per shot in out/isE2/before. Render queue c06.log waits on existing lock. Approval request to inspect lock owner via lslocks outside sandbox failed, so monitoring file timestamps.
isE1 — Drafts exposed a foot on the fire pit and a hand near the tripod. Moved that dancer into the middle row. Added hub continuity through lift/announcement and matching cup in bike closeups. Both batches queued behind lead. QA must be refreshed after final edits.
isE1 — Initial changes made for 1–25. Drafting and validating before signoff. Original JPEGs and explicit shot lists saved at /tmp/isE1 (ids1 c03–04, ids2 c05). Logs r1/r2 track completed batches. 31 dancers and 30 laughing classmates, reuse movie for all wide cinema beats.
isE1 — fk --shots also picks up unrelated changed shots. Restrict to explicit IDs via filmkit.render.batch under flock with one worker and 1500000 limit. Preserve keys for lead. Draw coaster trestles in front, cap reservoir at crest + 9, recompose lower canopy locally.
isE2 — fk render --shots also adds other changed shots (filmkit/render.py 148–169). Use locked single-worker Filmkit batch writer for explicit IDs to avoid rendering other helpers’ edits. Low seat and inset plate flags are opt-in.
isE1 — Shared is_kit_c2.beach_surf(k) ready for c06_n1, replaces clipped waves. Uses K1.shore.

## Build progress — isE1
- [x] Code drafted for MUST 1–7
- [x] Code drafted for SHOULD 8–17
- [x] Code drafted for MINOR 18–25
- [x] c03 and c04 render and comparisons
- [x] c05 render and comparisons
- [x] Final motionqa and report

isE2 — Preserve cue boundaries. Reuse crew callbacks for both chapters and inspect original JPEGs before rendering.
- isD: Desktop copy rejected by automatic approval review. Keep verified local package and SHA256 manifest. No active renders.
- isD: Master verified at -14.1 LUFS. Stage six files with a hard link to final.mp4, no Short, and request authorized Desktop copy.
- isD: Clean 368-frame follow-up across 10 boat shots. Rechecked 640 px midpoint sheet and confirmed both hands on oar. Use 98 percent black pixel threshold and 0.4s freeze threshold at -60 dB on decoded master.
- isD: Full fk qa 234 shots and 7842 samples clean before grip change. Proof frame 12769 shows both hands on shaft. Run incremental fk render, changed QA and serialized mix, assemble and full decode.
- isD: Pin local CC0 low rumble, fireworks, sizzle and playground by ID. Stock thunder is a finger snap, use for crab claw only, then ring bell. Remove spurious effects from keyword matches and leave reaction holds quiet.
- isD: c07 close-up shows Omar rear hand above oar. Align steering reach to blade slope in crew without editing approved rig. Recheck affected shots.
- isD: Resumed 8 missing keys (506 frames), passed opening again at 640 px. Freesound escalation rejected again. Verified all 110 local island recording sidecars list CC0.
- isD: Resume after owner pause using saved shotkeys, one worker and serial QA. Retain completed 234-shot review and repeat changed frames.
- isD: Opening pass at 640 px after actual render. Reviewed all 234 shot midpoints. Although shell exited 143, first fk log later reported 77/77 done in 485s. Second invocation may have overlapped it. Await completion before any Python. Use local harbor bed and CC0 substitutes with restrained crowd gains.
- isD: Review midpoints 13–234. Separate sign pointers, add backing under chair tallies, mask beach waves off palms, transform Omar bubble from boat space, remove short standalone ferry rail, frame garden and manual closer to their subjects.
- isD: c03 keep only the FX trolley and plate cable, disable the rig duplicate. Clip waves to open water between camp foliage and shift Ben clear of bottles.
- isD: Midpoint review found clipped coconut equation, Ben drawn over selfie group, Park pointing into a face and shoes on deck props and beach crate. Lower formula and adjust staging in c01 and c02. Check again during QA. Three original music-box motifs between chapters 3 and 7.
- isD: Added 7317 padded hard links for C1 frames, preserving originals. Replace first 77 frames with front-facing pointing Ben and move IQ formula left off the sail. Keep original timeline. Stage delivery in out/d/package. Stop slow dry run and use real adoption pass.
- isD: Enforce hard single-worker limit over step 1. Reuse complete verified frame ranges and rebuild opening. Freesound DNS failed and escalation rejected, check local CC0 inventory.
- isC2: Wired marker observed after 60 s polling. Use C1 kit and real narration cues. Opening modules still pending.
- isC2: c05–06 use cue phrases from aligned timeline, live aerial, crowd and coaster, hand-anchored paper and map, plate benches. First c05 QA launched.
- isC2: Widened c05 edge crops, separated coaster and shell riders. Split reaction on Rosie dialogue. c07 imports CLIMAX_CAM, CX and K1.climax_frame via shots_c01. Use FX vessel callbacks and IK grip centres for bamboo and zipline.
- isC2: First strip review. Restored one continuous Rosie bubble on the paper boat hold. Seated both builders on logs. Raised shell rider, enlarged deck, lowered bamboo tip, eased zip landings. Matched both c02 deck and dolphin angles via imports and mirrored camera moves. Ladder uses the ship plate rung spacing.
- isC2: First complete stride-8 QA reported 41 hits. Animated Ben on bench, changed both raft exits to short drops, brought riders in from offscreen, recropped edges. Moving decks use AIR for vessel travel. Use filmkit.write_frame on selected chapters only because fk render --shots forces those shots but can also write unbuilt chapters and unlink stale files. Run motionqa on frame records in the same single process.
- isC2: Full-size c05 strips showed hammer heads over both faces and the sand sketch touching the firepit. Tilted both hammers out and shifted the drawing clear. Re-render tools, sand, plan.
- isC2: Run shell returned 143 during c08 while its Python child continued. A c08 retry briefly overlapped before interruption. Both logs confirmed completion. Original 8283 frames, eight hits. Removed unsupported arm targets on drops, widened Park angles and queued all three riders on the cable from frame one. Kept cold-open marks, substituting X6 and X2 in X1 and X11 slots to contrast with Kai. Raised birthday hands and corrected Mia and Rosie tabletop contact.
- isC2: Recheck found two hits. Recentered the second zipline camera on Rosie and reused the opening whip move. C1 darkened X11. Use X11 for X5 and X4 for X7 in the reprise while those extras still share Kai’s coat colours.
- isC2: Standard fk QA 122 shots at stride 2, zero hits and no errors. C1 has now corrected shared colours for X1, X5, X7 and X11. Removed the provisional substitutions so c07 reuses the full unmodified opening crowd and whip. Re-render and check affected crowd shots.
- isC2: Final verification. 122 shots, 2.1 s median, frames 07317–15599 inclusive. All 8283 JPEGs have 1920×1080 headers and end markers. All 122 current three-frame strips are listed in out/c2index.txt. Reviewed every shot and rechecked the corrected strips against the visual checklist. fk qa --workers 1 --shots c05 c06 c07 c08 --out out/c2final reported 4167 samples, zero hits, zero errors. Final shared-colour refresh checked every frame of 14 affected shots (870 frames, zero hits in out/c2crowdcheck.txt). No C2 waivers. No render left running. Earlier c2 logs and unused minute strip are superseded. C1 requests resolved.
- isB: Part B complete. is_fx.py, tools_b/{strips,check}.py and out/fx/FX_REPORT.md with 30 inspected PNGs. Explicitly filter bake_layers movables (including dolphins and cone). Use lake between far and mid, kai+dry for draining, kai+flood for surge. Added a far bank, supported glasses, projector tripod and optional bike belt. Worn crown and bike reuse is_moves. No registered shots for Motion QA yet.
- isB: Following island lines.py and its IQ story for Part B. Use clean default layers, seconds and world pixels, reuse cast and set geometry. No cast or plate edits.
- 2026-12-21 lead: script v1, lines.py: 96 lines, 1,247 words, est. 8:38, check_script 0 FAIL. Waiting for the owner's OK on the script.
- 2026-12-21 16:35 lead: owner said "make the full video" + helper accounts end in ~2 days → keep hesab2/hesab3 busy to the max. VO running (ElevenLabs Starter, 6.5k chars). isStyle (anime touch test) on hesab2. isA SETS on hesab3 via tools/relay.sh (research/job_isA.txt).
  Queue: isStyle → lead picks the look → isK CAST + acting (hesab2) · isA sets → isB FX kit (hesab3) → timeline → isC1 c01–c04 ∥ isC2 c05–c08 → isD render/QA/audio/package (Codex seats if helpers run out).
- isK: face fix (owner 2026-12-21): MALE = BEN, OMAR, TANK, KAI. Boys: brows .088→.05 thick, straight (arch .018), .045 lower; no lash wing, thin even upper lash (.02–.03), lower lash faint; head lower half is a superellipse n 2.3 (jaw corners ~4 % out, top stays round so hair caps fit); mouth ×.80 wide ×.82 tall, closed-mouth bend ×.6; cheek blush .06 (blush emo .20, no blush lines); shoulders ×1.05.
- isK: eyes: anime eye was 1.14×1.30 of the house eye → now boys 1.03×1.02, girls 1.05×1.08 (−22…26 % area-wise ≈ the asked 20–25 % per dimension in height). Shock eye ×1.06. Girls keep a thin lash + a tiny flick (no big wing). Omar's glasses scale with 1.08.
- isK: Ben hair: 3 spike rings now 12/11/6 locks, length .28/.30/.24 (was .34/.38/.30), random lam ±7°, phi ±7°, len .68–1.22, width .8–1.15, up .3–.65, random curl sign → shorter, messier.
- isK: compare sheet assets/cast_compare_eyes.png (OLD column = render of the code before the fix, saved as assets/_old_compare.png). Checked at 100 %: Ben reads as a boy next to Rosie (straight thick brows, no lash flick, no blush, squarer chin); eyes clearly smaller.
- 2026-12-21 isA: sets core = copy of loser/lo_sets.py into is_sets.py; added grades storm (green-grey) + red (volcano); animated layers (animals, blades, boats, rider pulley, chair, crown, bike) are OFF by default and composited only with +with<layer>, so no shot can double-draw them.
- 2026-12-21 isA: sets done (is_sets.py core + is_nature.py + is_sets_sea/beach/jungle/city/home.py), 31 stage keys + 9 "+with<layer>" QA previews, all baked to island/assets/sets_*.png.
- isA decisions: outdoor sets use yv = horizon (physically consistent depth, camera ~2.2 m up) instead of loser's yv 350; interiors (home) keep loser's SEAM 1000 / F 1120 / yv 350. Ferry keeps yv 350 (deck, not open ground).
- isA decisions: red sets (climax, sea_escape, volcano:red, zipline:red, dam:red) and treehouse_view:night are native=True (painted directly, no second grade — the grade on top made them mud-dark).
- isA decisions: Ben City is ONE camera angle with states +camp/+village/full/+fun and :night/+empty, so time jumps read as the same place growing; early states have their own MARKS/WALK.
- isA decisions: raft on the climax beach and the life-jacket box / traffic cone are static props = layers ON (+noraft/+nojackets/+nocone). Everything a shot animates is OFF by default: dolphins, crab, parrot, windmill blades, zipline rider pulley, boat/raft at sea + rescue ship, Kai's chair, bike, crown, coaster cart.
- isA decisions: no rain, waves/foam, smoke, lava, fire flames, bubbles, steam, shower water, cinema picture or flood water are baked; MARKS give the spots (water.line, props.engine_smoke, crater, smoke, fire, spout, tub, screen_rect, breach, water.flood).
- isA QA fixes: black gaps under the horizon (far layer transparent) → sky paints below the horizon + underpaint; ferry funnel pillar → wheelhouse; windmill was 7 m at y 1000 (hub off-frame) → base y 860; zipline palm sat in the rider's path → moved; treehouse_view rail was 1.4 m → 1.0 m; school_hall doors overlapped the map; climax palms hid the crater; numeric check: every stand mark on a floor polygon and outside every block (0 issues).
- isK: is_moves.py = the island acting library on top of ifn/acting.py + loser lo_moves walk/run; API M.pose(name,t,d,who) / M.draw(c,name,who,x,floor,t,d,scale) with props; the leading arm (screen side faced) never swaps sides on a facing flip.
- isK: rig fact: ifnlib's hip line is always .36 Hs above the root whatever the build; legs() measures knee/ankle/head per build from a dry-run rig; seat_top = knee − .035 (shins upright, hips ON the seat, standing torso).
- isK: walk: lo_moves walk turned from yaw 1.15 (near profile) to .80 and arms swung ±.50 instead of ±.37 — near-profile arms crossed at the hips every half step (HANDS_LOW on all 7: 14 hits) → 0.
- isK: hug: acting.hug_pair moved both roots while the arms reached across a .7 Hs gap (RUBBER_ARM .76, SLIDE_NO_STEPS) → M.hug_pair keeps both at the final hug spots and only closes the arms.
- isK: bike: the sets bike (is_sets_city.bike, adult 0.34 m wheels, saddle .92 m) cannot fit the rig's short legs; M.bike_prop is a kid's bike sized from the rider's legs (wheel .13 Hs, crank .055, hips ON the saddle, soles ON the pedals). Shot builders must draw M's bike, not the set's 'bike' layer (that layer stays OFF).
- isK: think: the far arm to the chin hid behind big heads (Omar) or flared the elbow out; now the NEAR arm crosses the chest to under the chin (below the face circle), the far arm across the belly (thinker pose).
- isK: dropped 'row' (seated oar crossed the torso); steering oar 'steer' covers 'row/steer a boat'.
- isK: genius orbit rings moved up to −1.72/−1.60 R (clear of Ben's hair, no headband look).
- isK: Motion QA (isk_qa harness, 187 shots = every move × every character that uses it × both facings + 3 hugs, stride 1, 11,220 frames): 0 hits. Before the fixes: 30 (14 HANDS_LOW walk, 6 RUBBER_ARM + 6 SLIDE hug, 2 SEAT_MISSING sofa Omar from the wrong hip height, 2 HEAD_EDGE run).
- isK: visual check of every sheet at 100 %: sad_sit had both hands on the knees together in front of the lap on all 7 (no-low-hand rule) → leading hand on the knee, trailing hand flat on the seat beside the hip. Mia's sketchbook sat at her chin in think → BOOK_OK without think; hugs set book=False (it hung behind the partner's back). Omar's sofa hands vanished behind his belly → x + .07·(belly−.2). Cast sheets: Tank ×.66, Omar ×.80 and profile x −22 px so nothing leaves its column. Motion QA re-run: 187 shots, 11,220 frames, 0 hits.
- isK: accepted as is: bail (hands together low but holding the chair, body bent), Tank's blocky surprised (note in CAST_REPORT), Kai's side hair spikes (wild white hair, same texture as the beard).
- isK: DONE. Report assets/CAST_REPORT.md (API, moves list, limits).
- isC1: wiring. shots.py = loser copy on is_kit; it imports a shots_cNN module ONLY from island/ (is_cast puts loser/ on sys.path, so a missing island shots_c05 silently loaded loser's). motionqa_cfg: LEADS + HEIGHTS keyed by cast id AND Ch name (IS_OMAR …), isK's SEATS for is_moves props, ELBOW_BACKWARD=True. audio_cfg: keyword CUES (genius/invent = shimmer+pop signature, boom, zip, windmill, dam …) + island beds; sfx_library/island = links to loser categories. Heights (cast.py): Park 1.78, Kai 1.70, Rosie 1.24, Tank 1.62, Ben 1.40. research/.is_wired touched.
## Build progress — isA
- [x] core island/is_sets.py (copy of loser lo_sets core + storm/red grades, +with<layer>, animated layers OFF by default)
- [x] is_nature.py (anime sky, sea, sand, palms, jungle, rocks, bamboo)
- [x] sea: ferry (day/storm/mirror), ferry_rail, sea_escape, rescue_ship
- [x] beach: beach (morning/dusk), camp (day/dusk), climax (red), volcano (day/erupt/deck), zipline (day/red)
- [x] jungle: treehouse, treehouse_view:night, jungle_path (day/night), windmill (day/dusk), radio (day/dusk), kai (+dry/+flood/night), dam (+broken)
- [x] city: bencity +camp/+village/full/+fun, night, night+empty
- [x] home: tv_studio, school_hall, roof_garden, classroom
- [x] QA every plate full size + sheets + summary
- isStyle: 2026-12-21. Anime-touch style test, no engine redesign. Files: `is_cast.py`, `style_test/` (sheets.py, is_demo.py, motionqa_cfg.py, REPORT.md). Reference frames + rules: `research/style_anime/`.
- isStyle: the reference frames were downloaded at 720p, video only, to /tmp (not the repo). 12 frames per video are in research/style_anime/.
- isStyle: the body rig, IK, elbow limits, acting and the hoodie all come from `loser/lo_cast.py`, imported unchanged. The anime head goes in through wrappers made IN MEMORY at import time (`lo_cast._identity`, `back_view`, `_garment`; `HOODS` += IS_OMAR/IS_MIA/IS_ROSIE). They act only while `is_cast.draw()` draws an island character. No loser or shared file was edited.
- isStyle: island characters use their own Ch names (IS_OMAR, IS_ROSIE, IS_MIA, IS_TANK, IS_KAI, IS_PARK), so loser-only name branches stay off them (Tank boxer shorts, Rosie's watch, Omar's '9' jersey). BEN keeps the name BEN, for the hood fold.
- isStyle: skin tone. The house look (black ball, white face) cannot show "Ben light-skinned", so ANIME=True draws a skin-coloured cel-shaded head with an ink face. ANIME=False keeps the house ball colours. Skins: Ben f2c9a4, Rosie f1c7a3, Park edc29e, Kai d69b6e, Mia c48a60, Omar a8714c, Tank 7c4b32 (darkest; not near-black).
- isStyle: hair is drawn from 3D locks on the head sphere, projected with the same face turn the eyes use (θ = 0.93·f), so each character has the same hair in every view, back view included. Fringe tips end above the brows. A safety clip removes hair from each eye + brow zone (taken from the NEUTRAL eye, so shock faces get no fringe bite). Spikes that start below the hairline are dropped (v1 bug: blobs on Mia's and Kai's cheeks).
- isStyle: the eyelids are part of the eye path. Lowered lids are drawn inside a clip to the eye shape, and every eye reports to motionqa.lid at its own centre, so they cannot slide off the eye (owner error, ninjavalley).
- isStyle: Kai's hair, beard and moustache use the same wavy-lock primitive, colour, outline and strand line. The cel shadow on white hair is set to alpha .45, so the beard (which hangs in the shadow zone) does not turn grey next to the hair.
- isStyle: builds: Ben average 1.40, Omar round 1.34 (belly .85), Rosie 1.30, Mia slim 1.38, Tank huge 1.62 (shoulders .40), Kai stooped 1.46 (posture .55), Park adult 1.58. Nobody else wears blue.
- isStyle: demo walk. Arms swing .14 rad wider than `ifnlib.walk`: the plain 3/4 cycle put both hands together in front of the hips in 25 of 70 frames (HANDS_LOW); now 0.
- isStyle: demo raised arm. Reach-IK bent the front-view raised arm the wrong way (forearm turning away from the head reads as a backward elbow). It now uses explicit angles with natural flexion (chin 1.222/2.618 → up 2.45/0.25).
- isStyle: impact frames are built from the character's alpha. Frame 1: black world, white burst, the character in white + ink. Frame 2: red world, the same white face. A first version made the face red/black, which read as creepy, so it was dropped.
- isStyle: genius_mode.png has the impact frame as a bottom-left inset. The full-size impact frames are genius_impact_1/2.png.
- isStyle: motion QA on demo.mp4 (stride 1, 210 frames): 0 hits. Before the fixes: HANDS_LOW, plus DOUBLE_DRAW/POP from a dry-run rig draw during recording.
- 16:50 lead: OWNER APPROVED the anime layer, with fixes: Ben ~10 % more masculine, and everyone's eyes 20–25 % smaller → job isK (cast + acting + fixes) on hesab2 via relay. VO DONE: 96/96 lines, 458 s, vo16/*.wav, durations in vo_durations.txt (no outliers).
## Build progress — isK
- [x] 0 old-anime panels saved for the compare sheet (assets/_old_*.png)
- [x] 1 face fixes: male rules (brows, no wing, jaw, mouth, blush, shoulders, Ben hair) + eyes −20–25 % everyone
- [x] 2 compare sheet old vs new (Ben, Rosie, Omar, Mia) → assets/cast_compare_eyes.png, checked at 100 %
- [x] 3 cast sheets assets/cast_*.png (front, 3/4 both facings, back, expressions, crown, genius FX)
- [x] 4 is_moves.py: every move on both facings
- [x] 5 move sheets per character assets/moves_<who>.png
- [x] 6 Motion QA over every move, both facings: 0 hits
- [x] 7 visual check of every sheet at 100 % (elbows, low hands, seated torso, lids, hair, double limbs, feet, faces)
- [x] 8 assets/CAST_REPORT.md + NOTES state

## isA summary — sets (2026-12-21)
Code: island/is_sets.py (core; `python3 is_sets.py [group|key] [--walk]`), is_nature.py (anime sky, sea, sand, palms, jungle, rocks,
bamboo, thatch, crates), is_sets_sea.py, is_sets_beach.py, is_sets_jungle.py, is_sets_city.py, is_sets_home.py.
Use: `import is_sets as S; S.bake("kai+dry")`, `S.bake_layers(key)` (far, mid, <layers>, near — near goes OVER the cast),
`S.marks(key)` (stand/hs/seats/seat_floors/seat_h/tops/props/water + set-specific: platform, ladder, cable, blades, screen_rect,
map_rect, board_rect), `S.walk(key)`, `S.hs_at(key, y)`. Ben = 430 px at y 1120.
Elevated floors (treehouse platform, zipline tower) are NOT on the ground plane: use marks[...]["platform"]["px_per_m"].
Keys: ferry (:storm, +mirror), ferry_rail (+mirror), sea_escape:red, rescue_ship · beach (:dusk), camp (:dusk), climax:red
(+noraft), volcano (:red, +deck), zipline (:red) · treehouse, treehouse_view:night, jungle_path (:night), windmill (:dusk),
radio (:dusk), kai (:night, +dry, +flood), dam (:red+broken) · bencity+camp, +village, bencity (:dusk, :night, :night+empty, +fun)
· tv_studio, school_hall, roof_garden, classroom.
Script → set: c01/c07 climax:red + volcano:red + dam:red+broken + kai+flood + zipline:red + sea_escape:red · c02 ferry,
ferry_rail, ferry:storm, beach · c03 camp, treehouse(+withcrab), windmill, zipline, bencity, bencity+withcrown, beach/rock for
Mia (beach), treehouse_view:night · c04 kai, kai:night, dam, kai+dry · c05 radio:dusk, jungle_path:night, bencity+fun,
volcano+deck · c06 beach:dusk, bencity, bencity:night+empty · c08 rescue_ship, tv_studio, classroom, roof_garden, school_hall,
ferry+mirror, ferry_rail+mirror.
Sheets: island/assets/sets_sheet_sea.png, sets_sheet_beach.png, sets_sheet_jungle.png, sets_sheet_city.png, sets_sheet_home.png.
Known limits: Mia's map-drawing rock is not a separate set (use beach rocks at x 1900–2200); the classroom board text and the
cinema picture are drawn by shots; night grade on bencity is the loser recipe (sand goes grey-violet); the radio palm crown is
cropped (aerial top at marks props.aerial_top, just above the frame top edge).

- isC1: QA round 1 (63+5+7+4 hits) fixed: c01_rewind waived SLIDE/DEPTH/HEAD_EDGE/EDGE_CUT (camera spin under streaks + blue wash), c01_cant waived SLIDE (deliberate 3 px glitch jitter), c02_storm_tilt waived SLIDE (whole deck rolls in F.ferry_tilt). Cameras: beach_look/kids_wide pans kept Ms. Park's crate (far right) fully out of frame; c01_board/day40 show only Mia (Rosie sat cut at the edge). c01_seasick: hand-at-mouth bent the elbow forward → near hand flat on the belly.
- isC1: extras LOOKALIKE: motion QA compares top colours only (hair is None for the anime rigs) → X1 8c6a5a, X5 84877f, X7 6e4a3a, X11 6b5d52 (all ≥ 40 ΔRGB from Kai b99b6b and Park 9b3d52). Answers isC2's request (c07 imports the same extras).
- isC1: c03 windmill: Tank's walk-in started at the frame edge and the seat shot restarted his walk (CUT_JUMP 376 px) → Tank walks the first half from inside the frame to TANK_SEAT_X 1720 and the seat shot holds him there (walking=False; carry without it walked in place). speed must stay .8 for the carry gait (1.3 = FOOT_SLIDE ×1.63).
- isC1: c03_drink one hand tips the cup (two hands at the mouth bent Rosie's elbow forward whatever the elbow sign); c03_treehouse_invent Ben waves (crown pose froze 3 s); c03_crown Tank 60 px closer (RUBBER_ARM); c03_mia_unimpressed cy 700→900 (only her head poked up from the bottom).
- isC1: c04: seated Kai and crowned Ben sway (lean + look) so dialogue holds are never frozen; c04_kai_rule z 2.4→2.0 and film.toml bubble_right=[c04_k2_01] (bubble touched his hair); Rosie's dam carry starts inside the frame. c02_park_talk Ben 1180→1250 (was cut by the left edge), Park sways while talking.
- isC1: strip pass (all 112 shots c01–c04): c01_coconut blueprint + its formula sat above the frame → smaller house, formula lower, camera cy 840. c02 Omar close-ups (crisps / only_one / omar_face) showed only his head poking up from the bottom → cy 930/920/950. c02_jackets_grab "30 < 32" cut by the top → y 690. c02_ben_smile + c03_ben_crown_close: an orange sand prop sat right at Ben's mouth → Ben + camera 70–80 px left. Ben City cinema screen was blank white → shots_c03.movie(): sky/sea picture with a leaping dolphin, clipped to screen_rect, + F.cinema beam (c03_city_invent, c03_cinema_shower). TANK_SEAT_X 1790 (his crate covered Ben's stump). Re-QA of every changed shot: 0 hits.
- isC1: accepted: Omar rail close-ups now read as medium shots (full body, rail behind); c03_drink keeps a background coconut behind Rosie's shoulder (plate prop); c01_coconut formula leaves the top in the last 0.3 s of the push-in.
- isC1 → isC2: CUTS and ACT are module-level in shots_c01 (c07 already imports CLIMAX_CAM, CX, K1.climax_frame); extras X1/X5/X7/X11 recoloured in cast.py (not Kai/Park lookalikes any more), so c07 may go back to X1/X11 if wanted. Repo sync left to the lead (helpers still writing).
## Build progress — isB
- [x] isB: Weather, inventions and animals
- [x] isB: Water, volcano and vessels
- [x] isB: Paper and story props
- [x] isB: Render, inspect strips and document API
- 17:22 lead: isA SETS DONE (hesab3, 17:08; sheets assets/sets_sheet_*.png). isK cast: Ben more masculine + smaller eyes done (assets/cast_compare_eyes.png); hesab2 limited until 21:10, so the relay continues isK on hesab3. isB FX kit on Codex (cxrelay, research/cx_isB_task.txt).
- 18:05 lead: OWNER AWAY ('do whatever is needed, finish the video'). Timeline real (520 s). isK + isB done. research/is_chain.sh runs isC1 (hesab3/2 relay, c01–c04 + wiring) ∥ isC2 (Codex, c05–c08) → isD (Codex: full render, QA, audio, package). hesab2 library job libA (research/lib_after.sh) starts at 21:15 to use up the guest quota. Next for lead: my own independent QA of the package with a subagent, then fix and show the owner.

## Build progress — isC1
- [x] cast.py (heights PARK 1.78 / KAI 1.70 / ROSIE 1.24, extras X0–X11), sets.py, is_action.py, is_kit.py
- [x] shots.py, motionqa_cfg.py, audio_cfg.py → touch research/.is_wired (18:40)
- [x] shots_c01.py (cold open = reusable climax frame is_kit_c1.climax_frame, CLIMAX_CAM in shots_c01)
- [x] shots_c02.py
- [x] shots_c03.py
- [x] shots_c04.py (first strip pass done for all four; fixes applied)
- [x] render c01–c04, motion QA 0 hits (22:5x: c01 0 / c02 0 / c03 0 / c04 0, stride 1, 7,317 frames)
- [x] 640 px strips of every shot checked + fixed (112 shots, 3 frames each; changed shots re-rendered, QA 0 hits)
- [x] isC1 DONE (22:35). out/frames hold the final c01–c04 frames (frames 0–7316).

## Build progress — isC2
- [x] Wait for C1 wiring
- [x] c05 radio and split
- [x] c06 low point
- [x] c07 rescue and cold open
- [x] c08 return and mirror
- [x] Render and motion QA
- [x] Inspect 640 px strips and correct


## Requests for C1
- isC2: Please expose cold open and ferry opening through CUTS and ACT for reuse in c07 and c08.
- isC2: Cold-open staging compares extras X1 and X11 to Kai in LOOKALIKE. Please adjust shared extra colours if needed. The c07 import will pick it up.

## Build progress — D
- [x] 640 px midpoint review of 234 shots and 0–30 s opening gate
- [x] Opening and full render
- [x] Motion and visual review
- [x] Audio and assembly
- [x] Package and report in out/d/package and out/REPORT_D.md
- [ ] Desktop copy (approval request failed)
22:58 lead: OWNER ASKED TO STOP ALL (has a lesson). isC1+isC2 DONE (all 8 chapters built). isD (Codex final render/QA/audio/package, job_isD.txt incl. OPENING GATE) was killed during run 1 at its partial re-render — resume with: tools/cxrelay.sh research/job_isD.txt isD (relay adds continuation note). Then my own QA. Handover test + backlog waiters also stopped; restart research/handover_after.sh (needs .is_chain_done → touch it after isD) and tools/relay.sh research/job_backlog.txt backlog hesab2.

## Build progress — isE2
- [x] Originals and staging review
- [x] MUST 1–10 staging implemented
- [x] SHOULD 11–19 and MINOR 20–27 staging implemented
- [x] Locked render, motion QA, visual checks and report

## Build progress — isF1
- [x] Inspect originals
- [x] Cinema and coaster
- [x] Garden, dam, weather, churn and details
- [x] Render, motion and visual checks, report

## Build progress — isF2
- [x] Read handoff and inspect originals
- [x] Rock safety and chapter 7 continuity
- [x] Chapter 6 and 8 corrections
- [x] Locked renders, frame checks, motion QA and report
- 2026-12-22 08:15: v2 FINISHED (8:40, -14.1 LUFS), 2 fix rounds after visual QA; delivered to Desktop, awaiting owner review. Old faulty master = out/final_v1_faulty.mp4. Some Freesound effects are local substitutes.
- 2026-12-22: owner APPROVED v2 ("video eladir").
- 2026-12-22: scheduled on YouTube for 22:00 Baku, https://youtu.be/DBJVCp0Qr8M, A/B test of 3 thumbnails.
- 2026-12-23: V4 thumbnail approved by the owner, set in Studio, old A/B test removed (research/thumbs_v4/island.png).

- 2026-12-23 19:30: YouTube title changed to "What If Your Class Got Stranded on an Island and Only You Had Infinite IQ?" (old title had 24 near-same titles, 28 impressions in 21 h). Check impressions on 2026-12-24 evening.
