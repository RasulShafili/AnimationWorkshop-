# heS handoff
Ready for lead integration. Changed longform25/healer/audio_cfg.py, film.toml score only, SOUND.md and research/durable/heS.md plus this report.
Real v4 alignment checked, 101 lines, 1359 words. No voice files changed.
From workspace root, repeat the in-memory check with these three lines.
    ulimit -v 1500000
    export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
    sed -n '/^ulimit /,/^PY$/p' longform25/healer/SOUND.md | bash
Ran Python -B Filmkit imports, source and score checks, then the documented mix test.
20 windows of up to 30 s each, all 571.96 s. Active speech RMS dBFS before loudnorm
voice −22.43, bed −48.12, foley −48.11. Sidechain resets at window edges.
257 foley events. All nine holds sample-checked at zero on added buses.
117 note attacks. Eight-note Giving loses notes at cost milestones. No music in c06.
c07_n12 relay starts at jumps. Stair recall follows each husband's word.
Filmkit loads design automatically on fk audio once shots are ready. Do not manually layer it.
SOUND.md lists timings and substitutions. Clean Omar voice, continuous surf, approximate yawn/snore/parrot.
No listening pass, picture sync, full fk audio render or mastered LUFS check. No shots edited.
