# Motion study: IFNation "Upgrade Anything to the Million-Dollar Version" (eLrSzj40jZo)

Source: `hd_eLr.mp4`, 1920x1080, 30 fps, 1215.9 s, 36,473 frames, 340 shots (mean 3.58 s, median 3.23 s, 16.8 cuts/min).
Method: ffmpeg contact sheets, then numpy measurements: frame differences, colour-mask centroid tracking (yellow hoodie, pink ring), phase correlation + scale search for camera moves, SAD band matching for parallax, white-pixel counts for blinks. Scripts are in `/tmp/claude-1000/-home-rasul/c53f17ec-10e7-453f-a888-afffc1a2ad77/scratchpad/motion1/`.
Labels: **[M]** = measured, **[V]** = seen on contact sheets, **[I]** = inferred. Pixel values are 1080p unless marked.

---

## 0. Global facts
- **[M] Animated on 1s everywhere.** In every action I tracked (walk, jump, mouth, ring), the pose changes on every frame and moves smoothly between poses. There is no stepped 2s/3s timing. This is puppet animation driven by curves.
- **[M] Very few true holds.** 4.1 % of all frames are exact repeats of the previous frame (mean diff < 0.05). 23 % are near-static (< 0.3). Only 24 exact holds last ≥ 15 frames and 11 last ≥ 30 frames. The longest is 55 frames (9:56). Something is almost always moving, and most of that movement is the camera push (section 7).
- **[M] All 340 shot changes are hard cuts.** None are dissolves, and no frame drops below luminance 10, so there are no fades to black.

## 1. Walk / run
**Gym mile, hero walking toward camera, 1:47.9–1:49.4 [M]** (yellow-mask tracking at 960 px, values doubled for 1080p):
- **Stride:** the arm-swing width minima fall at 108.400, 108.633, 108.867, 109.100 and 109.333 s, which is **7 frames per step and 14 frames per full stride** (≈ 4.3 steps/s). The cycle is perfectly regular, so it is a looped cycle.
- **Arms swing:** the hoodie-plus-arms width oscillates 136 ↔ 160 px, i.e. each arm swings about ±12 px sideways in this front view. **[V]** The arms swing opposite to the legs.
- **Body bob:** the hoodie top moves 194 ↔ 195 px at 960, about **2 px at 1080p, almost none**. Lateral sway is also ±2 px, once per step.
- **Camera:** the hero stays fixed on screen (cx 415–417 at 960) while the camera trucks with him. The diagonal lane line travels ≈ 490 px/s, the cones (a little further away) ≈ 330 px/s, the far bleachers slower still, and the sky 0. This is true multi-plane parallax. Before locking onto him the camera eases in over ≈ 0.3 s (hero cx 342 → 417 at 960 between 107.90 and 108.20).
- **Feet:** they never slide visibly, because the camera speed matches the cycle. **[V]** The feet alternate in a scissor pattern, and the legs stay as rigid tubes with only a slight bend.
- **Feet close-up 1:35.3–1:37.6 [V]:** this is walking in place with the camera locked. The flapping left sole lifts with each step, about 5–6 frames per step. Background kids walk past heavily blurred (see 10). **[V]** The wide gym shot 1:44.5 shows ~20 small runners moving as a group under a slow lateral camera move.

## 2. Climb / jump / fall
**Climb into van window, 0:09.1–0:10.7 [M]** (yellow tracking):
- 9.10–9.43: standing hold (10 frames).
- 9.43–9.63: **arms shoot up in 6 frames and overshoot.** Width goes 66 → 135 → settles at 71 by 9.83 s.
- 9.70–9.83: the body stretches up 76 px in 4 frames. This is the anticipation.
- 9.83–10.13: hold, 9 frames.
- 10.13–10.63: **the jump rises 140 px in 15 frames with ease-out.** Per-frame rise (×2 px) goes 18, 26, 24, 22, 18, 14, 10, 7, so it is fast at takeoff and slows near the top.
- ≈ 10.70: hard cut to the "legs kicking in window" shot. The legs alternate open and closed, about 6 frames per kick **[V]**, while the camera pushes in ≈ 0.75 % per 6 frames (≈ 3.8 %/s) **[M]**.

