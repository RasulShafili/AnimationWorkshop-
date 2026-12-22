# pipe: progress (2026-12-22)
Scratch output: longform25/pipeline/_scratch/ (never rankzero/out). Finished films are read only.

## Checklist (most valuable first)
- [x] 1a jobs helper: worker count from free RAM + cores, per-shot locks, atomic frames
- [x] 1b `fk stale` (parallel, several frames per shot)
- [x] 1c `fk render --shots X` = ONLY X, parallel per shot
- [x] 1d `fk qa` parallel shards, nonzero exit on hits
- [x] 1e `fk assemble` using available cores
- [x] 1f `fk master` + `fk sheet`
- [x] 1g `fk finish` = stale, render, qa, assemble, master
- [x] 1h tests for 1a-1g, before/after times
- [x] 2a continuity at cuts (height, side, carried item, presence)
- [x] 2b person twice, shoes over furniture, bubble/tail over face
- [x] 2c text outside panel, prop far from hand, effect outside radius
- [x] 2d empty first/last frame, frozen crowd plate, flat-cut effect base
- [x] 2e VISUAL_QA.md for what cannot be automated; REGISTRY.md codes
- [x] 3a whisper venv found automatically; SFX dir correct in the scaffold
- [x] 3b newfilm.sh on lib_anime by namespaced import
- [x] 3c `fk voice` (dry run by default, no paid call)
- [x] 4 SKILL sections + one-page runbook, AGENTS.md, pipe_REPORT.md

## Decisions
- Test bed = pipeline/out/t (gitignored): copy of rankzero + lib_anime snapshot, frames hard-linked. Running code against
  rankzero itself rewrites rankzero/out/sets_cache whenever lib_anime changes (it did once at 11:44, plates checked OK).
- jobs.py: one forked process per shot, no Pool (a Pool hangs when a worker is killed). ~390 MB per rankzero process.
- `stale` = full-size pixel compare, 4 frames per shot (first..last); passed shots are remembered in out/stale_ok.json.
- `render --shots X` changed meaning: ONLY X (before: X + everything that changed).
- New checks live in pipeline/filmkit/checks.py (called by motionqa.analyse); synthetic tests in ifn/test_motionqa.py (48/48).
- `fk qa --shots X` also draws the frame on the other side of each cut, so the cut checks work on single shots.
- assemble = 20 s pieces encoded side by side, cached in out/segments.
- Measured (4 workers, rankzero 16694 frames): stale 93-109 s; assemble 1500 frames 35 s → 19 s, again after a fix 6 s;
  master 36 s; sound mix 41 s. finish with nothing to do 135 s. Sound mix runs in its own process (memory).
- source hash counts only drawing code (render.NO_PICTURE), so editing QA/tools/audio does not restart the stale check.
- 3a/3b/3c work: skeleton (pipeline/filmkit/skeleton) on lib_anime through filmkit/lib.py (Scene) + chapters.py; QA clean, sheet looked at.
  Kokoro voice + whisper venv found automatically (2 lines, 26 s). [render] bubble_face = bubble on the side the speaker looks to.
- Scratch films deleted; pipeline/out/t (test copy) deleted at the end too.
- CUT_GONE only when the rest of the scene goes on (73 → 9 hits on rankzero).
- Tests: filmkit/test_filmkit.py (10 tests on throw-away films, 75-110 s, single test by name), ifn/test_motionqa.py (51 cases).
- FX_FLAT: register the COMPLETE effect (body + foot), not its body: rankzero fixed 0 hits, skirt removed 8 shots caught.
- render marks its own shots as verified for `stale`. All written; job done, see pipe_REPORT.md.
