# Scared c03 for Claude
Built longform25/scared/shots_c03.py. Progress in research/durable/sc3.md.
The specific sc3/c03 assignment took precedence over the c01 template file list.
Filmkit discovers the chapter automatically. No shared or frozen files edited.

Three-line example for a serial frame check from the workspace root
    cd longform25/scared
    export OPENBLAS_NUM_THREADS=1 FK_WORKERS=2 PYTHONPATH=../pipeline
    ulimit -v 1500000; python3 -c "from filmkit import film,core; film.load('.'); s=next(s for s in core.registry().shots if s.id=='c03_n11_03'); core.render_frame((s.start+s.stop)//2).save('/tmp/sc3-window.jpg')"

32 shots for 16 lines. Orange headphones, stolen fry, classroom corrections, football,
haircut, ledge, market, clock, Orchard and knock. No sound or film render.
n11 uses two adjacent locked views sharing a single word-based gait clock.
The street and near fence track leftward travel. The boys stay 3.4 m apart.
WALK_IN_PLACE waived for n11_01 and _02 because the road scrolls below fixed roots.
FEET_OFF_FLOOR waived on n9_01 because the family is outdoors beyond the shop window.
n4_02 marked AIR for the teacher vault and roll on the lawn.

Checks run with ulimit -v 1500000, FK_WORKERS=2 and OPENBLAS_NUM_THREADS=1
- PYTHONPATH=../pipeline python3 /tmp/sc3check.py with shot indices and strip mode
- PYTHONPATH=/tmp/sc3serial longform25/pipeline/fk longform25/scared qa --shots c03 --stride 1 --out /tmp/sc3qa
- Repeated the QA command by prefix and individual shot after fixes, including n4_02.
  The temporary sitecustomize runs jobs sequentially in-process. No QA checks changed.
  First full pass had 120 hits. Final coverage in batches has zero unwaived hits.
- fk . qa --pending --stride 1 found an empty queue.
- Inspected 32 three-frame sheets beside words and 8-frame strips of fast actions,
  the tracking join and all three contacts. Temporary /tmp/sc3d0.jpg to sc3d31.jpg.
  Used serial Filmkit stills since draft.py forks and fk sheet reads rendered files.

Review priorities for the lead
- n4_02 rolls in a broad cartoon pose. Grounding follows the rotated silhouette.
- j1 hand comes up to the earcup. The cup itself stays attached to the head.
- n11 places the bakery sign on lot 1 so it precedes fenced lots 9 and 8 going left.
  The standard set has the bakery on 8. Match this if that part of Orchard returns.
- Full-speed playback, audio sync by ear and finished chapter transitions remain unverified.
