# Snowford

From the workspace root, check a six-second lift window in memory without VO.

```bash
ulimit -v 1500000
export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1 PYTHONPATH=longform25/pipeline
python3 -B -c 'from filmkit import film,audio; film.load("longform25/wrongkid"); import audio_cfg as a; m=audio.Mix(6); a.design(m,a.at("c01_n5","picks")-2); print(sorted(m.cues))'
```

For the lead's full build after shot assembly, use `longform25/pipeline/fk longform25/wrongkid audio` with full mix memory available. Filmkit loads the empty shot tables and the Mix.write hook runs design once. Never write a manually designed preview through that hook. Empty notes arrays prevent a second stock score. The score rows specify the pickup word, phrase length, spacing and arrangement. Every pickup uses the final words array checked against global.json. CONTACTS uses a trailing digit for repeated words.

## The pair

D4 A4 F♯4 E4, B4 G4 A4 D4. A leap out and a leap back. Short box attacks in the kitchen and school, a single slow piano through the TV failure and stairs, then lower octaves and open fifths as the roof moves. The last three notes leave room air from “outside”. The requested piano and box palette replaces the plan's orchestral colors. No library music.

The anvil is a heavy slam at 54% speed filtered at 420 Hz. The home clock and room repeat on Monday. The little metal latch stays the same size at the rink. The walk and return use one floor sample panned in opposite directions with extra word contacts on the run. Both dives use the same double scuff and the same sweep on “slide”. The rink egg keeps the Day 1 onset over a slowed shell and low wood. Falling rows use quieter knocks, rumble and snow.

Nine speech-only holds cover both “Nothing happens” lines, the 400 ms before “picks”, the frame removal aftermath, the quiet before laughter, Walter's reveal, Grandma's admission, “If I go” and “Yes”. Voice timing stays fixed.

## Numeric check

All 92 WAV lengths checked against the real timeline. In 20 s windows through 637.01 s, apply filmkit's 10 Hz voice envelope, activity threshold .55 and bed/foley ducking .553/.40. Sum squared samples across active frames, averaging stereo channels. Active RMS in dBFS was −22.53 voice, −48.02 bed including music and −48.01 foley. Voice peak .829. Window boundaries reset the envelope. Both backing buses were zero throughout all nine holds. All 248 foley starts were outside them. No listening, final picture review or loudnorm render performed.
