# bgS REPORT: sound and music for bodyguard
READY: longform25/bodyguard/audio_cfg.py, SOUND.md, [audio] score in film.toml (stays empty on purpose, tune lives in audio_cfg.py).

Use:
    longform25/pipeline/fk longform25/bodyguard audio
    cd longform25/bodyguard && OPENBLAS_NUM_THREADS=1 python3 audio_cfg.py          # after a new timeline: are all words there?
    OPENBLAS_NUM_THREADS=1 python3 audio_cfg.py 540 630                              # numbers of one part

## Checked by numbers
- 312 foley events, 256 notes, 10 silences; all words found in words.json; no event starts inside a silence.
- Active RMS, whole film: voice -22.5, bed -48.1, foley -48.1 dB. No line has the background closer than 15 dB to the voice.
- Mastered in two halves with the filmkit loudnorm: -14.1 / -14.2 LUFS, peak -1.6 dB. (Small edits came after this: the first three boots, the
  axe, c06_t2. The second half was mixed again without error, but LUFS was not measured again.)
- Silences: foley and bed fully zero. In the sinking lantern only the piano is left.
- The tune shares no run of four intervals with the THEME of another audio_cfg.py.

## Not verified
- Nobody has LISTENED to it. Timbre of the boot, the singing ice, the whip and the tuba is only known from spectra. Please listen to
  0:00-0:10, 6:10-6:16, 9:17-9:22, 10:13-10:46, 11:40-11:50, 13:20-13:30.
- `fk audio` on the full film was not run: shots are not finished, and the engine did not fit into my 1.5 GB limit (it needs more in one piece).
- Sounds sit on the spoken words, not on the pictures. When the shots are ready, run pipeline/synccheck.py on: BOOT c01_n1, flagpull c03_n6,
  CUP c05_n6, WHIP c07_n3, axedrop c07_n6, jump/PULL c07_n13. Correct with word:sound@seconds.

## Good to know
- `fk master` may report FAIL silence (limit .8 s) near 183, 306.5, 443.9 and 800 s: these are wanted (SOUND.md).
- The final tune plays in the last 60 s (your job text, as in believe and weakest). filmkit's older rule says no music there. To remove it: delete the SCORE row c08_n8.
- Last note is about 1.5 s before the end. If the last shot is held longer than total in global.json, room tone stops there too: extend finish().
- c06_t2 (Toby, "I heard your tummy") is 6 dB quieter than the other voices; I add 4 dB in the mix, the wav is untouched.

## Missing in the library
real boots on a floor, a real frozen lake, chair scrape: these are synthetic or made from other recordings.
- Of error_audit, REGISTRY, lib_anime NOTES, hv_LEAD and the SKILL I only searched the sound rules, I did not read them in full.
