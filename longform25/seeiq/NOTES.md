# seeiq — "What If You Could See Everyone's IQ?"
Started 2026-12-06 from the shift engine (newfilm.sh shift seeiq). Topic: 2026-12-06 long_outliers scan (ConChaser 3.6M, 45x).
Owner approved the plot outline; script v1 in lines.py (62 lines, 1,597 words ≈ 8:30–9:00), APPROVED by owner 2026-12-06 ("ok").
Cast: LEO (you, 13, light skin, yellow hoodie), NIA (quiet genius 181, brown skin), POPPY (sister 7, 140), DEX (cheater 72, big),
GUS (old janitor 210, ex-rocket engineer), VANCE (billionaire 300, white suit), MAYOR (woman, 85), NEWS, DAD (98). Voices in VOICES.
Number tags: green ≥120, yellow 90–119, red <90; Leo's own = "?". Tags follow heads (engine: draw after the head).
Thumbnail: skill thumbnail-style; device = neon number tags above heads (scan sheet in the skill's refs/).
Next phase (after /clear): owner OK on script → `python3 pipeline/voices.py seeiq all` in background → timeline.py fake → sets/shots.

## Build phase (2026-12-06, session 2)
- Engine libs copied from shift (fsets/rsets/zsets/ssets/fcast/rcast/rshlib/slib/beasts/strips2); newfilm.sh now copies them too.
- `kit.py` = cast + tags (`iq_tag`, `tag_over`, `who`, `crowd_tags`, `pedestrians`, `wk`, `pop`) + props (helmet, scanner, score_glasses,
  sir_beeps, rival_robot, boiler, generator, paper, flat_paper, laptop, trophy, puzzle (sh_d), countdown_tag…). `cuq()` = close-up with room for the tag.
- `qsets.py` = museum, plaza, office, bank, control_room, basement, contest_hall, vance_lab, tower_stage, tower_ext, broadcast, mirror_bath,
  car_night, stadium_dark/lit, city_dark/lit.
- Shots: sh_a (c01–c03), sh_b (c04–c06), sh_c (c07–c09), sh_d (c10–c11) = 142 shots on the fake timeline (~13 cuts/min).
- Tag colours: red < 85, yellow 85–119, green ≥ 120 (script says "yellow eighty-five" for the mayor).
- audio.py: seeiq cues written, all cue words validated.
- QA: 3 subagent passes over all 142 shots (fake timeline), ~70 fixes applied. Known minor leftovers: f01 lightning faint, f17 no dawn tint,
  j12 family front-sit reads as standing, f16 team name small in the ticker, k03 Gus's chalk hand short of the rocket (arm reach).
- Voices: `pipeline/voices.py seeiq all` running (slow while QA renders run: ~5 min/line).
STATUS end of session 2: voices 19/62 done, still running in the background (`vo/queue.log`).
Next: finish voices → `timeline.py` (real) → `pipeline/qa.py seeiq` all → grep `F.u *` motion → render → audio.py → assemble → package.

## Finish phase (2026-12-06, session 3) — STATUS: FINISHED, nothing posted
- Voices 62/62 passed Whisper; real `timeline.py`: 533.8 s (8:54), 142 shots, 16 cuts/min, no shot > 9 s (e13_win is 0.64 s, kept).
- Anchors/cue words all resolve (word indices from lines.py); `F.u *` grep: nothing leaves frame.
- Real-timeline QA (subagent over 18 overview pages) → fixed: a02/a03 the red-78 "man" was a ponytailed extra (now extra(47)); a04 green-145 girl
  ended on top of the queue (queue moved right); g08 brain graphic covered the baked "SCAN: LEO" label (smaller, reframed); h04 stacked walker tags
  (6 walkers, seed 57); j13 "THE SYSTEM IS BROKEN" callout over Vance's arm (moved up-left); k09 Poppy's 140 tag missing under the helmet.
- Final: out/final.mp4 1920x1080, 8:54, AAC audio (mean −17.7 dB). Package: ~/Desktop/YouTube_uzun_videolar/seeiq (mp4, title_and_description.txt
  with 11 chapters + tags, subtitles_en.srt, gemini_thumb_prompt.txt with variants A "HE CHEATED." / B "I SEE IT ALL." / C "IT'S FALLING!",
  style_reference.png). No teasers, no thumbnail render (owner makes it in Gemini).
- Leftovers (minor, not fixed): stage chapter shows Dex at red 72 although Leo saw 81 earlier (script logic: the glasses update once a year —
  approved script, not explained on screen); small tags cut at the frame sides on walkers entering/leaving (0, 33, 77, 121, 128, 131);
  g08 "THAT NIGHT" stamp touches the brain graphic for 1.5 s; caption band crossed by a hand/prop in 22, 79, 92; earlier leftovers f01/f17/j12/f16/k03.
