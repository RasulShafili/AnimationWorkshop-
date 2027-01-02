# Daisy exterior sets

Ready for shot integration in longform25/daisy.
- dy_placesB.py registers dy_front, dy_air, dy_city, dy_road and dy_street through filmkit.
- PLACES_B.md lists the controls, marks, views and c07 continuity by line.
- assets/placesB_{front,air,city,road,street}.jpg show 44 panels in B.cases order.
- research/durable/dypb.md records progress and decisions.

## Three-line example
```python
from dy_kit import S
opts = dict(rider=True, remy=True, pencil=True, pan=lambda f: 100*(f.p-.5))
rescue = S('dy_air+motion', 'rescue', lambda f: None, air=True, live=opts)
```

## Checks run
- In longform25/daisy with ulimit -v 1500000, FK_WORKERS=2 and PYTHONPATH=../pipeline, ran python3 dy_placesB.py once per set and again after revisions.
- Looked at all five JPGs, including close crops via ffmpeg. Pillow verified 1600 px width and under 1.4 MB each.
- Inline Python checked dy_kit ownership, 58 views and 46 marks. Compared SL.bake and B.live output across 20 states. Small grading differences remain.
- Checked 121 swing/lift combinations per rescue view. Front chain length stays constant for fixed lift and no loading. Lateral grip offsets stayed within 2.36 px front and 7.08 px air.
- Rendered 41 fold samples with both boys. Pixel probe confirmed the dust hid the arm until reveal.
- Reframed the driving mirror from Crow's head scale after the concurrent cast revision. Reviewed it again.

## Remaining shot work
The kit must call B.live on +motion. Static bakes alone do not animate.
The lead owns shot timing, dialogue, foreground blocking, the jump, and the change to rider='both' before fold.
Use impact only on c07_n12. Use swing=1 without impact for c07_n20. Explicit ball coordinates bypass the clearance model.
I did not render chapter shots, run fk motion QA or review a cut. This assignment covered sets only.
