# snB report: sayno chapters c03 + c04

## Ready
- `longform25/sayno/shots_c03.py`: all lines b1 to n10, 31 shots. `longform25/sayno/shots_c04.py`: all lines n1 to n9, 23 shots.
- Motion QA at stride 1: 0 hits left on every shot of both chapters, with the waivers listed below. QA was run in small groups, not once over both chapters together.
- Looked at: 4 frames of every shot, strips of neighbouring frames of the fast shots, then rendered frames of every shot.
- Rendered: all 54 shots into out/frames; `fk stale --shots c03 c04` afterwards: 0 stale, 0 missing.
- No file that I did not create was edited; no additions to sn_*.py were needed.

## How to use
```
FK_WORKERS=2 longform25/pipeline/fk longform25/sayno render --shots c03 c04 --workers 2
FK_WORKERS=1 longform25/pipeline/fk longform25/sayno qa --stride 1 --workers 1 --shots c04_n5
python3 research/durable/nlqA_tools/preview.py longform25/sayno /tmp/a.jpg 3 c04_n5_01:60,75,95
```

## Waivers (reason also in the file)
- c03_doorbell FEET_OFF_FLOOR: he runs in from outside the kitchen floor polygon.
- c03_first_tok HEAD_EDGE: the camera goes back and Ben comes into the picture (4 frames).
- c03_out_and_in, c04_drop, c04_sleeve TEXT_OUT: the turned box or book, same drawing as everywhere.
- c04_asleep EDGE_CUT: close on two faces, her legs are outside on purpose.
- c04_let_go HANDS_LOW: one frame, both hands are under her head.

## For the lead
- Bubbles are drawn after the page turn, so on a dialogue shot with a turn they float on the paper. `under_page()` in my two files fixes it; other chapters with a turn on a dialogue shot need the same.
- Pages turn c03_n10 to c04_n1 (one half in each file). There is no turn c02 to c03 and none c04 to c05.
- Team shirts all carry a 1 by default; use `outfit=shirt(n)` as in c03 when a team is on screen.
- The kit's TOK keeps overriding `look`; pass `yes=yes if t < yes + 1.15 else None` when she must look somewhere afterwards.
- Changed from the storyboard: c03_r1 is one shot (close, then back to the two hands); in c04_n5 a roll rolls away instead of the hat; c04_n6_02 is on the floor because 60 boxes fill the table.

## Weak shots, honestly
- c04_n2_01: the coat opens only a hand's width before the cut (1.7 s); her eyes look towards the hand, not clearly down at it.
- c04_n2_02: the street behind the fire engine stands still; only light on the glass, the steering and the shaking say "driving".
- c04_n4: half shut lids of the library slant inwards and look a little cross; own brows soften it.
- c04_n7_02: the pillow slides the last bit alone, his arms are too short to push it all the way.
- c04_n8_01: his hand covers part of the book's title.
- c04_n9: the last second is only the empty bin in the rain.
- c03_n4_01: one pizza box on a table, 1.6 s, the emptiest picture of the chapter.

## Not verified
- Not watched as a moving film with sound; no audio cues were written (`CUES` for tok, bell, book thud are missing).
- The cut c04_n9 to c05_n1 was not looked at.
