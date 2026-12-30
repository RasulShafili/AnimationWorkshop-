# Bodyguard c03 handoff
Ready for the lead's render. 15 lines, 29 registered shots, 3018 frames.
Created longform25/bodyguard/shots_c03.py, research/durable/bg3.md and this report.
No edits to shared code or other chapters. Filmkit auto-loads the chapter.

Three-line example for the lead (normal pipeline, sheet after render)
    ulimit -v 1500000; export FK_WORKERS=2
    F=longform25/bodyguard
    longform25/pipeline/fk "$F" sheet --shots c03

Checks run with the real global.json and words.json
- Serial Python using draft.core.registry and render_frame, three frames per shot beside each line.
- Reviewed rough and revised pages, then 27 six-frame strips against VISUAL_QA and owner registry.
- Review copies /tmp/bg3final0.jpg through bg3final7.jpg and /tmp/bg3s0.jpg through bg3s2.jpg.
- Used ffmpeg to scale or crop the review JPGs for inspection.
- Ran fk's python filmkit entry point with qa --shots c03 subsets --stride 1.
  Replaced jobs.run in memory with a serial iterator to prevent forks. No check code changed.
  All 29 passed in batches after fixes. Normal loader for final QA. Shared QA output shows only latest batch.
- Two waivers in shots_c03.py. n8_01 Greta stands outside on the sill behind the door,
  15 plate pixels above the indoor walk zone. n8_03 camera crosses her chin on the way up.
- n7 all 64 RGB frames had one hash. Static plate and camera, no steam.
- No chapter render, audio playback, sound work, assembly or post-render fk sheet. Lead owns those.

Decisions and weaker beats
- g1 uses three word-triggered framings inside one speaker beat to satisfy dialogue timing.
- n5 uses a close track, then a geography shot and a high view. Town is left, school right.
- n9 Toby closes both eyes, the boy watches his flag, Greta's expression changes on “looks”.
- n3 Brock presents the sandwich already in place and bows. His approach is implied.
- n4 tally marks appear directly on the page. n10 star starts luminous and brightens.
- No listening check. The alignment mishears “in gym” as “and Jim”. No cue depends on that phrase.
