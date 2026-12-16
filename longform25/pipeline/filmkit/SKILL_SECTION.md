<!-- To append to .claude/skills/cartoon-longform/SKILL.md (the helper had no write permission for .claude/).
     Also change line 480 of the SKILL to start with: "1. (Old films only — new films use the **filmkit** section at the end.)" -->

## filmkit — the one shared film pipeline (2026-12-17, use for every new film)
`longform25/pipeline/filmkit/` replaces the per-film copies of timeline/render/audio/assemble/short/hdcore. A film folder
holds only `film.toml` + `lines.py`, cast, sets, shots modules, `audio_cfg.py` (CUES/BED/BED_FILE), `motionqa_cfg.py`,
`vo16/`, `out/`, `NOTES.md`. A bug fixed in filmkit is fixed for every film. Never copy filmkit files into a film.
```
longform25/pipeline/newfilm.sh <name>                 # skeleton (renders out of the box: blue HERO + friend in a room)
FK=longform25/pipeline/fk; F=longform25/<name>        # fk = python3 -m filmkit with the right path
$FK $F timeline fake|real                             # fake = estimated timing for building shots; real = whisper on vo16/
$FK $F render [--fake-ok] [--force] [--shots c03_n7 c05] [--dry-run] [--adopt]
$FK $F qa --changed                                   # motionqa only on the shots the last render changed (or: qa --shots …)
$FK $F audio ; $FK $F assemble                        # → out/audio.wav (-14 LUFS), out/final.mp4
$FK $F all                                            # render → qa --changed → audio → assemble
$FK $F frames 540 2780 --to /tmp/x [--png]            # single frames for spot checks (no keys touched)
--out DIR (any command)                               # other output folder (needs global.json/env.json there)
```
- **Incremental render** (no more `rm -rf out/frames`, no hand-written changed lists): per shot, key = sha1(all Shot fields +
  line timing/words + mouth envelope) + raw pixels of `key_samples` (default 5) quarter-size qa_preview frames first…last.
  `out/shotkeys.json` also stores a source hash of every `.py` next to any loaded film/engine module (film, ifn, assetlib,
  luck, …). Nothing edited → skip in < 1 s. Code edited → previews of all shots (hidden: 176 shots in 8 s) and only shots
  whose preview pixels or fields changed re-render; the list goes to `out/changed.txt` (`<id> <first>-<last>`), which
  `qa --changed` and strip QA read. A shot's key is saved only after all its frames are written (crash = re-render); frames
  past a shortened film's end are deleted. Limit: a change visible only between the sampled frames of a shot is missed —
  after such an edit use `--shots <id>` (or raise `key_samples`). `--adopt` once for a film rendered before filmkit
  (trusts complete frames on disk).
- **Shot module contract** (same as hdcore): `register(r)` with `r.cut(line_id, beats, cues=…)`, `play(c, shot, u, t, rigs)`
  filling `rigs[who] = rig dict` (head is needed for the speech bubble), optional `overlay`, `move`, `LANG`/`lang_tag`.
  Import `from filmkit.core import registry, speaking, FPS`. Sets module: `bake(stage) → PIL 2400×1350`.
- **film.toml**: `[modules]` names (+ `aliases` so legacy `import hdcore/timeline/render_hd` map to filmkit — old films
  only), `[timeline]` lead_in/gap/long_gap/long_gap_after/dialogue_hold/vo_dir, `[render]` bubble_right/key_samples/workers,
  `[audio]` sfx_dir/loudness/score phrases (`{first, last, notes}`, 0 = rest), `[short]` (parked). Defaults: `filmkit/film.py`.
- Proof (2026-12-17, hidden through `longform25/hidden/film.toml`): 8 frames from 8 shots md5-identical old hdcore vs
  filmkit (and to out/frames on disk); motionqa via filmkit = identical 26 hits; audio premaster + cues md5-identical;
  short audio identical. Editing one framing entry re-rendered exactly that shot (94 frames, 14 s).
- Self-test: `python3 longform25/pipeline/filmkit/test_filmkit.py` (~10 s) after any filmkit change.
