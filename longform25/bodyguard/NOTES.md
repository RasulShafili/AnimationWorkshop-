# bodyguard: NOTES

filmkit + lib_anime. Guide: "From script to upload, alone" in .claude/skills/cartoon-longform/SKILL.md.
Cast/moves: lib_anime/README_CAST.md. Sets: sets_lib.py. Effects/objects: README_FX.md. Sounds: sfx_library/_shared/README.md.

## Commands (from the repo root)
    FK=longform25/pipeline/fk; F=longform25/bodyguard
    $FK $F timeline fake && $FK $F render --fake-ok && $FK $F sheet     # draft before the voices; look at out/sheets
    $FK $F voice ; $FK $F voice --go ; $FK $F timeline real            # plan, make (free), align
    $FK $F finish                                                      # stale, render, qa, sound, video, checks

## Facts / design choices

## Bugs found
2026-12-31 night: topic chosen by numbers (scary/cold girl: 28 small-channel films, 46 % over 10k), not by AI taste. Critic was asked for logic holes only (bgcr_REPORT.md); 9 of 10 accepted.
Owner 01:02: "no more questions, I am asleep". Nothing goes to YouTube.

## Hook questions — where each is answered
| Q | asked | answered | % |
|---|---|---|---|
| Who hired her? | c01_n5 | `c05_n2` | 46 |
| Why only three words? | c03_n4 | `c05_n7` | 51 |
| Who wrote on the wall? | c02_n2 | `c06_n5` | 60 |
| What does she do with the axe? | c02_z2 | `c06_p2` | 65 |
| What was the red flag? | c03_n7 | `c06_n9` | 66 |
| Why do they run from the one who can save them? | c01_n6 | `c07_n4` | 73 |
- c07_n7: last sentence (as high as her elbow) silenced in vo16 on purpose, the picture shows him taller; the pause before 'I'm her bodyguard' is wanted. Full take: vo/c07_n7_full.wav

## Finished 2026-12-31 03:05
13:31, 260 shots, 312 effects, -14.1 LUFS. Package ~/Desktop/YouTube_uzun_videolar/bodyguard. Not uploaded.
`fk master` says FAIL for silences 183.0 / 306.5 / 373.2 / 443.8 / 800.3 s and still pictures 5453 / 10852 / 13289 / 15710 / 21249: all planned (storyboard HOLD, SOUND.md).
Reviewers found 35 points, all repaired: research/night_dec31/rvA-C.md. Nobody has LISTENED to the sound, only measured.
