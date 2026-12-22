# nlB report: chapters c03 and c04 of longform25/nolook

## Ready
- `nolook/shots_c03.py` (all lines n1-n12, m1) and `nolook/shots_c04.py` (all lines n1-n8, a1, b1): 52 shots, no placeholder left.
- The whole film loads with both files (213 shots). My shots are 1.6 to 5.0 s long.
- No shared file was changed (no nl_*.py, no NOTES.md, no lines/voices/film.toml).

## How to use
    # the files are picked up by the film loader; for new flight shots in other chapters:
    from shots_c03 import flyer, w, seg
    flyer(f, x, y, 200, 1000, "glide", tilt=-.2, over=dict(emo="happy"))   # feet x,y; 200 px a metre; depth 1000
    t0 = w(s, "word", 1.2)                                                  # second in the shot when the word is spoken

## Checked
- Motion QA on every frame (stride 1), in parts: 0 hits left after fixes and waivers. Every waiver has its reason in WAIVE
  at the top of the file. The waived groups are: flying arms, lying bodies, close-ups, ladder, time lapse, sleeping train passengers.
- 4 frames of every shot looked at beside the line. Strips of 8 neighbouring frames for 12 shots: ridge_run, kite, hedge, kit,
  small_umbrella, ghost, forty, slipper, catch, drop, old_box, train.
- Iron rule: the kit's watcher check on every 6th frame (722 frames) found nobody who can see Ben fly.
- Dialogue shots c03_m1, c04_a1, c04_b1 drawn with the line 40 % shorter and 40 % longer: they work (m1 needed a fix).

## Not verified
- QA ran through my own loader, which loads only c03 and c04 and writes to /tmp; `fk . qa` on the full film was not run by me,
  so the cuts c02 -> c03 and c04 -> c05 are not checked.
- The last small fixes were re-checked by QA on the shots concerned; no second complete set of sheets was made.
- No video was rendered and nothing was watched in motion or with sound. The narrated shots were not tested with other line lengths.
- The watcher check knows only people declared through the kit. People drawn by a set (train passengers) I judged by eye: asleep.
- The review sheets are only in /tmp/nlb (s1-s5.jpg) and will be lost at a restart.

## Weak shots (honest list, worst first)
- c03_n10_02 psychic: the table is a flat purple cloth with no legs, standing tight in front of the sofa. Readable, not beautiful.
- c04_n4_01 drop: they are out of the picture after 0.6 s, then one second of falling leaves. Meant as a silent shock; needs the
  thud sound at about 0.6 s, or shorten the shot.
- c04_n1_03 slipper: the last 0.5 s is an empty roof (same idea).
- c04_a1: the tail of the bubble is a long thin spike across Mr Alder's cheek.
- c03_n10_04 never_wrong: Max's hand on his chest is below the frame; only the honest look tells it.
- c03_n12_01 ladder: dark picture; the screwdriver points at the camera but does not quite touch it.
- c03_n9_01: Max starts partly in front of a boy at the lockers for about half a second.
- c03_n4_03 hedge: the fall itself lasts 0.4 s; the laugh depends on the sound.
- c04_n8_01: the mother hides Ben for a moment while she walks round him.
- c03_n11_01: the wall clock that runs 40 minutes is small in the picture.

## Missing
- Nothing from the storyboard rows of c03 and c04. Changes: Alder's policeman scene is in alder_room:day, the camera in the
  hedge is screen 3, not 4; the box shot already shows the mask (hook to c05).
