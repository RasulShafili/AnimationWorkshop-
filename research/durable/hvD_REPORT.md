# hvD · Heavier · c07

Ready for lead review
- longform25/heavier/shots_c07.py covers rows 152–202. Added the quiet cabin reaction and the second angle of Ben standing.
- 53 shots, 4,283 frames at 30 fps, out/frames/11793.jpg through 16075.jpg. Render exited 0 with two workers.
- hv_gorge.py adds optional holder_fn, arrival, settle, listen and exit_shift parameters. Existing callers retain their defaults.
- research/durable/hvD.md holds decisions and the per-row log.
- The chapter uses aligned line words from out/global.json. The shared signature handles the ink changes. The b4 bubble is split manually across Ben and the listener.

Recheck from longform25/heavier, one line at a time
```sh
ulimit -v 1500000; export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
../pipeline/fk . qa --shots c07 --stride 1 --workers 1
../pipeline/fk . sheet --shots c07
```
I ran these commands, Python filmkit previews, free -m, and ../pipeline/fk . render --shots c07 --workers 2.
I inspected four samples per shot with spoken words before and after render, plus seven-frame strips of fast beats.
Nine rendered pages are in out/sheets/c07_*.jpg.
Final stride-1 QA exited 0 across 53 shots and 4,285 frames including two adjacent boundary samples. Zero unwaived hits.
The chapter documents waivers for cached sprite readings, uniforms, Omar passing Brock and Ben turning toward the queue.
I scoped QA to c07 because the shared pending queue included other builders' chapters.

Limits and weak shots
- n10_03–04 compress the rear of the line. The final two arrivals are tiny and the individual grips are hard to distinguish. The scarf gag is omitted.
- n14_01 shows a small drop and swing. The exact distance cannot be measured from the view.
- n15 uses a wide crouch and rise. Brock already holds the line on the cut.
- n17 switches from a window sprite to a walking rig as the door opens. The change in scale is visible.
- n18 focuses on the plate. Ben's hands are occluded by the table.
- No continuous playback, audio verification, full-film QA, assembly, packaging or upload.
