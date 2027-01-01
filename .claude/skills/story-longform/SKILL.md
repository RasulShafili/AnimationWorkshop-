---
name: story-longform
description: HOUSE FORMAT since 2026-12-08 — 16:9 YouTube "What If You…?" emotional story videos in the IFNation look (lib_anime cast: anime heads with mixed skin tones, round ball hands, Ben in the blue hoodie, bright clean 2D vector sets, speech bubbles, pink power-disc effect, no captions). Use for every new long video, script, storyboard, thumbnail prompt or engine change. Engine module longform25/ifn/ifnlib.py; pipeline, voices and QA from cartoon-longform.
---

> **2026-12-23 rival study: read `research/rivals/RIVALS_2026-12-23.md` before a script or thumbnail.** Tests for the next films: power works in a small funny scene in 0-10 s, premise by 0:15, first fun before 0:45, disaster + rewind in at most 1 of 3 films, one counter on screen.


# Story long-form (IFNation craft) — the house format

Reference channel **IFNation** (@IFNation-f4z, 66 videos; top: Infinite IQ in a Doomsday Bunker 2.7M, Crush's Little
Brother 1.9M, Infinite Aura 1.5M, Card Never Declined 1.0M). Studied 2026-12-08:
- `refs_watch/ifnation/MOTION_STUDY_eLr.md` — frame-measured motion, camera, effect, grade rules (read before animating)
- `refs_watch/ifnation/VISUAL_STUDY_2videos.md` — shot stats, shot mix, sets, graphics, ageing, emotional/climax recipes
- `refs_watch/ifnation/STORY_STUDY.md` — script patterns over 9 transcripts (read before writing)
- `refs_watch/ifnation/*_story.md`, `*_anim.md`, `audio/` — Gemini reports, separated music stems, loudness
- `refs_watch/ifnation/meas/` — HD frames + measurements; `thumbs_grid.png` — 20 thumbnails
We copy the CRAFT, never their characters, names, plots, titles or the yellow hero.
`cartoon-longform` still owns the pipeline (newfilm, voices, timeline, render, assemble) and every owner error list.

## 1. Numbers
- Length 18:30–20:16 (their older videos 11–13 min). Narration 156–163 wpm → 19 min ≈ 3,000–3,100 words of VO.
  Ours: 9–11 min is normal; a planned long film is 20–22 min (≈ 3,200–3,300 words).
- ~320–340 shots, **median 3.2 s**, 57–61 % of shots 2–4 s. Cuts/min: ~20 in the first 3 min, 14–16 after,
  6–12 in emotional scenes (4–8 s shots), back to ~18 in the climax. All hard cuts.
- Speech bubbles ≈ 1 per minute. Subscribe pop-up at ~2:15 and on the last shot.

## 2. Classic character, old films only (new films: cast from `lib_anime`, see AGENTS.md)
- Height H = feet → head top. **Head diameter .30 H**, hoodie .34 H (hem at .36 H above floor), legs to ankle,
  sneakers ~.05 H tall × .12 H wide. Shoulders = hoodie edge; sleeves hang OUTSIDE the body to the hem.
