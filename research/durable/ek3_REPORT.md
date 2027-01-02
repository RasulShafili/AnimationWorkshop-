# ek3 | enemyking chapter 3
34 shots in longform25/enemyking/shots_c03.py, registered through the film.
No shared edits by ek3. Kept Claude's four low angles and the shared phrase changes.
The chapter covers the retreat, rewards, bedroom, Mum's table and Rufus's knots.

Three-line example for a serial still from the workspace root
    export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
    ulimit -v 1500000
    PYTHONPATH=longform25/pipeline python3 -c "import draft; s=next(s for s in draft.core.registry().shots if s.id=='c03_n4_02'); draft.core.render_frame((s.start+s.stop)//2).resize((1280,720)).save('/tmp/ek3mouth.jpg')" longform25/enemyking

The earlier run logged stride 1 on all 34, all triples inspected and 23 fast strips.
The continuation checked the lead notes and inspected six updated triples via draft.job.
dupshots.py reported 351 film shots and zero repeats.
QA used the fk filmkit entry point with jobs.run replaced in memory by a serial iterator.
Used --shots for c03 pending IDs and lead angles, leaving other chapters to their owners.

Watch points
- n1_02 tilt crops crown tips near the end. The hand gap and faces read.
- b1 shows the long second sentence in two clauses, with progressive word reveal.
- n6_04 three quick trips merit a playback check for timing.
- Chapter waivers cover BACKSTEP, parade time cut, bronze and kitchen holds,
  and the rotated sleeper under the quilt. Reasons are beside WAIVE.
No film render, audio check, playback or assembly. Lead owns final playback.
Continuation stride 1 covered 17 shots in five batches, 1751 frame samples including neighbours, zero unwaived hits. Preview example tested.
