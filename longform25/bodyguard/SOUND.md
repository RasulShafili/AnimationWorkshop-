# SOUND bodyguard (audio_cfg.py)
Everything hangs on a line id + spoken word from out/words.json. No shot names, so recutting shots changes nothing. After a new `timeline real`: run the check.

    cd longform25/bodyguard
    OPENBLAS_NUM_THREADS=1 python3 audio_cfg.py            # do all words exist? counts
    OPENBLAS_NUM_THREADS=1 python3 audio_cfg.py 540 630    # numbers of one part, writes nothing (0 9999 = film, 6 s)

## Change something
- CONTACTS `07_n6 drops:axedrop@-.08` = line, word:sound, seconds after the word. `up2` = the second "up". Whisper wrote "40" in c08_n4.
- FX = library file, speed %, low-pass Hz, seconds, level. MADE = built sounds. SCORE = tune. ROOMS = air, from that line on. holds() = silences.
- VOICE, ROOM, TUNE, FOLEY = one knob for each bus. QUIET = gain for one voice line (c06_t2 only).

## Ideas
- BOOT: Greta's step, one sound for the whole film: first sound in c01, on snow with a little crunch, in c08_n9 it comes back as a friend.
- Tune in G major: E B A = three words. The fourth note, G, is home. Only three notes until c07.
  c05_g1: a note on "I", "thought", "we"; none on "were". c07_n8: one, two, three. c07_g3: the fourth note on her speech, all 16 notes.
  c08_n4 and c08_n8: complete again; the last one ends with the film.
- Ice: SING (deep, long) = good ice: c03_n5, c06_p2, c06_n9, c07_g3, c08_n1. WHIP = bad ice, once: c07_n3. Creak when he pulls the flag: c03_n6 "take".
- c05_n3 laughter: two short low laughs, -44 dB.

## Silences (only the voice)
before c01_g1 | after c03_n7 | after c04_n8 | c05_n5 "fourth" to c05_g1 | after c05_g1 to "breaks" | c06_n4 | c07_n3 up to "whip" | before c07_g3 | after c08_b1
+ c07_n13 "lantern" to c07_n14: only single piano notes.
`fk master` may stop with FAIL silence (limit .8 s): 183, 306.5, 443.9, 800 s are wanted. Compare with holds().
