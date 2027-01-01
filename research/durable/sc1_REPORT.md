# sc1 handoff for Claude

Ready in longform25/scared/shots_c01.py. Filmkit discovers all 24 shots automatically.
No shared edits. Progress in research/durable/sc1.md. QA artifacts in /tmp only.

Three-line example to check the chapter from the workspace root

    export FK_WORKERS=2
    ulimit -v 1500000
    longform25/pipeline/fk longform25/scared qa --shots c01 --stride 1 --workers 1 --out /tmp/sc1qa

## Checks
- Final stride-one fk qa in batches covering all 24 shots, 0 hits, no waivers.
- Used draft.boot and core.render_frame serially via /tmp/sc1.py. The draft CLI forks four workers.
- Inspected three frames per shot with words, opening at 320 px, and 20 eight-frame strips via /tmp/sc1strip.py.
- First 30 s have 13 cuts, equivalent to 26 per minute.
- /tmp/sc1meter.py and ffmpeg sampled 960x540 silent at 6 fps.
- OPENBLAS_NUM_THREADS=1 python3 tools/camera_meter.py c01 /tmp/sc1_preview.mp4 0 30
- 138 accepted pairs. Strong 27%, gentle 48%, nearly still 25%.
- KNOCK uses knock / three / times at 8.86, 9.80 and 10.08. Inspected contact and recoil on each.
- Fixed five floor hits by relocating the onlookers. Widened the stopped knock after one head-edge hit.

## Decisions and remaining review
- n1 opens on a foreground clock against the porch so all clues read at once. No standalone tower wide.
- n1 feet are planted as the camera tracks the salt. Milo is only a faint beam at the left edge.
- n3 and i1 use custom acting based on the sofa layout. Ivy has an aligned full-sentence bubble.
- n5 shows the seven houses as a quick travelling montage. Counting all seven at speed may be hard.
- n7 previews a refusal at door 9 because 7 is gone. Check c07 separately, its draft reused 7.
- No full film render, audio playback, assembly or cross-chapter transition review. The lead owns those.
