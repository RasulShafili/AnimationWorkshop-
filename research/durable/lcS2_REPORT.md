# Lunchchef picture sound | lcS2

Source ready. The systemd build is blocked. The existing audio.wav does not verify these changes.
Edited longform25/lunchchef/audio_cfg.py, film.toml (score rows only), SOUND.md, research/durable/lcS2.md and this report.
Three-line preview from the workspace root

    ulimit -v 1500000
    export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1 PYTHONPATH=longform25/pipeline
    python3 -B -c 'from filmkit import film,audio; film.load("longform25/lunchchef"); import audio_cfg as a; m=audio.Mix(12); a.design(m,974); print(sorted(m.cues))'

Build attempted with systemd-run --user --scope -p MemoryMax=2300M longform25/pipeline/fk longform25/lunchchef audio
Sandbox refused the user bus. Automatic approval failed for the scoped command outside the sandbox.
No assemble or master started. Missing full fk write, loudnorm result and listening pass.

Checked shots, storyboard, selected rendered frames and changed.txt frame ranges. One saved c02 sheet showed missing frames, so used frames directly.
Verified global word triples equal out/words.json. Shutters at chapter starts 2–10 and 13 only.
Plucked theme variations 10.56 / 11.11 / 12.43 s. Four warm statements c13_n6–n10. Music spans 72.97–1286.67 with gaps.
No score c06–08. All five holds sample-zero on both added buses. Voice stays intact.
One spoon wave. No liquid, electronic confirmation or comedy sounds. Doorbell stays untouched.
Glass, breath, wings, train and mic squeak use processed substitutes. Check by ear alongside the hum and last chord.
Some contacts are inferred from cuts or held poses. No claim of individual audiovisual playback review.

Ran python3 -B using filmkit core.registry, voice_clip, Mix and design in consecutive windows up to 24 s.
Reproduced filmkit sidechain with continuous filter state, active threshold .55. Voice peak .859 so gain stays unity.
Streamed stereo premaster to ffmpeg ebur128=peak=true. Integrated −21.5 LUFS, LRA 5 LU, peak −1.3 dBTP.
Ran git diff --check on assigned film files. No errors.
Counts by cue start. Beds count loop blocks, notes count individual voices. 727 entries including 457 foley events.
Active RMS dBFS under speech, before loudnorm.

Chapter  Spots Rail Beds Notes    Voice    Bed    Foley
c01        25    0    6     0    -23.03 -49.10  -47.60
c02        34    0    7    23    -22.56 -48.04  -48.06
c03        52    0   10    22    -22.09 -48.32  -47.95
c04        40    0   12    18    -22.83 -47.83  -48.27
c05        25    0   12     4    -22.61 -49.22  -49.35
c06        21    0    8     0    -23.03 -50.11  -47.79
c07        26    0   10     0    -22.43 -48.50  -48.78
c08        25    0   11     0    -23.30 -48.55  -49.04
c09        19    0    7     1    -23.21 -50.18  -49.59
c10        43    0   13     0    -22.53 -47.69  -46.92
c11        41    0   13     9    -23.13 -47.31  -50.61
c12        23   38   11     9    -21.59 -46.48  -47.55
c13        35   10   11    53    -22.89 -47.36  -47.55
Total     409   48  131   139    -22.67 -48.19  -48.31
