# bgS progress: sound + music for bodyguard
- [x] read models (believe, weakest, heavier), BIBLE, storyboard, AGENTS; error_audit, REGISTRY, lib_anime NOTES, hv_LEAD, SKILL only searched for sound rules
- [x] wait for out/global.json + out/words.json
- [x] audio_cfg.py: contacts, theme, ice, holds, rooms
- [x] test in parts < 1 min, by numbers
- [x] full mix check, film.toml score, SOUND.md
- [x] bgS_REPORT.md
## Decisions
- Model = believe/weakest (design inside Mix.write, everything bound to line id + word). Not shot-bound: shots are still being written by others.
- v1 of audio_cfg.py written (names and words checked against lines.py); times wait for words.json
- 312 foley events; levels -22.5 / -48.1 / -48.1. [audio] score stays [] (tune is in audio_cfg.py, as in believe/weakest).
- No stream recordings (sounds like pouring): water = one slow plop. c06_t2 voice +4 dB, the file is 6 dB too quiet.
- Tune also in the last 60 s (c08_n8 to the end), because the job says c08 plays it complete.
