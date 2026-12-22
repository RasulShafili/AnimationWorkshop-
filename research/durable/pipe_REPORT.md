# pipe: report (2026-12-22)

## Ready
- **`fk finish`**: stale → render → QA → sound (if changed) → assemble → master checks. Stops at the first problem, exit 1.
- **Single steps**: `stale`, `render --shots X` (ONLY X), `qa` (parallel, exit 1 on hits), `assemble` (cached 20 s pieces),
  `master`, `sheet`, `voice`. Workers are chosen from free RAM; `FK_WORKERS` = upper limit. Workers die with the parent.
- **16 new QA checks** (`filmkit/checks.py`, called by Motion QA): cuts (level, size, side, person gone, item), extra twice,
  bubble over face, tail behind, feet off floor, standing on a prop, shoes on sofa, text outside, effect outside,
  cut-off effect, frozen crowd, empty first/last frame. Settings go in the film's `motionqa_cfg.py`.
- **New film**: `newfilm.sh` copies a small working film on lib_anime (own namespace, right sound folder).
- **Voice**: `fk voice` is a dry run. `--go` makes free Kokoro voices; ElevenLabs also needs `--paid-ok`. Whisper venv is found alone.
- **Texts**: runbook "From script to upload, alone" and filmkit section in the cartoon-longform SKILL; `pipeline/VISUAL_QA.md`
  (what must be looked at, with example frames); codes in `REGISTRY.md` (section C); `AGENTS.md`.

## How to use
    longform25/pipeline/newfilm.sh FILM   # new film that renders at once
    longform25/pipeline/fk longform25/FILM render --shots c03_n2_01
    longform25/pipeline/fk longform25/FILM finish

## Times (rankzero, 243 shots, 16694 frames, up to 4 workers)
| step | before | now |
|---|---|---|
| assemble 1500 frames | 35 s | 19 s; 6 s when repeated from cache |
| fix 2 shots | re-rendered everything that had changed | only those 147 frames, 43 s |
| stale, whole film | no command | @STALE@ (188 s while other helpers were busy) |
| Motion QA stride 4 | not measured | 234 s with 3 workers, machine busy |
| master checks | by hand | 36 s |
| sound mix | not measured | 41 s, bit-identical to the original |
| finish, nothing to do | no command | 135 s |

## Tests
- `test_filmkit.py` 10/10 (107 s), `test_motionqa.py` 51/51.
- `stale` on rankzero: 0 false alarms; a planted patch, wrong frame and missing frame were all caught.
- Planted in a copy: tornado skirt removed → 8 shots caught (0 before); frozen crowd → 4 of 4 caught (0 before).
- Runbook walked once on a fresh 6 s skeleton film: voice, timing, finish (39 s), sheet and package all ran.

## False alarms: read this
On finished rankzero the QA gave about 81 hits at the last full scoring. 29 are FEET_OFF_FLOOR, mostly people in the stand outside the
walk zone. I tightened CROWD_FROZEN (12 → 2) and SHOES afterwards, but did not repeat the full count. A new film must
fill `WALK`, and use `WAIVE` for hits checked by eye, or `finish` will stop at QA.

## Not verified
- ElevenLabs path: never called (paid).
- A full 9-minute new film through `finish`; `package` on a real film with the new assemble.
- How many of the real old rankzero mistakes the checks would find: the unfixed code no longer exists. Only planted and synthetic
  errors were tested. CUT_ITEM and FX_OUT have only synthetic tests.
- Loudness, lip timing and story still need a person to watch and listen.

## Missing
- No automatic check for: people sitting at tables, a prop vanishing from a table, power radius per person, text painted
  into a set plate. They are in VISUAL_QA.md.
- `timeline real` (whisper) fails under `ulimit -v` of 1.5 or 3 GB; run it in a normal shell (it uses about 0.8 GB).

## Side effect
At 11:44 my first test rewrote `longform25/rankzero/out/sets_cache` (its own cache, because lib_anime had changed). All plates
load; no source, frame, audio or video of a finished film was changed. Later tests used a copy.
