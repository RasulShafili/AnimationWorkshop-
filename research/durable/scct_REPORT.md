# Whitepan cast handoff
Ready in longform25/scared/sc_people.py and CAST.md. Progress in research/durable/scct.md.
16 review JPGs in longform25/scared/assets/cast_*.jpg. See cast_floor, cast_hug and cast_sofa first.
17 named people, dog, 40 townspeople and 24 school extras. Shared engine files unchanged.
Import sc_people before looking up K.CAST heights. sc_kit.P.person resolves to this module.
Example with line-local clock t, direction d, scale k and progress u
    import sc_people as P
    r = P.person(c,'BEN',x,y,t,d,k,'knock',knock=u)
    hx,hy = r['hand']
Three strikes at .30 .60 .90. Use sc_kit.KNOCK for the four word-timed inserts.
pj=True for night. Add hoodie=True in c06–07. MILO day=True for green.
P.hug(c,x,y,t,d,k,hold=u) returns both rigs. Family on sc_living uses z=1099, sofa=False.
Props and mood options, seat and walking notes are in CAST.md.
Lead notes applied to collar, hair, hood, skin contrast and one-knee catch.

Ran under ulimit -v 1500000 with OPENBLAS_NUM_THREADS=1 and FK_WORKERS=2.
Used PYTHONPATH=../pipeline python3 from scared for Cairo sheets, rig checks and kit import.
Checked JPG bounds, no blue tops outside hero, and repeated hand coordinates at all beats.
M.rig_issues returned no hits for 81 people × two directions × seven states at a sample pose.
31 phases in both directions for both brothers' sleepwalk, knock, run and paired hug were clean.
Inspected mirrored pose and costume sheets, crowd, height lineup, tools and the actual living set.
Reviewed representative moods at large size. Did not inspect every extra in every state by eye.
longform25/pipeline/fk longform25/scared qa --pending --stride 1 exited 0 with nothing pending.
longform25/pipeline/fk longform25/scared sheet produced 40 pages. c01_n1_01 had missing frames.
No finished chapter motion, dialogue, occlusion or shot-level continuity verified.
Prop edge contacts are estimates. Hand centres are exact. The set supplies doors and vehicles.
Grandpa's full photo with the baby and stick belongs to sc_things. I did not verify that insert.
