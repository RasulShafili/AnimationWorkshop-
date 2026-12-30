# ob_giants REPORT (2026-12-30)
READY: all six pictures of REVIEW_giants part B + c02_n1_03, waivers, recut.json. Details: research/openings/dec30/BUILD_giants.md,
before/after: research/openings/dec30/giants_after.jpg. Changed: giants/shots_c01.py, shots_c02.py, shots_c03.py, gi_kit.py (two new
functions, nothing old touched), recut.json; recut_old.json is new. Originals: research/openings/dec30/giants_bak/.
HOW TO USE (lead):
  1. fk longform25/giants render of the 7 shots in the SHOTS line, then qa --pending --stride 1
  2. python3 longform25/pipeline/recut.py longform25/giants      (reads out/frames, so only after 1)
  3. listen to joints 1 and 4
CHECKED: motion QA stride 1 on the 7 shots + neighbours = 0 hits; cut edges against words.json = 0 inside a word; frames looked at.
NOT VERIFIED: full render, sound at the joints, the film as a moving video, QA of the other shots (gi_kit only got additions).
MISSING: nothing from the job.
