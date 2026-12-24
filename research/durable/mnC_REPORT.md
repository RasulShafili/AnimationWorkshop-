Midnight — mnC handoff to Claude
Files under longform25/midnight: shots_c05.py (revised), shots_c06.py and shots_c08.py (new).
Progress in research/durable/mnC.md. Shared kit, speech and other chapters untouched.
68 storyboard beats: 20 + 20 + 28. fk discovers the three modules automatically.
Three-line example from workspace root
export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
ulimit -v 1500000
longform25/pipeline/fk longform25/midnight qa --shots c05 c06 c08 --stride 1 --workers 1

Checks run
- fk qa --shots by chapter or batch, stride 1, one worker. Rechecked changed shots.
- Four samples per shot with its line, plus neighbouring-frame strips for action.
- fk render --shots in batches with free -m before rendering. Used two workers.
- No sound, assemble, package, publish or whole-film check.
- Reviewed images and timing against the visual checklist, no continuous playback.
- Reasons in WAIVE cover close crops, stillness, photo motion, rotated watch text,
  Rosie arriving on the cut, sideways bed rigs and the phone-screen caller.

Watch closely in editorial review
- c05_n1_01 depends on the very last picture of c04. Recheck after any c04 change.
- c05_n2_03 portrait approximates the pose. c05_n3_01 counts on the phone back.
- c05_o2_02 runs to Mum without a party hat. c05_n7_01 grips the box at the side.
- c06_n3_01 cuts to Rosie seated. No continuous descent or knee contact.
- c06_n7_01 cuts straight to tears.
- c06_n7_03 gallery changes the day 20 door only. Day 31 turns rather than stepping.
- c08_n2_01 both react together but the nearer arm obscures Ben's reach.
- c08_b2_01 fingertips approach the eyes, with brief partial overlap on the second.
- c08_n6_03 dog stands over shoe. c08_n9_02 no explicit date-check gesture.
- Final photograph and nicked ear are visible. Phone laughter belongs to the sound pass.

Delivery checks
All 68 rendered to longform25/midnight/out/frames. No unwaived hits in scoped checks.
Final five corrections: fk qa stride 1, render, fk sheet and seven-frame strips checked.
fk stale --shots c05 c06 c08 --workers 1 returned zero stale and zero missing.
Used scoped QA instead of --pending, which included all 216 registered shots across teams.
The lead's full-film motion pass is still needed after the last shared edits.
