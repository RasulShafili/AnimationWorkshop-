# dx6 · Daisy, c06 and c07 through n14
Changed longform25/daisy/shots_c06.py, shots_c07a.py and the optional GROW post_scale=1 in dy_kit.py.
Progress and per-shot checklist in research/durable/dx6.md.
- c06_n8 uses .22 width posts. Age swaps remain deliberate cuts in a continuous walk.
- c06_n9 rests both hands on the lit lid, with a small breathing bend through the hold.
- c06 short sentences use bubble_groups. c07a already had short groups. Both use the kit's 64 px first fit.
- c07_n8 tracks a slow step under the lintel. The glass and stub are enlarged for visibility.
- c07_n10 already had the gold flashback and green sleeve. Grip now begins earlier, with a longer lift before withdrawal.
- Three extra pictures improved: Plum's reaction c06_p3_01, the saved place c06_n10_03, the class recoil c07_n7_03.
## Example for the lead
    export FK_WORKERS=2
    ulimit -v 1500000
    python3 longform25/pipeline/dupshots.py longform25/daisy
## Checks and limits
dupshots found 0 repeats in 374 shots. Used existing frame JPEGs for the rough review.
No film render, audio, assembly or package. No playback check. dvB_REPORT.md missing on disk.
dvC weight 2 n8_01 addressed. No dvC weight 3 in this range. Could not verify dvB findings.
Ran fk longform25/daisy qa --shots <assigned IDs> --stride 1 --workers 1 in batches, temporary serial dispatcher to avoid forks.
c06 first pass 41 shots, one FROZEN at n9_02. Added breathing and rechecked both n9 shots, 0 hits. c07a 52 shots, 0 hits. Existing waivers kept, none added.
Used temporary /tmp/dx6.py with filmkit core.render_frame instead of multiprocessing draft.py or stale fk sheet frames.
Inspected 93 fresh three-frame JPGs beside lines and 20 eight-frame action strips. Rechecked six strips at different action phases.
Weakest remaining: c06_n2_05 holds on the unlettered shaft, c07_n8_01 stub is still small, c07_n14_02 crowd reactions read mainly as a group.
Only the lead's full render can confirm the final edits against continuous playback and audio.
