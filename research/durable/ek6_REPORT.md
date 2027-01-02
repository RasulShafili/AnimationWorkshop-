# Enemyking c06 handoff
Ready for lead review. 40 shots, longest 4.5 s. Automatically registered by filmkit.
Only production change is longform25/enemyking/shots_c06.py. Log in research/durable/ek6.md.
No shared changes. Low night bridge, warm faces, clover insert, kit SHOE with local reach and head correction.
K5 uses the kit speech overlay manually so both angles follow one voice envelope.
K2 stays on the laces through the three spoken instructions.

## Run from workspace root
    ulimit -v 1500000; export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
    python3 longform25/pipeline/dupshots.py longform25/enemyking
    longform25/pipeline/fk longform25/enemyking qa --shots c06 --stride 1 --workers 1 --out /tmp/ek6lead

## Checks
Ran dupshots (351 shots at check, 0 repeated) and fk QA as above, then in groups and affected-shot retests.
All c06 shots clean at stride 1 after corrections. One CUT_JUMP waiver for n8_02, the next door 790 px away.
Used single-process filmkit core.render_frame and PIL in place of multiprocessing draft and rendered sheets.
Inspected large rough stills, three frames per shot with line, corrections and six neighbouring frames for 18 moving shots.
Temporary review JPGs in /tmp/ek6{f,g,h,y,strip}*.jpg. Latest dialogue, satchels and biscuit in y, turn in strip3.
Reviewed VISUAL_QA and registry visual list. Rechecked ek_LEAD and grouped short speech.

## Limits
n1 nerves play in three phases within one continuous shot. n2 helmet signal is a quick gag between cuts.
n3 officers frame the boy from the foreground. His face is small in that group.
n4 gate slide uses a simplified side profile. k4 singles out one warm window among other town lights.
In some kit dialogue frames tails meet the hairline. The moon passes close behind the crown during kneeling.
No film render, playback, audio sync by ear, assembly or final cross-chapter playback. Lead owns those.
