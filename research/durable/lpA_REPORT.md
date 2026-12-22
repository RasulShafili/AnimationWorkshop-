# lpA report: lastplace c01 + c02 (2026-12-22)

## Ready
- `longform25/lastplace/shots_c01.py`: 15 shots (frames 0-1236). `shots_c02.py`: 29 shots (frames 1237-3668).
- All 44 are rendered in `out/frames`. 4 frames of every shot were looked at beside its line (`out/sheets/c01_*.jpg`, `c02_*.jpg`); shots changed after that were looked at again.
- Motion QA, every frame (stride 1): 0 open hits in both chapters, after waivers with a reason (see below). Run in batches of shots, so cuts between two batches (e.g. c02_n4 -> c02_n5) were only looked at on the sheets.
- Freshness: `fk stale` found 0 of 44 shots out of date and no missing frames (2 frames per shot compared).
- No audio, no assemble, no package was run (as the job says).

## How to use
```
cd longform25/lastplace
FK_WORKERS=3 ../pipeline/fk . render --no-overview --shots c01_n3_03        # name single shots: a chapter name renders all of it again
python3 ../../research/durable/lpA_stills.py /tmp/x.jpg c01_n3_03:0,.8,2.6  # stills without rendering
```

## Changes outside my two files (additive, logged in the film's NOTES.md)
- `lp_kit.py`: `Frame.__exit__` no longer loads every layer a second time (memory, speed); the medal is hidden in back views.
- `lp_sets_arena.py`: the scoreboard says BEN "2 m" (was "0 m"), as the lead's note asked.

## Different from the storyboard, on purpose
- c01_n6: Ben's eyes first, then the hand, so the hand comes on "somebody moves".
- c01_n7 is two shots: Ben 2 m after the start, then the boy with one shoe crosses the line.
- c02_n6: Ben wears a blue, then a yellow T-shirt; the line asks for it. The only shots where he is not in blue.
- c02_n10 has a first beat more: Dad runs out to the siren.

## Motion QA waivers
They stand in `WAIVE` of both chapter files with the reason. Each was looked at on frames or stills. Most are limits of the checker:
track lanes go on past the set's walk zone, carries have their own gait, people run in from the edge, the tram driver stands in the tram.
A waiver covers the whole shot for that check, so a NEW error of the same kind in that shot would stay silent.

## Weak shots, honestly
- c01_n1_02: Ben is very small at the start; the camera now pushes in on him.
- c01_n4_02: half of the crowd stands crooked, half in neat pairs (the clue). Hard to read without knowing it.
- c01_n4_01: Ben is not in the picture for the first moments; the woman stays in a stiff sitting pose when set down.
- c01_n7_01: plain, he only walks slowly.
- c02_n5_03: the seven runners far away are seen from behind but their legs move like side runners. Ben's bend looks more sideways than forward.
- c02_n9_02: the cardboard medal is not drawn during the hug (the pair move has no medal), so it goes away at the cut into the hug.
- c02_n10_03: Dad is already in the doorway when the door opens; he does not walk far.
- c02_b1, c02_r2: only track behind the speakers.

## Not verified
- Never watched as a moving film with sound. Timing was checked against words.json and on frames only.
- The cut c02 -> c03 was looked at on two frames only.
- `lp_kit.py` is shared: I did not re-check the other chapters after my two changes there.

## Missing
- Nothing from the storyboard rows of c01 and c02.
