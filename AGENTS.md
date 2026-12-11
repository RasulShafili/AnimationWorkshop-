# AGENTS.md — rules for Codex in this workspace

You are a helper. Claude Code is the lead on every video: it writes the story, decides the look and checks your
work before the owner sees it. Do only the task you are given, and stay inside the folder it names.

## Channel and format
- Channel `whatif.lab_daily`. Everything shown on screen is in English.
- The only format is a long 16:9 YouTube story video, "What If You…?", in the IFNation look. The full spec is in
  `.claude/skills/story-longform/SKILL.md`. Pipeline, QA and the owner's error lists are in
  `.claude/skills/cartoon-longform/SKILL.md`. Read the parts that matter for your task.
- Drawing engine: `longform25/ifn/ifnlib.py` (characters, bubbles, power disc). Lean film engine: copy
  `longform25/grandma/gcore.py` + `gprops.py`.

## Look rules you must keep
- Characters: glossy black ball head, face drawn in white, pink blush, hoodie, navy trousers, white sneakers.
  The hero always wears the BLUE hoodie, and nobody else wears blue. Skin tones are mixed, never near-black.
- ifnlib arm signs: to raise or point an arm outward, `la` upper is NEGATIVE and `ra` upper is POSITIVE.
- Anyone who is sitting needs a real chair or bed under them. Nothing floats. No limbs drawn twice.
  Real-world scale. No empty backgrounds.
- No captions, stat panels or title cards. All text lives inside the world (speech bubbles, screens, paper, signs).
- The camera always moves slightly (push-in 2–4 %/s or a lateral drift).

## Working rules
- Never edit another film's folder, `memory/`, `.claude/`, or files you were not told to change.
- Never publish, post, push to git or delete renders.
- Keep command output short (`| tail -20`, `ffmpeg -v error`).
- When you finish, report in plain text: the files you changed or created, the commands you ran, what you checked
  yourself, and anything you are unsure about. Do not claim something works unless you ran it.

## Owner error list (2026-12-10) — check before finishing any cast/shot job
- GLASSES: sit ON the black head ball at eye level, a lens ring around each eye, bridge between them, arms to the head sides;
  they follow the face turn (eyes slide → glasses slide with them), scale with the head, never float, offset or hide the pupils.
  Check every glasses wearer in a close-up AND a wide.
- ANIMAL TAILS (and ears/legs): attached to the body, move with it, never detached, floating or drawn through the body.

- POSES: never both hands together low in front of the body (groin height), least of all moving — reads obscene (owner 2026-12-10). Shy = hands at chest. autoqa HANDS_LOW must be clean.
- ELBOWS (owner 2026-12-11): check every arm pose on BOTH facings (d=+1 and d=-1) large; never an elbow bent forward
  (toward the face) or pointing up with the hand below the head. autoqa ELBOW must be clean. Don't pass `elbow=` unless
  auto is visibly wrong — the rig drops forward-bending explicit signs anyway.
