# sz2 • scared chapter 3
18 shots ready for lead review. IDs are in research/durable/sz2_changed.txt.
Changed longform25/scared/shots_c03.py and opt-in drawing options in
sc_people.py, sc_placesA.py and sc_things.py. Defaults retained.
Created research/durable/sz2.md, sz2_changed.txt and sz2_REPORT.md.

## Repairs by svA finding
- 3 and 4. Hips on the wall cap, feet swing without floor shadows. Open sash,
  visible room and garden, teacher lifts one leg first.
- 5 and 6. Crooked fringe for the barber gag only. No airborne clippings.
- 7 and 22. Day sweater, raised sill, different seller with a green apron.
- 10 and 17. Lots from left to right are 12, 8, two gaps, 9.
  Plate 12 and headphones both clear in the close-up.
- 13 and 14. Three scared pupils against the wall. Empty chairs around lunch.
  Kept the STOP shot unchanged.
- 19. Push from Juno's face to a pen drawing on her round hand.
- 20. Used the same inset of 78 as c01 for panel contact and the white ring.
- 21 and 24. Beige mat on cream. Cup tips, plate slides and fries scatter.

## Three-line example from workspace root
    ulimit -v 1500000; export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
    longform25/pipeline/fk longform25/scared frames 5132 6066 7097 7209 --to /tmp/sz2
    longform25/pipeline/fk longform25/scared qa --workers 1 --stride 1 --out /tmp/sz2/recheck --shots c03_n8_02

## Verification and limits
Ran fk frames and inspected large stills plus six adjacent frames per shot.
Made JPGs from fresh frames and filmkit.sheet.spoken in /tmp/sz2/review0.jpg
through review2.jpg. Saved film frames predate these edits.
Ran fk qa --shots for all 18 in three final batches with the options above.
All exited 0. The batches reported 583, 579 and 681 frame samples, zero hits.
Added one HEAD_EDGE waiver on c03_n8_a2 for the deliberate tilt off Juno's
face to her hand. Existing walk and outside-window waivers remain.
The binding geography puts gaps before the bakery when walking left.
The narrator names the bakery first. Script and timing unchanged.
No film render, audio review, full-film QA or other chapter checks.
