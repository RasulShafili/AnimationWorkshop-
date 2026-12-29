# wS ready for lead integration

Edited longform25/wrongkid/audio_cfg.py and only the score array of film.toml. Created SOUND.md there and research/durable/wS.md and wS_REPORT.md.
One original eight-note theme, 302 attacks including harmony, 248 word contacts, nine holds. Full piano and box arrangement replaces orchestral suggestions. Final voice timeline is 637.01 s.
From workspace root for an in-memory preview without speech

```bash
ulimit -v 1500000
export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1 PYTHONPATH=longform25/pipeline
python3 -B -c 'from filmkit import film,audio; film.load("longform25/wrongkid"); import audio_cfg as a; m=audio.Mix(6); a.design(m,a.at("c01_n5","picks")-2); print(sorted(m.cues))'
```

Ran shell file inspections, sed, Python -B alignment and shared sample checks, then Python Mix simulations in 20 s parts over all 92 voices. Verified hook registration and WAV lengths. Active RMS voice/bed/foley −22.53/−48.02/−48.01 dBFS with window resets. All nine holds digitally zero on both backing buses, including 28.78–29.18 before the lift.
No speaker playback, visual sync check, master or loudnorm test. Lead still needs full fk audio after shots. See SOUND.md for integration.
