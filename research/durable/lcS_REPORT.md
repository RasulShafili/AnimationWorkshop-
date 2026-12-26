# lcS handoff
Ready for lead integration. Changed longform25/lunchchef/audio_cfg.py, film.toml (score only), SOUND.md and research/durable/lcS.md plus this report.
Nine original notes, solo and group synth hum, cut and return, split phone reply. Word cues and holds use real global.json. No shot dependency for preview.

Three-line preview from repo root
```bash
ulimit -v 1500000
export OPENBLAS_NUM_THREADS=1 PYTHONPATH=longform25/pipeline
python3 -B -c 'from filmkit import film,audio; film.load("longform25/lunchchef"); import audio_cfg as a; m=audio.Mix(16); a.design(m,1123); print(m.cues)'
```
After shots, lead runs longform25/pipeline/fk longform25/lunchchef audio with full mix memory available.

Ran shell reads, Python -B with filmkit film.load, Mix/design and voice_clip, scipy Welch and ffmpeg ebur128=peak=true.
29 consecutive in-memory stereo renders up to 45 s each covering 1291.91 s. No WAVs left behind.
Added sound before ducking, window loudness −49.9 to −40.8 LUFS, max −18.3 dBTP.
Whole RMS dBFS VO −25.47, beds including score −47.31, effects −55.58, combined added sound −46.71.
Left channel power below 120 Hz / 120–4000 / above 4000 Hz was 37.1 / 61.6 / 1.4 percent.
All five holds sample-zero on added buses. VO retained. Verified filmkit bed lookup activates write hook.
Missing final picture sync, full fk audio, mastered measurements and human listening. No shots edited.
Check hum realism, chapter shutter alignment, steam timing, spoon transient, phone reply, train illusion and music levels. See SOUND.md.
