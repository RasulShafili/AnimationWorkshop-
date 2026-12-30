Ready for Claude — tensec opening
Edited longform25/tensec/shots_c01.py and shots_c03.py for B1–3.
Created longform25/tensec/recut.json for A1–4. No previous config existed.
Created research/openings/dec30/BUILD_tensec.md and tensec_after.jpg (1440 px wide).
Progress in research/durable/ob_tensec.md.
Use after refreshing the three shots and premaster in the lead render
    cd longform25
    export FK_WORKERS=2
    python3 pipeline/recut.py tensec
Checks run from longform25 with ulimit -v 1500000 and OPENBLAS_NUM_THREADS=1
- python3 /tmp/obten/check tensec new followed by the action names, serial draft.py import to avoid its four-worker CLI.
- Inspected five full draft-size samples per shot (400×225), larger comparisons and eight-frame strips. Only selected details viewed at source resolution.
- Checked clap contact, truck support and cat clearance, reach into nine, ruler grip and reveal. July wipe briefly covers Omar at entry.
- python3 /tmp/obten/edges tensec ran recut.py word-loop logic against the live registry, checked picture mapping and drafted joint frames.
- All edges passed. Day 3 confirmed. 263 frames removed. git diff --check passed on both chapter files.
No fk, full film render, recut execution, audio audition or exhaustive motion QA. Lead still needs to check final playback and fades.
Temporary scripts and drafts removed after inspection.