- Head = glossy black ball (#1b1820 centre → darker edge), thin grey ring outline, oval specular highlight top side.
  Brown-skinned heads = dark brown ball (#3a2a24). Same head on every character incl. crowds.
- Face drawn in WHITE on the ball: two white oval eyes with big black pupils + catch-light, white arc brows,
  white smile line; soft pink blush under the eyes; mouth = red oval only when talking/shocked/crying.
  Turning = eyes slide toward the facing side (to ~.6 R) and squash; near eye a bit bigger. No 3D head turn.
- Hoodie: hood collar ring around the neck, two white drawstrings with metal tips, kangaroo pocket, hem band,
  slight horizontal shading; every shape outlined in a darker tone of its own colour (~.0045 H).
  Hands = small glossy black balls. Navy tube trousers (#2b2b41). Chunky white sneakers with a sole line.
- Who-is-who = hoodie colour + ONE hair/hat silhouette (bun, bear-ear buns, curly ring, braids, beanie, cap, long).
  **Hero: one saturated hoodie colour nobody else wears, same in every film** (IFNation = yellow, bald) — ours must differ.
- Cast ages (owner house cast): Ben/Omar/Maya 17, Rosie 14 — do NOT use the 10–13 hero age for scripts.
- Ageing: head stays the same size, the body grows (baby .25 of adult height, toddler .35, 7–9 y .55, 12 y .7);
  outfit colour stays (onesie → hoodie).
- Sitting (front view): upper body drops .127 H, thighs become knee ellipses in front of the hem, hands in the lap
  (`LAP` pose). Seat furniture must be in the SHARP mid layer at hip height.

## 3. Motion & camera (from MOTION_STUDY rules — numbers there)
- Animate on 1s with eased curves; poses hold 1–3 s, life comes from blinks (every ~3–8 s, 5-frame blink),
  pupil darts, mouth flaps and the camera. No breathing loop.
- **Camera always moves** (≥ 85 % of shots): push-in 2–4 %/s eased (`push_cam`), or lateral drift ~2 % frame width/s;
  pull-out only for reveals; pans 120 px/s, follow 450–500 px/s with 3+ parallax planes (0 / .3 / .65 / 1.0,
  blurred foreground 1.3–1.7). Shake only on impacts (8 frames).
- Walk: 14 frames/stride, legs ±25°, arms ±20° opposite, bob 2 px; lock walker, move the world (no foot slide).
- Jump/fall/land and prop-drop timings: MOTION_STUDY §6–7.
- Mouth: one oval opening/closing every ~4 frames while the voice RMS is above threshold.

## 4. The power effect = house signature (`ifnlib.power_disc`, `sparkles`)
Frames 0–4: white dot + thin pink ring pulse. 5–16: disc grows with acceleration, hot-pink rim #FF3C8C + translucent
gold band #E8B84A, the NEW version is revealed inside the disc. 17–27: rim fades. Long objects: a pink band runs along
them; small objects: pulse + ✦ sparkles ~1 s; big reveals: bloom. Pair with a shimmer SFX. Make our own variant
(colour/shape) but keep the timing and the "wipe-in reveal" idea.

## 5. Sets, light, graphics
- Bright, clean flat vector with soft gradients and 10–20 props per master set; 4–6 master sets per film, each shot
  from 3–6 angles with day/night/season variants. Thin darker-tone outlines on furniture too.
- Blur only for depth: mid-shot background σ 0–3 px, emotional close-up background σ 8–15, blurred FOREGROUND objects
  / over-the-shoulder heads σ 15–20 (≥ 25 % of frame).
- Grades: day bright warm (vignette .85), night navy with one warm light pool (vignette .35–.45), sad/sterile
  desaturated, climax navy + gold with bloom on lights. `grade_night()` in `ifn/test_night.py` is the night recipe.
- **No captions, no stat panels, no tags.** All text lives in the world: speech bubbles, news lower-third (LIVE badge,
  white bar, bold caps), TV bezel, phone/flip-phone chat, video player with view count, newspaper, graph-paper plan,
  spiral notebook, wall calendar with red X's, LED countdown, giant LIVE scoreboard counter, signs/T-shirts.
- Speech bubble (`ifnlib.bubble`): white rounded box, 2.5 px dark outline, tail to the mouth, Nunito Heavy ~30–36 px,
  sized for the full text, pops 0.87→1.03→1.00 over 6 frames, words appear at the voice word times, leaves at the cut.
- Time jumps: never title cards — calendar insert, same set in a new season/decoration from the same angle, a yearly
  event wide that escalates, a bigger body.
- Shot mix per scene: wide 25 %, medium 40 %, close-up 12 %, insert 10–15 % (paper, screen, hand with hero sleeve),
  OTS with blurred foreground head 10 %, aerial/Dutch ≤ 3 % (big moments).

## 5b. Engine modules (sprint 2026-12-10 — engine CLOSED after this, bugs only)
All in `longform25/ifn/`; every film imports these, never rebuilds sets/camera per film.
- `acting.py` — 30 poses (talk, shout, plead, offer, kneel, kneel_cry, dig, hammer_overhead, cower, cheer…) + contact
  helpers (hug_pair, hold_hands, grab_collar, hand_on_shoulder). Merge with face params via `A.merge`.
- `sets_kit.py` — 12 sets × day/dusk/night in a 2400×1350 world: kitchen, bedroom, bakery(+lemonade), bank, bike_shop,
  grocery_checkout, main_street, warehouse(pile=0..1), garage(pig), studio, car_interior, car_exterior. `bake(name,tod)`
  cached image; `MARKS[name]` = floor_y, stand spots, seats (+ seat_floors), table/counter tops, hand props, door;
  `seated_pose(seat, floor, Hs, pose)` puts a sitter ON the seat; `pile_crest(amount)` = top of the penny pile.
  Place people ONLY from MARKS (no guessed y). New places: add them to the kit, not to the film.
- `camera.py` — grammar in its docstring (shot sizes, look room, eyes on upper third, 180° rule, every shot moves).
  `frame(x,floor,Hs,size,face)`, `frame_head(head,Hs,size)` for sitting/kneeling people (use the rig's real head),
  `two_shot(xa,xb,floor,Ha,Hb=…)` (frames the taller), `ots`, `insert`, moves `push/pull/shake/handheld/lerp_cam`,
  `render_shot(set_img, cam, draw_cast, size, fg)` with depth blur + blurred OTS foreground.
- `emotion.py` — `arc(t, [(t,emo,{…}),…])`: emotions never snap (cover blink + head beat, shock take squash, cry shake,
  laughcry bounce); `blink_track` idle blinks; `held(c,ch,r,"r","hammer",Hs,angle)` props gripped in the mitten:
  hammer, cash, bill, coin, cup, necklace, notice, jar, bell, calculator, phone_flat (×1.35 readability scale).
  Forced/brave smile = smile with mouth 0 (talking with mouth>0 on "smile" reads as surprise).
- `autoqa.py` — `watch(ifnlib, shotmodule, heights=HT)`, `begin(label, wide, allow_touch)` … `end()` → HEAD_CUT,
  FACE_CLASH, BUBBLE_FACE, BUBBLE_OUT, SUBJECT_LOST, TINY_CAST, DEPTH_SCALE; `static_check(frames,fps)` for the
  motion-every-second rule. Run it on EVERY rendered frame of a film; fix all hits before any visual QA.
  HANDS_LOW: never both hands together low in front of the body (groin height), least of all moving — owner
  2026-12-10: it reads obscene. Shy/nervous = hands at chest; shame = hands at belly, still.
  ARMS (rig fix 2026-12-10, owner: arms_crossed/clap/nervous looked broken, hand 'behind the back'): the rig now
  picks the elbow itself (hand below shoulder → elbow hangs low; above → elbow out); a far-side hand ON the torso
  (|x| ≤ .14 Hs) is drawn in front; raised-over-head arms use pose flag `arms_back` so they don't cover the face.
  Only pass `elbow=` when auto is wrong. Check new poses LARGE (380 px) on both facings, never only on a sheet.
  ELBOW FIX 2026-12-11 (owner, money film: arms looked swapped / elbows reversed): (1) `_limb_order` was reversed —
  facing right, the screen-LEFT arm/leg is the NEAR one (drawn in front); a back-side arm reaching forward used to
  vanish behind the torso. (2) Hand below head height → `_natural_elbow`: lowest elbow, forearm may foreshorten
  (no forward/up 'wing'). (3) Explicit `elbow=` signs that bend FORWARD in a turned view (|sin yaw|>.25) are ignored.
  (4) |sin yaw| ≤ .12 → no far arm (was popping front/behind). autoqa ELBOW flags forward/up elbows in turned views:
  must be clean (money sample 105 → 29 hits, rest = hidden-behind-counter/prop-grip poses). Backup ifnlib_pre_elbow_fix.py.
  It does not judge realism/acting — the human-eye QA list (detail-and-realism) still applies.
- Reference: `test_sets_kit.py`, `test_camera.py`, `test_emotion.py`, `sprint_demo.py` (8-s night-kitchen scene using all
  modules → out/sprint_demo.mp4), `qa_storyboard.py`.

## 6. Story — follow `refs_watch/ifnation/STORY_STUDY.md` §10 "SCRIPT RECIPE v1" (word targets + 20-item checklist)
Beat map (average % of runtime over 9 videos; 12-min and 19-min videos hit the SAME percentages):
premise line 3.5 % (≤ 0:35) · "At first, it's amazing." within 6 s of it · "Then it gets bigger." 18–26 % ·
cliffhanger line ≤ 30 s before the turn · **turn 40 %** (harm the hero caused, to a stranger first) ·
cost in two waves (friend, then family; the hero lies/hides/turns villain) · **low point 70 %** (alone, holiday nobody
celebrates) · **climax 75 %** (public live event, numbered crowd, countdown/broadcast) · hero's decisive line 87 %
(≤ 5 words, gives something up; friend/sibling completes the act) · resolution "Now…" montage · mirror 98–100 % ·
last line "So would you want …?" and nothing after it.
Rules that never change: second person present; the power is never explained; hero = the boy in the blue hoodie, 17, only "you" (see "Unnamed hero" below), in his own life with a
named younger sibling and best friend (NEW people in every film) in the first 2 min; heart object planted before 25 %, paid off after 85 %; the
best friend refuses the power once; 8+ jokes with a separate short button sentence in the first 25 %; a time cut every
30–70 s; sentences ~8 words; dialogue 7–12 % of words, hero ≤ 5-word lines until the climax; 3–6 real facts, 1–2
sentences each, used in the plot at once and sourced in the description ("Is any of this real?").
Longer videos stretch only the middle (second cost wave, hiding/cruel stretch, 8–12 callbacks).
Topic/title: "What If You Were…" (median 411K) beats "What If You Could…" (131K); best families: "Reborn as…" (~580K),
Charisma/Aura (~418K), well-known memes/wishes (Infinite IQ, aura, crush, card never declined); a kid + sibling/best
friend heart + real danger by the middle. Weak: adult hero, petty stakes (Rival's Baby 110K).
Premise ideas not done by them or us: STORY_STUDY §10 (priority: Grandma Woke Up 12, Dog Talks Only to You,
Invisible to Your Own Family, Pause Everyone Except Your Best Friend). Check `done-topics` first.

## 7. Audio (measured on separated stems, `refs_watch/ifnation/audio/`)
- Mix integrated ≈ −14 LUFS. **Voice ≈ −13.9 LUFS constant**; music+SFX bed −26 (light scenes) / −29 (climax) /
  −30 (ending) / **−33 (tense)** LUFS → bed sits 12–19 dB under the voice and ducks ~7 dB under speech.
- Narration is nearly continuous: only ~3 % pauses, gaps ≤ 0.8 s.
- Narrator: one calm, warm, deadpan adult male. Character lines = separate voices (kids, mom, villain).
- Music: light, bouncy cartoon underscore ~120–125 BPM (D minor / F major region in the opening): pizzicato strings,
  marimba/glockenspiel, piano, ukulele/acoustic guitar, soft drums/claps, low brass/tuba accents on jokes;
  quieter and sparser for tension; continuous otherwise. Ours must be original/royalty-free.
- SFX one per visible action (clunk, squeak, thump, snap, purr, whoosh, chime/ding on the power, crowd chant) —
  `real-sfx`.

## 8. Thumbnails (differ from the video art)
Use the skill `thumbnail-style`; its `PROMPT_V4.md` is the default. Every film gets two thumbnails, drawn by us.

## 9. Engine: `longform25/ifn/ifnlib.py`
`Ch(name, top, pants, shoes, hair, hair_col, head, laces)`, `draw_char(c, ch, x, y_feet, H, pose)` with pose keys
`face` (−1..1), `look` (pupil offset), `emo` (neutral/smile/happy/sad/cry/shock/angry), `mouth` (0..1), `blink`,
`la/ra` (upper, lower rad from straight down; − = screen left), `ll/rl`, `lean`, `sit`, `bob`; `LAP` pose.
`bubble()`, `power_disc()`, `sparkles()`, `vignette()`, `push_cam()`.
Calibration renders: `ifn/test_clip.py` (5 s motion test: push cam, blink, mouth, bubble on word cues, power disc) →
`out/test_clip.mp4`; `ifn/test_track.py` → `out/compare_track.png` (vs reference frame), `ifn/test_night.py` →
`out/compare_night.png`, `out/power_strip.png`. Re-run both after any change to ifnlib and compare.
Next to build (as needed per film): walk cycle with world scroll, side-view pose set, crowd layers, the in-world
graphics library (§5), ageing sizes, blink/mouth drivers from env.json, parallax camera.

## 10. Lean film engine (first used on grandma, 2026-12-08)
`longform25/grandma/gcore.py` + `gprops.py`: reuse the 71 rlib sets via `bake(SETS[n], blur=1.2, sat=1.05, bright=1.03)` (bright clean look),
draw ifnlib characters on top; one `X(line, word, set, cam_a, cam_b, cast, fx, grade, post)` line per shot (194 shots ≈ 3 files).
Auto: blink, mouth from env.json, speech bubble for dialogue, chair under every `sit` pose, walk cycle `walk: Hz`.
Pitfalls: ifnlib arms — raising/pointing OUT is la upper NEGATIVE, ra upper POSITIVE (wrong sign crosses arms over the face);
close-up framing cy = yf − .8 H standing / − .68 H seated; "beanie" covers the eyes in close-ups; night grade must stay readable.
Old film engine. New films start with `longform25/pipeline/newfilm.sh`; never copy an engine from another film.

## 11. Codex workflow + ifnlib v2/v3 (first used on invisible, 2026-12-09; film 10:57 built in one evening)
- Split: I write the script, give the review notes and do all the QA. Codex (`codex exec`, rules in AGENTS.md) builds the engine,
  the sets (`isets.py`), the cast and the shot files (`ish_a/b/c.py`) chapter by chapter, and renders its own sheets.
  Follow-ups use `codex exec -c sandbox_mode='"workspace-write"' resume --last` (keeps the context, cheaper).
- Order that worked: script → voices in the background → Codex sets → Codex cast + motion wiring + c01–c03 → my sheet review →
  fixes → c04–c06 → c07–c10 → real timeline → retime → render (gcore render, ~25 min) → gaudio (cues per film) → assemble → qc → package.
- Errors Codex made that I must check every time: a cast that does not match lib_anime, extras wearing family colours,
  day grade in night scenes, sitters floating in front of the seat, figures that are only symbols (a "gorilla" drawn as a kid),
  the host covering on-screen digits, and a character far from the object he acts on.
  Owner 2026-12-10 (invisible): GLASSES drawn wrong and the DOG TAIL wrong — glasses must sit on the head at eye level, lenses
  around the eyes, follow the face turn, same scale as the head; animal tails attached to the body rear. Close-up QA of every glasses wearer and animal.
- ifnlib now has `hold` = phone / phone_out / box / cup / book; motion functions walk / run (front + profile), sit_down / stand_up,
  pick_up / put_down (a squat), hand_off, turn, jump, wave, point, hug, cry_shake, laugh_bounce, feet_lock. Demos are in ifn/v3/out.
- Reserve one hoodie colour per family member for the whole film. Extras get neutral greys and browns.

## Acting library (engine sprint 2026-12-10) — use it for EVERY character pose
`longform25/ifn/acting.py` (test sheet: `ifn/test_acting.py` → `ifn/out/acting_test.jpg`). Never hand-write arm angles for
emotions again; pick a pose and override face keys with `A.merge(pose, emo=..., look=...)`.
- Single poses (d = facing ±1, t = seconds for loops): talk, shout(at=True points at the other), plead, offer, refuse,
  arms_crossed, hands_on_hips, shrug, hands_on_head, cover_face, wipe_tears, hug_self, fists_clenched, slump,
  look_down_shame, nervous (crush), cheer, dance, fist_pump, clap, throw_money, cower, recoil, kneel, kneel_cry, dig,
  crouch, reach_up, pull, hammer_overhead(k).
- Contact between two people (any heights): hug_pair (tall one bends — parent+child hug works), hold_hands, grab_collar,
  hand_on_shoulder, to_reach(world point → reach target).
- New faces in ifnlib: emo blush / laughcry / scared / shame.
- Rig facts: `reach`, `ankles`, `lean`, `root_y` only work with `motion_yaw` set (every acting pose sets it).
  Reach units = fraction of Hs from the floor point, y up negative: head -.85, shoulders -.665, chest -.55, hips -.36.
  A hand target inside the head circle draws OVER the face — keep hands at |x| ≥ .16 near head height.
- Lesson (money storyboard v1 → v2): wide shots with standing figures read "flat"; every keyframe needs a body pose from
  this library + a medium/close camera (per-shot zoom), bubbles drawn in screen space so zoom never crops them.

## 12. Hybrid 3D sets (owner APPROVED 2026-12-12) — `longform3d/hybrid/` (read its NOTES.md)
IFNation's sets are real 3D: dolly/orbit shots change perspective, flat soft colours, AO, no outlines, DOF on the
foreground. Our version: the 2D cast stays exactly as in ifnlib/acting (rendered as transparent PNG sequences by
`hybrid/chars.py`), the set is built in Blender (`hybrid/scene.py`: billboards = emission+alpha image sequence,
LOCKED_TRACK to the camera, floor-shadow decal, Standard view transform, 28 mm, f/2.2, camera always dollies/orbits).
Full-body shots need ~4 m camera distance → rooms ~7 m deep; walkers move H_m × pose['travel'] per frame (no foot slide).
Render on Colab T4 (memory colab-render: ~1.4 s/frame at 1080p; upload with rclone `gdrive:colab3d`, owner clicks
"Tümünü çalıştır"). Check 4 stills locally first (`blender -b -P scene.py -- still`): buried wall props, colliding props,
characters cut by the frame, blown-out light.

## Description rule (owner, 2026-12-12)
YouTube description = 2–3 hook sentences + one "Would you…? Tell us in the comments." line + hashtags. NO chapters/timestamps
(the niche channels don't use them; chapters let viewers skip the middle). Since 2026-12-12 long videos go to the new channel
(planned @WhatIfVille), old whatif.lab_daily keeps Shorts only.

## Lessons 2026-12-15 (nevermiss QA)
- Held props: a ball held overhead must sit BETWEEN the hands (grip width ≈ ball width), never float above spread hands; signs/papers
  are positioned from the rig's hand points, or lie flat on a surface — a card with no hand under it reads as floating.
- Thin set lines (cables, wires) crossing the whole frame read as render glitches: 2 px, muted colour, and keep their props away from the rim/key action.
- A "miss" gag must still show the character aiming at the target (ball clangs off the backboard), otherwise it reads as a facing error.
- Semi-transparent "dust/glow" rectangles look like ghost boxes — use specks or a halo, never a flat alpha rectangle.

## Opening rule v4 — DEFAULT since 2026-12-26 (owner OK; evidence: `research/openings/OPENINGS_2026-12-26.md`)
Measured on our 10 retention curves: lines that jump back in time ("Three weeks earlier") lose the most viewers; a short forecast holds them.
- 0–5 s: voice by 0.2 s (`lead_in = 0.1` in film.toml). The odd detail of the title readable at thumbnail size, a face or hand big, the scale reference in the picture.
- 5–15 s: somebody answers it, tries it or reacts. 15–30 s: this small scene gets its RESULT; the rule in one sentence.
- After the first result ONE short forecast ("In nine days, she'll be holding up a clock tower"). No jump back; the story goes forward.
- 30–60 s: the result causes the next problem. Name, age, family only when they explain an action or pay off later.
- 60–120 s: a benefit, then a limit, then a decision. Never two attempts in a row with the same outcome.
- Kept from v3: second person, small funny details, no narrator question list, a one-line cliffhanger at the end of each chapter.
- `check_script.py` defaults to `--hook v4`. Model: strongmom after the re-cut.
- A finished film can be re-ordered without new voices: `python3 longform25/pipeline/recut.py longform25/<film> [--preview]` with `<film>/recut.json` (see its head). Keep the line that explains the title's premise.
- TWO MOUTHS (owner, 2026-12-27, first second of strongmom): a drawn mouth is placed for the head angle known when `acting()` runs. Set `face_yaw` BEFORE `acting()` and `mouth=0` under a drawn mouth. Before every finish: `python3 longform25/pipeline/mouthcheck.py longform25/<film> <kit>` must say 0 slipped. Look at the first shot at full size, face crop included.
- One film proves nothing: compare 6–8 films (5 s, 15/5, 60/15, 120/60 in Studio).

## Build lessons (hidden film)
- Insert shots use camera (1200,675,1.0) and draw full-frame; derive continuity props (sleeve patch → hole → new) from
  story order in code (heart_state), not by hand; a 30 m robot is only whole in far shots with people at true scale.

## Script tools (2026-12-17) — run before showing ANY script to the owner
- `python3 longform25/story/check_script.py longform25/<film>` must end with `0 FAIL` (exit 0). It prints lines, words,
  estimated length (163 wpm + pauses, calibrated on hidden: 1,318 w → 9:18), lines over 22 words, narration/dialogue %, speakers,
  a chapter word-% table, the opening rule v4 checks (default; `--hook v2|v3` run the older rules), and loop answers at 40–90 % read from the NOTES.md table
  `## Hook questions — where each is answered` (`| Q | asked | answered | % |`, ids in backticks; the first answered id counts).
  WARNs (fact-card lines, repeated line openings, lists of 3) are for judgement and never fail the run.
- Write the NOTES.md loop table together with the script. Without it the loop check is only a WARN.
- `longform25/story/BANK.md`: hook bank (our openings + researched hits) and beat bank (escalation ladders, low points,
  sibling/friend completes the act, mirror endings, callbacks). Pick patterns from it when drafting c01, the climax and c08.

## Night build with Codex seats (2026-12-24, heavier: idea to mp4 in about 2 hours)
- Order: script + critic → voices → `fk timeline real` (11 min, run it at once and only after `long_gap_after` is final) → places jobs (two) → storyboard → kit → four chapter builders in parallel → `fk <film> sheet --mid` (whole film on six pages) → lead's list in research/durable/<x>_LEAD.md → four reviewers + one fixer for shared files + sound job in parallel → `fk finish --full-qa`.
- Job texts: `python3 research/durable/mkjob.py NAME body.txt` (common head), start with `research/durable/cxjobs.sh NAME...`; job_hv*.txt are the models.
- What builders always get wrong the first time, put it into the first job: faces too small and too calm in the big feelings, summer behind the window in December, "arm around" that only touches the near shoulder, black ring round a thumb, people standing in the road.

## Solo build without helpers (2026-12-25, giants: 87 voiced lines to finished mp4 in one evening)
- Before any render: `python3 longform25/pipeline/draft.py longform25/<film> OUT.jpg c04_63-84` draws 3 frames per shot in seconds without touching frame keys. Needs shot actions named `c04_63`. Fix on drafts, render the whole film once.
- After the first render look at every shot (3 frames each), then at ~25 doubtful ones at 800 px. The big look found what the small sheet and the motion QA missed: four arms on one body (a drawn body plus the rig), a prop through the face, a roof pigeon floating in set variants that have no lamp post, a table drawn twice.
- Anything added to a set for one variant must be checked in ALL variants of that set.
- A runner in a 3 s shot leaves the picture after 1 s at gait speed: use `f.fig(who,'run',x0+720*t,...)` or start the later runners far outside.
- Giant faces: the bubble tail to the mouth crosses the eyes; keep it at the side of the head and waive TAIL_BEHIND.
- The planned silences of `holds()` make `master` stop with FAIL silence: compare the five times with holds(), then copy the mp4 by hand.

## Before writing a script (2026-12-26, lunchchef)
- If a rival has a film on the same topic, read its transcript FIRST. lunchchef v1 turned out nearly the same story as IFNation's chef film and was thrown away.
- 20-22 minutes = about 3,200-3,300 words, 16,500-17,000 ElevenLabs characters.
- Seen in their newest films: one physical rule used three ways (joke, pain, ending), one counter to one date, small named people with a win, a loss and a repair, and a hero who refuses the easy way at the loudest moment.

## Finishing a 22-minute film (2026-12-28, gullrock)
- After the full QA run `pipeline/synccheck.py` on 30 contact sounds BEFORE the assembly. Sheets of single shots looked fine, but the strips showed a door that opened behind the hero after he was already inside, a crash 3 s late and a splash before the jump.
- `fk stale` misses very small changes (a mouth, eyebrows on a small face): after a face fix use `render --shots <id>`.
- `mouthcheck.py` with "0 angles compared" is NOT a pass (kits that draw the face inside K.draw): look at laughing, crying and speaking faces large.
- In a shot `s.t` is film time (use it with word times), `f.t` is time inside the shot (use it with Walk t0/t1).
- Hands in a holding pose need the thing in them in EVERY shot of the scene (Tina's beam), brows of 'focused' look angry in tender scenes: use 'soft smile' or 'worried'.
- The PC may be switched off at night: cxrelay now continues a cut job from research/durable/NAME.md; delete old research/.cxbusy_* locks first.

## Unnamed hero, new friends (owner, 2026-12-30) — new films only, overrides older cast rules
- The hero is the same boy (round head, spiky brown hair, blue hoodie) but only "you": nobody says "Ben", others say "kid", "son", "you".
- Friend and sibling get a new name, look and voice in every film, chosen for its setting; mixed skin tones, boy/girl readable at a glance, no blue clothes.
- Omar and Rosie: only silent background surprises. Finished films stay as they are.
- `check_script.py` fails on "Ben", warns on Omar/Rosie; `--oldcast` for older films. Judge after 3-4 films.

## Hands and Omar (owner, 2026-12-28) — overrides every older hand rule above
- A hand is ALWAYS a plain round ball, in wide shots, when it holds, points, writes or presses, and in inserts. Never draw fingers,
  thumbs, nails or knuckles: they always came out wrong. Use `lib_anime/la_hands.py`: `ball(c,x,y,r,who)`, `grasp(c,who,rig,lab)`.
- Close-up of a holding hand: sleeve, short wrist, ONE ball. Leave both ends of a pen or knife visible (a ball over the whole pen looks
  like a bird's head). Ink or dirt on it = one smear, not dots (dots look like a paw). Writing on the palm = on a big ball.
- Story things with fingers stay (a six-finger glove, a badly drawn hand in a drawing).
- Omar: plain ears, no gold or round thing near an ear (it reads as an earring), short flat-top cut, squarer jaw, thicker brows.
- After a cast change redraw cached pictures too (`assets/*.jpg`, phone tiles, photos on walls), they keep the old face.
- Before showing: one `leadsheet.py` over ALL shots and look only for hands and ears.
- Put these lines into every Codex cast or prop prompt.

## Faith rule (owner, 2026-12-28) — check every topic, title and script first
- "Creating and healing belong to Allah": no character creates living things, brings drawings or objects to life, heals by touch,
  raises the dead, or gives or takes life. Films healer and drawn are not published for this reason.
- Ask the owner before a topic with an all-knowing hero, control of fate or nature, immortality, spells, or people worshipping a person.
- Doctors, medicine and plasters are fine. A strong, heavy, fast or clever hero is fine too (owner: "güclü ola bilər").
- No crosses or other worship signs in sets (church windows = plain rosette, `lunchchef/lc_town.py`); in new scripts hold weddings in a hall or garden.
- Never put Ben beside Rosie in a shot whose line or sign is about love: she is his SISTER (found in lunchchef c13_n5_04, 2026-12-28).

## Lessons from the TOI-style skill (2026-12-29, reports in `research/toi_study/reports/`) - to TEST on new films, not proven
- First frame: hero visible, nobody crosses in front of Ben in the first 10 frames, the subject is in the picture by frame 3.
- The secret of the title is SHOWN by about 6 s and SAID before 30 s (sister says it only at 35 s). Opening about 65-75 words.
- First 30 s: try 28-32 cuts a minute (hands, reactions, objects) instead of about 20; compare 6-8 films before making it a rule.
- Reaction order: eyes, then face, then head and body. Hair and hoodie strings settle 2-4 frames later.
- One camera purpose per shot (danger, discovery, shame, power), not the same 3 % push everywhere.
- Opening sound: 2-4 meaningful effects in the first 20 s; a short hole of 0.3-0.6 s in the bed before the first surprise.
- Never use TOI's character or its sound files.

## Dynamic camera (owner, 2026-12-29: "I have not seen dynamic camera movement in our films")
Measured with `python3 -I tools/camera_meter.py NAME film.mp4 5 35` (OMP_NUM_THREADS=1). Share of time with strong movement (>10 %/s) near the start: lastplace 31 %, hidden 24 %, sister 19 %, TOI demo 25 %; heavier 2 %, strongmom 1 %, giants 0 %, gullrock 0 %.
Cause: filmkit's default (3 % push + small sideways drift) in every shot, one baked background, no parallax. Viewers do not notice it.
New films: give the opening real moves with a reason (track with the runner, tilt up to the giant thing, fast push on the shock, short whip to the reaction), calm shots between them, via the `move()` hook. Aim for 20-30 % strong movement in the first 30 s, then check with the meter. Not proven to raise views.

## Night build lessons (2026-12-30: tensec, wrongkid, weakest, lend, believe in one night)
- **Order that worked for a film in one hour of own work:** script + check → voices → copy kit/people/things modules of the last film, own places file → one overview picture of all places, one of all things and people → all eight chapter files at once → drafts (3 frames a shot) → fixes → sound file → motion QA stride 4 → `fk finish --full-qa`.
- **Real-world scale before the shots:** check doors (2.05 m), big things and people with `ppm(y)` at the depth where they stand. A "hotel-size" rock beside a person needs a floor line high in the picture (y ≈ 790-870), not at the front edge.
- Cars and trucks on raised hands: the *floor of the car* lies on the hands (`UP(draw)`), wheels hang beside; with the wheels on the hands it floats.
- Raised arms = move `cheer` (its reach and elbows); a pushing hand needs reach .38-.40 H forward because the body leans.
- Close pictures must hold whole heads at the END of the push too: push 1.15-1.25 from a 1000 px picture, not 1.5 from 700.
- `f.town` picks people by (i*11+seed)%40: two groups in one shot need different seeds (0 and 5). Town colours must stay away from the main cast's colours.
- A walking person or a carried thing with `track=` must not reach the plate's edge: choose start and speed so the camera is never clamped.
- One thing must not end twice: if the next line says "it lands", the shot before ends in mid-air.
- "You sit" in the line = they sit in the picture. Read the line again beside every draft row.
- The line's small prop (lemonade, cone, string) must be readable at full-picture size: about .25-.35 m, bigger than real.
- `fk package` overwrites description, tags and title drafts: keep the texts in `research/<night>/texts/<film>/` and copy them back after every package.
- `systemd-run` units need `-p WorkingDirectory`; `timeline real` runs in its own unit without `ulimit`; `fk` always from the `Animations` folder.
- **Doubled shots:** the engine cuts a shot longer than about 5.5 s in two and plays the SAME action again from its start (found by accident on 30 Dec). Run `python3 longform25/pipeline/dupshots.py longform25/<film>` before the render; it must say "0 shown more than once". Give the second half its own picture and a cue word.
- **Speaking shots:** draw all of them on one sheet (3 frames each) and check: the bubble never changes sides inside a shot, never covers a face, both heads whole at the end of the push. Push 1.1-1.15 for two people, `bubble_left/right` in film.toml fixes the side.
- **Word against picture:** `python3 longform25/pipeline/wordsheet.py <film> /ABS/OUT.jpg c01 c02 …` puts every shot next to its sentence. Read all of it before packaging (it found shoes "going into the water" on dry sand).
- **Second pair of eyes before `fk package`:** give the finished frames to a helper that only reviews (job text: `research/night_dec30/rev_lend.body`, change the film name). On 30 Dec it found 40 points in five films that I had passed, most of them real. The usual ones: a lifted thing does not touch the hands (sofa, fridge, cow: long arms `high=True` / `ONE()`, body of the thing on the hands, feet beside them); a prop vanishes in the next shot (rope, flashlight, jar, the wedged wheel); the sentence says "closes the book" and nothing closes; a fall shown twice across a cut; the ground changes between a wide and its close-up; a calendar with 28 days; a coloured disc over the face instead of coloured skin.
- **Disk:** one film needs about 5 GB for frames; check `df -h /home` before a render.
- **Impact sounds:** a sound on the spoken word is often .3-1.6 s too early (the van reaches the water long after "in"). In `audio_cfg.py` write `word:sound@.5` (seconds after the word, minus allowed). Before the assembly draw strips for ALL slams, splashes, cracks and falls, not for a sample of 8.

## One film in one night by the measured rules (2026-12-31, bodyguard: topic to frames in 1 h 45 min)
- Order that worked: script + logic critic (asked ONLY for errors, no marks) -> voices -> BIBLE.md + storyboard.md written by the lead (one bullet = one shot) while 4 base jobs run (school places, lake places, people/things, kit) -> 6 chapter jobs at once -> render -> 3 reviewers + motion QA -> 3 repair jobs -> render of changed shots. Texts of all jobs: `research/night_dec31/*.body`.
- Look at the kit's first picture before the chapter jobs start: "one and a half heads taller" in the bible made the helper put the girl on a high stool. Write real centimetres, not heads.
- A feared person needs heavy eyelids: big round eyes read as cute. `GLARE` in `bodyguard/bg_people.py` (lid .34, brows low), switched off when the story learns who she is.
- Night on ice or snow: close shots without sky look like day. Grade in the overlay (multiply, darker edges) and draw the speech bubbles AFTER it (`TOP`, `PENDING` in `bodyguard/shots.py`).
- `synccheck.py` after the first render: falling things land about one second after the word "drops"; move the sound to the landing, not to the word.
- A narrator sentence that the picture contradicts and that nobody needs can be silenced in `vo16` (same length, timing stays).

## Lessons 2027-01-01 (scared: finished script to assembled film in one evening)
- A sound the story depends on (knock, bell, crack) never sits under the narrator's words: let the line end, then play it alone in the gap; picture and sound read the same numbers. Measure onsets in `out/audio.wav`, do not trust the cue list.
- `still=True` longer than about 1.5 s reads as a frozen video: give it a slow push (1.00 to 1.12-1.16).
- Rows of plain ovals behind a crowd look like balloons: use cached back views of real cast people, smaller and darker by row.
- "0 compared" from a checker is no pass: check that thing by eye and say so.
- Three independent reviewers by chapter (66 findings) + six repair jobs by file = about 35 minutes; write the lead's decisions (house numbers, clothes, colours) into every repair brief or the repairs contradict each other.
