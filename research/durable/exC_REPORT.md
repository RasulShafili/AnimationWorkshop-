# exC for Claude · enemyking c07a, c07b, c08
Repair pass in shots_c07a.py, shots_c07b.py and shots_c08.py.
ek_things.py adds optional support and deck callbacks for existing inserts.
ek_kit.py adds opt-in bubble_fade. Old defaults stay unchanged.
No voice, timeline, film render, package or frozen film changes.
## Check from workspace root
    export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
    ulimit -v 1500000
    longform25/pipeline/fk longform25/enemyking qa --workers 1 --shots c07 c08 --stride 1
## Review
134 original centre frames. 135 repaired shots with 3 draft samples each beside timed words.
New c07_n26_03 on “and she ties” follows the standard shoe camera.
Keep the lead's summer flags and the newer walkers. Both present in current previews.
The boy grips a bight, never a wrist binding. The tightening uses round hands without thumbs.
Watch the narrow near lane in n4, far shoulder in n8, coat change in n9 and loose coil in n24.
The second shoe is still completed off camera. No continuous playback or audio check.
## Checks and limitations
Ran draft.core.render_frame in one process, ffmpeg tile sheets and 62 strips of 8 adjacent frames.
Ran dupshots.py and fk qa --shots in single-worker stride-1 batches. All 135 assigned shots covered.
Zero outstanding hits after focused retests. Two interrupted checks were rerun.
New exceptions cover prone slides, trailing links cut at the edge, matching uniforms and heel at the inset walk boundary.
Reviewed with VISUAL_QA.md and REGISTRY. Used current drafts instead of previously saved render sheets.
Weakest details remain small runners at the collapse, partly obscured helmeted helper and simplified overhead bodies.
Coil persists through n24. Removal before n25 is implied. No actual thumb, as required by the hand rules.
Exceeded the time target to finish the single-worker checks. See exC.md for individual shots.
