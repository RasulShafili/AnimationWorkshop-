---
name: mma-edit-project
description: Fight edit (Amin vs Surac) for the owner's MMA coach; v1 built 2026-12-28, no music, no added text
metadata:
  type: project
---

Edit for the owner's MMA coach, v1 built 2026-12-28 (28 s, 9:16): ~/Desktop/MMA_edit, rebuild with work/go4.sh (render.py). Owner said v1 was too low-res on a big screen, so v2 (30 s, 50 fps) was rebuilt from the official 4K YouTube fight video (youtu.be/-Y32QHlynHg, offset +5.649 s to the screen recording): ~/Desktop/MMA_edit/Amin_vs_Surac_edit_4K_menbe.mp4. Owner then asked: no black gap at the cut, no glove-to-shoulder moment, no missed first spinning kick; no blocked kick, no sound during the opening speed-up; final (25.3 s, kick only from the side angle) in two versions: silent "MMA EDIITmp4" (owner renamed) and "MMA EDIT sesli.mp4" with only the real hall sound, no hit effects (work/audio_natural.py); older versions trashed 2026-12-28 at the owner's request (owner renamed v4 to "MMA edit.mp4"). Coach feedback 2026-12-28 16:49: slow motion must start when the hook ("bakavoy") touches the face, not after the fall, and the video must keep its own sound; newest = "MMA EDIT sesli FINAL.mp4" (25.8 s, work/go5.sh, slow frames by work/slowhook.py).

**Why:** the owner asked for no music in this edit and confirmed no title text.
**How to apply:** before editing phone or screen recordings, look for the original upload first (yt-dlp -F); for fixes change render.py/audio.py; never use the sound of IMG_0095 (it is music); hide the name bar and player buttons of IMG_0093. Reuse the script for other fight edits. See [[speak-azerbaijani]].