**Jump off the stage, 17:36–17:38.7 [M]:** after a hard cut the hero throws both arms up, and the yellow top rises 210 px in 9 frames (1057.40 → 1057.70, decelerating). At the apex the camera cuts to a lower angle (≈ 1057.77). He falls in about 3 frames, lands in a **squash pose** (arms out, body low), then **recovers to standing in 10 frames with ease-out** (1057.90 → 1058.23). After that there is a 0.4 s near-hold.

**Prop fall, glass box 17:29.6 [V]:** the box enters from the top of frame on an arc, rotates ≈ 30°, levels out and lands in ≈ 12 frames. There is no bounce. The breakage is shown in the next shot as shards on the grass.

## 3. Dialogue
**"Why are there stars in my car?" 0:50.9–0:53.7 [M]:**
- **Bubble entry:** the bubble appears on the first frame of the shot and pops in with overshoot. Its white width goes 552 → 621 → 649 → 651 → 641 → 633 px: **87 % → 103 % → 100 % in 6 frames (0.2 s)**, a back-ease scale-in.
- **Bubble shape:** a white rounded rectangle, ≈ 633×170 px, sized for the **full final text from frame 1**, with a straight wedge tail pointing at the speaker's mouth. Text is bold black sans, ≈ 26 px cap height, centred per line.
- **Text reveal:** whole words appear, synced to the voice. The words land at 50.95 ("Why"), 51.28 ("are"), 51.48 ("there"), 51.68 ("stars"), 52.15 ("in"), 52.21 ("my") and ≈ 52.6 ("car?"). That is about one word every 0.2 s on this fast line, and the gaps follow the voice's pauses. Words are revealed in place, and the line wraps to its final layout. There is no letter-by-letter typing.
- **Bubble exit:** the bubble stays until the hard cut. The 18:14 shot ("I said not yet.") works the same way: a small bubble top-left, one word at a time, held until the cut.
- **Mouth:** the mouth's red-pixel area cycles 500 ↔ 950 px² and changes on almost every frame. The open/close period is **≈ 4 frames (≈ 7.5 Hz)**, with smooth in-betweens. The mouth closes to a small shape during the 0.37 s pause (frames 47–57). It is a single oval mouth that scales open and closed; I saw no separate phoneme shapes. **[V]**
- **Head:** **[V]** no head bob while talking. The eyes act instead: half-lidded and unimpressed for 17 frames, then they snap wide open in shock on "in my car" (in about 1–2 frames).

## 4. Idle
- **[M] Standing characters can be completely frozen.** In the "three Walmarts" car shot (1:53–1:56), whole stretches have a frame difference of exactly 0.0 for 1.3 s, with characters in view. Exact holds of 1–1.8 s also occur at 4:30, 6:07, 9:56 and 17:27.
- **[M] Torsos do not breathe.** Tracking the hero standing at 1:49.6–1:52.8 showed no periodic height change. The only change was a steady 13 % growth from the camera push.
- **Blinks [M]:** a blink at 19:30.13 lasts 5 frames: half-closed, closed line, closed, half-closed, open. The blink at 1:51.0 is a 3-frame dip. Blinks are **rare**: my detector found ~2 real blinks in ~28 s of close and mid shots, i.e. about one per 5–15 s per character.
- **[V]** Life in "idle" shots comes from small acting moves instead: a head turn, a lean toward the other character, a hand gesture, and the constant camera push.

