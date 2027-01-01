# sx1 — c01 hook
Ready for lead review. Edited longform25/scared/shots_c01.py only in the film.
Progress and report in research/durable/sx1.md and sx1_REPORT.md.
Uses existing registration, real word timings, shot fractions and the shared knock hold.
n1 clock push, seven fenced pits, salt and tilt, round peephole.
n3 five cuts including a combined curtain sweep and a separate low view.
n4 both parents throw cases onto the red sedan. n5 faster drops, pointing, watering and wave.
n6 shared wake_up and bed_pose with quilt, then feet lift in POV. n7 seven streets go dark.
Example from workspace root
    ulimit -v 1500000; export OPENBLAS_NUM_THREADS=1 FK_WORKERS=2
    longform25/pipeline/fk longform25/scared frames 0 59 130 235 410 691 843 1348 1410 1804 --to /tmp/sx1
    longform25/pipeline/fk longform25/scared qa --shots c01 --stride 1 --workers 1
Checked all 23 shots via fk qa --shots in batches, stride 1, zero remaining hits.
Two intentional exceptions in WAIVE for the aerial insert floor and tilt past the head.
Used fk frames and single-process core.render_frame plus filmkit.sheet.main with fresh temporary frames.
Viewed all four 3-frame sheets, large stills and six-frame strips of fast actions.
Scoped to c01 because the shared pending list included other chapters. git diff --check passed.
Temporary proofs /tmp/sx1, camera samples /tmp/sx1cam. No chapter or film render.
ffmpeg 960x540 silent 6 fps preview. python3 tools/camera_meter.py hook /tmp/sx1cam/test.mp4 0 30
39% strong among 132 measured samples of 180. 12 cuts in 30 seconds.
Caveats
Seven pits before number 7 falls follows the requested hook but anticipates the seventh loss.
Peephole uses circular glass shading and magnification without radial image distortion.
Pointing is a foreshortened ball-hand gesture. The turn is head and torso yaw.
No final audio sync, full-speed playback or later shared-kit revisions verified.
