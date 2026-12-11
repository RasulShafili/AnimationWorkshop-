---
name: owner-error-list-youtuber
description: "owner's harsh review of youtuber v1 (2026-12-11) — first 60 s flat/empty, hair horns, floating beard, sitting errors, motion bugs (finish line/tires move with camera, heads detach in camera moves, paper text slides, legs move while standing still)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 37e12154-e0a1-415d-884e-a82c1a3f43b3
  modified: 2026-12-11T12:51:49.016Z
---

Owner watched youtuber v1 (6:20) and was very angry: "every scene worse", "never worked on", wants it fixed properly, time no problem.
Errors named (timestamps of v1):
- 0:02/0:10/0:12 c01 maze: scattered, empty, undetailed; "what are these balls"; positions wrong. First 30 s MUST be the best part.
- Mia's braids look like horns → give her proper hair.
- 0:16 Dad's beard not sitting on his face (offset/floating).
- 0:19 Mia holds the camera illogically; backgrounds undetailed, foreground "like trash".
- 0:28/0:40/0:46 c02 Sam: illogical, undetailed, looks like sitting on the desk/air; floating "INCOMING Mom" text; headphones look inside the eye; arms broken.
- 1:04 c03 baby/position errors; 1:52 c05 worse; 2:23 c06 race = "worst scene ever": background static, finish line and tires travel WITH the karts,
  karts overlap each other, bad karts, bad sitting.
- 3:08 a child stands still while legs walk (foot-slide / walk cycle without travel).
- Camera moves: character heads look detached from bodies (parallax per part); 4:15 text on paper slides during camera move.
**Why:** I and Codex QA'd only mid-frame stills; motion/parallax/world-lock bugs and "is the set rich enough" never got checked.
**How to apply:** QA every shot as a MOTION strip (first/mid/last + diff), check world-locked props (lines, tires, text) move with the
set not the actor, walk cycles only with travel, heads glued to bodies; judge set richness vs a real cartoon, not "no autoqa hits".
Show the owner the first 60 s rendered BEFORE building the rest. Related: [[detail-and-realism-qa]], [[owner-error-list-discipline]], [[youtuber-project]].