## 5. Eye acting
- **Design [V]:** two white ovals with a thin dark outline and round black pupils, placed on the front of the black glossy ball. There are no eyebrows. The upper lid is cut flat at an angle for moods.
- **Looking / turning [V]:** to turn the head, the eye pair **slides across the sphere surface** (1:50.9: the hero's eyes travel from his right side to front-centre in about 6–8 frames) and gets narrower near the silhouette edge. The pupils shift inside the whites in 2–4 frames before the head follows.
- **Shapes [V]:**
  - Shock: the whites grow about 20 % and the pupils shrink to dots (0:52.2, 17:38).
  - Unimpressed: flat upper lid covering about half the eye (0:50.9).
  - Happy/laughing: closed "^" arcs, a wide open mouth and pink cheek blush (0:12 crowd).
  - Worried: wavy mouth line with pupils low (17:38 landing).
  - Sad: lids slanted down toward the outside, pupils low, mouth an inverted "u".
  - Crying (18:12): the whites get a blue-tinted lower half, **two blue tear streams** run from the lower lids down the face, and the open mouth is red with a visible tongue. The crier stays almost still; the distress is carried by the face, not the body.
- **Night/tense [V]:** the eye whites go blue-grey under the moonlight grade (10:28 bathtub), and the eyes become the brightest thing in a dark frame.

## 6. Upgrade ("million-dollar") effect
The effect is **not** a cut, dissolve or flash. It is a **pulse ring followed by a circular iris wipe** that reveals the upgraded art.

**Van interior, 0:31.0 [M]** (pink-rim tracking; r = radius at 1920 width):
- **Frames 0–4 (31.017–31.150), pulse:** a white dot appears with a thin pink ring around it. The ring expands r 60 → 124 px with deceleration while fading out.
- **Frames 5–16 (31.183–31.55), reveal wipe:** a new disc grows from the touch point. It has a **thick hot-pink rim plus a translucent gold band inside the rim**. Its radius goes 58, 79, 104, 132, 163, 198, 236, 278, 323, 352, 372 px. Per-frame growth (41, 50, 56, 62, 70, 76, 84, 90) is **ease-in, about 6 px/frame² of constant acceleration**, until the rim leaves the frame. Inside the disc the upgraded art is already final.
- **Frames 17–27, cleanup:** the rim residue on the frame edge fades out. The whole effect, from the first dot until it is clear, takes **≈ 27 frames (0.9 s)**. The wipe alone takes 16 frames.
- **Ceiling stars, 0:33.57 [M]:** the same iris wipe, with r 37 → 200 px in about 17 frames, decelerating this time, revealing a black starfield. Stars then twinkle in.
- **Pencil, 1:08.4 [V]:** for long objects the wipe becomes **a pink band that travels along the object** from the hand to the tip in ≈ 7 frames. Then 4–5 frames of gold sparkle bits fly off the tip.
- **Ice pop 1:24.3, sneakers 1:37.9 [M]:** these are short ring pulses (r 47 → 284 px in 5 frames). Then a 4-point ✦ sparkle glints on the object for ≈ 1 s (gold star on the shoe at 1:41).
- **Bunk bed, 2:02.4 [M]:** a full-frame wipe with r 59 → 453 px in ≈ 11 frames.
- **Christmas tree, 8:01.8 [V]:**
  - The tree upgrade is set up by a separate close-up: a hand pulls a lever, and an indicator lamp changes from red to green.
  - A pink ring appears at the hand and the gold/pink arc sweeps up the tree in ≈ 0.4 s.
  - Then **bloom** (a soft white glow on the star, radius ~150 px) and ✦ sparkles twinkling for ~2 s. The crowd's arms go up on the same beat.

## 7. Camera
**30 random shots, classified by measured scale and shift at start, middle and end [M]:**

| Class | Count | Shots |
|---|---|---|
| Slow push-in | **16** | 1:31, 2:01, 2:33, 2:37, 3:30, 4:14, 7:14, 9:51, 12:50, 13:16, 17:05, 17:29, 17:46, 17:57, 19:28, 20:07 |
| Pull-out | **4** | 1:00, 1:14, 6:16, 19:24 |
| Pan / truck / follow | **8** | 1:35, 1:53, 2:23, 6:40, 11:22, 12:13, 15:47, 16:41 |
| Locked | **2** | 1:33, 13:01 |

So **≈ 93 % of shots have a moving camera**.

- **Push-in [M]:** typically **+1 to +4 % scale per second**, sometimes +6–10 %/s for emphasis (2:31, 3:30). It is **ease-in-out**: at 1:49.6–1:52.8 the frame difference ramps 0.7 → 1.95 → 0.3, and total scale grows 13 % over 3.1 s. Pushes are centred on the subject.
- **Pan / truck [M]:**
  - Follow truck: 456–490 px/s (gym walk).
  - Slow stadium pan or tilt: **120 px/s, linear** (17:13 and 17:18).
  - Night street pan: about 145 px/s on the near trees (6:40).
  - Opening (0:00–0:03.3): follows the van, decelerating from ~500 px/s to 0 (ease-out). This one is low confidence because the moving van dominates the measurement.
- **Shake [M]:** used once in the sampled material: the rock through the window (13:14.6). It lasts **8 frames, alternating, decaying**: offsets +8, −12, +12, −4, +4, −4, +4, 0 px. There is no shake on the stadium stampede; it uses a pan plus crowd motion instead.

## 8. Transitions and time devices
- **[M] 100 % hard cuts.** There are 6 apparent "soft" cuts, but each is a hard cut into fast motion, not a dissolve.
- **In-shot background swap [M]** (1:53–1:56, "three Walmarts"): the car slides in with an ease-out over ≈ 0.7 s and then holds. The background is swapped twice with a **5–6 frame blurred cross-change** while the car stays sharp and still. This is the time-passing device.
- **Other devices [V]:**
  - TV news screens with a "LIVE" bug (7:26).
  - A giant dollar counter ($206,000,000).
  - The flashback at 18:16 is a hard cut into a **blue, desaturated grade with heavy vignette**.
  - The upgrade iris wipe itself works as a "before → after" transition inside the shot.

## 9. Crowds
- **School pickup, 0:12 [V]:** every visible member is animated, 6 out of 6 in a cropped area.
  - Laughing kids: hands on belly, torso bobbing ≈ 3–4 frames per bob.
  - One kid points with an outstretched arm that bounces.
  - Two kids watch, wide-eyed and still, with occasional head moves.
  - A blurred kid in the foreground raises an arm.
- **Stadium, 16:57–17:30 [V]:** the front rows are full puppets with **alternating arm-waving and objects held overhead**, out of phase with each other. The far stands are a dense, tiny-figure texture that shimmers on every frame (mean frame diff 20 on the 15:47 stands pan).
- **Town square, 7:55–8:05 [V]:** the crowd is mostly still before the lighting. On the lighting beat about 70 % of them raise both arms at once, and a few cheer with open mouths.
- **[I]** Rule of thumb: the hero's row and the row behind it get individual acting; the middle ground gets 2–3 looped gestures, phase-shifted per person; the far ground is a near-static texture.

## 10. Depth
- **Foreground blur [M]:** the near head at 1:27.5 has an edge 10–90 % width of ≈ 48 px, which is a **Gaussian sigma of ≈ 19 px**. The purple kid in the foreground at 0:12 is softer, with sigma ≈ 4–6 px **[I]**.
- **Background blur [V]:**
  - Emotional close-ups (18:12, 18:14) blur the stadium strongly (est. sigma 8–15 px).
  - Normal dialogue mid-shots keep backgrounds sharp or only lightly soft.
  - Pushes into faces often add more background blur. **[I]**
- **Parallax [M]:** gym truck: sky 0, bleachers slow, cones 330 px/s, lane line 490 px/s. Night street: near trees 145 px/s versus houses 85 px/s, a **ratio of ≈ 1.7×** between planes.

## 11. Lighting and grade
Measured on the 120 overview frames (L = mean luma 0–255, S = HSV saturation, V = corner/centre luminance ratio) **[M]**:

| Mood | L | S | V | Notes |
|---|---|---|---|---|
| **Day exterior** (0:00–2:00) | 145–175 | 50–70 | 0.55–0.95 | Blue cast (B−R +20…+38), soft sun glow / lens bloom at top centre (0:00, 0:12) **[V]** |
| **Interiors, day** | 120–150 | 40–80 | | Warm, neutral |
| **Night exterior** (4:34, 10:08) | 55–90 | 90–115 | **0.31–0.47** | Navy/purple, warm yellow windows and lamps; strong vignette |
| **Tense / dark** (10:28 bathtub) | ≈ 60 | | | Blue moonlight, faces lit by a cool rim |
| **Sterile "Ashby" white room** (13:30–14:10) | 188–208 | **10–25** | | High key, near-colourless: a deliberately cold, sad tone |
| **Stadium climax** (16–18 min) | 75–105 | 70–110 | | Dark navy with gold accents, vignette |
| **Flashback** (18:16) | | | | Blue monochrome tint plus heavy vignette |
| **Ending tunnel** | ≈ 62 | | **0.24** | Darkest vignette in the film |

- **Glow [V]:** bloom is used only on light sources and magic (the sun, the tree star, the upgrade sparkles, stadium screens).

---

## Rules for our engine
1. **Timing:** render every frame (on 1s) with eased curves. No pose-stepping. Use real holds of 10–55 frames only for stillness beats; aim for ≤ 5 % exact-repeat frames per film.
2. **Camera default:** every shot gets a camera move unless it is a deliberate stillness beat (target ≥ 90 % moving).
   - Default: push-in of **2–4 % scale per second** (3 % if unsure), smoothstep ease-in-out over the whole shot, centred on the speaker or subject.
   - About 1 in 7 shots: pull-out at −2 to −4 %/s.
   - Emphasis: push of 6–10 %/s for at most 1 s.
3. **Pans and trucks:** 120 px/s (slow, linear) for stands and crowds. 450–500 px/s for following a walker, with 0.3 s ease-in and ease-out. Use at least 3 parallax planes with speed ratios sky 0 : far 0.3 : mid 0.65 : near 1.0, plus blurred foreground objects at 1.3–1.7.
4. **Shake:** only on impacts. 8 frames, offsets [+8, −12, +12, −4, +4, −4, +4, 0] px at 1080p.
5. **Walk cycle:** 14 frames per stride (7 per step). Legs scissor ±25°, arms swing opposite at ±20° (about ±12 px hand travel in front view). Body bob 2 px, sway ±2 px. Lock the character on screen and move the world, so the feet never slide.
6. **Jump:**
   - Anticipation: 6-frame arm raise with overshoot (+90 %), then 4-frame stretch up of 70 px, then 9-frame hold.
   - Rise: 140–210 px over 9–15 frames, ease-out.
   - Optional cut at the apex.
   - Fall: 3–5 frames.
   - Land: squash pose (body −10 % height, arms out), then 10-frame ease-out recovery.
7. **Prop drop:** arc entry from out of frame, 25–30° rotation, landing in 12 frames, no bounce.
8. **Speech bubble:**
   - Shape: white rounded rectangle (radius ≈ 14 px), sized for the final text, wedge tail to the mouth, bold sans at 26–30 px, centred lines.
   - Entry: on the shot's first frame, scale 0.87 → 1.03 → 1.00 over 6 frames.
   - Text: reveal whole words at the voice word timestamps.
   - Exit: only at the cut.
9. **Mouth:** one oval mouth that scales open and closed with a 4-frame period (7.5 Hz) while the voice amplitude is above threshold, and closes within 2 frames in pauses. No head bob.
10. **Idle:** no breathing loop. Blink every 5–15 s at random. A blink is 5 frames: lids at 50 %, 100 %, 100 %, 50 %, 0 %. Add a small gesture (head turn, lean, hand) about every 2–3 s on secondary characters, and keep the camera push running.
11. **Eyes:**
    - Head turn: slide the eye pair across the ball in 6–8 frames and squash it horizontally to 60 % near the silhouette edge. Pupils lead the head by 2–4 frames.
    - Shock: whites +20 %, pupils 40 %, switched in 1–2 frames.
    - Happy: "^" arcs plus pink blush.
    - Sad: outer lids slanted down, pupils low.
    - Cry: two blue tear streams plus open red mouth.
12. **Upgrade effect (house signature):**
    - Pulse (frames 0–4): white dot plus thin pink ring, r 60 → 125 px, fading out.
    - Wipe (frames 5–16): disc grows with ease-in (start radius 58 px, growth 41 px/frame increasing by 6 px/frame²). Rim = hot pink #FF3C8C at ~12 px plus a translucent gold band (#E8B84A at ~40 % alpha) ~15 % of the radius wide inside the rim. New art inside the disc.
    - Cleanup (frames 17–27): rim residue fades out.
    - Long objects: a pink band travelling along the object for 7 frames instead of the disc.
    - Small objects: the 5-frame pulse plus ✦ sparkles for 1 s.
    - Big reveals: add bloom of radius ~150 px.
13. **Transitions:** hard cuts only. For time passing, blur-crossfade the background over 5–6 frames while the subject stays sharp, or use TV/LIVE screens and counters. For flashbacks: hard cut plus a blue monochrome grade plus vignette at 0.35.
14. **Crowds:**
    - Front row: individual acting.
    - Mid rows: 2–3 looped gestures (arm-wave period 16–24 frames, laugh bob 3–4 frames), random phase per person.
    - Far rows: a static or slightly jittered texture.
    - On a big beat: 70 % raise their arms within 3 frames.
15. **Depth of field:** foreground objects Gaussian sigma 15–20 px. Backgrounds in emotional close-ups sigma 8–15 px. Normal mid-shot backgrounds sigma 0–3 px.
16. **Grades:**

    | Grade | L | S | Vignette (corner/centre) |
    |---|---|---|---|
    | Day | 150–170 | 55–70 | 0.85 |
    | Night | 60–90 | navy/purple base, warm windows | 0.35–0.45 |
    | Sterile / sad | 190–205 | 10–25 | |
    | Climax | 80–100 | navy plus gold | 0.6 |

    Use bloom only on light sources and magic.
