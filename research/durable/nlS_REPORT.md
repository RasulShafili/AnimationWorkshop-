# Nolook sound handoff

Ready in longform25/nolook/out/audio.wav, 568.20 s, stereo 48 kHz 24 bit. Keep generated WAVs local.
Changed audio_cfg.py and only the score array in film.toml. Progress in research/durable/nlS.md.
Rebuild and measure from the repo root in a fresh shell.

    cd longform25/nolook
    ulimit -v 1500000; export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1 MALLOC_ARENA_MAX=2
    ../pipeline/fk . audio && python3 audio_cfg.py

The audit checks words, cue timestamps and length. Each line prints ID, active voice and background RMS before mastering, then mastered full-line RMS and sample peak in dBFS.
The ten named rows give 0–250, 250–4000 and 4000+ Hz band levels followed by 20 consecutive 100 ms RMS values, all nonvoice, from shot start. −120 is the display floor.
Use out/audio_cues.json for every spot time in seconds. Beds and score are separate. The first fk build passed. After timing refinements the second exited 143 during mastering. I reran filmkit.audio.loudnorm on the updated premaster and verified the resulting WAV.

## Placement by chapter
- c01 · 12 spots. Tower silk, audience gasp, heartbeat, lift, peek, cake, laughs, mic grip, dawn birds. No score.
- c02 · 32. Curtains, fall, garden, people/lens/cat, dog, desk, classroom, flag, flapping, spoons, swing. Score n7–8 and n9.
- c03 · 31. Lights, ridge, train, cloud, kite, tile, clock repair, cat, hedge, bell, biscuit, shirts, kit, umbrellas, vacuum, stool, mop, ladder. Score n1–3.
- c04 · 21. Hammer blows, slide, catch, air, camera, live viewer, landing, rewind, pencil and footsteps. Score n2–a1 and n7–8.
- c05 · 17. Mask, hall murmur, lift, Max, piano, sheet music, laughter, flaps. Score n1 and n4–5.
- c06 · 12. Flaps, page, steps, microphone, applause, pudding, burners and rope. Rain continues indoors at reduced level. Score n2–b1 and r1–n6.
- c07 · 40. Torn balloon, grip, ladder, thread, mic, ridicule, confession, switches, face plant, umbrella, ascent, drop, mask and catch. Score n16 with bass harmony.
- c08 · 26. Sleeves, flapping wave, playback wind, plate, nine bells, cat, mask, flight and final eye. Score n6–7 ends before the last five seconds.

## Checks
- 213 shot intervals match out/changed.txt. 1,400 words match out/words.json. 191 placements match the rendered log. 44 source categories have numeric recording IDs. All 13 eye accents use the same 155 ms brass cut from 353233.
- Reviewed shot functions and 12 available frames via an in-memory FFmpeg JPG sheet. Checked timing against word and movement cues. Some continuous movements have approximate accents.
- Independent FFmpeg ebur128=peak=true measured −14.1 LUFS, −1.6 dBTP and 4.9 LU range. All 99 lines have active speech. Mastered line RMS spans −23.0 to −14.1 dBFS. Narrowest active voice margin was 16.4 dB on c05_n7.
- Premaster active RMS voice / beds including music / spots was −22.35 / −51.22 / −50.68 dBFS. Only gaps below −80 dBFS for 100 ms or longer occurred at 340.85–341.03, 465.22–466.07 and 506.50–507.36.
- Nonvoice nulls throughout c06_n3, c07_n9 and c07_n15. Reviewed spectra and curves for canvas, big umbrella, Max eye, piano, lie aftermath, silent crowd, face plant, release, catch and departure. Strongest 100 ms piano −28, catch −32, Max eye −38 dBFS.

## Limits
- No listening pass by me. Check brass dryness, piano attack, crowd distance, repeated wind, clock bells and the balance over speakers. Full rendered playback and encoded video unverified.
- No native mic echo. No synth buzz, counter ticks, feedback squeals, pouring or glass. No convincing library baby coo, owl, purr, single giggle or distant band. Left space there.
- Recorded air doubles as room tone, net swishes as fabric, soft impacts as stage steps, motor as train/vacuum and pigeon wings plus staff swing as umbrella. Piano is the library crash recording.
- Filmkit normally excludes the last minute. A film-guarded in-memory Mix.write wrapper shapes beds and plays the last two entries via Mix.score before stock ducking. Shared files untouched. Fixed 1.12 s beat, varied rests and register. Recheck this adapter if filmkit changes its margins or write order.
