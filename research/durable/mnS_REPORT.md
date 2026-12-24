# Midnight sound handoff
Built longform25/midnight/out/audio.wav, 548.533 s, stereo 48 kHz 24-bit. Dialogue, beds and effects only.
Changed audio_cfg.py and only the film.toml score array. Checklist in research/durable/mnS.md.
Filmkit generated the large local WAVs plus audio_cues.json and audio_loudnorm.log. Source files under 4 MB.

    cd longform25/midnight
    ulimit -v 1500000; export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1 MALLOC_ARENA_MAX=2
    ../pipeline/fk . audio && python3 audio_cfg.py

## Missing score
Sound generated music-21s-14f40e4b59bb.wav. Sandbox DNS blocked retrieval and the approval request failed.
Recovery returned remote links only. No local WAV or continuation saved. No music in the master.
Eleven film.toml placements use empty note lists and clip names. audio_cfg reads that WAV from assets/ if available.
Provisional sections 0–6 s friendship, 6–13 s playful, 13–21 s rise. Phrase boundaries and four-note quality unverified.
Rebuild and measure again if the source becomes available or the cut changes.

## 142 effects and planned music
- c01 15 · spoon, cards, sock, LOCK, watch, paper, sleeve and seat. Friendship n4.
- c02 23 · playback, fabric, family, bell, LOCK, coin, box, rubber, milk, run and roll. Friendship n4, playful n8.
- c03 28 · wind, steps, LOCK, throw, sign, bin, bus, four puffs, till, sneeze, wings, chess, snacks, dog, poster. Playful n2 and n4, friendship o2.
- c04 18 · phone, paper, window, LOCK on why, cards, laugh, dog, roll. Rise n3.
- c05 8 · fabric, cheer, shutter, swipe, LOCK, box, two marker strokes. No music.
- c06 13 · clothes, phone, repeated doorbell, door shut, wind, buzz and two writing strokes. Friendship n4 on Hi.
- c07 23 · cards, shoes, chair, switch, cloth, clock jump, seven crowd pulses, three ticks, paper, ear, fall, laughter. Rise n12.
- c08 14 · breakfast, ear, tick, LOCK, buzz, plate, bonk, park, dog, fabric, ringback and pickup. Friendship o1 and b2.

## Checks
Ran fk . audio twice, python3 audio_cfg.py and FFmpeg ebur128=peak=true. Final −14.0 LUFS, −1.5 dBTP, 4.5 LU LRA.
Local +0.13 dB PCM trim follows loudnorm. Active voice / beds / effects −22.13 / −53.04 / −53.57 dBFS.
94 lines checked against words.json. Minimum active margin 21 dB on c02_r1. Line RMS −22.3 to −12.7 dBFS.
Verified all cue timestamps against the registry and export. Six LOCKs, identical source. No hit on UNPAIR.
Reviewed 20 sampled picture frames. Reviewed three-band spectra and 100 ms curves for LOCK, milk, snow, c05_o3,
day 20, switch, ticks, paper, hand and fall. All 17 premaster gaps below −80 dBFS >=100 ms inside intended holds.
c05_n3 through o3 keeps only LOCK. After n7 in c06 a 0.85 s break. At 408.65–411.70 only ticks behind dialogue.
Paper starts on n8 rain and trails into n9. Hall fades out for n11 and returns on laugh. Ear squeak before laugh.
Recorded wind as room air, metal creak as rubber, broom as marker, snow as puffs, splat as sputter, message as ringback.
Hall crowd drops after mic switch. Foreground voices unchanged. No added spoken words, glass or pouring cues.
No listening pass by me. Check recognition of substitutes, distance, crowd intelligibility, sync of secondary gestures and encoded playback.
