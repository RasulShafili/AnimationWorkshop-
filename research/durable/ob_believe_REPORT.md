# Believe opening handoff
Ready for the lead to render. All B1–6 are in longform25/believe/shots_c01.py, shots_c02.py and shots_c03.py.
New longform25/believe/recut.json contains A1–3. No prior recut existed.
See research/openings/dec30/BUILD_believe.md and believe_after.jpg for shot IDs, joints and matched comparisons.
Progress is in research/durable/ob_believe.md.

Lead example after refreshing the six source shots
    cd longform25
    export FK_WORKERS=2
    python3 pipeline/recut.py believe

I ran a temporary single-process Python driver from longform25 using pipeline/draft.py and draft.core.render_frame under ulimit -v 1500000.
Inspected 1080p start, quarter, middle, three-quarter and last frames, contact crops and eight-frame strips for each, plus extra release and flight strips.
Checked the comparison sheet and ran git diff --check -- believe.
Checked all block edges against registry words with recut.py's 20 ms margin and end exception. Verified each picture extension ends at the next intended shot.
Rosie's last kept frame repeats once to bridge 13 frames with 12 left. Ben flies left to preserve screen direction.
Vic partly overlaps the cinema poster in the wide reveal. The poster remains in the set.
No fk, motion QA, film render, audio audition or recut execution. Final joins and motion between samples remain unverified.
