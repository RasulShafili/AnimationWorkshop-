# Lunchchef shared kit handoff

Ready in longform25/lunchchef
- storyboard.md joins both boards. All 471 rows are identical and in source order, above the 420–450 target. Filmkit numbers beats within each line.
- sets.py routes all 24 board keys. No stand-ins.
- cast.py owns line and stage defaults. lc_kit.py supplies Frame, cut, reprise lenses, returning pictures, inserts, steam timing wrapper, palette, shutter and lc_state.
- shots.py discovers available chapter files. motionqa_cfg.py adds walk zones including the two dance table banks.
- KIT.md has twelve executable examples. assets/kit_*.jpg contains examples and review sheets. Progress in research/durable/lckit.md.

Three-line example inside a chapter
    import lc_kit as q
    def c03_n9_wall(s):
        with q.Frame(s) as f: q.CHAIR(f)

Register that action with q.reprise('lc_cafeteria','c03_n9_wall','CHAIR') in the chapter CUTS.
Use lc_cafeteria+dance+withsnow for the dance and lc_kitchen:night+sack for the second sack.
Use the line's stage for clothing. On mixed memory cuts select the source plate and grade.
Opening Ben wears a net without a bib. Grubb's reveal drops the shades from c11_n8.
The current taste painter chews through 1.12 s, freezes to 1.52, then breathes. Allow 3 s.
Frame clamps the painter's minimum clock to .22 to prevent an overextended first-frame fork.

Checks run with FK_WORKERS=2, ulimit -v 1500000 and one Python at a time
- python3 research/backlog/storyboard_check.py longform25/lunchchef passed. Also compared every board row.
- From film folder with PYTHONPATH=../pipeline OPENBLAS_NUM_THREADS=1 ran python3 sets.py and python3 lc_kit.py.
- Inspected all twelve 1024px previews, 24 plates, extra motifs and motion strips using VISUAL_QA and the registry.
- Inline Python checked 163 lines of wardrobe, five wrong state declarations, registry loading, shutter drawing and JPG limits.
- Inline motionqa.begin/end/analyse at stride 1 for 90 frames per example separately. Zero final hits. Dance first flagged 12 dancers above floor. Added table polygons only for +dance and reran successfully. No waivers.
- longform25/pipeline/fk longform25/lunchchef qa --pending --stride 1 exited 0 with an empty queue.

Limits
No shots_c files or out/frames at review. No fresh fk sheet, full timeline render, cross-cut QA, dialogue layout or shutter over final edits verified.
Examples are isolated demonstrations. Chapter builders still supply cues, acting, handoffs, blocking, snow variants and transitions within lines.
lc_state checks declared properties and selected helper inputs. It cannot infer missing props or inspect custom pixels. The drain protects green and pink by hue, so similar colours can survive.
Custom worm, hands and oar need visual review in the final crop. Numeric rig checks cannot cover every hand-drawn contact.
