sc5 • Whitepan c06 • ready for lead review
Chapter source longform25/scared/shots_c06.py. sc5's explicit c06 assignment takes precedence over the c01 template.
49 cuts. Filmkit loads this file automatically. No changes to shared kit, sets, lines, timeline, voices or neighbouring chapters.
Three-line usage from workspace root
    ulimit -v 1500000
    export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
    PYTHONPATH=/tmp/sc5serial longform25/pipeline/fk longform25/scared qa --workers 1 --shots c06 --stride 1 --out /tmp/sc5-review
My checks used a temporary /tmp/sc5serial jobs.run adapter to execute the identical QA worker in process without forks and --out /tmp/sc5-pass-*.
The chapter follows final word timing and shot fractions. c06_m2 includes the storyboard's unvoiced n11b as floor and rolling wall inserts.
The wheel uses an integrated stop ending at “stops”. The shot stays still through the pause.
The family tracking shot scrolls the street and people by the same distance.
Waivers in chapter cover wide arms, the still photo rig, sleeping diagram figures, scrolling street, ladder exits and similar sepia clothes.
Weak spots to review in motion
- n2 Juno braces the boy while he pulls the wardrobe. The bed and wardrobe change between room variants.
- n3 the tight foot view approximates tread height with a rising path.
- m2 the ceiling is suggested by a 90-degree roll on the wall. Speech bubbles stay with the speaker before the flashback.
- n10 the eight families pass quickly. The square crowd in n12 is representative.
No film render, audio, assembly or playback. Sound timing and chapter-to-chapter playback remain with the lead.
Checked all 49 shots in eight stride-one groups. 4873 samples including adjacent cuts, zero unwaived hits and no frame exceptions. Logs /tmp/sc5-pass-{A..H}.txt.
Viewed three stills per shot with lines and 31 seven-frame strips for 27 shots. Serial Python helper /tmp/sc5check.py uses core.render_frame.
Temporary JPGs /tmp/sc5{0,6,12,18,24,30,36,42}.jpg and /tmp/sc5s{0,11,22,25,34,46}.jpg. Temporary QA adapter and sheets are local to this machine.
Progress and decisions in research/durable/sc5.md.
