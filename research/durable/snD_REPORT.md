# snD — Say No, climax and mirror

Files: longform25/sayno/shots_c07.py and shots_c08.py. Resume log research/durable/snD.md.
No shared engine or kit changes. All times are line cues, aligned voice words and local seconds.
The chapter loader discovers both files. Example from longform25/sayno:
    ulimit -v 1500000; export FK_WORKERS=2
    ../pipeline/fk . qa --shots c07 c08 --workers 1 --stride 1
    ../pipeline/fk . sheet --shots c07 c08

Checked c07 (48 shots, 3758 frames) with fk qa --stride 1 by shot groups, then combined
the frame dumps with corrected shots taking priority and reran fk qa --load. Zero remaining hits.
Rendered via fk . render --shots c07 --workers 2 --no-overview, then rerendered fixes.
Reviewed preview.py, my four-frame sheets, fk sheet, six-neighbour strips from rendered frames.
Key fixes: run stop, second rollback, flying book and page crop, rescue face framing, spoken mouths.
Documented exceptions: spinning cover text bounds, deliberate fists insert, overhead lifebelt throw.
c07 first_picture/grip_picture match the kit used by c01. c08 copies c02's kitchen staging.
No audio, assembly, upload or full-film review. No evaluation of sound design or playback sync by ear.

Limits for lead review:
- The fast n3 cut uses a short approach, then a cut to the jacket pull. Boat lamp blooms by Ben.
- n7 book impact is on the head beat, not the earlier word “hits”, to allow the flight to read.
- b1 uses the seated boat rig with arms raised. The speech tail goes behind the page.
- n12 shock sweeps the crowd by the harbour kit's individual delays. The wall is wide, faces small.
- n13 wave carries Omar left with his head out. It stays below the pole top for visibility.
- n16 grip is an insert. The cut to o4 skips climbing aboard. One arm is visible around Omar.
- c08 uses shouting residents and a kicked umbrella, without a baby or moving cars.
- Bell's blind is automated. The paper bag appears at the gap. No separate arm pulling the blind.
- Rosie adjusts the picture in place. The zoo uses Kevin's quick waddle, no custom running rig.

c08 is rendered (23 shots, 1901 frames). Signed 413 hangs on the refrigerator clear of the plant.
Reviewed 4 fk sheets, six-frame strips and corrections including the zoo sign, pen and milk.
Waivers cover the shop clerk inside the window, outside the street walk zone, and the hands-only milk insert.
The milk direction reverses c02. The 415 page closes via a drawn cover wipe.
Both chapters have all 5659 JPEGs present according to filmkit.render.frames_present.
Compared shot_fields to out/shotkeys.json for all 71. All matched at handoff.
Last check used fk . qa --shots c07 c08 --stride 1 --load /tmp/sndfull.pkl --out /tmp/sndpost
on the combined per-frame records, including all corrected shots. Zero hits and no render errors.
Used --shots for the shared pending queue so other builders' chapters stay untouched.
Zero c07/c08 entries remain in qa_pending.txt. Temporary dumps and strips are local to /tmp.
