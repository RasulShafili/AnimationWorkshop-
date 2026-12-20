# loser — NOTES

Built on the shared filmkit pipeline (longform25/pipeline/filmkit, SKILL cartoon-longform "filmkit").
Film folder holds only: film.toml, lines.py, cast.py, sets.py, shots.py, audio_cfg.py, motionqa_cfg.py, vo16/, out/.

## Commands
    FK=longform25/pipeline/fk; F=longform25/loser
    $FK $F timeline fake            # draft timing before voices
    $FK $F render --fake-ok         # draft frames (incremental: only changed shots, out/changed.txt)
    $FK $F timeline real            # after vo16/<line id>.wav exist
    $FK $F render && $FK $F qa --changed && $FK $F audio && $FK $F assemble   # or: $FK $F all

## Facts / design choices

## Bugs found

## Build log
- 2026-12-20 Claude: script v1 (lines.py) 1,344 w ≈ 9:18, check_script 0 FAIL. Topic lane from Miko's martial-arts film, story fully ours (owner: keep our style, don't copy scenes; 'surprise me with scenes'). Rule: each loss x10, one win resets; counter = Rosie's orange calculator watch (NO bars over heads). Heart object = Mom's glass bird. Codex job research/cx_lo1 builds BODY BUILDS + cast + moves (lo_cast.py/lo_moves.py). ElevenLabs: 12.5k chars left, script ≈ 8.4k.
Codex: Local build-aware rig in lo_cast.py, world heights in metres at learnall scale. Separate K1–K3 proof renders in out/lo_qa. No story or shared engine edits.

## Build progress — Codex cast
- [ ] K1 Build rig
- [ ] K2 Cast and lineup
- [ ] K3 Moves and QA

## Hook questions — where each is answered
Hook v3 (Miko style, owner 2026-12-20): no spoken questions — the loops are the cold open and the prophecy.
| Q | asked | answered | % of film |
|---|---|---|---|
| Cold open: the punch 40 million watch — how did you get there? | `c01_n1` | `c07_n3` ("And that's how you got here.") | ~77 % |
| Granny cliffhanger: the one person who isn't impressed | `c03_n10` | `c04_n4` (same secret, strongest alive) | ~38 % |
| Prophecy: you might have to win, and winning costs everything | `c01_n5` | `c07_n12` (first win, ten million → one) | ~89 % |
