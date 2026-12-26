---
name: openings-study-dec26
description: Study of the first 2 minutes (our 10 retention curves + 22 rival openings, 8 Codex reports); "three weeks earlier" restarts lose most viewers; rule v4 is the default since the owner's OK 2026-12-26
metadata:
  type: project
---
Owner asked 2026-12-26 to brainstorm with the Codex seats how other channels make the first seconds and minutes work, and to run the rival study once more.
Read `Animations/research/openings/OPENINGS_2026-12-26.md` before writing any opening: short, with evidence, rule v4 and pointers to ready cut lists (no new voice) for strongmom, lunchchef, heavier, midnight, giants.
**Why:** our loss is in the first minute; the restart required by the old hook rule v3 is our worst kind of line. The opening keeps people, it does not bring them (topic + thumbnail do).
**How to apply:** rule v4 is in skill story-longform and check_script.py (`--hook v4`); judge it over 6-8 films, not one. Finished films are re-cut with longform25/pipeline/recut.py + recut.json. Tool for new curves: `research/openings/ours_retention.py`. Related: [[hook-mystery-first]], [[rival-study-dec23]].

2026-12-26 20:35: strongmom, heavier, midnight, giants and lunchchef are re-cut; the good file of each is `longform25/<film>/out/recut/final.mp4` = the package mp4. `out/final.mp4` is the older cut: never copy it over the package.
