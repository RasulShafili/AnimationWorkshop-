# ekS handoff to Claude

Ready for filmkit import in longform25/enemyking/audio_cfg.py. SOUND.md has the contact table and mix notes.
Progress recorded in research/durable/ekS.md. No voice, timeline, config, shot or other film edits.

    cd longform25/enemyking
    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 FK_WORKERS=2
    ulimit -v 1500000; python3 audio_cfg.py 0 9999

Ran the numerical checker in thirds and the final complete 45-second block pass.
Ran python3 audio_cfg.py contacts, checked filmkit audio.data(), Mix.write hook, core.registry() and transient peaks.
332 foley events, 99 notes. Original piano plus B4 G4 C5 cloth motif, two notes on the ordinary attempt.
Active RMS dBFS on final VO −22.6, bed −48.0, foley −48.0.
All 11 holds have zero backing and a verified continuous silent section across all tracks. VO tails preserved.
No crowd, downloads, playback or media renders.

Missing picture verification. Selected c01/04/05/07 contacts compared with available shot code and actual registry cuts.
c02/03/06/08 were storyboard placements. Recheck contacts against completed animation before mastering.
No listening, final loudnorm or mux verification. Leave film.toml score empty.
