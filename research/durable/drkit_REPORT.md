# Drawn shared kit handoff

Ready for chapter builders in longform25/drawn. Read KIT.md for the 32 beat examples and matching review sheets.
The six recurring pictures, PAGE tracing and peel, cat business, bike and FIX, beach roll and bridge, scribble, ladder and rescue are in dr_kit.py.
Frame owns live set layers, actor details and dialogue rigs. Use one per action.
Shots loads available chapter files through filmkit and skips only the two stock newfilm actions in c01.
The opening builder still owns replacing the starter chapter. No chapter files edited.

Example after importing dr_kit as q
    def c01_ink(s):
        with q.Frame(s) as f: q.PAGE(f,draw=.85+.15*f.p)
    CUTS=[('c01_n1',[q.reprise('dr_art:day','c01_ink')])]

Files changed in drawn
dr_kit.py, cast.py, sets.py, shots.py, motionqa_cfg.py, KIT.md
assets/kit_0.jpg through kit_7.jpg, kit_pages.jpg, kit_detail.jpg
Progress and report in research/durable/drkit.md and drkit_REPORT.md.

Tests run with FK_WORKERS=2, ulimit -v 1500000 and one python3 at a time
- PYTHONPATH=../pipeline python3 inline probes, from drawn. All 26 storyboard variants baked at 2400 × 1350.
  Pass dr_beach:dawn through q.cut or sets.stage to get dr_beach:sunrise. No stand-ins.
- Executed KIT.md Python blocks and rendered the standalone action and 32 beat examples via core.render_frame with synthetic clocks.
  Reviewed the JPGs against VISUAL_QA and the owner checklist. Corrected paper framing, chair crop, cat support, bristles and pen placement.
- Traced 16 PAGE subjects, tested each peel at .25 and .85, checked completed pictures. Trace order follows nearby dark marks.
  Watch for quick pen jumps between disconnected marks. Use the first wide brow contact then the EYEBROWS insert for both strokes.
- Registered 109 lines in memory. Checked all storyboard wardrobe lookups, warning cases and repeated-word cut selection.
  c01_n7 art room keeps fingers. Storm preview uses elbows. Transition is opt-in because the board calls for action cuts.
- longform25/pipeline/fk longform25/drawn qa --pending --stride 1 exited 0 with no pending shots. No motion coverage.
- longform25/pipeline/fk longform25/drawn sheet exited 1 because out/global.json was absent. No timeline written.
Missing verification includes final chapter cuts, continuous limb contact and motion, dialogue and real voice timing.
Other helpers are still editing the imported assets. Recheck shots against the final versions.
