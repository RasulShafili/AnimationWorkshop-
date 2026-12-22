# nlC report: chapters c05 and c06 of longform25/nolook
## Ready
- `shots_c05.py`: 28 shots, every line of chapter 5. `shots_c06.py`: 29 shots, every line of chapter 6. No nl_*.py file was changed.
- Real `fk . qa --shots` (stride 2, all chapters loaded): 0 hits on my 57 shots.
- Stride 1 with my own tool: 0 hits on every shot after its fixes.
- Looked at: 4 frames of every shot (c06_r1 and c06_n7_02: 2-3 frames); strips of 8 neighbouring frames for 12 fast shots.
## How to use
    cd longform25/nolook && export PYTHONPATH=../pipeline FK_WORKERS=1
    python3 -m filmkit . qa --shots c06_n8_03 c06_n10_02        # full shot ids
    bash ../../research/durable/nlC_run.sh look /tmp/a.jpg -n 4 -w 390 c06_n4   # sheet, prefixes allowed (c05_n1_ not c05_n1)
- The preview tool writes to /tmp/nlc (out/ has symlinks to the film's out/). After a reboot that folder is gone: see the top of nlC_run.py.
- Times come from `cue(shot, "words", fallback)`. After new voices run qa and a sheet again.
## For the lead to fix (not my file)
- Cut c06_n10_02 -> c07_n1_01: one S3 hit left, CUT_GONE: X72 (c07_gone) stands there after the cut but not before.
  Either let him run in from the side in c07_gone or waive it. The basket height matches now (.45 m on both sides of the cut).
## Waivers (reason beside each, WAIVE in both files)
- c05: stage and back wall have no walk zone; Max walks towards the camera; camera pushes that leave a head on purpose; knee and shoe inserts; the mask held away.
- c06: ELBOW for the mocking flap; stage steps; pushes to Max and to the shoes; "the next night" jump.
## Not verified
- No sound, no rendered video, no real playback speed: only still frames and strips.
- Final voices: the 40 % longer/shorter rule was not tested with other timings. It did survive one timeline change (c06_b1 1.9 -> 3.5 s).
- No strips for c05_n5_02 (aerial), c05_n9_02, c06_n5_01/02.
- Watcher rule: checked by nl_kit and by eye in my shots; Rosie on the stage has shut eyes until the crash.
## Weak shots, honestly
- c05_n7_01/02 piano: the fall is short; lying Ben is stiff, his head hangs over the edge of the lid.
- c05_n6_03 eye: first .3 s still show Max with shut eyes, then a hard jump to the big eye.
- c05_n10_02: Rosie enters over the lockers on the right (there is no door there).
- c05_n5_03: close-up in front of plain curtain, the left third is empty.
- c06_n8_01: about 38 balloons, some partly hidden, not a counted forty. Three hang close together above the stage.
- c06_n8_03: the burner flame is large and close above Rosie's head (set drawing, m = 180 px).
- c06_n9_02: a pillow with a dent and one needle; only works if the viewer remembers c06_n5_03.
- c06_n5_02: Omar's open mouth is small; the breath reads mostly through the eyes.
- c06_n4_02: the puddings drop in from above, the dinner lady's hand does not hold them.
- c06_b1: the speech bubble's tail crosses the microphone head.
## Missing
- Nothing from the storyboard. No render, audio, assemble or package (as ordered). No commit.
