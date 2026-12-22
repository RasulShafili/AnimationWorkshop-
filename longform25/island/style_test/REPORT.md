# isStyle: anime-touch style test (2026-12-21)

## What changed
- **New file `longform25/island/is_cast.py`.** It holds the island cast (BEN, OMAR, ROSIE, MIA, TANK, KAI, MS. PARK) with a switch:
  `ANIME=True/False` (`set_anime()`, or `anime=` on each `draw()`). The rig, acting poses, elbow limits and hoodies are the loser
  ones (`lo_cast`), imported unchanged. No loser or shared file was edited: the hooks are wrapped in memory, only for
  our characters.
- **The anime layer:**
  - a skin-coloured head with one hard cel shadow and an ink outline;
  - eyes 1.14× wider and 1.30× taller, with a thick upper lash and wing, a coloured iris (darker at the top), a pupil and 2 white highlights;
  - lids are part of the eye shape, so they cannot move off the eye;
  - tapered brows in the hair colour, a nose tick, a small anime mouth;
  - hair from 3D locks: spiky curls for Ben, pigtails for Rosie, a curly volume for Mia, a buzz cut for Tank, a white mane + beard for Kai, a bun for Park. Each has a cel shade, a highlight and strand lines;
  - extras: sweat drop, blush lines, sparkle eyes, shock-white eyes (+ emanata beside the head).
- **FX:**
  - `genius_mode()`: neon cyan orbit rings above the brow line, side arcs, a dotted trajectory, an angle diagram and floating formulas. The irises turn cyan. Nothing is drawn on the face.
  - `speed_lines()`.
  - `impact_frame()`: frame 1 is black and white, frame 2 is red and white. Both have burst lines.
- **Mixed skin:** Ben light, Rosie light, Park light, Kai tan, Mia tan, Omar brown, Tank dark brown (7c4b32, not near-black).

## Paths
- Reference: `research/style_anime/NOTES.md` (rules), 36 frames + 3 sheets
- `longform25/island/style_test/compare_cast.png`: CURRENT (house) vs ANIME, front + 3/4, all 7 characters
- `longform25/island/style_test/heads_A.png`, `heads_B.png`: big heads, 6 views each (current front/3/4, anime front/3/4/profile/back). Use these to check the eyes and hair.
- `longform25/island/style_test/expressions.png`: Ben + Rosie × 6 (smile-talk, sparkle, shock-white + sweat, blush lines + sweat, angry, crying)
- `longform25/island/style_test/genius_mode.png` (impact inset), `genius_impact_1.png`, `genius_impact_2.png`
- `longform25/island/style_test/demo.mp4`: 7.0 s, 1080p30, silent. Walk on the beach → turn to camera → think + genius mode → eureka with speed lines → 2 impact frames → happy fist up.
- Re-make: `python3 longform25/island/style_test/sheets.py all` and `python3 longform25/island/style_test/is_demo.py video|genius` (with `ulimit -v 1500000;`)

## QA done
- Motion QA (`motionqa_run.py ... --core is_demo --stride 1`): **0 hits** over 210 frames. This covers ELBOW/backward elbows,
  HANDS_LOW, LID_OFFSET, DOUBLE_DRAW, FACE_COVER, FOOT_SLIDE, FLOATING and POP.
- I looked at every sheet at 1920×1080 and at the demo as contact sheets plus full-size crops of the walk, turn, eureka and after.
  - Elbows: only natural bends. The raised arm was re-done (see below).
  - Hands: no two hands together low in front.
  - Eyelids: on the eyes in every emotion and view.
  - Hair: never over the eyes in any of the 6 views.
  - Limbs: none drawn twice. The front and 3/4 figures were spaced apart so they no longer touch.
  - Faces: friendly.
- **Fixed during QA:**
  - hair spikes growing from bare skin (blobs on Mia's and Kai's cheeks);
  - a glitchy zig-zag hair highlight;
  - Park's side locks reading as headphones;
  - Kai's beard turning grey next to his white hair;
  - a fringe "bite" on shock faces;
  - Rosie wearing a loser-film watch;
  - the shock lines reading as an antenna;
  - formulas and orbit rings crossing the face;
  - the 3/4 walk putting both hands together at the hips;
  - the reach-IK raised arm bending the wrong way;
  - a red/black creepy face in impact frame 2;
  - figures overlapping on the compare sheet.

## Which look is better (honest view)
**The anime layer is better for this film,** with two conditions.
- **Why it is better:**
  - The topic is "Infinite IQ", and the 2.3M reference sits in the anime/shonen space. Spiky hair, coloured irises and sparkle/shock-white eyes say "genius kid" at once.
  - The genius-mode glow and the impact frames give the power a signature that the white-on-black face cannot carry: cyan irises do not read on a black ball.
  - It also solves the standing skin-tone rule. In the house look every head is a black or brown ball, so "Ben light-skinned" is impossible there.
  - Expressions read much further away: blush lines, sweat drop, shock-white.
- **Condition 1:** the house look is our proven brand (glossy ball heads = IFNation look, and our best video). Changing it mid-channel is a brand bet. The owner should decide, perhaps with a thumbnail A/B.
- **Condition 2:** the anime layer is a *chibi* anime (ball head, no ears or jaw). It is not a full Miko-style anime human. It reads as anime in close-ups and mediums; in wide shots (head < 60 px) most of the difference disappears.

## Remaining issues / not done
- These come from the rig, not the anime layer:
  - in profile and 3/4 standing poses with no arm keys, the near arm sticks forward;
  - the blue hood fold behind Ben's head is large in close-ups.
- Kai's moustache sits close to his mouth. With a wide-open mouth it touches the moustache; check it in talking close-ups.
- The orbit ring crosses the top of Ben's hair, which reads like a headband for a moment. That is fine for this test, but could go higher.
- Ears are not drawn, as in the house look. A real anime face would need a jaw and ears, which would change the rig.
- The demo is silent (no VO/SFX in scope), so reel-qc loudness was not run. Motion QA and the visual QA were run.
- Backgrounds: only the simple beach for this test. The anime background rules (strong skies, low angles) are in the research notes, not built.
