# Anime-touch reference study (isStyle, 2026-12-21)

Frames: 12 per video, evenly spread over 3–97 % of the runtime, 720p.
- `i6uMvou3VYI_*.jpg`, `sheet_i6uMvou3VYI.jpg`: Miko, "Beat every martial art", 8.3M
- `FXJO5fIHidQ_*.jpg`, `sheet_FXJO5fIHidQ.jpg`: DOOMPERK, "Infinite IQ on a Deserted Island", 2.3M
- `mfeaB8zGN9w_*.jpg`, `sheet_mfeaB8zGN9w.jpg`: our own best video (IFNation house look)

We study the craft only. We never copy their characters, designs or scenes.

## What each one does
**Miko.** The hero is a white ball-head stick figure with an anime face: a thick black brow wedge and a short, flat, angry
eye line. Everyone else is drawn as a full anime human:
- ink outlines that vary in weight
- two-tone cel shading with hard-edged shadows
- coloured irises with a white highlight
- a hard shadow from the fringe onto the forehead
- hair made of long tapered locks with sharp points
- a sweat drop and blush hatch lines on the faces

Backgrounds are painterly with ink linework, warm sunset grades and lots of atmosphere: petals, dust and fire.
The FX are speed blur, light streaks and glowing chalk lines that trace a motion path around the hero.

**DOOMPERK.** It uses our own grammar: a black ball head with a white oval-eyes face. What makes it read anime is one thing,
the **hair silhouette**: a crown of sharp, triangular, outward spikes, like shonen hair. Its shots are low-angle
close-ups of the head against the sky, with on-screen day tags and big sky/sea backgrounds.

**Ours.** The ball head is glossy, the face is white, the hair is round (a ring of circles for curls). It reads as
cute and Western. There is no ink outline on the face, no iris colour and no FX vocabulary except the power disc.

## Drawable rules for our anime layer (`longform25/island/is_cast.py`, ANIME=True)
1. **Eyes, near-front views (|face| < .55):** about 1.2× wider and 1.3× taller than the house eye. Each eye has:
   - a white sclera
   - a THICK dark upper lash line (≈ .07 R) with a short wing at the outer corner
   - a thin lower line that covers only the outer half
   - a tall iris in a character colour, darker at the top (the upper lid casts a shadow on it), with a dark pupil
   - TWO white highlights: a big one up on the light side and a small one low on the other side

   In side views the eye shrinks, and the far eye is dropped at the same yaw where the house rig drops it.
   Eyelids are part of the same eye shape and drawn in the same transform, so they can never slide off the eye.
2. **Skin head:** a flat skin colour with ONE hard cel shadow (a crescent on the side away from the light, skin × 0.86).
   There is also a hard fringe shadow on the forehead under the hair. The outline is a darker tone of the skin. There is no glossy
   specular on skin. Faces are drawn in dark ink (#2b1d24), not white.
3. **Hair:** tapered locks that end in sharp points, a hair colour plus one darker cel band and one light highlight
   stripe (the anime "angel ring"). The fringe tips must stop ABOVE the brow line (tip y < brow y − .04 R) in every view:
   hair never covers the eyes. One parameter list draws each character's hair, so it is the same hair in every view.
4. **Brows:** short, thick, tapered strokes in the hair colour. They sit 0.12–0.18 R above the eye and never touch it.
5. **Mouth:** a small ink line when closed. Open, it is a dark red shape with a tongue, and it stays small. A tiny nose tick
   sits on near-front views.
6. **Expression marks** (drawn on top, in head units):
   - sweat drop: a light-blue teardrop with an ink outline, beside the temple
   - blush: 3 short diagonal hatch lines on each cheek over a soft pink patch
   - sparkle eyes: 4-point stars as the highlights
   - shock-white eyes: an iris-less white eye with a tiny dot pupil, plus 2 blue shock lines on the forehead
7. **FX:**
   - genius mode: thin glowing cyan lines (an additive glow plus a white core) running in arcs around the head, with
     tiny formulas and orbit dots
   - speed lines: radial or horizontal white streaks, thicker at the outer end, outside the subject's safe circle
   - impact frame: 2 frames of high contrast, either inverted (black on white) or a 2-tone posterise with a red burst
     and radial lines; then cut back
8. **Line weight:** outlines are about 1.5× the house outline on heads and hair. Bodies keep the house hoodie (owner: keep the rig).
9. **Backgrounds** (for later, not in this test): stronger skies and gradients, and low-angle close-ups against the sky, as
   on the deserted-island hit.

## What we do NOT take
Their character designs, the white stick-figure hero, the yellow tank top, any of their scenes, the day-tag graphics
(we use no on-screen tags).
