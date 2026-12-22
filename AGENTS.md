# AGENTS.md — rules for Codex in this workspace

For solo film assignments, Codex owns story, art direction, production, QA and corrections through delivery.
For helper assignments, follow the named lead and scope. Only edit the requested film and explicitly assigned files.

## Channel and format
- Long-form channel `WhatIfVille`. Everything shown on screen is in English.
- The only format is a long 16:9 YouTube story video, "What If You…?", in the IFNation look. The full spec is in
  `.claude/skills/story-longform/SKILL.md`. Pipeline, QA and the owner's error lists are in
  `.claude/skills/cartoon-longform/SKILL.md`. Read the parts that matter for your task.
- Drawing engine: `longform25/ifn/ifnlib.py` (characters, bubbles, power disc). Use shared
  `longform25/pipeline/filmkit` and the runbook "From script to upload, alone" in cartoon-longform. Keep engine files shared.
- New films: `longform25/pipeline/newfilm.sh <name>`. People, moves, sets, effects, objects come from `longform25/lib_anime` through
  `from filmkit.lib import K, M, A, SL, FX, OB`. Never import from another film's folder and never copy the engine.
- A small film that uses everything (crowd, pairs, held things, effect, seats, night, dialogue): `longform25/proof_test`. Copy its way of writing shots.

## Look rules you must keep
- The look since island and rankzero is anime heads with skin tones, from lib_anime. Blue clothes belong to Ben only.
- Classic characters (old films only): glossy black ball head, face drawn in white, pink blush, hoodie, navy trousers, white sneakers.
  The hero always wears the BLUE hoodie, and nobody else wears blue. Skin tones are mixed, never near-black.
- ifnlib arm signs: to raise or point an arm outward, `la` upper is NEGATIVE and `ra` upper is POSITIVE.
- Anyone who is sitting needs a real chair or bed under them. Nothing floats. No limbs drawn twice.
  Real-world scale. No empty backgrounds.
- No captions, stat panels or title cards. All text lives inside the world (speech bubbles, screens, paper, signs).
- The camera always moves slightly (push-in 2–4 %/s or a lateral drift).

## Working rules
- Leave other films untouched. Only edit `memory/` or `.claude/` when explicitly assigned those edits.
- Never publish, post, push to git or delete renders.
- Shared machine (7 GB): `export FK_WORKERS=2`; never leave a process running. `fk` picks its worker count from free RAM.
- Keep command output short (`| tail -20`, `ffmpeg -v error`).
- When you finish, report in plain text: the files you changed or created, the commands you ran, what you checked
  yourself, and anything you are unsure about. Do not claim something works unless you ran it.

## Owner errors — check before finishing any cast/shot job
Run `longform25/pipeline/fk <film> qa --pending --stride 1` (see "Motion QA (auto)" in
`.claude/skills/cartoon-longform/SKILL.md`): exit code 0, or every hit waived in the chapter file with a reason. Then look at
`fk <film> sheet` with `longform25/pipeline/VISUAL_QA.md`, and the VISUAL checklist at the end of
`research/owner_errors/REGISTRY.md` when allowed. For restricted reads use the inline visual checks in cartoon-longform
and disclose any checklist you could not consult.
