heplB | Four exterior sets ready for shot integration. Roof has a separate key.
Created longform25/healer/he_outside.py, he_outside_test.py, PLACES_B.md
and assets/placesB_{bank,valley,out,street}.jpg there.
Progress and report in research/durable/heplB.md and heplB_REPORT.md.

Three-line example for c07_n12, with scene s and normalized progress p
import he_outside as B
stage = 'he_bank:dusk'
B.live(s, wave=p)

Import before stage resolution in each worker. Set the shot stage and call live once before flush.
See PLACES_B.md for states, marks, walk zones, seating, depth and usage.
At c07_n14 keep wave=1, glow=0 while animating yawn. For c06_n10 drive fall=0..1.
Six ambulances, water, bridge, runners, sheets, queue and rain require live.

Read sources with cat, grep, head, tail, sed. Checked status and file sizes with git status and ls.
Ran separately from longform25/healer with bank, valley, out and street
ulimit -v 1500000; FK_WORKERS=2 PYTHONPATH=../pipeline python3 he_outside_test.py bank
Checked SL.check on the four base keys, camera availability, marks and walk data.
Checked 300 distinct positions, adjacent spacing and symmetry of all 299 grip targets.
Inspected every JPG with two test actors, including bank details and four stages of the fall.
Rechecked after adjustments to crowd clearance, broken span, planter and queue.
The final ramp exit mark change did not affect the sheet actors.

Limits
Set tests only. No shot changes, voice timing, fk motion QA, film sheet or continuous playback.
Stage-loader and chapter integration belong to the lead. Test actors use library defaults.
High and low views are plate crops. No alternate 3D perspective.
Runners are stylized numbered distance figures. Named close-ups and the link to Ben need shot rigs.
The street shows 18 queue positions extending off screen. No separate next-town panorama.
