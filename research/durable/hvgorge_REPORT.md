# Heavier gorge handoff

Ready in longform25/heavier
- hv_gorge.py implements wide, station, ben, line, cabin, land and above.
- GORGE.md lists controls, camera crops, depth, walking zones and marks.
- hv_gorge_test.py regenerates assets/gorge_{crossing,shaft,deck,line,arrival}.jpg.
- Progress and decisions are in research/durable/hvgorge.md.

Import in sets.py and resolve stages before Filmkit loads their plates.
```python
import hv_gorge as G
stage = G.resolve("gorge:snow+station")
def action(s): G.live(s, weight="falling", drop=min(1,s.u/.72))
```

Checks run with ulimit -v 1500000, FK_WORKERS=2, OPENBLAS_NUM_THREADS=1
- PYTHONPATH=../pipeline python3 hv_gorge_test.py in heavier. Reviewed all five JPGs.
- After final edits the combined retest exited 143 after producing sheets.
  Reran python3 hv_gorge_test.py verify separately with the same environment. Passed.
- All seven stage bakes, marks, walks and Scene.live via G.live plus Scene.flush tested.
- 100 unique slots, expected grip counts at rest and 12 samples of Ben's grip height passed.
- Cached 800x450 crowd averaged 53 ms/frame over 12 frames on the final verify run.
- longform25/pipeline/fk longform25/heavier qa --pending --stride 1 exited 0 with no shots pending.
- longform25/pipeline/fk longform25/heavier sheet exited 1 because out/global.json was missing.

Limits and choices
- No chapter edits, film timeline, full render or actual shot motion checks. Lead owns integration.
- Register BROCK before preview or TANK stands in. Omar's left arm has plaster. Confirm side with cast.
- The line folds back in seven ranks. Front two ranks change leg poses on step, distant ranks translate.
- Pass dialogue face values for seated Ben. Stage Rosie walking and Omar pushing in chapter actions.
- Cabin drop and catch are keyed by shots. Keep fall fixed when switching loose to held.
- Camera movement belongs to the shot. Above is an oblique view with a scale change for the fall.
