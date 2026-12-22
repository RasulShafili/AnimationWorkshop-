# sound: progress (2026-12-22)
Files: sfx_library/_shared/**, longform25/pipeline/sound_index.py

## Checklist (most valuable first)
- [x] read rules, filmkit/audio.py, audio_cfg of island/rankzero/loser, all source sidecars
- [x] 0 measure every source file (level, peak, events)
- [x] 1 library build: `sound_index.py build` → _shared/lib/<name>/<name>_NN.wav + index.json
- [x] 2 search + cue table + automatic CUES/BED, read through on island/rankzero/loser (36-47 % of shots get a sound; the rest is mostly talk)
- [x] 3 music phrases per mood
- [x] 4 test table, missing list, report

## Decisions
- Layout = one folder per sound name, so filmkit can use it unchanged: sfx_dir = "../../sfx_library/_shared/lib".
- sfx_library/ and *.wav are git-ignored → the whole recipe (Freesound id, cut points, tags) lives in sound_index.py,
  which is committed; the library can be rebuilt from the originals or after a re-download by id.
- copypower has no audio yet (script only), nothing to take from it.
- Mislabelled sources found by metadata/spectrum: thunder/807391 = finger snap, metalcrash/232549 = coin machine, luck/splash/647381 =
  grasshoppers, street/473723 = kitchen, schoolyard/396529 = shipyard (hot), fairground/703657 = music with voices, kitchen/859767 = pour.
- Out: all glass, pour, gunshot, heart-monitor beep, music with voices, hot helicopter. No sidecar (buzzer.wav) → replaced by own synth.
- Repo-safe copy: _shared/pack/*.ogg (small), restorable with `sound_index.py unpack`; needs one `git add -f` by the lead.
- FOUND: footsteps were INAUDIBLE in the approved films (snowsteps -57…-59 LUFS, speech -17): 10 Hz rumble in the snow recording used up the
  RMS level. The library cuts rumble (hp) and sets gains by loudness (LUFS), not by RMS.
- Mix targets come from measured island/rankzero cues (median -33/-31 LUFS, 10–90 %: -39…-25), with speech at -17.
- Looked at both sheets. Fixed: harbour recording has a hum → waves bed is synthetic; storm bed had a hard edit; late onsets re-cut.
- "waves" 195877 at 12 s is a person jumping in, not a wave → splash_jump.
- Very dry transients (catch, kick) were near silent because filmkit caps a cue at -15 dBFS peak → short room tail + soft saturation.
- "red" stage = grade, not fire → soft wind; dog/cat/egg words give a sound only when they bark/meow/crack.
- DONE 2026-12-22. Report: sound_REPORT.md
