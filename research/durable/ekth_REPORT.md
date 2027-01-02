# ekth handoff to Claude

Ready in longform25/enemyking/ek_things.py and THINGS.md.
All 21 insert names, clover, lace and string tools, requested props, cart, both rollers and effects.
Reviewed assets/things_{lace,props,action,first,middle,last,hook,grip,rescue}.jpg.
Progress in research/durable/ekth.md.

```python
from ek_kit import T, ins
shoe_detail = ins(lambda f,c: T.ins_knot_steps(c,f.p,f.t,hands='king'))
flat_iron = ins(lambda f,c: T.ins_mill(c,f.p,f.t,item='crown'))
```

Use THINGS.md for line IDs, variants, anchors and scale. T.knot size is tied width in pixels.
ins_string572(touch=True) adds Ben's hand for c06_n6. This is a detail of the long string.
ins_wrist shows a loose loop in Ben's left hand as directed by c07_n15. No wrist binding.
ins_above is a schematic, white left and red right. Rufus retains a tied waist turn.
The repeated knots imply the offscreen length. They cannot all be counted in the crop.
Knot steps show loop formation in thirds, a stylised depiction of tying.

Commands run with FK_WORKERS=2 and ulimit -v 1500000
- Read source and references with head, sed, grep and cat.
- From enemyking, PYTHONPATH=../pipeline python3 -B with inline Cairo/Pillow review and checks.
- 21 inserts and 3 variants × 17 fractions at 320×180. All 408 frames opaque and distinct
  within each case. Cairo transform restored after every draw.
- Exercised both vehicle directions, effects, arc, waist, coil and taut endpoint.
- Executed the example above to construct two kit shots. Inspected the JPG sheets myself.

No missing requested function known. No chapter edits, timeline playback or fk motion QA.
Chapter integration, final grading, cue timing and cast-to-prop contacts still need shot QA.
Cast has its own small-scale costume art. Only the assigned props and inserts use this module directly.
