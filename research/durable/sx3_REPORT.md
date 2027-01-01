sx3 | scared | chapters 4 and 5

Film files: longform25/scared/shots_c04.py and shots_c05.py.
Progress and handoff: research/durable/sx3.md and sx3_REPORT.md.
Existing chapter registration and voice timeline are unchanged.

c04: Juno nightwear and hair, warm doorway, Dad pulled from bed,
falling planters, shake, three faces with sinking reflections, staged shock.
c05: sunset kitchen, tears, audience wave, mayor at lit podium, turned backs,
braced furniture pushes, brothers and string, corridor blackout and hold,
bedtime outfit, moving party light across the eye.

Example from workspace root
ulimit -v 1500000; export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
longform25/pipeline/fk longform25/scared frames 11552 11607 11662 --to /tmp/sx3/frames
longform25/pipeline/fk longform25/scared sheet --out /tmp/sx3 -n 3 --shots c05_n5_01

Checks used fk frames, fk sheet and fk qa --workers 1 --stride 1 --shots in batches.
Scratch JPGs and QA logs under /tmp/sx3. Used ffmpeg for scaled still review.
Earlier pass recorded c04 and late c05 still reviews and targeted QA in sx3.md.
Resume checked kitchen, hall and pushes at 960px, plus c04 crowd frames 9887 and 9995.
Kitchen and pushes passed 395 and 188 frames. Mayor and promise clear in hall batch.
Entrance passed 101 frames after documenting the near shoulder crop.
The crowd is represented by seated actors and receding rows of heads.
b3 keeps continuous dialogue with a whip to both brothers, then Milo's reverse.
No full film render, playback, audio review or whole-film pending scan.
Earlier completed batches were not repeated against later shared cast edits.
c04_n8_02/03 passed 204 frames with the verified uniform colour match waived.
