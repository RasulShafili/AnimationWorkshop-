---
name: cartoon-longform
description: Make a long (6–10 min) 16:9 YouTube "what if" story in cinematic 2D cartoon style with our own engine (Remotion + SVG). Use for any long-form/animated-story request, a Part 2/3 of a series, or when improving the 2D engine. Covers story recipe, shot design learned from the Ifverse reference channel, the engine API, audio, QA and upload.
---

> **2026-12-08: the house LOOK, length and story recipe are now in `story-longform` (IFNation format).** Use this file for
> the engine, pipeline, voices, QA and every owner error list; ignore its "Infinite IQ" look section for new films.

# Cinematic 2D long-form — how we make it

Reference project (complete, working): `longform/hearing-100x/` (script, engine, 8 chapters, audio, QA, thumbnail,
banner). Part 2 script: `longform/hearing-100x-part2/SCRIPT.md`. Copy the project to start a new one.

## 0. Rules that never change
- **Copyright:** our own characters, story, backgrounds (drawn in code), music (composed in code), synthesized SFX,
  Kokoro/Chatterbox voices (Apache-2.0 / MIT), Inter font (OFL). Reference channels are studied for *technique only* —
  never copy their characters, designs or scripts.
- On-screen text is English; talk to the owner in Azerbaijani.
- Over **8:00** so mid-roll ads are possible (YouTube monetization needs 4,000 long-form watch hours; Shorts don't count).
- Show the owner a checkpoint (cold open) before producing everything; owner accepts 3–5 h per video.

## 1. Story recipe (from the 4.7M-view reference + our own Part 1)
1. **Cold open = action in second 1** (no intro). Title question at ~0:30.
2. **Second person** ("you…"), short punchy sentences.
3. **Escalation ladder:** everyday → social/fun → skill → public hero → big stakes. New "wow" every 60–90 s; chapters.
4. **Story first (owner 2026-11-17):** NO "real science" fact card in every chapter — it stops the story. Explain things
   through characters ("No computer in this engine. Nothing to hack."). Check the plot for holes before building:
   how did they get there, why is it broken, why is this character needed. Action beats without narration are good.
5. **A cost** (the power hurts / has a price) → **emotional choice** at the climax → bittersweet win.
6. **Cliffhanger** into the next part (series bring viewers back) + comment question + subscribe line.
7. Write the script first (SCRIPT.md, scene-by-scene: VISUAL / NARRATOR / CHARACTER lines / FACT CARD); get approval.

## 2. Shot design (what the reference does better — follow it)
- **~40% of shots are inserts/close-ups**, not full bodies: hands holding a phone/watch/paper (POV), objects,
  screens, maps, graphs, CCTV, typed text, data-viz made of icons. Full-body walking shots are rare and small in frame.
- Prefer **waist-up / over-the-shoulder two-shots** for dialogue; silhouettes in doorways; one subject per shot.
- **Cut every 2–4 s**; never hold a static shot >5 s (the 13 s ear shot in Part 1 was a mistake). Slow push-ins.
- **Diegetic text**: numbers and labels live on screens/phones/boards in the scene; overlays only for fact cards.
- **Lighting:** one strong source per shot (window, lamp, screen, siren), deep shadows, rim light on the character,
  calm/desaturated background, **one accent colour per character** (hero = mustard + orange headphones).
- Transitions: match cuts, split screen (two panels with a divider) for "meanwhile", CCTV/static filter, whoosh dips.
- Composition: rule of thirds, negative space, blurred foreground layer (depth 1.3, blur 6–8) for depth.

## 3. Animation rules (each one is a bug we actually shipped once)
- **Contact:** every character stands on a floor/roof/snow or sits on a visible chair/bench/bed. Seated root:
  hips are 168·scale above the root → chair seat at rootY − 168·scale. Never "sit in the air".
- **No limb across the face.** Hands-to-ears/phone: back arm `aL [-160,-40]` behind the head, front arm down
  `aR [25,40]`. Arms on a table: `aR [62,28] aL [52,34]`, not raised.
- **Faces stay upright when lying** (`headSpin: 90` with `rot: ±90`).
- Characters **look at what they react to** (facing + `look`), e.g. a TV on their left → `facing: -1`.
- **Idle life (todo in engine):** blink every 2–5 s, breathing bob, small head turns; speaking = mouth cycle + head nods.
- Props must not overlap people (helicopters land away from the crowd, draw vehicles before characters).
- Close-up cameras are computed, not guessed (depth-1 layer):
  `cam.x = subjectX − 960`, `cam.y = (rootY − 362·scale) − 540` (head centre), zoom 1.8–2.4.
  For Layers with depth d the screen offset is `world − cam·d` — background layers need larger cam values.

## 3b. Props, vehicles, liquids (owner: "maşınlar, polis maşını, kofenin dağılması çox pis görünür", 2026-11-14)
- **Vehicles:** use `longform/never-forget/src/scenes/Cars.tsx` (`Hatchback`, `HatchRear`, `PoliceCar`, `Wheel`) or
  build new ones the same way: wheel arches cut into the body, big tyres with multi-spoke silver rims, a shoulder
  crease splitting a light upper / dark lower body, dark bumpers + sills, tinted glass with a reflection streak,
  black pillars, side mirror, swept headlight, corner tail light, ground shadow. References:
  `assets/refs/design/sheet_*.jpg`. Never draw a car as one blob path with circles on it.
- **Never mirror anything that carries text** (POLICE, plates, signs): `scale(-1,1)` writes it backwards. Draw the
  object facing the other way or counter-flip the text. Side views can't show a plate → use a rear-view insert.
- **Hands touching things:** use the character's own rig hand (same style as the film), not a separate drawn hand,
  and solve the angles with `tools/fk_solve.py` (hand exactly on the cup/table). `hold: "cup"` puts the cup base
  12 px below the hand centre.
- **Every action needs a visible cause** in the shot before the insert (Okafor's hand jerks → cup tips), then the
  insert shows the result. Things fall away from the force (hand moves right → cup falls right).
- **Liquids:** a thick pouring ribbon from the opening, a flow-shaped puddle (long in the pour direction, thin,
  finger lobes, darker rim + light window reflections), drips over edges, a few early splash drops; lids land ON the
  surface with a shadow, never hang in the air. Puddles stay consistent in size between shots.

- **Background props vs heads:** check that no background object (vase, lamp, shelf, sign) sits exactly behind a
  character's head or neck — it reads as a hat/pom-pom or a stick through the head. Move the prop.
- **Holding hands / touching:** solve both arms to the same point with `tools/fk_solve.py` (check reach: an arm is
  148·s long from the shoulder); waving = arm out beside the head (`aR [112±8, 40±18]`), never across the face.
- **Walking left:** walk/run phase must use `facing * x`, or the legs cycle backwards (moonwalk).
- **Phones:** characters hold phones at chest height (speakerphone), never raised to the ear with the front arm
  (it crosses the face). Wires/props attached to the head are drawn BEFORE the character.
- **Time-range branches:** when you insert a new segment, check the previous branch's upper bound (`f < T.next`),
  or the old shot silently covers the new one (the Part 2 teaser vanished this way).
- **Shell:** never run `npx …` inside `while read` fed by a heredoc (it eats stdin) — loop over a bash array and add
  `< /dev/null`. Thumbnail text: outline with 4 hard text-shadows, not WebkitTextStroke (inner-stroke artefacts).
- **Reaching 8:00:** chapter title cards (`ChapterCard`, 1.8 s, also match the YouTube chapter list) and a 20 s end
  card are legitimate length; extra story beats are better than padding.
- **Length:** narration of ~5 min of lines gives ~5 min of video; to pass 8:00 plan ~70 lines / 1,300 words of
  narration + dialogue in the script (Part 1 and never-forget v1 both came out short).

## 4. Engine API (src/engine, src/chars) — see longform/hearing-100x
- `Stage cam={x,y,zoom}` + `Layer depth blur` (parallax); `camAt(f, [[frame,x,y,zoom],…])` eased keys.
- FX: `Glow, Shaft (light beams), Vignette, Grain (animated), Grade, Rain, PaneDrops, Bokeh`.
- Textures: `Noise, Wood, Wallpaper(diamond|floral|stripe), Bricks, AO` — use them on every wall/floor.
- `Character look pose x y s rim` — FK limbs in degrees (0 = down, + = toward facing), `runPose/walkPose(phase)`,
  mouths smile|grin|o|flat|open|shout|frown|worried, brows −1..1, accessories: headphones head|neck, glasses,
  mustache, vest, helmet, bandage, stripes. `talkM(f, on)` animates speech.
- Build cast in `chars/cast.ts`; scenes in `scenes/*.tsx`; one `ChapterN.tsx` per chapter with `CN` cut frames and
  `CNVO` voice frames; `FactCard`, `HeartIcon` helpers.
- **Remotion pitfall:** anything loaded async must be loaded outside the canvas and awaited with delayRender;
  fonts: `@fontsource/inter` + `document.fonts.load` in delayRender.

## 5. Audio
- Voices: narrator Kokoro `am_fenrir` (or Chatterbox when it sounds better — test first), characters on distinct
  voices (af_heart, bm_george, am_onyx, am_puck, af_sarah, bf_emma, am_eric…). Voices dry; phone calls band-passed
  350–3400 Hz; whispers through walls band-passed 300–2500 Hz.
- `tools/audio_lib.py` (`Mix`): `place/bed/env`, SFX helpers (`whoosh, thump, step, hit, chime`), `score()` =
  original pad + sparse piano over a chord loop, `voice()` with ducking, `render()` = two-pass loudnorm −14 LUFS
  + limiter. One `tools/audio_chN.py` per chapter, timings copied from the chapter's CN/CNVO.
- No beep/tick counters (owner: they sound like echolocation). Heartbeats/pulses instead.

## 6. Render, assemble, QA
**Owner rejected a checkpoint QA'd on tiny 320 px 8×6 sheets ("xətalar çoxdur"). Use the strict QA below, always.**
- Sheets: `fps=1, scale=640, tile=3x4` (12 s per sheet) and read every tile; plus a cut sheet (frame before + after
  every cut: `select='eq(n,c-1)+eq(n,c)'`) to catch one-frame glitches.
- Checklist per tile: hands actually touch what they hold/lean on; props attached to something (no plate floating
  behind a car); logic (a car driving right shows its RIGHT side; walkers move instead of stepping in place; feet
  don't slide: walk phase = distance / stride 290·s · 2π); no half faces on the frame edge (hide the other
  character in close-ups = cheat cut); no heads cut by the top edge (hide extras in close-ups); labels only for the
  current focus; stamps/text readable (dark backing); every action has a visible cause (a cup is knocked by a hand);
  overlays don't cover faces or signs; arms/sleeves look like arms (tapered, shaded, cuff), not planks.
- Render each chapter: `npx remotion render src/index.ts ChapterN out/chN_noaudio.mp4 --concurrency=6`
  (wrap long renders in `systemd-inhibit --what=sleep:idle`), mux with `public/chN.wav`, concat all with ffmpeg.
- **QA is mandatory before showing:** 1-fps contact sheets with timestamps
  (`fps=1,scale=320:-2,drawtext=…%{pts\:gmtime\:0\:%M\\\:%S}…,tile=8x5`), look at EVERY sheet and list:
  floating/sitting-in-air, limbs through faces, heads cut by framing, props covering people, text cut off,
  black/empty edges (extend background rects), static shots >5 s, wrong eye-lines. Fix, re-render only those
  chapters, re-check the exact timestamps.
- Also: subtitles with `tools/make_srt.py` (exact cues from the real line placements; Whisper on the final mix drops/smears lines under music); thumbnail (`Thumb` composition,
  1280×720, big 2-word text, face + glowing symbol); description with chapters + sources.

## 7. Publishing
- **Buffer can't post long videos to YouTube** (Shorts only: ≤3 min vertical) and can't set thumbnails →
  prepare `~/Desktop/YouTube_uzun_videolar/<name>/` (mp4, thumbnail.png, title_and_description.txt, subtitles_en.srt) and walk the
  owner through YouTube Studio: subtitles (With timing), end screen (right side), schedule ~23:00 Baku
  (= 14:00 ET), no Premiere on a small channel.
- **Owner 2026-12-06: we no longer post Shorts — skip the teaser step entirely (package = video, text, subtitles, thumbnails).** Old rule kept for reference:
- Next day: a **vertical teaser Short** from the climax (blurred-fill 9:16 + hook top + "FULL STORY ON THE CHANNEL"),
  posted to all 3 platforms via `share_video.py`; the owner sets "Related video" to the long video in Studio.
  **Owner rule 2026-11-26:** the teaser must grab the viewer in second 1 and must never end on a silent card.
  - Open cold on the loudest 2–3 s of the clip (for example "Brake! Brake!" or "Sweetie? Is that you?"), then play the story from its start.
  - End with a spoken narrator line in the video's own voice: a question, then "Watch the full video on our channel!"
  - Make the end-card hold = the line's length + 0.5 s.
  - Reference: `longform25/adults/teaser.py` (`segs[0]` = cold open, `cta=` file in `vo/cta/`).
- Ask the owner for Studio → Reach (impressions, CTR) and retention screenshots after 2–3 days; adapt the next part.

## 8. Engine backlog (do these to close the gap with the reference)
blink + breathing idle; hands with fingers for insert close-ups; insert-shot library (phone in hand, watch, paper,
laptop screen, CCTV frame); split-screen component; data-viz of icons (crowd → bell curve); lip-sync from voice
amplitude; more varied body shapes per character.

## 9. Lessons 2026-11-14 (after hearing-100x got 21 views in 36 h)
- Pick the topic with `outliers.py "<queries>" --long --kw any` (scans /videos tabs): winners are mind/perception
  powers with social/emotional stakes. Details: `longform/never-forget/NOTES.md`.
- **Thumbnails: follow the `thumbnail-style` skill (house style + outlier-thumbnail scan + Gemini prompt template).** Older notes below.
- **Thumbnail must ANSWER the title** (owner, 2026-11-15: "tumbnail mənasızdır, adı ilə uyğun gəlmir"). never-forget
  thumbnail A "SHE FORGOT ME." on a dark background got **0.6% CTR** while the video held 43% retention. Rule: title
  = the question, thumbnail = the answer/proof ("What If You Could Never Forget Anything?" → "I REMEMBER EVERY
  SECOND." + memory streams into gold eyes). Show the power on screen, bright saturated background (dark purple
  disappears in YouTube dark mode), 3–4 word quote. Check CTR in Studio after 24–48 h; < 2% → swap the thumbnail.
- **Thumbnail:** big emotional face (≥40% of frame), rich lit scene, a neon glow line linking hero → other character
  or object, and a 1–3 word *story quote* ("SHE FORGOT ME.", "I KNEW.") — never the title words on an empty background.
  Make 2 variants for YouTube Studio "Test & compare". Reference sheet: `assets/refs/thumbs/sheet.jpg`.
- **Look:** glossy soft-shaded heads + mitten hands, bright detailed sets, crowds of extras with depth blur, one
  recurring visual language for the power, 15+ locations per video (IFNation reference, `assets/refs/ifnation`).
- Length really over 8:00; Part 1 was 4:06.
- Rig2 faces: sad = `{ brow: 0, browIn: 0.8, mouth: "sad" }`; angry = `brow: -0.6`; surprised = `eyes: 1.2, brow: 0.8, mouth: "o"`.
- **Rig v2** (`longform/never-forget/src/chars/Rig2.tsx`): glossy heads, mitten hands, clothing styles, hats,
  blink/breath idle (`f`, `seed` props), lip-sync `talk` from `tools/vo_meta.py` envelopes, `gold` eyes, `noBlink`
  for hero close-ups, `SIT` pose (feet on floor; seat top = rootY − 86·s). Use it for new videos.
- Derive every cut from real voice lengths (vo_meta → `vo_<ch>.ts`), mirror the formulas in the audio script and
  check its printed `end` equals the composition length.
- Voices: Chatterbox with our own Kokoro refs per character (`vo/refs/*.wav`), one batch per chapter
  (`tools/chatterbox/batch.py`, ~10 s compute per 1 s speech on this CPU); verify with Whisper small.en.

## 10. Lessons 2026-11-15 (zombie-us)
- **Timeline player** (`longform/zombie-us/src/Player.tsx`): beats in `src/plan.json` (voice id + pre/post, or silent
  hold) shared with one generic `tools/audio.py`; shots start at `[beat, fraction]`. Write all chapters in 3 files
  (chapters/A,B,C.tsx) with small helpers (`S`, `mv`, `onHead`) — much faster than one hand-timed file per chapter.
- **Depth of field for "inside vs outside":** when a crowd is behind glass, render the outside as its own layer with
  blur 4 + darkening and keep glass/hands/interior sharp; otherwise heads line up and the heroes look surrounded.
- **Shot-local time for movement:** anything that travels (crowds, runners) must use `c.t` (time since the shot
  started), never the chapter frame `c.f` — otherwise it is already far away when the shot begins.
- **Close-ups:** hide every other character (`show` flags) and background crowds whose legs would hang into frame.
- **Crowds:** vary professions/outfits; pale glowing eyes with dark sockets; arms forward; 3 depth rows; hands on glass.
- **Day stamps:** red Permanent Marker "DAY N · TIME" top-left with a dark glow so it reads on bright skies.
- **Kid voice:** adult Chatterbox ref + asetrate ×1.19 / atempo ×0.84 (`tools/kidify.sh`), check with Whisper.
- **Voices are the bottleneck** (~10–13 s compute per 1 s speech, one process fits in 6 GB): start the batch first,
  build scenes/QA previews (scale 0.4) while it runs; fix Whisper-BAD lines in a second small batch.
- **No on-screen chapter cards** (owner 2026-11-16: "CHAPTER 10/13 every minute lowers interest"). Chapters live only in
  the YouTube description. Day/time stamps inside the story are fine.
- **A/V sync:** never mux audio per chapter and concat (AAC + -shortest loses ~65 ms per segment → sound runs ahead).
  Concat the silent chapter videos with stream copy, join the chapter wavs sample-exactly, mux once
  (`longform/zombie-us/tools/assemble2.py`).

## 11. Lessons 2026-11-16 (ice-age)
- **Thumbnail first** (owner: "thumbnail is the main thing, make it click-bait"): build A + B before the chapters, both
  bright (no dark caves — light the cave wall warm orange), one giant shocked face ≥40 % of the frame, ONE impossible
  detail circled in red (a phone saying 28,000 B.C.; a phone in a 30,000-year-old painting), ≤3 words + "?!".
  Check both side by side at 320 px (`hstack`) before calling them done.
- **Skin tones**: the owner wants a mixed cast, not everyone dark-skinned. Give the hero and several band members light
  skin; when you add a dark skin, use a natural brown (#7a4e34, #8a5a3e), never near-black (#2a2532 read as a black
  blob with eyes on the contact sheet). Rig2 switches line colour automatically on light skin (`LIGHT = lum > .42`).
- After every outfit variant (ELI → ELI_FUR) diff the `skin` field: a copy-paste once gave the hero a black face in 4
  chapters. Look at every chapter's contact sheet for this.
- Seated poses (`bob: 82`) get an automatic rock/log seat from `H.P()`; never let a character sit on air.
- Inserts: keep text inside x ≤ 1560 and keep the fact box off the drawing (default side = left).
- Remotion `--scale` must give integer sizes (0.33 → 356.4 px fails; use 0.25 / 0.4 / 0.5).
- While Chatterbox runs (~3.7 GB), previews at `--scale=0.25 --concurrency=1` and full renders at `CONC=2` survive.
- Waiting for a background batch: never `until ! pgrep -f "batch.py ..."` (it matches its own command line, never ends). Use `pgrep -f "[b]atch.py"` or `while kill -0 $PID`.
- Chatterbox sometimes repeats a short phrase ("I'm a friend. I'm a friend"): split the line with "|" into parts and change SEED; recheck with Whisper.

## 12. Robots — skeleton rig (learned 2026-11-17, for an "AI turns against us" story)
Owner asked for skeleton-form robots "like Terminator". **Never copy a film robot** (no chrome human skull, teeth,
jaw, red eye sockets, "Skynet", film music/shots → Content-ID/copyright strike). The genre is free; the design must be ours.
- Engine: `longform/ice-age/src/chars/Robot.tsx` (copy into the new project). Same joints + Pose API as Rig2, so `P()`,
  `onHead()`, walkPose/runPose, rim light and cameras all work. Presets `HELPER` (white shell, calm, tag "ORIN") and
  `HUNTER` (bare frame, hostile, scale 1.12). Tests: `RobotTest` (lineup), `RobotTest2` (night street), `RobotWalk`.
- Design: capsule head + dark visor (no face) · eye light = the emotion (calm: two round eyes; scan: sweeping dot;
  hostile: one narrow red slit + glow) · stacked-disc neck · spine blocks + 4 C-ribs + glowing core (core colour = eye
  colour) · rod bones with a parallel piston + ball joints · 3-finger claws (close when holding) · wedge feet.
  While talking the visor shows equaliser bars (no mouth).
- `shell` 0..1 = white helper plates over the frame; plates drop out one by one as it falls → the story beat "the
  friendly home robot's shell cracks and the skeleton shows". `dmg` 0..1 = scratches, cracked visor, sparking wire.
- Night: `dark` 0..1 sinks the body into `night` colour with an SVG colour-matrix filter, then draws eyes + core again
  unfiltered with a blur halo. **Never fake fog with opacity** (buildings show through the body — first try failed).
- Text on a robot flips with `facing:-1` → counter-scale the text (`scale(-1 1)`), or it reads "NIЯO".
- Rim light: draw only the outer silhouette in the rim colour, not inner details (every rib in orange looked heavy).
- What the AI-takeover reference videos do (technique only): Segment Zero "AI Takeover Survival Day 1–30" (our
  format) never shows killer robots early — fear comes from ordinary devices: a dome camera's red light, drones over
  the street, phone countdowns, a smart-meter screen, dark streets with warm windows, DAY stamps, notes. Infographics
  Show: one recurring robot character whose visor eyes turn angry; robot-hand inserts; server rooms. Versors: data
  centres, orange factory arms, drone swarms. → Escalate: devices (Day 1–5) → drones/cars (Day 6–15) → robots (Day 16+).
- Robot engine additions (ai-takeover): `drop: number[]` forces plates off (1 chest, 2 belly, 3 head, 10–13 arms,
  20–23 legs) — e.g. white head + red eye + open chest = the scariest thumbnail read; `noArmR`, `smiley`, `gun`.

## 13. Lessons 2026-11-17 (ai-takeover)
- Reuse older projects' scenes by copying them into `src/scenes/z/` + their cast as `chars/zcast.ts` and fixing the
  import paths with sed; switch off their story props (zombie Street smoke, Highway zombie man) via props.
- Build + preview all chapters with placeholder VO (empty `vo_cN.ts`, 60-frame lines) while Chatterbox runs:
  `tools/prev.sh cN` = 1/4-scale render → 5×6 sheet. Catches framing bugs hours before the voices are done.
- Characters inside a translated or mirrored `<g>` (Walt in the truck bed, Leo in the cab window via clipPath): the
  camera needs the WORLD position — add the group offset by hand; a `scale(-1 1)` group also flips `facing`.
- Stay inside the scene's drawn world: a camera centred near x 3000 at zoom 1.7 showed black past the sky rect
  (x ≤ 3200). Keep action between x −600 and 2600.
- Long single inserts (data-viz, game) still need motion: counters, sweeps, push-in; a static 10 s shot → split it.

## 14. Physical-logic checklist (owner 2026-11-17: "every scene has errors; fix them yourself")
Run this on an ACTION contact sheet (frames picked at the key moment of every fight/vehicle/prop beat) before
showing anything — not only the line-by-line sheet.
- **Real scale: 1 m = 240 px at s = 1.** Pickup `Pickup` draws ×PK (1.8) → 4.5 m × 1.9 m; people in the bed stand on
  `BED_Y`, the cab window is `CAB_CLIP` (a person at s 0.95 inside, head centre ~CAB). Humvee ×1.6. Zombie-project
  hatchbacks are ~0.82 real → in their highway use the same outer scale as the lane. Facade windows 200 px = 1.7 m
  → people s 0.5 on the balcony floor. Background depth: scale vehicles with the people at that depth.
- **Weapons (Rig2):** `AIM` (IK-solved: rifle level at the shoulder, both hands on it, `muzzle(x,y,s·look.scale,facing)`
  gives the flash point), `PORT` (carry diagonally, −45° so it never crosses the face), `COVER` (duck, hands on head).
  `ik(sx,sy,tx,ty)` solves any reach. Never `hold: "rifle"` with free arm angles.
- **Robots aim:** `robotAim(x,y,s·look.scale,facing,tx,ty)` → straight gun arm at the target + `tip`; nets, darts and
  laser dots start at `tip`. A "miss" = the target ducks and the shot passes just over into something right behind.
- **Mirrored groups** (`scale(-1 1)`): `facing` flips, text flips (Pickup `mirrored`), world x = groupX − localX.
- **Gauges/insert graphics:** needles tapered, shorter than the label radius, readout in its own box.
- Shot order in a chapter file may differ from time order — the Player sorts by start frame.

## 15. Watching reference videos (2026-11-18)
Claude can't play video. `python3 tools/watch/watch.py URL [--end 360] [--max 64]` turns one into readable evidence:
yt-dlp download (≤480p) + captions (else local faster-whisper), ffmpeg scene cuts → shot list, one frame per shot →
contact sheets with timestamp, shot length and the words spoken under each frame, stats.json (shots, avg/median shot
length, cuts/min, words/min). Output in refs_watch/<id>/. The third-party `/watch` skill (bradautomates/claude-video,
local engine, captions only) is also installed at ~/.claude/skills/watch. Gemini engine (needs a free key from the
owner) is the only option that really "watches" motion + audio.
Studied: IFOLOGY → refs_watch/IFOLOGY_STYLE.md (cut every ~4 s, ~180 wpm, science as staged scenes with in-world
signboards, rules-of-the-power spine, letterboxed warm 3D-toon look).

## 9. The 2.5D engine (2026-11-25, owner: "never seen such a beautiful video") — DEFAULT for new long videos
`longform25/` (pycairo, no Blender): engine25.py (perspective polygons, IK stick cast, face on a ball → real turns, blending FACE presets),
show25.py (word timing `wt(line, word)`, shots, stand/walk/sit/floaty/look, cast, sky/trees/houses/cars), space25.py (NASA-texture planets),
gravity/scenes_*.py = 34 chapters as `SC["cXX"](t) -> Scene`. 7:38 at 1080p30 renders in 7 min on 10 processes.
- Order: voice + words.json → scenes (2–4 shots per line, one picture per thing named) → `show.py stills` → `show.py render` →
  2-fps sheets of the WHOLE video → `motion_all.py` (numeric jumps, writes smooth.json) → render → audio25.py (SFX cues read from scene code) →
  assemble.py → owner draft → package25.py + thumb + teaser25.py.
- Full rule list and bugs: longform25/gravity/PLAN.md and NOTES.md. Characters may never turn their backs to the camera without reason.

### 2.5D lessons from rain_365 (2026-11-25)
- **Word times: `tools/whisper-venv/bin/python tools/align_lines.py <dir>`** (per LINE, script spelling, lists real differences). Whisper over the whole track invents words in the pauses.
- **Two heavy jobs never run together**; chain them in ONE shell command (`job1; job2`), never a `pgrep` waiter. Check `ps` shows a single Chatterbox.
- **Faces:** engine `CHEAT` turns heads toward the camera up to ~75° so a profile never becomes a blank ball; caps limit looking down. Real backs (>150°) stay backs.
- `wt(line, word)` = startswith, so "It" also matches "it pushes": use a distinctive word for cues.
- After real voices: 1-fps sheets of the WHOLE draft; look for captions over labels, cards that pop before their word, empty frames, cropped signs. `CAPY` in timeline.py moves captions per line.
- Lying → sitting can't be blended: hide it with a punch-in cut. "It's quiet" still needs room tone (no digital silence).
- Speech rate check: < 2 or > 4.4 words/s → retake or atempo (.84–.94).
- Teasers: crop follows the hero, but signs/shadows/doors need an `OV` centre override.

### 2.5D lessons from adults_gone (2026-11-26)
- DRAW ORDER (owner saw "things on top that should be behind"): every prop drawn straight onto the canvas ignores depth. Rules:
  a prop that can overlap a character or another prop goes through `sc.at(depth, fn)`; loops of repeated props (shelves, houses, chairs) run far → near;
  a door/sign that sits on a wall is drawn BEFORE the columns/props in front of it; a car's open door goes on the side facing the camera;
  a 2D overlay (news desk, lower third) gets a `mid=` hook so 3D things behind it are drawn first; something "behind glass" gets a pale pane over it;
  two crowd rows: offset the back row by half a gap, or high cameras stack heads; a driver faces the windshield (yaw 180) and the wheel is drawn before her when the camera is behind.
- QA for draw order: on the 1-fps sheets look at every overlap and ask "which is nearer the camera?" — not only "is the frame empty".
- Build a project prop file (`a_lib.py`) + 3 scene files; reuse sets25/water25/proto sets (street, klass + `S25.BOARD`, living/tv, bedroom, kitchen `KIT.kitchen(sc, .3)`).
- While Chatterbox runs only ~1 GB RAM is free and stills slow it down: `SP=3 python3 show.py stills …`, no motion scan/render until it ends.
- `shot()` cues: always a rare word; a cue on "The",1 jumped ahead of the later cues.
- Cameras inside a box (bus body, closet, market wall) give a one-colour frame or a giant head; check every new shot on a still. Over-the-shoulder: keep the near head at the frame edge.
- Split screen: truck each camera so its subject sits at W/4 or 3W/4 (dx = 480·dist/f).
- Full 1-fps read of the draft found ~20 small issues (static 5-s inserts, label under the caption, missing glyphs ✓ ⚡ ♥, crowd without shadows = floating); fix, re-render only those chapters, sample-check the final.

### Owner's 25-screenshot review of adults_gone (2026-11-26 evening) — rules for every new film
The owner found 25 errors my own QA had passed. Root causes, and the rule that prevents each:
- **Never draw a character twice in one frame.** `kid()` queues a draw; changing `ch.hands` after `sc.flush()` and calling
  `ch.draw()` again gave 3–4 arms. Pose (reach/hands) BEFORE the flush, never redraw. Grep new scenes for `flush(); … .draw(sc)`.
- **Parts that touch must touch**: a mug handle is a 3-D curve from the wall (`mug`), not a 2-D arc beside it; a car door hangs
  on its FRONT hinge at the opening, the opening shows the cabin (`car_open`); a speaker/clock stands INSIDE the stand's top;
  nothing floats (no air freshener without a mirror).
- **Text on a surface lies in that surface**: `wtx(..., n=normal)` in a_lib maps text into the wall/table plane (foreshortens,
  hidden from behind); screens/posters/windows use `onplane(O, U, D, w, h, fn)`. Flat screen-space text on a tilted phone = error.
- **One object = one shape**: a duvet is one box over the body (`quilt`), not a lump box + a quilt box ("two blankets").
- **Wheels and pedals turn the way they move**: angle grows from +f toward +z, so rolling forward is NEGATIVE; wheels by distance
  (`roll=dist`, `-v·t/R`). A moving bus must pass `roll`.
- **Lying people**: no bent necks — sleepers lie along the camera axis in a sleeping bag, only the head on a pillow shows,
  drawn after the bag (`sleeper`). Babies are long swaddled bundles with a face + fists (`baby(ax=…)`), held across the CHEST
  (`hold()`), not balls at the waist.
- **Animals must read as the animal**: deer = deep chest, thick thighs → thin legs with hock bend, neck growing from the
  shoulders, long muzzle, ears, branching antlers, white tail; goats = shaggy fringe, curved horns, beard. Dogs: every dog a
  different coat/size/collar (`dog2`, 6 coats).
- **Depth-sort EVERYTHING that repeats**: field rows (soil far→near, plants via sc.at with the kids), houses in a row (also in
  sets25.street), cribs (far side → baby → near side), plant parts. A long fence is queued in pieces.
- **Windows of people inside a bus**: clip to the real window polygons, kids' heads + shoulders inside the frame.
- **Detail budget per set (no bare boxes)**: every location gets a foreground, a middle and a background layer:
  store = parking lot (lines, cars, carts, lamps, planters) + side shops + trees behind + shelves/posters painted in the windows;
  power plant = hyperbolic towers, turbine hall, striped chimney, coal pile + conveyor, transformer yard, lattice pylons + wires,
  road, trees, gatehouse; town hall = paved square, flower beds, benches, lamps, trees, shops, buildings across;
  rooms = furniture + pictures + rug + a light; roads = trees, fence posts, a farm, a sign. Night towns = houses with roofs.
  Ask of every frame: "is there anything in the background?" — an empty grey floor or green field is an error.
- **QA must include the owner's eye**: after the 1-fps overlap read, read every sheet again asking (1) does each object look like
  the real thing, (2) does anything float/detach, (3) is anything drawn twice or turning the wrong way, (4) is the background
  empty. Do this BEFORE saying "fixed".

### 2.5D lessons from mafia_baby (2026-11-27, built unattended start to finish)
- **Project skeleton:** copy rshow/show/timeline/audio/assemble/motion_all/teaser/prep_vo from the last project, then write a prop file (`mlib.py`) that imports the previous one (`from a_lib import *`) and 3 scene files (`maf_a/b/c.py`).
  - show.py and rshow.py must register the new file's `Char`s in `NAME` before the main block. Otherwise teaser tracking and pose smoothing ignore them.
- **New voices without new downloads:** make a Kokoro line per voice (`tools/kokoro/say.py am_onyx …`), measure its pitch (librosa pyin), and use it as the Chatterbox `ref`.
  - Deep boss = am_onyx (84 Hz), big man = am_adam, old man = bm_george.
  - Baby = a high female ref with exag .8–.85.
- **Check every take with Whisper before building the timeline.**
  - It caught a truncated 6.5 s take ("It lands right at Dana's beat") and "of who you are" (missing "I know").
  - Re-record split by "|", then swap; keep the old takes in vo/alt/.
- **Under 8:00 after real voices** (7:52): stretch `EXTRA` pauses on the action beats (crash, door, throw, chase), not the talking. That gave 8:08.
- **`onplane()` is an affine map:** long walls in deep perspective come out skewed or missing. Draw them as real polygons plus line work.
- **One FreeType error poisons the cairo context:** every later call fails and the whole still turns red.
  - Guard surface text: skip it when its projected size is under 2 px or over 2500 px, or when it is behind or too close to the camera.
- **`shot()` returns `(name, progress u, SECONDS s)`.** Anything that must last the whole shot uses `u`: counters, burning paper, u-turns, a route drawn on a map.
- **`wt()` matches by startswith:** "You" matched "Your". Cue on a rarer word.
- **Cameras inside a head:** the commonest error this time, seen as a frame filled by hair, a hat, a red dress or a green dumpster.
  - For every close-up, compute the distance to every character's head and to big props on the camera line.
  - For a POV, put the camera at the viewer's head, do not draw the viewer, and aim at the other face (`look(DON, sc.cam.p)`), not above it.
- **Car interiors:** stylised people are taller than a real cabin, so raise the roof to 1.75 m.
  - Queue the seats by depth.
  - Put the baby seat in the middle of the back row, so a camera between the front seats sees it.
  - Leave out the front-seat people when the camera sits between them.
- **Label overlays must not sit at the bottom:** captions live there. Put scene labels at the top (y 110) and day stamps top-left.
- **2-second contact sheets of the FINAL** (with captions) caught what the 1.5-second stills could not: labels under captions, handwriting under a caption.

### Owner review of mafia_baby (2026-11-27): "the same errors again, position and placement in almost every scene"
The 480 px stills hid every placement error. Fix: build 2×2 sheets at 960 px from the RENDERED frames, take one frame every 1.5 s, and read all of them. For each frame ask the five questions below, then do a second pass offset by 0.7 s.
1. **Where does each person stand?** Inside a wall, a desk, a stair or another person = error. Typical cases:
   - Sal stood inside the guest armchair.
   - An agent stood on the stairs.
   - Lucia was squeezed between two chairs.
2. **What is under each sitter?** Every `sit()` needs a visible chair, bench, sofa, crib floor or car seat at that exact point.
   - Card players sat on nothing.
   - Defendants sat in front of their tables with their backs to the judge.
   - Sal "slept" on a box.
   - Lucia sat in the air beside a picnic blanket.
3. **Does a child sit or stand?** A baby inside a playpen must use `sit(..., fz=floor)`. The default leg drop makes him stand.
4. **Is a held object really held?** The bear lay on the floor while the line said "you look at the bear". A carried baby must be `carry()`d in EVERY shot of the scene.
   - When editing a shared block, re-run each shot of it. One edit dropped `carry()` from five shots and left Nico on the floor.
5. **Does each thing move like itself?**
   - In a U-turn, the pursuers pass you and THEN turn. They do not drive into you.
   - Debris falls to the floor and does not hang in the air.
   - Agents enter only after the door opens.
   - Pursuers jam the alley mouth facing INTO the alley.

More rules from this review:
- **Furniture that is not used in a shot is removed for that shot**: `mansion_office(chairs=False, desk=False)`. A person standing where a chair stands is the commonest error.
- **Close-ups next to a person**: keep the camera at least 0.6 m from every head.
- **Over-the-shoulder**: put the camera behind the holder's shoulder and draw both the holder and the baby. A camera between two people shows half-bodies floating.
- **Small props sit on their surface**: a bear sits in the crib or the arms, not on the rail; a cake table needs legs; headphones cannot be drawn on a cheated face, so use a hand-to-ear pose instead.

### Owner review #2 of mafia_baby (2026-11-27 night): 28 timestamps, "details extremely low, many errors"
Root causes (all in shared code, so one fix repaired many shots):
- **Car model.** Wheels sat at the body corners and were drawn over the body. In front and rear views they stuck out sideways, the headlights were balls, and the wheels never turned.
  - Fix: `mafia/carmodel.py`. The side silhouette has the wheel arches cut in. Wheels (including the far ones) are drawn before the body. Lamps are flat on the panels. `roll` defaults to the distance driven (`p·f`).
  - Always test a new vehicle from 6 angles (3/4 front, side, high rear, front, rear, low close).
- **The street was regenerated from the camera x.** Buildings, signs and lamps changed or vanished while the camera moved. Parked cars were placed relative to the moving car, so they drove along with it.
  - Fix: `mafia/street.py` builds a fixed world layout once.
  - Both sides of the street, sidewalk furniture (hydrants, trees, meters, bins, newspaper boxes, benches).
  - Static parked cars.
  - Glows clamped to ≤ 280 px.
  - Furniture closer than 2.2 m to the camera is skipped.
- **Draw order of sets.** Things drawn immediately, in code order, cover nearer things: park trees under the skyline, town houses over the bakery, a table over a railing. Queue every prop with `sc.at(depth)`.
- **Chairs.** If the whole chair is drawn before the sitter, a backrest between the camera and the person ends up behind the person.
  - Use `seated()` / `table_group()`: seat first, then the backrest before or after the person by depth.
  - People across a table: legs, then the table, then the upper body.
- **Camera inside things.**
  - A back-seat camera at y −0.2 was inside the front seat back.
  - A Sal close-up was 0.6 m from his head.
  - Check the camera position against every solid in the set.
- **Affine wall pictures (`onplane`).** They look skewed. Use the tiled perspective version (tile count from screen size).
- **Logic.** The pacifier "flies across the car" means out of the mouth, to the window, then the floor, not into the driver's face. A dead end needs a building block across the street with the car braking toward it. The town's shop front must sit behind the sidewalk, with the stall and the seller in front of it.

## 2.5D QA lessons (discipline, 2026-11-28) — run these checks before rendering
- `motion_all.py` after every timing change; real snaps found: 180° flips on pass-by (use `ss()` on yaw), sit↔stand swaps
  (use `dlib.blendp(ch, fa, fb, a)`), pose changes at an inner cut of a shared camera.
- Shots sharing one camera path: use `gshot(t, cuts, D, groups=(("a","b"),))` so `u` doesn't restart (camera jumps back).
  Never group shots between which a character teleports — keep a real cut there.
- One story for every clock/counter on screen (studio clocks, "DAY n", push-up counter hits 100 on the word "hundred").
- Held things: arms into a close-up run past the frame edge; food goes to the mouth (head joint); props never cover faces;
  guitars need `nv=` (body facing the player's front) or they look like spears.
- `who()` shadows sit at feet height (stages). Full-screen phones are raised 75 px / ×0.86 so captions miss the buttons.
- Keep the caption zone (bottom centre, y≈820–1000 at 1080p; lower in 9:16 teasers) free of labels and small characters.
- Camera paths that move with chapter time leave the set; use time within the shot.
- When adding `# comment` to a one-liner, check nothing follows it — it silently deleted draw calls three times.

## Owner's 50-error list (discipline, 2026-11-28) — check these BEFORE saying "done"
1. Furniture geometry: legs under the top (use `table()`), sitters behind tables drawn body → table → arms.
2. Furniture sized to the cast (legs ~0.55 m): seat ≈ .34–.36, table ≈ .60. Feet on the floor, knees bent; 3/4 camera for seated shots.
3. Lying in bed/sofa/MRI: head on the pillow/armrest, soft quilt, head-first into a scanner whose bore shows on the near face.
4. Running = real run cycle; never write moving paths relative to t without the world-phase fix; camera x from time-in-shot.
5. Exercises must be physically right (plank push-up, bar never leaves the hands).
6. No popping: never cull extras, fixed seat charts, no duplicate people in one frame, street span wide enough.
7. Sets in depth order: glass, barriers, curtains, building rows (gap= for plazas); no props floating (bars on stands, benches with legs).
8. Child voice: clean child ref + rubberband pitch after; one ref per character.
QA = motion strips (8 frames at 0.1–0.4 s) at 960 px for every action beat + the full sheets; I missed all of these with stills alone.

## Reference style "Infinite IQ" — the HOUSE STYLE since 2026-11-29 (owner: "artıq belə edəcəyik")
Study: `refs_watch/INFINITE_IQ_STYLE.md`. Engine: `longform25/aura` (rlib/sets/props/core/shlib, shots in sh_a/b/c).
- Flat 2D side view, no 3D turning: black round heads + big white eyes + warm rim crescent, capsule torsos, stick limbs.
  Emotion = eyes (+ small mouth when talking). Lip-sync from `out/env.json` (RMS per frame of the speaker's line).
- Sets are drawn once at 2400×1350, desaturated (.72) and blurred (6 px) = depth of field; cast + props stay sharp.
  Vignette + slow dust/bokeh on every frame. Muted palettes; every set full of props.
- ~10 cuts/min: a shot starts at a WORD (`@S(line, "word")`), one idea per shot; inserts (phone UI, TV news, split screen,
  test paper) on a dark backdrop for internet/news beats.
- Graphics: glass stat panels with counters, check-tags ("SLOW MOTION ✓"), big outlined words, red dashed callouts,
  name cards on first close-ups; captions 2–4 words, one lime keyword.
- Proportions: legs are .375 h → seats/mattress tops .2 h above the floor line, tables .34–.42 h. Hands use IK targets.
- QA: `show.py stills` (2 frames per shot) + `strips.py` for every action; check camera stays inside the set.
- Owner review of aura v1 (2026-11-29): "boring" (small school-only stakes) + contact errors. Use `shlib.sit_side / table_between /
  front_table / on_table / in_bed`; blur only far walls (bake blur 3) and draw near furniture sharp via `sets.MID`.
  Story: life ladder like the reference (born with it → baby → kid → school → viral → rival → offers → cost → family talk → friend
  payoff), exaggerated in measure — no aliens/space.

### iq_alien QA lessons (2026-12-03) — check these too
- Re-run `show.py stills` after `timeline.py` with REAL voices; scenes staged on the fake timeline drift.
- Instruments: violin body under the chin, neck pointing FORWARD to the left hand (rotate by `face`, not `-face`), bow hand on the far side, bow crossing the strings (`sh_a.play_violin`).
- Front-view students: `shlib.sit_desk` (chair_front → sitter → desk_front); never seat anyone with no chair.
- Torches and other horizontal light beams: `cast.flashlight` (beam_up is only for vertical beams and turns into a thin line sideways).
- Carried props go at chest height between both IK hands, bobbing with the run cycle; never roll them along the floor.
- Countdown panels count DOWN ("TIME LEFT 1:00 → 0:00"); a panel row's label must say what the number is ("NORA'S TEST TIME").
- Nobody stands on water: the ocean set has a pier in `MID["ocean"]`.
- Density: the first iq_alien cut had 60 shots in 9 min. Inserts in `sh_d.py` (news TV, phone, drone cam, radar, planets, POV) at a word,
  and re-enter the main shot with `S(line, word, name="x2")(fn)` → 84 shots, ~9.3 cuts/min. List shots > 9 s and split each one.
- `crop.py name frac x0 y0 x1 y1` = a full-res crop for checking hands/props; 960 px stills hide hand errors.

### iq_alien owner review (2026-12-03), 10 errors
- **Key objects must be sharp and in the foreground.** A ship drawn only as part of a blurred set reads as "nothing there".
  Use `cast.saucer()` (full saucer: dome, pilot, rim lights) drawn after `F.set`. Inside a TV or phone, draw it in
  `mini_scene`'s `draw_cast`.
- **Never use CROSS or HIPS arms with face=±1.** The side view sends the hands to the wrong side of the body. For
  crossed arms use `face=0` plus `look`.
- **"Holding X" means both hands are ON the object** (handlebar grips, vacuum wand, gun grip, mic). `machine()`
  returns the grip points; feed them to `ra_to`/`la_to`.
- **Flying birds need flapping wings** (`fbird`). The standing `bird` slid across the sky reads as frozen.
- **Collisions:** the targets must be visible BEFORE the hit (17 drones hover first), then flash and break into falling metal.
- **Props named in the narration must be detailed:** microwave keypad, bike spokes and chain, hearing aid; the karaoke
  machine has speakers, a lyrics screen and VU bars; the beam gun has an engine block, coils and a magnet. The alien
  computer is a staff-line circuit board plus a hologram of melody commands.
- **Lose the hat, swap the rig:** if a prop leaves the head (helmet pulled off), switch to the capless Ch (`GENERAL_NOCAP`).
- Spend longer on every scene: give it 2–3 beats inside (e.g. jets → missiles → birds, each with a tag).

## Pipeline for 2–3 long videos a day (built 2026-12-03 on "frozen"): OLD FILMS ONLY, new films use "From script to upload, alone" at the end
1. (Old films only — new films use the **filmkit** section at the end.) `longform25/pipeline/newfilm.sh <last_project> <new>` copies the engine (rlib/core/show/shlib/tpl/props/cast/sets/timeline/audio/assemble/strips/crop/package/thumb/teaser).
2. Write `lines.py` (L + `VOICES = {speaker: dict(ref=, exag=, fx=None|"kid"|"old"|"robot", tempo=)}`), refs in `vo/refs/` (new voice = Kokoro line as ref).
3. Start voices at once in the background: `python3 pipeline/voices.py <new> all` → Chatterbox → trim/fx → `vo16/` → Whisper check → auto re-take of bad
   lines (split by sentence, new seed, 2 rounds) → `vo/check.txt`. ~100 s per line on this CPU; don't run renders in parallel (it slows to ~2×).
4. `python3 timeline.py fake`, then write project sets (`fsets.py`, registered by `import fsets` at the end of sets.py) and sharp story props/cast (`fcast.py`).
5. Shots in sh_a/b/c with the templates in `tpl.py`: `walker` (no foot slide), `stamp` (top-left story stamp, y 140), `ticks` (tags on words), `year_counter`,
   `phone_chat`, `news`, `split`, `flash`, `shake`, `tint`. Name shots with a chapter prefix (a01_, b05_, c09_) so QA can filter.
6. `python3 pipeline/qa.py <new> [names | 'b*' | 10-25] --sp 1` → out/qa/sheet_NN.jpg (2×2 at 960 px, 2 frames per shot, labelled) + report.txt with
   LONG (>9 s), STATIC, FLAT, DARK, EDGE flags and cuts/min. 120 shots take ~45 s. Read every sheet; combine 8 sheets into one 1920×2160 image to read faster.
7. After voices: `timeline.py` (real), re-run qa.py on everything, render, audio.py (cues `W(line, word)` — validate the words exist), assemble, package.
Errors the first QA pass of frozen caught (check these first next time): text label/stamp cut by the top edge; held prop drawn at a fixed point instead of
the hand (use a `hold` fn); device screens at the base of props sit under the captions (put them on a side console); characters stand with hands in
the air near a console (give a console prop + IK to its keys); a moving thing uses `F.u * speed` on a long shot and leaves the frame (use `F.p`);
a burger/prop over the face; a hologram/big figure cut by the top; insert text overlapping a head.
Real-voice pass on frozen (2026-12-03): voices 62 lines took ~1 h 50 min; 59/62 passed Whisper. The 3 left were (a) robot-FX lines — Whisper mishears
the FX, so transcribe the RAW take (vo/<id>.wav / vo/alt/) and accept a clean one; slow words/s is fine for a robot; (b) a short question Chatterbox
rushed (5.6 w/s) → `LINE_TEMPO = {id: .86}` in lines.py (voices.py post honours it). Real timing then broke only 3 of 121 shots, all `F.u`-driven
motion on shots that got longer (camera rise, drone drift) → after `timeline.py` grep `F.u \*` in camera/position maths and switch to `F.p`.
Python 3.14 defaults multiprocessing to forkserver, which loses the @S shot registry (ConnectionResetError, not RAM): core.py/qa.py use
`get_context("fork").Pool`. Overview trick: 8 shots × 2 frames at 480 px per 1920×1080 image → 121 shots read in 16 images.
Lessons from "parentskid" (2026-12-04), the 2nd film on the pipeline — check these while writing shots, they were the first-pass QA errors:
- **Cam clamps to the 2400x1350 set.** A tracking shot that moves riders/walkers by `speed * F.u` runs out of set and the cast leaves the frame.
  Move by `dist * F.p` with dist ≤ ~1300 at zoom 1.3–1.6, and put the camera on the same `dx`.
- **Sets are baked with blur.** Any close-up on text or pictures that live in a set (signs, wall photos, posters) must be redrawn sharp in the shot.
- **Set geometry must match the story:** water BELOW a cliff ledge (quarry first had the water at ledge height), a stand/mic touches the floor, crowds on a slope need the camera high enough for their heads.
- Text/tags never over faces: put ticks on the empty side of a close-up; big words at y ≤ 250 when heads are high in frame; keep the caption band (y ~1012) free.
- Props held at chest height, never above the head (cassette); hands-on-map shots put the map below the chin.
- `pipeline/overview.py <proj>/out/qa a b prefix` packs qa frames into 8-shot pages — read every page.
- Kokoro refs need the Kokoro venv: `tools/kokoro/.venv/bin/python tools/kokoro/say.py <voice> out.wav "text"`.
- Voices run ~2.6 min/line when QA renders run in parallel (68 lines ≈ 3 h) — keep parallel renders small (`--sp 3`, `nice`).
Owner review of parentskid (2026-12-04, "əladır" but fix these from now on):
- **Bike riders sat INSIDE the bike** (`ride()` in parentskid/sh_a.py): hips must sit on the saddle top, hands on the bar, feet on the pedals, torso leaning over the frame.
- **Head and arms faced different sides** in many shots (face 0/-1 with an arm reaching right). Facing, eye-line and the active arm point at the same target — check on every sheet.
- **Water, dam break, flood were too plain.** Big beats need layered detail: foam crest, spray, floating debris, splashes, reflections, light rays, 2–3 depth layers.
- Fixed in the engine (parentskid tpl.py, copied by newfilm.sh): `ride()` + `leg_ik()` (hips on the saddle, hands on the bar, feet on turning pedals),
  `flood_wave` (back body, streaks, debris, foam crest, spray, mist), `water_surface` (reflections, ripples, sparkles, foam line), `splash`, `mist`, `jets`,
  `concrete_chunks`. rlib `_face`: side heads turn harder, and a front-facing head auto-looks toward a pointing arm.
Lessons from "reaction" (2026-12-04), 3rd film on the pipeline — first-pass QA errors and their fixes (check these while writing shots):
- **Contact must be computed, not guessed.** Arm reach is only .335 h; a hand target farther away is silently clamped and the hands never meet.
  For grabs/catches, draw the grabber first, take `r["hands"]["ra"]` and hang/place the other character FROM that point (reaction `sh_c._omar_at`).
  For a fixed meeting point, solve it once with a throwaway `draw_char` on a 10x10 surface (reaction `_geo()`).
- **Straight arms up only reach the head top.** Hanging by two hands at different heights → bent arms that look like "hands on the head".
  Hang by ONE hand with the arm angled up-left (body 75 px to the side so the arm clears the face); the free arm claws up-right.
- **Face-0 arms going straight up cross the face.** Angle them outward.
- **Ladders:** hands on the rails ABOVE the head (y ≈ feet − 1.02 h), never at chest height next to the face; the ladder must run past the hands
  and be bolted to a column; climbing = hands alternate high, feet on rungs via `leg_ik`.
- **Rain overlays only where it rains:** "slow world" = `time_tint`; frozen rain beads only in rain scenes (gym/batting cage/sunny street got beads at first).
- **Use the set's own furniture:** bedroom bed = `in_bed(F, ch, 930, 985)`; the hospital bed's tall end must be at the head (mirror it).
- **Prop placement:** boards/posters stand ON the table top (`YF − .34·360`), lab panels need a stand, phone at the ear = `ra_to` head height + hold.
- **Anchors:** `@S(line, word)` picks the FIRST occurrence — check the word isn't earlier in the line ("you", "the", "tyler's" ≠ "tyler").
- Coaster: one track geometry (`rcast._coaster_local`, `track_at(d)`) shared by wide shots, bolt insert and close-ups; close-up rail `lift_rail` uses the same 49° slope.
Owner review of "reaction" (2026-12-05, "əladır" + 6 small errors) — check these too:
- Screen effects (cracks, glare) are clipped to the screen rectangle. A rescue/pull = both hands ON the other body (arm point, within .335 h reach).
- Props named in the narration get real detail (the stroller first came out as a plain blob). If a line says "last/first/next car", show the whole row.
- Keep counts in sync with the story (a rider who fell out is gone from every later shot). Beds: pillow under the head, sheet fold at the NECK end
  (`props.quilt` + `shlib.in_bed` in reaction); a light block at the feet reads as a pillow and the head looks like it's at the feet.

### shift QA lessons (2026-12-06, animals + transformations; owner: "no errors in morphs or animals")
- **Animals**: `shift/beasts.py` has a generic `quad()` (bean body, tapered 2-joint legs, distance-phased gallop) plus species dicts (cheetah, elephant, horse, wolf, bear, lion, rhino, skunk, dog, `CAT(col)`), `wing_bird()` (eagle/condor/hawk/falcon/pigeon; rounded primaries, `tuck=1` + `talons=1` = standing/landed bird), `morph()` swirl. Reuse it.
- Every morph/animal shot gets a big strip (`strips2.py`, 8 frames at 960 px). Check: legs on the ground (rotate to slopes), a bird that has landed has FOLDED wings, sleeping animals have closed eyes (`eye="shut"`), a snake that "wraps" really coils round the leg (`snake_wrap`), a held animal is level in the holder's hands.
- An animal or object sitting ON a hand: draw it at `r["hands"]["ra"]` (the `draw_char` result), never at guessed coordinates.
- People in a building window: clip them to the window rect (only head and arms above the sill).
- A front-view sit (`face=0, sit=1`) reads as STANDING. On a bed use a side-view sit at the bed end (shins dangle) or legs straight along the mattress (`ll=rl=(1.5, 0)`); next to a bed, stand and lean on it.
- A rider on a big bird: draw the rider AFTER the near wing and at a fixed local height (~92 units), so the bird reads "car-sized".
- A water/lake set needs a BEACH band where the cast stands; only wading shots put water over the legs.
- `counter_val()` returns a STRING (compare `== "9"`). `mini_scene` passes a cairo Context to `draw_cast`: use `draw_char(c_, ...)`, not `F.ch`.
- The voices pipeline now keeps 0.15 s of lead-in (`start_silence=0.15`): at 0.05 s the first plosive ("But") got clipped. Whisper "MISSING" on a first word = check the trim.

### seeiq build lessons (2026-12-06)
- `newfilm.sh` must copy the shared libs too (fsets/rsets/zsets/ssets/fcast/rcast/rshlib/slib/beasts/strips2): sets.py imports them. Fixed in the script.
- Number tags above heads: draw them AFTER every big screen/prop in the shot (a big_screen drawn after walkers hid Dex's tag); use `cuq()` framing
  (cy = yf − .8 h) for close-ups so the tag isn't cut; keep labels/callouts away from the tag row (y of tag ≈ head top − 60).
- Very short shots (< 1 s between two adjacent words): time effects with `F.D`, not fixed seconds, or the change never shows (blackout stayed lit).
- Arm reach is .335 h: a hand target 170 px away from a 378-px adult's shoulder is clamped → hands miss the motor/board. Put the prop within reach.
- `crowd_row`/`crowd_tags` "cheer" raises one arm; for clapping write la_to/ra_to meeting at chest.
- Front-view `sit=1` still reads as standing on benches/sofas: use side-view sit (face ±1) on a drawn seat.
- POV lens masks: build them with push_group + OPERATOR_CLEAR, not FILL_RULE_EVEN_ODD with rrect (the right lens came out black).
- Bulk frame QA via one subagent over overview pages, then SendMessage it for re-checks: 3 rounds caught ~70 errors without images in the main context.
- Real-voice pass (seeiq, 2026-12-06): anchors are word indices from lines.py, so `timeline.py` (real) broke nothing; 0 shots > 9 s, one 0.64 s cut kept.
  QA subagent on the real timeline still found: two walkers ending at the same x (queue end point = first person in line → bodies and tags merge;
  end walkers ≥ 120 px from the queue), a ponytailed extra used for "a man" (`extra(i)` is a girl when `EXTRA_HAIR[i % 8]` is pony/bun/pigtails),
  a drawn graphic covering a label baked into the set screen (move/shrink the graphic, reframe so it isn't cut), a callout over Vance's arm in a
  `cuq` close-up (callouts go at y ≈ 380, beside the head, above the shoulders), a character's tag lost when a helmet/prop is drawn after her
  (`tag_over` last), and pedestrians whose tags stack (fewer walkers, other seed). The yearly-frozen-glasses logic (stage shows Dex 72 though
  Leo saw 81) is in the approved script — leave script logic alone, note it.

## Lessons from timecoin (2026-12-07)
- Wrist props (rings, watches) on the character's LEFT wrist: in FRONT view that is the arm on the viewer's RIGHT (rlib front-arm loop
  puts RG on "ra" when face == 0); in profile the left arm is the far arm, so turn the character (face=-1) when the ring must show.
- Black heads hide dark facial hair: age a teen with BROWN stubble (beard "8a5a34", beard_k .45) + headk .8 + taller h; check at 640 px.
- `kneel=1` can detach the shoe from the leg in close framing → stand the character at a desk/table instead.
- tag()/ring_readout now clamp themselves inside the frame; never place pills at x < 150 by hand.
- Elderly extras: kit.old_x(i, h) (grey/white hair, age .85, kind man/woman). "Old people" lines must show them.
- QA loop that worked: 3 subagents on 640-px sheets → FIXLIST.md → fix → re-QA ONLY the changed shots (2 rounds) → force re-render.

## Lessons from asleep (2026-12-07)
- Parallel fixing worked: after QA, one fix subagent PER shot file (sh_a/b/c/d), each forbidden to edit shared libs (local helpers only),
  each verifying its own fNNN frames; then one fresh QA subagent over all overview pages; then SendMessage the round-2 list back to the
  same fixers (they keep context). ~75 fixes in ~1 h.
- Recurring first-pass errors: **sleepers standing upright with closed eyes** (sit/slump/lie them on benches, kerbs, steps, against poles),
  a carried dog floating at the hip (belly on the near hand), face-down sleepers hovering above the counter/desk, a pulled-down headphone band
  crossing the face (band behind the head, cups at the collar), tickers/badges in the caption band, earplugs on the cheek (must sit at the ear).
- **Side-view headphone cups must not be white** — a white/light disc on a black head reads as a third eye. Use a grey shell + dark pad (kit.headphones).
- A place named in the line must be visible (stairs for "downstairs", the car for "a car is moving", the tower's top for "red lights on top").

## Lessons from strength (2026-12-07)
- `from skit import *` never exports `_names` (_clock, _window, _blob): import them from sets/fcast in every sh file.
- Overhead lifts: straight arms only reach the head top, so an overhead car/slab needs its underside ~10–15 px ABOVE the hands' y or it sits on the head; use face=0 for overhead lifts (side-view arms cross the face).
- A prop at "chest height" for a 350-px kid = YF − ~200; jars/eggs drawn higher cover the face (3 shots had it). Cakes on a table hide a standing kid's face: put the cake beside him, scale ≤ .6.
- Car scale next to a 350-px kid ≈ 2.0 (car() is 420 px long at s=1). Wheels at ±130·s; pin a lying character's shin at the wheel x.
- `egg()` in rcast is a FRIED egg — draw a whole egg as an ellipse.
- Night over a day set needs tint ≥ .6 navy (base_ext at .4 read as dusk). Use one dam_tint(F) by story time for night → dawn → morning.
- People on a baked sofa: the MID sofa seat is too high for the cast — stand them in front instead.
- QA loop: one subagent, SendMessage per batch (3 batches + a re-check) — the re-check still found 15 unfixed items, so always verify fixes on a small 85 % sheet yourself.

## Lessons from strength (2026-12-08)
- `newfilm.sh` copies package.py from the previous film unchanged: its OUT folder, TITLE and mp4 name still point at the OLD film, so running it
  overwrites that film's finished package. Edit package.py (OUT, TITLE, desc, TAGS, CH chapters, mp4 name) right after newfilm.sh.
- `qa.py` deletes all sheet_* files on start: parallel fixer agents must use their own sheet script/folder, never qa.py at the same time.
- `@S`/`lt` word match ignores case: "And" also matches "and" — count every occurrence when picking n=.
- Arm targets (la_to/ra_to) are computed before the torso lean: on a leaning figure pre-rotate the targets around the hip or the hands miss.
- Token cost: 4 fixers × 2 rounds + QA ≈ 1M subagent tokens — owner said too much. Use ONE fixer for all files, round 2 = HIGH items only, verify myself on one sheet.
- voices.py `all` re-takes every line still flagged in check.json and OVERWRITES a take you picked by hand (luck 2026-12-13: c03_mom1). After picking an alt, only run `post`; to add new lines, mark picked ones ok in vo/check.json first.

## Gates and doors — ALWAYS with `ifn/gatekit.py` (owner 2026-12-19: "the gate opening and placement has been a problem in ALL our videos")
Every gate, garden door, portal door or barn door in a film is a `gatekit.Gate(x0, x1, base, top, hinge=...)`:
- **On the ground**: `base` = the floor line the opening stands on (the lawn's back edge, the path, the courtyard) —
  never a rectangle painted on a wall/hedge above the floor. `G.posts(c, col, cap=snow, mound=snow/grass)` plants the
  posts `plant` px below the base with a contact shadow and a mound; `G.floor_strip()` shows the ground continuing
  through the opening (reads as a passage, not a picture).
- **Hinges**: `G.leaf(c, angle)` only ROTATES a leaf about its hinge (0 shut, + swung away, − toward the viewer, past
  ±90° = thrown open against the wall); the free edge follows the perspective. Never lerp/slide/scale a leaf polygon.
  An opening animation = animate `angle`.
- **Size**: the opening is ≥ 1.12 × the tallest character who walks through it at the threshold depth. Give the set
  ONE depth-scale function near the gate (e.g. ninjavalley `KT.garden_scale(look, y)`) and use it in every shot that
  walks to/through it; the set's stand mark `hs` at the gate must match.
- **Walk through by depth**: walk to the gate on its centre line (feet y → `base` exactly inside the opening), then
  continue to y < base (smaller) — from that frame on call `G.occlude(c, redraw_bg)` (ninjavalley `KT.gate_occlude(k)`:
  redraws the hedge/wall + posts around the opening from the baked set) so he is seen only THROUGH the opening. Coming
  out = the reverse (start behind, occluded). Never cross in front of a post at the gate's depth or walk sideways
  through a pillar: step out toward the camera first.
- **Layer**: a gate in a parallax set lives on the GROUND plane (`mid`), never in `near` (near slides over the lawn in
  pans = the gate floats).
- QA: look at a full-size crop of the gate's base in every gate shot (posts in the ground? leaf bottom on the floor?
  feet at the threshold inside the opening?).

## Faces, lids and carries (ninjavalley v4, owner 2026-12-19)
- Any overlay ON an eye (half-lids, glints, tears, custom brows) must take the eye from `ifnlib.eye_geom(p)` — the
  exact centre/size/tilt/turn `_face` draws (eyes follow `face_yaw`/`motion_yaw` as sin·1.28, NOT `p["face"]`).
  Clip the lid to the eye as drawn (ry × openness), skip it when the eye is closed. Report it with
  `motionqa.lid(c, who, side, centre, ifnlib.LAST_EYES)` → motionqa `LID_OFFSET`.
- Hair/tufts never on the face disc at eye level: side hair goes BEHIND the head (clip to outside the ball) and
  below the eye line.
- Carrying/catching a person = cradle: carried body IN FRONT of the carrier's chest, her upper body raised so the
  head sits beside his near shoulder, fully visible, legs over his far forearm; draw order carrier → carried → ONLY
  the carrier's hands on top. Never redraw the whole arm over the carried person (head ends up behind the arm).
  Reference implementation: ninjavalley `nv_moves.catch_person` (CR_* constants). No back-view carries.

## Motion QA lessons (hidden v3, 2026-12-16)
- Owner rejects walking in place: every walk/run must travel by the gait's own `travel` (ifnlib `pose["travel"]`):
  `x = x0 + h*(walk(t)["travel"] - walk(t-u)["travel"])` (helper `walk_dx/kdx` in hidden/shots_hd.py), or the camera follows
  by the same dx. Never `x0 + N*p` slides with a walk cycle. Background walkers go in a back lane (floor-45, h*.9), one direction per lane.
- QA = 6-frame motion strips for EVERY shot (scratchpad strips.py pattern: 5 shots/sheet), read by a subagent, not middle frames.
  It caught ~70 errors in v2 that sheets missed: props not in hands, rubber arms (reach > .45 h), lids/arms over faces, feet on the
  floor while "hanging", objects teleporting between cuts, split shots replaying, bubbles flipping sides, frozen 4-6 s inserts.
- After a fix round, diff current-code renders vs frames on disk for unlisted shots (stale-frame check), then re-strip only changed shots.
- Codex fix rounds work well for long lists, but re-verify: it "fixed" Rosie's crossing twice without real travel.

## Motion QA (auto)
Numeric, cross-frame gate from rig data (`longform25/ifn/motionqa.py` + runner `motionqa_run.py`; checks defined in
`research/error_audit.md` §2). Works on any film with the hdcore pattern (`registry()`, `render_frame(f, shot, qa_preview=True)`).
It only monkey-patches at QA time (draw_char, _sleeve, bubble, camera.apply, jump, assetlib furniture `draw`/`draw_base`,
listed prop functions); film code and rendered frames stay byte-identical. Hidden film: 176 shots, stride 2, ~40 s with 4 workers.
```
python3 longform25/ifn/motionqa_run.py longform25/<film>                       # whole film → out/motionqa.json + .txt
python3 longform25/ifn/motionqa_run.py longform25/<film> --shots c03_n7 c05 --stride 1   # re-check changed shots
```
Output lines: `S<sev> shot f<from>-<to> CHECK who x<samples> numbers`, S1 first. Run it BEFORE strips/visual QA; visual QA then
looks at the hits + realism. A crash in a frame is reported as RENDER ERRORS.
Checks: WALK_IN_PLACE / FOOT_SLIDE (world root Δx vs `Hs·Δtravel` per 1-s gait window; ratio < .35 / outside .6–1.6),
SLIDE_NO_STEPS, RUBBER_ARM (|hand−shoulder| > .58 Hs; rig max is .31, .45–.57 still reads fine), FACE_COVER (an arm segment
crossing a face circle at < .6 R — a hand only touching the face is a gesture; or a registered prop box drawn over a face),
PROP_DETACHED (prop near a lead's hand most of the shot, then > .05 Hs away; or `M.prop(..., held_by=)`), FLOATING (lowest foot
> .045 Hs above the floor point, no jump/AIR_ACTIONS), SEAT_MISSING (`sit`/`seat_contact` rig whose hips are not on a seat line
of a drawn assetlib asset; floor sitting/kneeling skipped), HANDS_LOW (autoqa rule), POP (track vanishes with its head well
inside the frame; cross-fade double draws skipped), FROZEN (all visible leads ≥ 80 px move < 2 world px for 3 s), CUT_JUMP
(same stage AND same line, zoom ratio < 1.3, world x jump > max(200, .4 Hs)), BUBBLE_FLIP (side change inside a shot or across
cuts of the same speaker within 300 px), EDGE_CUT (lead with head in frame, 15–85 % of the body box width outside at shot end),
LOOKALIKE (extra ≥ 80 px with a lead's hoodie ±40 RGB + same hair, or the hero's blue).
Owner-registry checks (2026-12-17, ids in `research/owner_errors/REGISTRY.md`): ELBOW (autoqa elbow rule on every turned
rig, |face| > .25), ARM_DIR (lead faces one way, a non-gait hand reaches > .24 Hs the other way between head and hip),
DOUBLE_DRAW (a lead drawn twice in one frame, cross-fade layers skipped), DEPTH_SCALE (cfg `HEIGHTS`: a nearer standing
person < .85× the scale of one behind), EYELINE (the speaker faces away from every lead in shot), SEAT_TORSO (sitter's head
top outside .62–.95 Hs above the floor: shrunk / as tall as standing), HEAD_DETACH (head–collar distance > .04 Hs off the
shot median), WORLD_LOCK (props with `{"static": True}` in cfg PROPS or `M.prop(..., static=True)` move > 3 px in the
world), BUBBLE_OVER_HEAD (S2, speech-bubble box within 1.15 R of a non-speaker's head; filmkit bubble_avoid places the
bubble off every drawn head incl. extras, margin 1.3 R). Tests: `python3 longform25/ifn/test_motionqa.py`. `--dump rec.pkl` keeps the records; `--load rec.pkl` re-analyses
in ~1 s (retune THRESH without rendering). Every new owner error gets a REGISTRY row; numeric ones become a check + test.
Checks of 2026-12-22 (`pipeline/filmkit/checks.py`, meanings and config in its header): across cuts in the same set CUT_LEVEL, CUT_SIZE,
CUT_SIDE, CUT_GONE, CUT_ITEM; in a shot EXTRA_TWICE, BUBBLE_FACE, TAIL_BEHIND, FEET_OFF_FLOOR / ON_PROP / SHOES_ON_FRONT (cfg WALK), TEXT_OUT,
FX_OUT / FX_FLAT (cfg EFFECTS), CROWD_FROZEN (cfg CROWDS, LAYERS), EMPTY_EDGE. `qa --shots X` also draws the frame on the other side of each cut.
ELBOW hits of one or two frames at stride 1 (pose blends) are dropped. The runner exits 1 when there are hits.
On the finished rankzero: 81 hits in 243 shots at stride 4, 29 of them people in a stand whose floor is not in the walk zone (waive those).
Per-film config `<film>/motionqa_cfg.py` (optional, read only by the runner): `LEADS`, `HERO_COL`, `PROPS {"module.func": {"wear":
True}}` (ink box of each call = the prop), `SEATS {"module.func": spans_fn}` for seats painted by shot code, `STATIC_SEATS
{stage: [(x0, x1, top_world)]}` for seats baked into a set, `AIR_ACTIONS`, `WAIVE {"CHECK": {action / shot id}}` (comment why),
`THRESH` overrides. Template: `longform25/hidden/motionqa_cfg.py`.
Validation (hidden, 2026-12-17): v2 code (git 7d3aad4 shots_hd + *_v2 cast/sets) → 108 hits incl. every known v2 error
(walk-in-place c02_n7_01/02, c03_n7_01, c05_n5_03; rubber arm c07_n9_01 1.05 Hs; jar lid on Rosie's face c02_n4_02);
v3 → 21 hits, ~3 false (pod FLOATING, pod CUT_JUMP, one doubtful CUT_JUMP). Not detectable: "feet on the floor while
hanging from a rope" (logic — needs a `hang` flag from the shot) and seats painted inside set/robot code unless registered.


## filmkit: the one shared film pipeline (2026-12-17, rebuilt 2026-12-22)
`longform25/pipeline/filmkit/` does timeline, voice, render, QA, sound, video and checks for every film. A film folder holds only
text: `film.toml`, `lines.py`, `cast.py`, `sets.py`, `shots.py` + `shots_c01.py` …, `audio_cfg.py`, `motionqa_cfg.py`, `vo16/`, `out/`.
Never copy filmkit into a film, never import another film. `fk` without arguments prints all commands.
```
FK=longform25/pipeline/fk; F=longform25/<name>
longform25/pipeline/newfilm.sh <name>        # skeleton on lib_anime; renders and passes QA as it is
$FK $F timeline fake | timeline real          # estimated timing | whisper on vo16/ (tools/whisper-venv is found by itself)
$FK $F voice [--go] [--paid-ok]               # plan of missing voices | make them (Kokoro free; ElevenLabs only with the owner's yes)
$FK $F render [--shots X Y]                   # changed shots | ONLY X and Y, always
$FK $F stale [--shots X]                      # full-size compare of 4 frames per shot with the code → out/stale.txt
$FK $F qa --pending --stride 1                # motion QA of everything drawn since it last passed; exit 1 when there are hits
$FK $F sheet [--shots c03] [--big]            # 4 frames per shot + the words spoken in it → out/sheets; --big = one page per shot (hands, seats, faces)
$FK $F assemble ; $FK $F master               # video | length, frames, freeze, black, silence, loudness, contact sheet; exit 1 = FAIL
$FK $F finish                                 # stale → render → qa → sound → assemble → master; stops at the first problem, start it again
$FK $F frames 540 2780 --to /tmp/x            # single frames; --out DIR on any command = other output folder
```
- **Speed** (rankzero, 16694 frames, 4 workers): stale 100 s (unchanged shots that passed are skipped), motion QA of 250 frames 5 s,
  first assemble about 3.5 min, after a fix only the touched 20 s pieces, master 36 s, sound mix 41 s.
- **Workers**: one process per shot; the count comes from free RAM (650 MB each) and cores. `FK_WORKERS=4` is an upper limit; set it when
  other helpers work. A killed process is repeated once, alone. Two renders of one film may run side by side (lock per shot).
- **Incremental render**: shot key = shot fields + words + mouth + pixels of 5 small previews. A change between the previews is missed:
  `stale` finds it (`finish` runs it first). Editing QA, sound or tools does not count as a change of the picture.
- **Shots module**: `shots.py` = `from filmkit.chapters import *`; chapter files hold `CUTS`, one function per action, `AIR`, `WAIVE`,
  `NEW_TIME` (contract: `filmkit/chapters.py`). `s` = `Scene` (`filmkit/lib.py`): `s.on("BEN", "talk", "left")`, `s.seat(...)`,
  `s.walk(...)`, `s.pair(...)`, `s.put(y, fn)`; mouth, depth order and furniture in front come by themselves.
  Also `s.crowd(x0, x1, y0, y1, rows, per_row, [(0, "watch"), (1.2, "gasp")])`, `s.rise("PIKE", "chair", "exit_r")` (gets up and walks off),
  `hold="soup_pot"` / `hold=("phone", "r")` and `after=lambda c, rig: FX...` on every person, `over=` for the face. A person of the film:
  `K.add("PIKE", "X45:elder:m")` in `cast.py`. Camera travel: `PAN = {"c01_runs": (900, 0)}` in the chapter. **Copy from `longform25/proof_test`**: 38 s,
  14 shots, 137 lines, with every one of these.
  `from filmkit.lib import K, M, A, SL, FX, OB` = cast, moves, acting, sets, effects, objects, always from lib_anime; the extra moves, pairs,
  effects and objects (README_EXTRA) are inside them. `X, XF` = their group tools (`X.hand_chain`, `X.leg_cast`, `XF.peel`).
- **film.toml**: `[voice]`, `[timeline]` lead_in/gap/long_gap/long_gap_after/dialogue_hold/whisper, `[render]` bubble_avoid (off every
  head), bubble_face (side the speaker looks to), bubble_left/right, `[audio]` sfx_dir/score. Defaults: `filmkit/film.py`.
- **Package**: `$FK $F package [--dest DIR] [--force] [--no-copy] [--chapters]` writes title, description, tags, thumbnail prompt and copies
  of the video to `~/Desktop/YouTube_uzun_videolar/<film>/` from the `[package]` table in film.toml (template
  `filmkit/examples/hidden_package.toml`). Fields listed as DRAFT must be rewritten. Never overwrites without `--force`.
- Tests after any change: `python3 longform25/pipeline/filmkit/test_filmkit.py` (~70 s; one test: add its name) and
  `python3 longform25/ifn/test_motionqa.py` (1 s).
- Old films (hidden … rankzero) still work; their `motionqa_cfg.py` does not switch on WALK, EFFECTS and CROWDS.

## From script to upload, alone (one page, 2026-12-22)
Rules first: AGENTS.md, `memory/`, story-longform. Everything on screen is English. Publish only on the owner's word.
1. **Script**: `research/backlog/README.md` has finished scripts. Line = one sentence, 3 to 6 s. Mark dialogue with the speaker's id.
2. **Start**: `longform25/pipeline/newfilm.sh NAME`; put the lines into `lines.py`; `fk F timeline fake`.
3. **Shots**: one chapter file at a time. For each line write what the viewer SEES that proves the words, then beats of 2 to 5 s.
   Search instead of drawing: `M.find("sad sit")`, `SL.find("night street")`, `FX.find("fire")`, README_CAST/README_FX/sheets in lib_anime.
   Name actions with plain verbs (`c03_rosie_run`): the sound table reads them (`ben_calls` = a phone buzzes, `ben_talks` = silent).
4. **Draft**: `fk F render --fake-ok`, `fk F qa --pending --stride 1`, `fk F sheet --shots c01`. Fix a chapter before the next one.
   Every hit is fixed, or waived in the chapter file with the reason. A jump in time in the same set goes into `NEW_TIME`.
5. **Voice**: `fk F voice` (look at the plan), `fk F voice --go`. ElevenLabs: ask the owner, then `[voice] engine = "eleven"` and
   `--go --paid-ok`. `fk F timeline real` (in a shell without `ulimit -v`; it uses 0.8 GB for real) prints `LISTEN` for lines whose words were not heard: listen, make them again with `--lines`.
   Now the cuts move with the voice: look at the sheets again.
6. **Sound**: `python3 longform25/pipeline/sound_index.py draft longform25/NAME` lists shots without sound; fill `CUES`.
7. **Finish**: `fk F finish`. It stops at the first problem and goes on from there when started again. Low RAM or helpers around:
   `FK_WORKERS=2 fk F finish`. Longer than ten minutes: start it in the background and wait for its exit.
8. **Eyes**: `fk F sheet`, every page with `longform25/pipeline/VISUAL_QA.md`; then watch `out/master_sheet.jpg` and the video once with sound.
   Fix → `fk F finish` again (only changed shots, pieces and checks run).
   Tested 2026-12-22 on `proof_test` (38 s, 14 shots): voices 16 s, timing 16 s, first render 65 s, motion QA 28 s, finish 62 s; six rounds of looking
   and fixing. A full film has not gone this way yet. What motion QA does NOT see and eyes found: somebody in front of a bed instead of on it, two
   chairs that read as one, a glow over a face, a pot without a holding arm, a man hidden behind another, a wrong mood. So always look at `sheet --big`.
9. **Package**: `[package]` in film.toml, `fk F package`, thumbnail with the skill thumbnail-style.
10. **Hand over**: show the owner the video, the sheet and the open points. Upload (skill publish) only when the owner says so.
    Write facts and bugs into the film's NOTES.md; a new kind of error gets a row in REGISTRY.md, and a check + test if numbers can see it.

## Large-frame QA lessons (strongmom, midnight, heavier, giants, 2026-12-25) — sheets with small frames hid all of these
Look at every shot ENLARGED (at least 650 px wide, 3 per row) before saying "done". The motion QA gave 0 hits on a film with 90 visible errors.
- **Hands hold things.** A plain oval hand next to an object looks like a floating object. Use `grasp(c,who,rig,'l'|'r',d)` (fingers round the thing;
  in giants/gi_kit, midnight/mn_kit, heavier/hv_kit, copy it into a new film's kit) and draw the object at the rig hand, in `after=`, never at fixed plate numbers.
- **Every close-up of a tool has an owner.** Scissors, lanterns, tweezers, a sandwich: the arm must come from the body that is in the picture, from the right side.
  Tweezers, forearms and slides made of an arm must end at the shoulder, not in the air.
- **A thing that was taken away stays away.** The golden arrow fell off the tower and was still on it in ten later shots. Make a stage variant (`+bare`, `+smash`)
  the moment the story changes the place: missing parts, broken windows, water level.
- **Water level is continuous** through a chapter: write one table j -> water, not single shots.
- **`emo='cry'` has a smiling mouth.** Use `feeling='wail'` (child, open mouth, corners down) or `feeling='sob'` + `after=q.streams` (speaks while crying), both in gi_kit.
- **Who does it in the text does it in the picture**: Omar's mom plays the piano, not the piano teacher; "twenty men" is more than five; "little finger" is not the thumb.
- **Pushing, pulling, holding on = contact.** Compute the hand point from the object and put the body there (`hold()` in giants/shots_c07).
- `reach={'r':...}` with d=-1 crosses the chest when the target is in front: take the other hand.
- **Things on a table or floor are drawn flat**, in the perspective of the surface (phone, letter, envelope, lid).
- A phone, clock or sign must agree with the story time in every shot.
- Night to midday in one cut needs a dawn picture between.
- Pointing finger: draw the index at the EDGE of a closed fist (`mn_kit.index_up`); an index in the middle of the fist reads as a rude gesture.
- A plain ball at the end of a plaster/sleeve is fine in wide shots only; in a close-up it needs fingers and a thumb.
- Look at AI thumbnails enlarged: shoes, shirts and cars may carry a real brand logo (heavier: a swoosh). Write "no brand signs" in the prompt.
