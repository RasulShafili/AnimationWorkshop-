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
