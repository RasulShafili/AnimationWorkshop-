# dy6 · Daisy, chapter 7a
- Source in longform25/daisy/shots_c07a.py. Filmkit discovers it through shots.py.
- Covers c07_n1 through c07_n14, including b1–b3 and c1–c2. 19 lines, 52 distinct shots.
- Uses the final word clock, 2:55 classroom clock, three-centimetre stub and 4:00 tower.
- Kit HAND holds the recurring composition. The reflected arm gets a detail before the window portrait.
- The lead’s updated key note is in n10. A gold flashback shows the green sleeve taking the key.
- Added optional groups=None to dy_kit.phrases. TALKBOX reads the shot's bubble_groups if supplied.
- c07a sets those counts for short sentences. Other shots retain the kit default.
- b1 and b3 use the kit’s aligned mouth and TOP overlay across two angles per speech.
- Progress and decisions in research/durable/dy6.md.

## Three-line example from workspace root
```bash
export FK_WORKERS=2
ulimit -v 1500000
longform25/pipeline/fk longform25/daisy qa --workers 1 --stride 1 --shots c07_n{1..14}_ c07_b{1..3}_ c07_c{1..2}_
```

## Review
- Ran serial draft stills, inspected each shot and revised staging, timing and hand contacts.
- Ran fk qa --pending --stride 1 (empty) and direct fk qa --shots by line, one worker.
- Ran python3 longform25/pipeline/dupshots.py longform25/daisy and filtered to this assignment.
- Five documented exceptions in shots_c07a.py. Two concern the ear macro crop.
- The others cover matching safety uniforms, crossing the landing off camera, and the impact cutaway.
- No film render, audio check, assembly or package. Only stills used for visual QA.
- The shared code and adjacent chapters are being edited independently. Recheck at final integration.

## Watch during playback
- n5 chairs retreat in depth. The camera pull is easier to read than the individual chair legs.
- n8 the glass case at the doorway is small at true scale.
- n10 the borrowed-item montage is brief. The key gets the longer part of the flashback.
- n11 the search skips from the stairs to the shelves. No traversal of the landing is shown.

## Continuation checks
- Verified latest per-line stride 1 logs for 52 shots and 4,089 frames with zero remaining hits after waivers.
- Reviewed nine sheets, all seven revised speech angles and six-frame strips for 15 shots.
- Checked an additional n12 contact strip with python3 /tmp/dy6check.py 42/.81 from the film directory.
- The b3 invitation clears Crow's chin. Bricks break loose as the ball meets the wall.
- Repeated dupshots.py across the current film. 374 shots, zero repeats.
- No missing assigned shots. Review files are temporary under /tmp, including dy6-review.
