# Bodyguard kit handoff

Ready in longform25/bodyguard
- bg_kit.py, cast.py, sets.py, shots.py, motionqa_cfg.py and KIT.md.
- assets/kit_01.jpg through kit_17.jpg and kit_{01,05,13}_review.jpg.
- Progress and decisions in research/durable/bgkt.md.
- Uses real bg_people, bg_things, bg_placesA and bg_placesB. The shared chapter loader discovers numbered modules and skips the exact starter cuts.
- PAIR frames SIDE, LOOKUP, LOOKDOWN and WALK2. SIDE uses a higher chair and foot rail for Greta to keep the cast's physical proportions. WALK2 stops before the plate edge.
- RECEIPT, MAP and WALL push in. Use transition='out' then transition='in' across each chapter boundary. Light follows the line ID.
- Keep Greta registered under GRETA. shots.play draws her special bubbles on c01_g2, c05_g1 and c07_g3 and moves her rig to GRETA_speech for that frame to prevent double text.

Three lines for shots_c01.py
```python
from bg_kit import *
pair = PAIR('bg_cafe', SIDE, R=dict(face_yaw=0,look=(0,0)), live=dict(mood='freeze'))
line(globals(),'c01_g2',pair)
```

Tests and limits
- Ran single-process Python under ulimit -v 1500000 with PYTHONPATH=../pipeline. Executed KIT.md, registered examples in memory and rendered against the real line timeline with filmkit.core.render_frame.
- All 17 examples passed motionqa.begin/end/analyse at stride 1 individually, 2368 frames total, no waivers. Checked phrase reconstruction, word cap and all seven frost boundaries at five phases.
- Looked at the large JPGs and three four-frame sheets from filmkit.sheet.main with live in-memory frames. No production frames were written. Largest JPG under 0.5 MB.
- longform25/pipeline/fk longform25/bodyguard qa --pending --stride 1 exited 0 with an empty queue. Only scaffold cuts existed. Used the sheet API to stay within assets/kit_*.jpg.
- No final chapter cuts, cross-cut continuity or full film verified. Examples demonstrate techniques, not storyboard coverage. Changing cafeteria crowd phases triggered KID pop/seat hits in an earlier synthetic test on cache misses. Final cafe examples use freeze. Check moving crowd shots separately.
