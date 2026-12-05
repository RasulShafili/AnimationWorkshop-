# Animation Workshop

Short science videos for the channel `whatif.lab_daily` (Instagram, renamed from `pixel_fact.8bit` on 2026-11-11), YouTube and TikTok — all named `whatif.lab_daily` since 2026-11-11 (YouTube was "LiminalART" in Buffer).
The owner writes in Azerbaijani; answer in Azerbaijani. Everything on screen in a video is English.

## Read first
- `memory/` holds the working rules agreed with the owner (a snapshot of the PC's Claude memory). Read `memory/MEMORY.md`
  and the files it lists before making a video. **They override `RULES.md`** where the two disagree
  (length, music, 3D style). When a rule changes, update the file in `memory/` too.
- `RULES.md` is the older channel rulebook: original topics only, English only, at most 5 hashtags, short captions.
- Each project has a `NOTES.md` with its facts, design choices and the bugs found while making it.

## Current formats
1. **2D pixel, main format** (`memory/pixel-calm-music-format.md`): about 18 s, 270x480 canvas scaled 4x, a surprising
   shareable fact, "send this to X" ending, calm original music-box melody under the sound effects, no voice.
   Templates: `output/work/cat-no-sweet`, `output/work/dog-red-ball`.
2. **3D "what if"** (`memory/whatif-3d-format.md`, `memory/lowpoly-premium-style.md`): 30–35 s, smooth low-poly, never
   pixelated, Kokoro `am_fenrir` narration. Templates: `lowpoly/oxygen-doubled`, `lowpoly/testosterone-x2`.
   People are rigged CC0 models from `assets/characters`, never built from primitives.

Every video needs a new setting, palette and transition (`memory/vary-each-video.md`).

## Skills (in `.claude/skills`)
`topic-research` (pick a topic; run `outliers.py` first: Shorts that beat their channel's median many times),
`tools/captions` (word-by-word burned-in captions for every narrated line), `cartoon-longform` (8-min 16:9 animated
stories: recipe, shot design, engine, QA, upload), `sim-video` (real physics particle simulations), `publish` (Buffer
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

## Setup on a new machine
Large and private files are not in the repo (see `.gitignore`):
- `node_modules`: projects share one install through symlinks. Run `npm install` in
  `output/work/liver-regeneration-70` (pixel projects) and `lowpoly/height-doubles` (3D projects), then recreate the
  `node_modules` symlink in the project you work on.
- Renders and audio (`*.mp4`, `*.wav`, `*.mp3`): rebuild with each project's `tools/build_*.py` and
  `npx remotion render`. 3D renders need `--gl=swangle` and are slow without a GPU.
- Kokoro voice model: download `kokoro-v1.0.onnx` and `voices-v1.0.bin` into `tools/kokoro/` (see `tools/kokoro/say.py`).
- `.claude/skills/sprite-forge`: `git clone https://github.com/isabellagreco1997/sprite-forge .claude/skills/sprite-forge`.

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
