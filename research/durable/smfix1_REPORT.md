# smfix1 — Strongmom shared drawings

Ready in longform25/strongmom/sm_kit.py and sm_places.py. Usage appended to KIT.md.
cast.py unchanged. No shared engine, chapter, voice or script edits.
Mom has crossed wet eyes and a twitch through the itch, then a squeezed sneeze.
Relief includes a breath and standing sink. Exhaustion and sweet helpless revised.
The c07 insert synchronizes the fingertip and nose. Both facings work.
Jolt and q.FX.dust use translucent clouds. The square has three crowd depths.
Move uses bent arms, open hands on opposite faces and a shaded masonry return.

Three-line example inside a Cairo painter
```python
import sm_kit as q
u = q.ramp(t, .2, .85)
q.nose(c, 940, 660, 525, left=u, relief=q.ramp(t, .9, 2.1), d=1, t=t)
```

Tests run with ulimit -v 1500000 and FK_WORKERS=2
- python3 sm_kit.py qa passed all 900 frames across ten examples.
- ../pipeline/fk . qa --pending --stride 1 exited 0 with an empty queue.
- ../pipeline/fk . sheet made missing-frame pages. Inspected one and used direct renders.
- Python Cairo comparisons and direct motionqa at stride 1 passed 615 frames, zero hits.
  c05_n3_01/02, c07_m1_01, c07_n8_01/05, c07_m2_01, c07_n9_01/02.
- 122 fingertip anchors inside the nose across both directions and relief.
- All spectator phone states matched at five shares each for wide and close.
- Personally reviewed research/durable/smfix1_{itch,faces,nose,dust,crowd,hug}.jpg.
  Before above after, except crowd alternates before/after for each view.
  smfix1_chapters.jpg shows eight direct chapter samples.

Open for lead
- c07_m2_01 midpoint bubble tail crosses Ben’s hand. Chapter builder owns bubble placement.
- No completed render was available. Later chapter edits, full-film QA and playback remain unverified.
- Re-render affected shots after the shared changes. Check the right-side shading in other tower views.
