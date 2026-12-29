# tS | Ten Seconds sound

Ready for lead integration. Changed tensec/audio_cfg.py and only the audio score
in tensec/film.toml. Added tensec/SOUND.md and research/durable/tS.md plus this report.

From workspace root, inspect the wheel, midnight bell and second activation.

ulimit -v 1500000
export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1 PYTHONPATH=longform25/pipeline
python3 -B -c 'from filmkit import film,audio; film.load("longform25/tensec"); import audio_cfg as a; m=audio.Mix(10); a.design(m,a.at("c07_n9")); print(sorted(m.cues))'

Ran the above and the full numerical check embedded in SOUND.md via
python3 -B /tmp/tensec_ts_check.py. 20 s blocks, no media output.
99 VO lengths and word groups match. 249 effects, 274 notes, 11 holds.
Voice / music+air / foley active RMS −22.48 / −48.00 / −48.03 dBFS.
Air-only worst sustained peak +5.14 dB, sub-90 Hz power −64.98 dB relative.
First clap at .400 s to keep the full gap, about 35 ms after estimated contact.
Skipped hums, ticks and buzzes per owner. No new recorded voices.
No audition, final picture contact check or mastered audio file. Lead should
check the opening, four failed contacts and wheel exits against locked shots.
No shot or cast edits. Motion QA and image sheets outside audio scope.
