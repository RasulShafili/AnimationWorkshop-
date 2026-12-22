# lpD: chapters c07 and c08 of longform25/lastplace (2026-12-22)

## Ready
- `shots_c07.py` (49 shots) and `shots_c08.py` (21 shots): code, frames in `out/frames`, sheets in `out/sheets/c07_*.jpg`, `c08_*.jpg`.
- `lp_duo.py`: shared helper (people who travel with the ground, pairs in film clothes, rows of the stand, bubbles).
- Final check: 0 stale shots of 70 (frames on disk = code), no frame missing between 11942 and 17407.
- Every shot was looked at as 4 rendered frames beside its line; what I changed afterwards was rendered and looked at again.
- No audio, no assemble, no package (not in this job).

## How to use
    fk . render --shots c07 c08        # draws them again
    fk . sheet --shots c07_n4 c08_n5   # 4 frames beside the line
    import lp_duo as D; D.act(f, "BEN", "jog", D.st(5.7, 0), active=True)

## Motion QA: 0 hits left, but with waivers
- First runs: 157 hits in c07 (103 of them one cause: the still crowd starts to live in n15_01) and 27 in c08.
- Fixed for real: Omar counted twice in the photo, Dot's elbow, Ben missing beside the coach (c1), Ben/Dot swapping sides (c08_n3), the bubble of r3 on the wrong person.
- Everything else is WAIVED with a reason at the end of both files (entering or leaving the picture, carried people, relay pairs, trolley). A waiver is my judgement: read the lists before trusting the "0".
- Stride 2 to 4 (every 2nd to 4th frame). Not run at stride 1.

## Not verified
- Motion only as numbers and stills, never as playing video with sound. Check the rhythm of c07_n5 to n7 and c08_n7 in the film.
- The cuts c06 -> c07 and c08 -> end.
- Speed-up in `lp_crowd.seen()`: 0 px difference on the frames I compared, not on every chapter.

## Weak shots, honestly
- c07_n7_01: the "very large man" is large, but his bun of hair does not say "man" at once.
- c07_n12, o1: the trolley is another model than in n1/n11 (no kit, other colours), because the passengers need its open basket.
- c07_n10: Rosie does not sit down; she brakes and jogs on the spot. The victim she carried is gone after the cut.
- c07_n10_02: for about half a second Rosie covers Ben in the foreground.
- c07_n4_02: Ben is tiny, the blue line tells the story.
- c07_n11_01: Omar stands at the foot of the stairs, not on them.
- c08_n1_02/03: the blurs on the board are small; "FOR MY SLOW BROTHER" is hard to read in the wide shot.
- c08_n2: Dad looks at us more than at Mom; no tea and no second chair (storyboard had them).
- c08_n4_03: the first third of a second shows Rosie alone, Ben runs in.
- c08_n4b_01: Omar and Rosie wave stiffly.

## Edits in shared files (all additive, in lastplace/NOTES.md)
`lp_crowd.py` (people outside the picture are not drawn), `lp_sets_arena.py` (board BEN 2 m), `lp_world.py` (`hide=` for front layers, `flags` from extra).
