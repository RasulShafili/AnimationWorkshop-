# sx4 • scared c06
Ready for lead review. Changed longform25/scared/shots_c06.py only in the film.
Progress and report are research/durable/sx4.md and sx4_REPORT.md.
20 revised shots. No timing, voice or shared library edits.
- n1 wakes on impact, shoe tumbles through the boards. j1/j2 use converging roofs, gusts and a slip on the bin.
- n2 Juno braces the boy while he pushes the wardrobe left. Light spills out before Milo appears.
- n3 tighter lake tracking with passing reeds. n5/n12 foreground turns to the map.
- n8 warm shaft, three ladder exits and shoulder pat. n9 frown cuts to two feet settling in sequence.
- n10 eight waving groups pass the camera, then tears, laughter and Milo leaning in.
- b2/m2 tighter faces. n12 opposing dance rings. n13 wheel coasts to rest and light falls across three faces.

Three-line still example from workspace root
    ulimit -v 1500000
    export OPENBLAS_NUM_THREADS=1 FK_WORKERS=2
    longform25/pipeline/fk longform25/scared frames 13737 16642 17465 --to /tmp/sx4proof

Verification
- Ran filmkit qa --shots in batches --stride 1 --out /tmp/sx4qa via runpy with jobs.run serial in memory.
- All 49 c06 shots covered, zero outstanding hits after documented waivers. fk qa --pending --stride 1 found an empty queue.
- Reviewed fk frames large, filmkit.sheet.main three-frame pages and six-neighbour strips in /tmp/sx4proof.
- c06_n1_02.jpg supersedes rows 2 and 4 of c06_n1_01.jpg after eye and shoe timing corrections.
- Used direct serial core.render_frame previews since draft.py starts four workers.
- Checked owner registry and VISUAL_QA. Waivers cover balance, wall photo, sleepers, hatch, insert furniture, family track and feet.
Limits
- The shoulder pat is quick and the hand blends with the warm sleeve. Check frame 16642.
- The eight groups pass in a single track, so edge groups crop as they enter and leave.
- Only stills and frame sequences checked. No film render, playback, audio sync review or publishing.
