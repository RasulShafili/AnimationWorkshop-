# Strongmom shared kit
Ready for chapter assembly. See longform25/strongmom/KIT.md for ten runnable examples.

```python
def reveal(s):
    with Frame(s, set_live=False) as f:
        f.lift('bus', x=1200, g=1250, h=410)
```

Import Frame from sm_kit. Register reveal with cut on sm_road:day.
Use set_live=False when drawing the whole load. Use the live beach carry on its own.
Use q.thumbnail(s) for the live window composition. Use q.jar_shot(line) with q.JAR_CAM.
Only the incoming cut at shot 76 should request tear=True.

Files in longform25/strongmom
- sm_kit.py, cast.py, sets.py, shots.py, motionqa_cfg.py, audio_cfg.py (empty)
- sm_places.py additions, KIT.md, assets/kit_*.jpg
- Progress and report in research/durable/smkit*.md

Checks
- 24 storyboard keys baked in the previous session. Reviewed kit_sets and live layers.
- PYTHONPATH=../pipeline python3 sm_kit.py qa examples
- All ten examples rendered and reviewed. Zero hits across 900 synthetic frames at stride 1.
- python3 sm_kit.py lifts after raising moving tower by 8.5% of Mom's height.
- Reviewed all mirrored load and expression pairs, hands, props, cast and TEAR samples.
- Tested sm_state with five wrong values and saw five warnings.
- fk longform25/strongmom qa --pending --stride 1 exited 0 with an empty list.
- fk longform25/strongmom sheet --out /tmp/smkit-fk used earlier sample frames.
  Reviewed the opening page and all 76 available frames as a contact sheet.

Limits
- No chapter modules yet. Missing frames on fk sheets are expected outside the demos.
- Full chapter timing, cross-cut continuity and the actual 75 to 76 transition remain unverified.
- sm_state checks supplied values. Custom drawings and contact geometry need visual review.
- Keep the moving tower insert tight. The wide square uses the places tower.
