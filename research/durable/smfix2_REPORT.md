# smfix2 shared drawings for strongmom

Ready in longform25/strongmom/sm_kit.py, cast.py, sm_places.py and KIT.md.
No chapter, voice, film render, engine or other film edits. Rebuild stale shots before delivery.

Three independent drawing examples using a Cairo context c
    import sm_kit as q
    q.one_finger(c,1210,314,4.1,facing=1)
    q.ticket(c,1200,675,1,413)

## Live references at inspection
- q.point now uses one_finger. Palm toward camera, edge index, thumb across three curls.
- c01_n5_04, c02_n6_02/03, c04_n3_01–03, c06_n1_02/03, c06_n4_01/03,
  c06_n5_01–03, c06_n8_03, c07_n8_04/05, c07_m2_01, c07_n9_01, c07_b2_01, c07_n10_01.
- No independent raised-index drawing found. Local callbacks seal, rub and gesture use point.
  c06_n2_02 and c07_n16_02/03 unfold the edge index first via fingers and ten.
- One printed ticket question. q.TICKETS pairs the six loads with pictures.
  Old handwritten piano/boat/sofa overrides now resolve to 1/9/106. DONE via stamped=True.
  413 has Tuesday and all three lines in Z003 script. A blank triple leaves it empty.
- Ticket references include c04_n2_01, n3_01–03, n5_01–03/05, n8_01/02, m1_01, b1_01, n9_01/02,
  c05_n1_01/02, c06_n1_01–03, n2_01/02, n4_01–03, n5_01–03, n6_01, n7_01–03,
  c07_n1_02/03, n10_02, b3_01/02, n11_01, m4_01, b4_01, n12_01, c08_n7_01/02.
- Q1 is short blond in the orange coat. Queue references include c04_n1_01–02, n2_01–03, n5_01–05,
  c03_n8_03 and c08_n6_01–03. Five pot colours, three sizes, spoon in Q1's pot.

## Reviewer handoff
- c04_n3_01–03 still paint Helper and Day over the ticket. Remove the overlay in shots_c04.
- c08_n7_01 has a separate cream strip drawn by the chapter. It needs Rosie's pink hand.
- Test-only adapters exercised these optional calls with actual chapter cameras.
  c03_n2_04 bus_inside(t), c03_n6_02/03, b1_01 and n7_01/02 beach_blur(t).
  c03_n7_01/02 shoes_flat(c). c07_n2_03/04 cafe_window(t).
  c07_n4_01 effort, c07_m4_01 and n12_01 quiet_cry, n12_02 dry_face with closed eyes,
  n12_03 listening and n12_04 tired_proud. Use amount=u. See KIT.md for offsets.
- These optional helpers still require chapter calls. No permanent shot overrides.

## Verification and limits
- Used ulimit -v 1500000 and FK_WORKERS=2. Temporary serial jobs adapter and copied
  pending list in /tmp/smfix2qa preserved the reviewers' live QA state.
- longform25/pipeline/fk longform25/strongmom qa --pending --stride 1
  passed on the c03/c04 snapshot, 40 shots, 3069 frames, zero hits.
- fk qa --shots ... --stride 1 passed on 9 gesture shots (629 frames) and 11 ticket
  and soup shots (905 frames). Rechecked both 413 margin shots after adjustment, 176 frames.
- fk sheet --shots c01_n5_04 c04_n3_01 c06_n1_02 c07_n8_04 c08_n6_01 showed old renders.
  Python filmkit.core.render_frame previews verified current drawings. Inspected the
  JPGs against VISUAL_QA.md and REGISTRY. No full render or all-film QA.
- assets/kit_*.jpg created for this pass
  index, count, forms, soup, emotion, wipe, cafe_window, bus_inside, beach_blur, flats,
  gestures, adjust, paper, read, neighbors, locationStudy, closeStudy, integration.
  index is at 160 px per cell. Study and integration show temporary preview calls only.
  integration samples five moments each where fewer than five different shots exist.
- Check the 413 hold duration and all new insert calls during the chapter rerender.
  c06_n5_02 briefly shows only the fingertip at the edge as the last line is revealed.
  Switch quiet_cry to tired_proud halfway through the wipe so the tear stays gone.
