# lcA • lunchchef opening
Ready for lead review. Shot-scoped stride-1 QA passed in batches before rendering, with waivers below. The one-worker render finished in 1179 seconds.
Source files are longform25/lunchchef/shots_c01.py and shots_c02.py.
Filmkit auto-discovers both. No kit, other chapters, voice, script or config edits.

Example from workspace root
    export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
    ulimit -v 1500000; longform25/pipeline/fk longform25/lunchchef qa --shots c01 c02 --stride 1 --workers 1 --out /tmp/lcaCheck
    ulimit -v 1500000; longform25/pipeline/fk longform25/lunchchef render --shots c01 c02 --workers 1 --no-overview

72 storyboard pictures use 64 Filmkit slots. Six short c01 word cuts share plates because the 48-frame minimum pushed the radiator over the sink line.
c02_g1 and c02_g3 each cut just ahead of “And” inside one dialogue to hold the same speech bubble.
Words matched against out/words.json via aligned global.json lines. No absolute frame cues.
HOT uses q.HOT. To land the tail at the cheek the c02_g2 lens is (1045,730,3.81+.06*u). Compare c11 separately.
Inspected three samples per lens and eight adjacent frames for 15 fast actions using serial filmkit.core.render_frame and PIL.
QA waivers in chapter files cover transformed gallery and hatch table floors, a distant pupil sharing Grubb’s colour, and Ben outside two dialogue close-ups.
Small gags include the teacher’s 2 + 2 = 5 and the all-Ben lunch rota. No extra older-film cameos.

Weak spots for lead review
- c01_n1 the headmaster fills the opening aisle. Many more faces arrive on the wide cut.
- c01_n4–5 the sink hides the mop strings. The cooking smile replaces the ladle reflection. The seated pair is isolated by the wall.
- c02_n1 the return roll and apology are compressed. c02_n2 the spoon carries the emphasis instead of a finger count.
- c02_n7–8 the lemon, tissue, recipe and colour chart are simplified. No separate younger Grubb model.
- c02_g3 Grubb lowers the carton while the stove stays visible. The handshake, bolt and apron are inserts or cuts.
No audio, assembly, package or full-film checks.
Output in longform25/lunchchef/out/frames/00000.jpg through 04063.jpg. Checked all 4,064 JPEG headers at 1920×1080, largest 480,339 bytes.
Inspected all eight rendered review sheets, three samples per lens, and selected larger frames. No continuous playback.
The render repopulates Filmkit’s pending QA list. No shared pending-list pass after render.
