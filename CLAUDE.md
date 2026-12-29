# Animation Workshop

Long story videos for the YouTube channel `WhatIfVille`. `whatif.lab_daily` is the old Shorts/Reels name.
The owner writes in Azerbaijani; answer in Azerbaijani. Everything on screen in a video is English.

## Read first
- `memory/` holds the working rules agreed with the owner (a snapshot of the PC's Claude memory). Read `memory/MEMORY.md`
  and the files it lists before making a video. **They override `RULES.md`** where the two disagree
  (length, music, 3D style). When a rule changes, update the file in `memory/` too.
- `RULES.md` is the older channel rulebook: original topics only, English only, at most 5 hashtags, short captions.
- Each project has a `NOTES.md` with its facts, design choices and the bugs found while making it.

## Current formats
**Since 2026-12-08 the only format is the long YouTube story video in the IFNation style** — skill `story-longform`
("What If You…?", 9–11 min, planned long films 20–22 min; lib_anime cast with skin tones, Ben in the blue hoodie, round ball hands, bright clean 2D sets, speech bubbles,
no captions), built on the longform25 pipeline documented in `cartoon-longform`. No Shorts (`memory/no-shorts.md`).
The old Reel formats (2D pixel, 3D low-poly, sim, story-Shorts, Blender toon) are parked: their skills are in
`skills-off/`, their projects stay as they are.

Every video needs a new setting, palette and transition (`memory/vary-each-video.md`).

## Skills (in `.claude/skills`)
`topic-research` (pick a topic; `outliers.py --long`, then `tools/title_clones.py`), `thumbnail-style` (two per film),
`tools/captions` (parked Reel formats only), `story-longform` (house format: look, story recipe, shot language), `cartoon-longform` (engine, pipeline, QA, owner
error lists), `publish` (Buffer
posting, checks, long-form uploads), `reel-qc` (check every render), `kokoro-voice`, `real-sfx`, plus Remotion and three.js (three.js skills parked in `skills-off/` to save tokens; `git mv` them back into `.claude/skills` for a three.js job)
references. Run `reel-qc` and look at the contact sheet before showing or publishing anything.

## Token budget (owner's weekly limit, 2026-12-06)
Every call re-sends the whole session, so a big context is the main cost (past sessions hit 500–620K tokens).
- One session per phase (script → build → QA/fixes → package). Before ending a phase, write the state into the
  project's `NOTES.md`, then the owner runs `/clear` and the next phase starts by reading `NOTES.md`.
- Frame checks: one contact sheet (grid of frames, ≤1600 px wide) instead of many single frames; re-check only the
  shots that changed. Bulk frame QA (more than ~6 images) goes to a subagent that returns a text list of errors, so the
  images never enter the main session. QA standards stay the same.
- Quiet tool output: `| tail -20` on renders/installs, `ffmpeg -v error`, `grep`/`sed -n` a range instead of whole files.
- No long recaps in replies; the owner reads results, not summaries of what was done.

## Helpers
Every job file for a helper has a line `LEVEL: hard|normal|easy`. `tools/pick_agent.py` picks the helper from that and from the 5-hour and
weekly limits: enough quota for the job first, then the one with much left close to its reset. `python3 -I tools/pick_agent.py table` shows all.

## Setup on a new machine
Large and private files are not in the repo (see `.gitignore`):
- `node_modules`: projects share one install through symlinks. Run `npm install` in
  `output/work/liver-regeneration-70` (pixel projects) and `lowpoly/height-doubles` (3D projects), then recreate the
  `node_modules` symlink in the project you work on.
- Renders and audio (`*.mp4`, `*.wav`, `*.mp3`): rebuild with each project's `tools/build_*.py` and
  `npx remotion render`. 3D renders need `--gl=swangle` and are slow without a GPU.
- Kokoro voice model: download `kokoro-v1.0.onnx` and `voices-v1.0.bin` into `tools/kokoro/` (see `tools/kokoro/say.py`).

## Keeping this repo current
`tools/sync_github.sh` copies the working memory into `memory/`, commits whatever changed and pushes. On the PC, run it
at the end of every piece of work that changed a rule, a skill, a note or a project source (the owner asked for this
on 2026-11-10), and say in one line that the repo was updated.
On another device, commit and push your changes the normal way. The repo holds only what is needed to make a video;
old projects, renders and audio stay on the PC (see `.gitignore`).

## Publishing
`python3 share_video.py <topic-id> <video.mp4> <caption.txt> [services]` posts to YouTube, Instagram and TikTok (default all three; e.g. `tiktok` to add one platform later) through Buffer and records
the post in `memory_db.json`. It needs the Buffer token in `$BUFFER_TOKEN` or `.secrets/buffer_token`; the token is
never committed. **Publish only when the owner asks**, and leave at least 3 hours between posts.
