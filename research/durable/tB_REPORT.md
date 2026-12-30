# tB · Ten Seconds · July and Friday

Chapters c03 (28 shots) and c04 (29 shots) are registered by the normal chapter loader.
Files in longform25/tensec
- shots_c03.py and shots_c04.py contain all 57 storyboard beats.
- ts_kit.py adds S(locked=False). True bypasses the default drift and zoom.
- ts_people.py adds P.wrestle(released=False). True leaves Ida’s seat empty so she can land separately.
- Progress and decisions in research/durable/tB.md and this report.

Three-line example for the lead, from workspace root
```sh
ulimit -v 1500000
export FK_WORKERS=2
longform25/pipeline/fk longform25/tensec qa --shots c03_ c04_ --stride 1 --workers 1 --out /tmp/tensec34
```

Checks performed
- Used serial Python with filmkit.core.render_frame for draft stills and review sheets. No film render.
- Reviewed three samples per shot beside words, plus eight neighbouring frames for fast actions.
- Checked against VISUAL_QA and the owner registry. Temporary JPGs in /tmp/tBv*, tBa*, tBb*, tBr*, tBtr*.
- Ran filmkit.__main__.main (fk qa) with an in-memory serial jobs iterator. Stock jobs.run forks even with one worker.
- Ran fk qa --pending --stride 1. Pending was empty, so the shot-specific passes are the evidence.
- Four unlit contacts in c04_n7. Checked kit camera coordinates at four fractions of each of the nine shots from the splash onward.
- c03_n8_02 and c03_r1_01 change time to childhood and back.
- Waivers in c04 cover the whip crossing Ben and Bell’s translation in the cab and out of the water.

Limits for the lead
- c03_n2_03 uses the library’s discrete car views during the turn. The framing is frontal with a lateral arc.
- c03_n5 starts at the stool with shopping already beside it. The neighbour sits and plays.
- c03_n6 compresses three scissor bites into the close-up before the clipping slides under the bed.
- The kit protects complete dialogue. The watch leads Omar’s warning, and the insect insert trails Rosie’s line.
- c04_n7 uses a chase and two pairs of moving hand inserts. c04_n9_04 holds on the rebound.
- c04_n9_01 is a stylised climb with a waterline mask. Check this cut in the final edit.
- No audio, lip-sync playback, full-resolution movie, assembly, upload or package verification.
- Final QA logs /tmp/tBfinal1.txt through /tmp/tBfinal8.txt cover 57 shots at stride 1. All eight batches returned zero hits with the documented exceptions.
