# Last Place sound handoff

## Rebuild

From the workspace root, with the real timeline and local vo16 clips, run

    export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
    longform25/pipeline/fk longform25/lastplace audio

This writes the shared audio WAV and cue log. Leave assembly to the lead. The sound_index.py draft command still prints the generic guesses. Inspect audio_cfg.CUES through filmkit for the authored version. Actions resolve against the current registry on import. Recheck after action renames or Clock edits. The seven warm entries in film.toml cover Rosie's medal, Dot's aftermath, Omar training, the abandoned trolley, the medal on the table, its return and the survivors on the grass.

## Beds

| Place | Sound |
|---|---|
| Stopped time | Synthetic room_night at .013 of filmkit's first layer. No environmental sound or score during the hold. |
| School track | bed_wind_soft and distant bed_crowd_out by day, air alone at dusk |
| Hill, balcony, live square | bed_wind_soft |
| Street | bed_city, engine_run for the moving street before the freeze in failing |
| Arena, stand, pool, warehouse | room_hall with local audience, splash or fire cues only where pictured |
| Hospital, home hall, classroom, bank | room_day, no monitor tone |
| Cafeteria | room_day with bed_cafeteria at .105 of second layer |

Filmkit groups whole stages. Stages shared with mid-shot changes use a continuous quiet floor with timed ambience clips and 25 ms fades. Other changes use filmkit's 50 ms bed fades. The last square shot goes live at .45 s despite its stopped stage tag. The two short world flickers in failing briefly restore street sound. The repeated hush and spares actions have their stop accent on the preceding cut to prevent repeats. The warehouse flash is a memory within the hold.

## Intentional gaps

These shots have no spot effect. Voice, location tone and scheduled music can remain. Join each chapter and suffix with an underscore. Dialogue, reaction holds, clocks, hanging objects and silent inserts get space. The hospital monitor and frozen pigeon stay silent.

- c01  n2_01, n5_01, n5_02, n6_01
- c02  n1_02, c1_01, o1_01, n2_02, n4_01, n5_01, n6_01, n6_02, n7_03, n9_03, r1_01, b1_01, r2_01
- c03  n1_02, n1_03, o1_01, n6_01, n6_02, n9_01, n11_01
- c04  n2_02, n4_01, n4_03, n5_01, p1_01, n7b_01, n8_01, n8_02, n9_02
- c05  n1_01, n1_02, c1_01, o0_01, o1_01, b1_01, o2_01, n8_02
- c06  n6_01, n6_02, r1_01, b1_01, n7_01, n8_02, d1_01, n9_01, d2_01, n10_03
- c07  n1_02, n2_01, n4_03, n4_04, n5_03, n5_04, n6_01, n7_02, n7_03, n10_02, n11_01, n11_02, n13_01, n15_03, o1_01, c1_01
- c08  n1_03, n2_01, n4_01

## Checks and limitations

- Reviewed timeline, word times, shot code and sampled 30 fps frames at four points in selected action shots. No rendered midpoint available at last check for c07_b2_01, c07_n13_01 through 03, c07_n15_03 and c07_n16_02. Used source timing there. Footfalls follow .28 s run/jog and .23 s sprint half-cycles with exceptions for hops, holds and deceleration. Repeated actions share fractions sized for the shortest shot, so contact sync is approximate on longer repeats.
- Ran fk --help, sound_index.py draft longform25/lastplace and score warm, standalone import, registry checks and two in-memory filmkit.audio.main() passes with Mix.write replaced by measurement. No shared mix or final files written. All 217 shots resolved, 947 effect placements including timed beds. Checked library folders, decoded sounds, cue bounds and score intervals against both 60 s margins and holds. Final Python peak RSS 762588 KiB.
- Measured stereo RMS before ducking or mastering, excluding voices from the background. Active voice after filmkit peak trim was −21.54 dBFS using its activity threshold per shot. Loudest cue window including prior overlapping effects was −32.84 dBFS. Loudest sliding 400 ms of all nonvoice layers within any shot was −31.18 dBFS at roof landing, 9.64 dB below active speech. These are RMS comparisons, not sample peak limits.
- Duration-weighted normal versus stopped by stage was −38.35 versus −55.05 dBFS, a 16.70 dB drop. Splitting at the actual Clock changes gave −38.19 versus −56.43 dBFS, an 18.24 dB drop. Stage averages include the final pigeon release. Individual quiet shots vary.
- No listening pass or mastered loudness check. Verified source titles for beds and reviewed levels visually and numerically. The frozen tram in c02_tram makes no sound. The library has no dedicated tram, trolley, cap pistol or debris recording. The live tram uses vehicle motor, trolley uses rolling and creak, starter uses snap and party popper, roof uses strained metal, low rumble, heavy impacts and wood rattle. Fire uses the flame loop. The alarm is radio noise and a distant siren. No glass smash, pouring, beeps, ticks or coach whistles selected. Check the synthetic stop pair, repeating air clips, foley substitutes and soft steps by ear before release.
