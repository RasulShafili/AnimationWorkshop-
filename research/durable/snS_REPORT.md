# Say No sound handoff

Local stereo master in longform25/sayno/out/audio.wav, 572.967 s, 48 kHz, 24 bit.
Changed audio_cfg.py and only the score list in film.toml. Keep generated WAV files local.
Run from the workspace root after shot or timing changes.

    cd longform25/sayno
    ulimit -v 1500000; export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1 MALLOC_ARENA_MAX=2
    ../pipeline/fk . audio && python3 audio_cfg.py

Audit columns are line, ID, active voice and background RMS before mastering, then mastered line RMS and sample peak in dBFS.
The ten detail rows show nonvoice power below 250 Hz, 250 Hz to 4 kHz and above 4 kHz, then twenty 100 ms RMS values.
The film-local write hook fades beds and effects around four holds and resumes the last two phrases beyond filmkit’s 60 s cutoff. Recheck if its 1.12 s beat or margins change.

## Cue map
- c01 · 16. Storm, surf hits, grip, crowd, pocket rattle, forced nod, nine backward pages. No score.
- c02 · 19. Milk, bus door, whistle, bag, writing, crisps, fish, chair, candle, lights. Score n6–7 and n8.
- c03 · 46. Nods, plate, bus pass, Pike, pizza deliveries, applause, Kevin, handshake, moped, erasing and lamp. Score n1–3, n5–6 and n10.
- c04 · 27. Steps, lock, coat, engine, catch, birds, push-ups, book drop, wet sleeve. No score.
- c05 · 16. Imagined Mia nod, team, seat, Rosie, door, crisps, Omar, vibrating phone, car, tide. Score n1 only.
- c06 · 24. Studio, town nods, lamp, claps, fire, wave, cardboard, page, dryer, tide, thunder. Sweet theme n3–8 with progressively longer rests.
- c07 · 41. Whistle, rowing, three forced replies, book hit, Rosie’s yes, scream, running, throw, motor, wave and heartbeat. Score n3 and o4 into c08_n1. No tok on Omar’s free yes.
- c08 · 16. Town, switch, blind, bag, tin, pizza, zoo, heartbeat, pen, birds, milk, book closing. Score continues into n1 and returns m2–n8.

## Verification
- Ran fk . audio twice, python3 audio_cfg.py, FFmpeg ebur128=peak=true and git diff --check. Final −14.0 LUFS, −1.6 dBTP, LRA 5.4 LU.
- All 113 lines active. Mastered line RMS −23.4 to −13.4 dBFS. Minimum active voice margin 16.6 dB on c06_n3 after reducing the wave under c06_n8. Active voice / bed with music / effects −21.93 / −48.12 / −50.14 dBFS.
- Checked locked words, 220 shots in registry, 205 logged placements, 48 recording categories with numeric sources and 16 selected rendered frames in an in-memory FFmpeg sheet.
- 33 wooden hits use the same 135 ms bamboo cut at nod time (+120 ms from mouth). Simultaneous nods share a hit. The team has three distinct times and the street has nine.
- Background nulls after c05_o1 (5.21 s), after c06_n8 (0.85 s), c07_n10 through the start of the scream shot (16.62 s), c07_n16 (5.41 s). All six full-mix gaps below −80 dBFS lasting at least 100 ms fall in these holds. After No there is 1.49 s of quiet.
- Reviewed spectra and curves for first tok, boxes, Omar, town, last wave before the pause, whistle, bonk, No, rescue and one wave. Loudest 100 ms of bonk −28 dBFS. No and one wave show silence behind the voice.

## Limits
- No human listening pass by me. Speaker balance, repeated wind, whistle distance, dry tok character and final encoded playback remain unverified. Some continuous movements have approximate accents.
- No native studio echo. Recorded air replaces room tone, wind and gulls cover the calm sea, rain/thunder and splash recordings cover storm surf. No synthetic wave or footstep loops.
- Snow steps stand in for running, net swish for rope, short gasps for exertion, paper rustle for writing, bike bell for deliveries, gulls for Kevin and wind for dryer. No convincing solo Mia giggle or song hum available. The phone is a recorded vibration. No pouring, glass, counter ticks or synthetic buzz.
