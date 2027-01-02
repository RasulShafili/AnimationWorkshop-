# ek7 · Saturday on the bridge

Ready for the lead's render. Filmkit discovers longform25/enemyking/shots_c07a.py automatically.
50 distinct, contiguous shots cover c07_n1 through n12 and b1, t1, g1, k1.
The final timeline gives 3,900 frames, 130 seconds, longest shot 4.73 seconds.
No shared engine, cast, plate, story, voice or other chapter edits.

## Three-line example from the workspace root
    export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
    ulimit -v 1500000
    longform25/pipeline/fk longform25/enemyking qa --workers 1 --stride 1 --shots c07_n{1..12}_ c07_{b1,t1,g1,k1}_ --out /tmp/ek7_lead

## Checks run
- Loaded real global.json and words via filmkit. Verified contiguous cuts and unique actions in core.registry().
- Ran fk qa --pending --stride 1 (empty queue) and targeted fk qa --workers 1.
- Ran filmkit.__main__.main qa --shots in groups with jobs.run dispatched inline for the one-Python limit.
- Every shot passed stride 1 after targeted corrections. Final combined stride 8 checked 510 frames, zero hits.
- Chapter WAIVE documents the dais, post, boiler and sloping floor, uphill boots, belly crawl, camera passing faces and posts insert.
- Used core.render_frame and Pillow in one process instead of draft.py's four workers. Reviewed every rough and corrected sheet.
- Reviewed 50 three-frame JPGs with line text and 33 eight-frame strips. /tmp/ek7f00.jpg to ek7f49.jpg and /tmp/ek7sNN.jpg are temporary.
- python3 longform25/pipeline/dupshots.py longform25/enemyking found zero here. The 17 repeats were todo_c03 and todo_c08.

## For final viewing
- n1 and n2 follow spoken word order. n4 and n5 use a wide view for the falling spans. The stranded drivers are small.
- n8 rear helper's grip is partly behind the man's shoulder. The near hand and trapped shin carry the action.
- n9 coat comes off in a short stylized movement. The adviser keeps the scroll.
- n12 side grips use sloped ankle coordinates. The last overhead pull-out simplifies faces and clothing.
- Red remains right. Rufus ends bareheaded and coatless, cord still on his waist, Ruby at his boots.
- No film render, playback, sound check, package or upload. Final viewing across chapter boundaries remains with the lead.
