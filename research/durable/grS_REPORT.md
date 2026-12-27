# grS handoff
Ready for picture integration. Changed longform25/gullrock/audio_cfg.py, SOUND.md and only the [audio] score block in film.toml. Progress in research/durable/grS.md. No VO or timing edits.

Review 212 from workspace root
```bash
ulimit -v 1500000
export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1 PYTHONPATH=longform25/pipeline
python3 -B -c 'from filmkit import film,audio; film.load("longform25/gullrock"); import audio_cfg as a; m=audio.Mix(12); a.design(m,1216); print(sorted(m.cues))'
```

Ran Python filmkit window renders in RAM, cue checks, active RMS, peaks and FFT (full command in SOUND.md), plus git diff --check on film.toml.
58 windows of at most 24 s across 1370.198 s. 464 foley events including 23 identical click samples aligned to words.json. 36 score notes. All 11 holds zero on both added buses. VO untouched.
Ducked active RMS dBFS voice -22.38, beds -47.98, foley -47.99. Sample peaks -1.62, -22.18, -16.99, combined -1.62 before loudnorm.
Left channel FFT energy percentages below 152 Hz / to 1.5 kHz / to 6 kHz / above
Voice 16/69/14/2, beds 18/69/12/0.34, foley 21/52/25/1.29 (rounded).
212 gets .48 s before silence. One press on thirteen. No click on badge numbers. C13 slide has no catch.
Missing final picture sync, human audition, full fk audio WAV and loudnorm checks. No cast or shot changes.
Hear click clarity, opening and closing music, gull distance, pedal and bar squeaks, rain repeats, wall impact, crank, scarf, pan, sponge and clock substitutes. Match chapter slides and contacts once cuts exist.
