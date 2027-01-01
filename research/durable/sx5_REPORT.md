scared c07 | sx5
Film source changed only in longform25/scared/shots_c07.py. Loaded by existing chapter registry.
Progress in research/durable/sx5.md. Temporary review JPGs under /tmp/sx5-review.

Three-line example for serial QA from workspace root
export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1 PYTHONPATH=longform25/pipeline
ulimit -v 1500000
python3 -c 'import runpy; from filmkit import jobs; jobs.run=lambda fn,tasks,*a,**k: ((t,fn(t),None) for t in tasks); runpy.run_module("filmkit",run_name="__main__")' longform25/scared qa --stride 1 --out /tmp/sx5-check --shots c07_n14_01

n2–9 staggered reactions, three-depth flight, hats and doors, hand insert, Ivy reveal, accelerating knocks and climb.
y2/b3 and n11–13 paper, rope, moving count, Milo between legs, bench replacing duplicate fountain.
n14 keeps the full 418-frame narration. Three registry entries share a walk and collapse clock.
The collapse takes about 7.7 seconds. Camera eases at each join. Recheck if narration changes.
n15–17 silent faces, Milo's tears and hand, six individual impacts and 45 by 20 synchronised distant figures.
n18–19 and m2 wrong turn, jump, whiteout, warm hug and hold.
Distant crowd uses simplified shapes. Background people in the hug are soft colour silhouettes.

Stride 1 chapter coverage in batches, zero outstanding hits with WAIVE reasons in source.
Earlier repair results from sx5.md. Resumed serial QA covered 15 shots, 1499 frames including cut neighbours.
Combined attempt exited 143. Smaller runs passed. Shared fk qa --pending --stride 1 also passed 4 queued shots.
The shared queue repopulated with other chapters before that command ran and used fk's normal worker settings.
Reviewed core.render_frame n14 joins, 960px stills, final sequence sheet and 22 six-frame strips tiled with ffmpeg.
Used temporary stills instead of rendered fk sheets. Earlier large-frame checks rely on handoff.
No full-speed playback, sound verification, film render or assembly. Lead to verify final pacing and sound.
