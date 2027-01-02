# Daisy c06 · dy5
Ready for the lead's render. 41 shots, 3,510 frames, 117 seconds. Longest shot 4.90 seconds.
Created longform25/daisy/shots_c06.py, research/durable/dy5.md and this report.
No shared code, script, timing, voices or other chapters changed. Filmkit loads c06 automatically.

Three-line check from workspace root
    export FK_WORKERS=2
    ulimit -v 1500000; python3 longform25/pipeline/dupshots.py longform25/daisy | awk '/^c06_/{n++} END{print n+0}'
    ulimit -v 1500000; longform25/pipeline/fk longform25/daisy qa --shots c06 --workers 1 --stride 1 --out /tmp/dy5check

Ran dupshots with zero c06 repeats. Checked fk qa --shots in 11 batches at stride 1.
All exited 0. Reran changed shots at stride 1, including both age changes. Pending queue empty.
Documented waivers in chapter for GROW tracking and age swaps under lamps, and tilted lettering during snap.
Verified by eye with six adjacent frames at each change. Added wider post bases to mask the shoes.
Reviewed three frames per shot beside spoken words twice via single-process core.render_frame.
Used this instead of draft.py's four workers and fk sheet's requirement for rendered JPGs.
One review process exited 143. Smaller batches completed. Read VISUAL_QA, owner VISUAL and lead updates.
Local review JPGs in /tmp with prefix dy5. final0–4, mem0–2, end0–2, corrections redo0–1 and age0.
Strips a0–d1 and wipe0 cover rapid movement, the walk across its cut and both sponge wipes.

Decisions and limits
- p3 uses Plum's mouth envelope then voice over the memory, without bubbles. Filmkit locks dialogue for the entire line.
- n7 uses an unstamped eviction letter because Crow's company did not exist yet. Cart puller is beyond frame.
- n8 has two action IDs and one clock. n9 recalls the pencil in the case before the theft.
- Weakest shots for final playback are the brief offscreen sleeve handoff in p3 and the small carrots in n10.
- No audio playback, movie render, assembled-film review or verification of subsequent shared changes.
