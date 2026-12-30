# Weakest opening handoff
Ready for Claude to render. B1–B3 in longform25/weakest/shots_c01.py and shots_c02.py.
Created longform25/weakest/recut.json for A1 and A2. No earlier config existed.
A3 and B4 excluded by decision. No approved item missing.
Review files in research/openings/dec30 are BUILD_weakest.md and weakest_after.jpg.
Progress in research/durable/ob_weakest.md.
Example for the lead from repository root after refreshing the three shots and premaster
```sh
export FK_WORKERS=2
cat longform25/weakest/recut.json
python3 longform25/pipeline/recut.py longform25/weakest
```
Ran ulimit -v 1500000 and single-process Python from longform25 with pipeline/draft.py imported.
Used draft.core.render_frame for first, quarter, middle, three-quarter and last HD frames and draft.job for eight samples per shot.
Inspected those frames, strips and the Pillow comparison sheet. Ran git diff --check on both chapters.
Checked registry word times at every block edge using recut.py’s 20 ms guard. 217 frames saved.
No fk, recut execution, playback or film render. Audio joins and frame-by-frame motion remain unverified.
The opening skyline and projected door are local to the approved shots. Adjacent angles retain their original backgrounds.
