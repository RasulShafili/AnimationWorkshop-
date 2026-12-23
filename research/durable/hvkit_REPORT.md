# Heavier kit handoff to Claude

Ready in longform25/heavier
- hv_kit.py, cast.py, sets.py, shots.py, motionqa_cfg.py, KIT.md
- assets/kit_cast.jpg, kit_props.jpg, kit_inserts.jpg, kit_examples.jpg, kit_crossing.jpg, kit_sweep.jpg
- Recovery log and this report in research/durable. No chapter files, voices, scripts, set sources or frozen films edited.

Use in a chapter with CUTS already defined
```python
from hv_kit import Frame, cut
def ask(s):
    with Frame(s) as f: f.dialogue(("BEN","scale"),("OMAR","omar"))
```
Register ask on c03_o1 with cut("hv_yard:day","ask","pair",dlg=True). KIT.md has ten executable examples.
Import first_cut and first_picture together in c01 and c04. Use a unique action with sweep="back" or "forward" on incoming cuts.
Frame supplies live stages, marks, wardrobe, plaster, doors and graphite. Keep custom set animation options in Frame.
Use Frame(write=seconds) for the two yard pencil updates. For inserts use f.hand(write=progress).
Use Frame alone for gorge +face and +ben. Give count, cable, damage and bridge state explicitly.
Omar wears green per lead. The film-local gorge adapter maps the fixed puller seeds to the registered cast.
Left plaster begins c04_n7. C08 has 99 different short signatures plus a webbed print. Flashbacks restore earlier states.
Only c07_n13 reduces the weight. The real line has 10.34 seconds before the next line and ink clears at 9.74.
The one soft THUNK belongs at Frame.thunk in shot seconds. Default offsets from each line start in seconds
c02_b2 .94, c03_b1 .26, c03_n6 3.48, c03_b2 .28, c04_n2 4.70, c08_m1 .30.

Checks run with ulimit -v 1500000, FK_WORKERS=2 and one Python process at a time
- python3 hv_kit.py sets — 31 distinct storyboard keys baked at 2400×1350. No stand-ins.
- python3 hv_kit.py examples — ten real-line examples rendered. Inspected the sheets and corrected framing and grips.
- python3 hv_kit.py qa in two groups — 795 preview frames at stride 1, zero hits after corrections. Rechecked signed separately.
- ../pipeline/fk . qa --pending --stride 1 exited 0 with an empty queue. No production chapters present.
- ../pipeline/fk . sheet --out /tmp/heavier-kit --shots c01_n1_01 c03_b1_01 c03_n9_01 c05_n2_01 c07_n13_01
  Inspected four samples per example from temporary real-timeline renders. Also checked both directions of the sweep.
- Local Cairo probes and assertions checked 225 storyboard rows, 100 unique puller IDs, all five warning fields,
  non-trigger lines and reverse steps. Pixel comparison of the shared c01_n1 and c04_n1 frame at 1 second matched.

Limits
- No full-film render, production chapter QA, audio mix or chapter-specific blocking. The sound pass must add the THUNK.
- hv_state checks declared overrides and stage snow. It cannot inspect arbitrary drawings. Collision and seat checks still need eyes.
- The gorge has moving floors. WALK excludes gorge stages. Check deck, bridge, straps and cabin contacts in chapter strips.
- SWEEP uses the previous final picture in full-size output. Quarter-size QA omits the outgoing image.
- The protected film.toml still has the previous film title. Left it untouched.
