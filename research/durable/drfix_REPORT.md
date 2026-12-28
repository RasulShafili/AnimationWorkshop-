Drawn round 2 helper handoff
Ready in longform25/drawn/dr_harbour.py, dr_ink.py and dr_harbour_test.py.
PLACES_A.md and CAST.md document controls. Progress in research/durable/drfix.md.
Black wet three-turn dragon, white face, newborn, descent and sorry pose.
Moving reflections and foam, potato cat, grooming Omar Two, varied crowd with riders.
Use these on separate beats with normalized line progress u and the appropriate stage.
    H.live(s,'c07_n1',rise=u)
    H.live(s,'c07_n12',down=1,brow=2*u-1,wet=u,jaw=.24*(1-u))
    I.cradle(c,x,y,m,t,dr_people.rosie,lift=u)
H is dr_harbour and I is dr_ink. Queue the cradle once instead of standing Rosie.
From longform25/drawn I ran
    ulimit -v 1500000; export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1 PYTHONPATH=../pipeline
    python3 -c 'import dr_harbour_test as T; T.fixes()'
Reviewed ten assets/drfix_*.jpg motion strips including mirrored bow, rain and rescue.
From workspace root I ran longform25/pipeline/fk longform25/drawn with
    qa --pending --stride 1    exit 0, empty pending list, no shots tested
    sheet                     exit 1, missing out/global.json
No timeline generated in helper scope. Final chapter blocking, timed playback,
pen contact and full motion QA remain unverified. Chapter owners must animate rise.
