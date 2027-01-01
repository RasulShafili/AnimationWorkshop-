sy1 | Whitepan last repairs
Film files changed in this run and its handoff
sc_kit.py, sc_things.py, shots_c02.py, shots_c05.py, shots_c07.py, shots_c08.py.
shots_c03.py needs no local change. Both its fixes use existing shared calls.
Progress is in research/durable/sy1.md.

Ready
c07_n17_02 barber hits inside the spoken noun.
c07_n17_04/05 use 12 cast members with stones, 40 middle figures and four far ranks.
The crowd suggests 900. It does not draw 900 separate people.
The three strikes share a clock with the light travelling back toward town.
c02_n1_01 and c08_n9_03/05 use the lamp for near parallax.
c02_n9_02 and c03_n10_03 show Milo's cream sleeve with red stripes.
c05_n3_03/04 reuse the dais, lamp and audience while the mayor folds and presses the paper.
TALKBOX pins c03_j1/b1, c05_b3/b4, c07_b1/y2 and c08_i1.
The rest retain their existing placement relative to the speaker.
If a render predates these changes, refresh the listed shots.

Example
export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
ulimit -v 1500000
longform25/pipeline/fk longform25/scared frames 6217 10874 21824 23988 24277 --to /tmp/sy1proof

Checks
A temporary Python probe recorded heads and replayed TALKBOX for all 35 dialogue lines.
3,556 visible frames. Checked tail side and placement relative to the speaker.
The probe skipped background paint and some live scenery. QA used actual shots.
No film render, playback, audio check, upload or verification of existing render freshness.
All 17 affected shots passed fk qa --workers 1 --stride 1 --shots in batches.
1,796 QA frame records including boundary checks. Crowd pair from the earlier clean run.
No new waivers. Used selected shots because the pending queue includes other helpers' chapters.
Inspected fk frames, three fk sheet -n 3 pages from fresh proofs in /tmp/sy1rev/sheets,
and six consecutive frames each of the barber and crowd using ffmpeg tile.
The dialogue probe found no remaining tail side flips. Bubble width still follows phrase length.
