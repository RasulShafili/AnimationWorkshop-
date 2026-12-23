# Heavier sound handoff
Local 597.033 s stereo master at longform25/heavier/out/audio.wav (48 kHz, 24-bit).
Edited audio_cfg.py and only the score array of film.toml. Progress in research/durable/hvS.md.
The generated WAVs are large local build outputs. Keep them out of source control.

    cd longform25/heavier
    ulimit -v 1500000; export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1 MALLOC_ARENA_MAX=2
    ../pipeline/fk . audio && python3 audio_cfg.py

## Cue map
- c01 · 15. Studs, rope, bite, iron, ear, wind, split, chair taps. No score.
- c02 · 23. Bags, keys, cello case, book, yard engine, fridge, goose photo, rollers, plate, post, pocket, ×2, crack. Score n5–6 and n7.
- c03 · 39. Scale, graphite, ×5, needle, two taps, lockers, hoodie, ×20, storm, doors, van stop, ×50, zoo. Plucks n1–2, n4–5, n8–9, n12.
- c04 · 28. Rope, sandwich, ×100, sneeze, hedge, cheers, snap, ambulance, stairs, beam, latch. Score n1–2.
- c05 · 11. Gate, snow, notebook, pocket, paper. Score n1 only. Recalled words get no hits.
- c06 · 27. Bus, note, running boards, windows, distant horns, wave, hook, iron fall, loose cable. No score.
- c07 · 41. Catch, seat, twang, splits, two slaps, Omar runs, grips, heartbeat, snow slide, arrest, haul, dock, door, plate, hug. Rising n9–10, warm n16–17.
- c08 · 25. Hook and scale, writing, cello case, rope, sandwich and hedge, phone, bags, Mom, crack, chairs, grip. Score n1–4 and n5–9 with rests around Mom.
- Includes 19 sweeps from hv_kit. Twelve score phrases span 67.94–590.30 s with rests and gaps. Closing phrases resume beyond filmkit's 60 s cutoff.
- Six hit_soft cues use the same 57 Hz-dominant recording on first fine or slept. Mom gets 55% gain. Location beds overlap 360 ms.

## Verification
- Ran fk . audio twice, python3 audio_cfg.py, FFmpeg ebur128=peak=true and git diff --check. Final WAV −14.0 LUFS, −1.5 dBTP, LRA 5.6 LU.
- The loudnorm log is before a +0.11 dB PCM trim in the film-local write hook. Remeasure the WAV after VO changes.
- 106 active lines, mastered line RMS −22.7 to −13.3 dBFS. Minimum active voice margin 18.1 dB on c03_b1. Active voice / beds with music / effects −21.69 / −48.72 / −50.33 dBFS.
- Verified words.json, 227 shots, 209 cue placements in audio_cues.json and 45 recorded categories. Compared 16 rendered frames in a single in-memory JPEG. Tested all 12 location combinations at transitions.
- Background nulls after the snap through Omar (5.52 s), letter (11.09 s), breath through No (3.61 s), gorge (6.13 s), cable cars (2.20 s). All nine full-mix gaps below −80 dBFS lasting 100 ms or more lie inside these holds.
- Reviewed three-band spectra and 100 ms background curves for first thunk, duck walk, van, snap, letter, hook, platform split, snow slide, cable cars and Mom. Snap reaches −44 dBFS over 100 ms then null. First thunk −37, Mom −41.
- Audit prints each line's active voice and background RMS, mastered RMS and sample peak. Detail rows show bands below 250 Hz, 250–4000 Hz and above 4 kHz, followed by twenty 100 ms levels.

## Limits
- No human listening pass by me. Tonality, repeated steps, distance of crowds and horns, speaker translation and encoded video playback still need ears.
- Dry finger snap for pencil, creaks and net for rope, short metal ring for twang, ice for wood, layered snow for a hundred shoes, horns for alarms, recorded wind for indoor air. Continuous gestures have approximate accents.
- No isolated cello pluck, goose/trumpet, individual giggles or added voice echoes. No glass taps, pouring or clock ticks. Rebuild after picture or word changes.
