Enemy King shot kit | ekkt
Ready for chapter authors with provisional art. Use from longform25/enemyking.
Files created there
  ek_kit.py, cast.py, sets.py, shots.py, motionqa_cfg.py, KIT.md
  assets/kit_0.jpg through kit_5.jpg, kit_chain.jpg, kit_lace.jpg
Logs in research/durable/ekkt.md and ekkt_REPORT.md.

Three-line chapter example
    from ek_kit import *
    shoe = SHOE('RUFUS','BEN','ek_bridge',tie=lambda f:f.u(.1,.9))
    line(globals(),'c01_n3',shoe)

Daisy camera and dialogue tools, Filmkit chapter discovery including c07a/b,
8 chapter lights, automatic clover wipes, SHOE, BACKSTEP, CHAIN, LOWWORLD,
CARRY and DOMINO. See KIT.md for arguments and the gallery replay command.
Only the two MATCH views stayed locked in the gallery. 20 of 22 cameras moved.
Filmkit registered 14 chapter edges. No chapter files were present to load.

Ran shell inspection, cp/sed and single-process Python edits and checks.
Ran the KIT.md gallery with PYTHONPATH=../pipeline and film.load('.').
Rendered all 22 samples and personally inspected six JPG pages plus chain and lace.
Called motionqa.install, begin/end, analyse at stride 1 on isolated sample beats.
2,573 sampled-beat frames, zero remaining hits. Rechecked affected beats after edits.
Checked 2 and 30 people in each chain view with crawl and pull.
Maximum measured distance from ball centre to preceding ankle under 1e-9 px.
Ran longform25/pipeline/fk longform25/enemyking qa --pending --stride 1.
Exit 0 with empty pending list. This did not validate any production cuts.

Missing at final check
ek_people.py, ek_things.py, ek_placesA/B/C.py and all shots_c*.py.
Fresh imports select real modules when available. Review sheets use stand-ins.
Real costumes, crown clearance, T.knot size, floor marks, night and live layers,
full dialogue visibility and continuity between actual cuts remain unverified.
No rendered film frames for fk sheet. Used the permitted kit JPGs and both checklists.
Bubble placement skips a phrase if every tested slot intersects registered heads.
Reframe any such crowded dialogue before final render.
