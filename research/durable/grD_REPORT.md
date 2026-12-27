Gull Rock c07 / c08 · grD handoff
Source files in longform25/gullrock are shots_c07.py (39 rows) and shots_c08.py (27).
No gr_* edits, audio work or changes to any other chapter. Filmkit discovers both modules.
How to use
    ulimit -v 1500000; export FK_WORKERS=1
    longform25/pipeline/fk longform25/gullrock qa --shots c07 c08 --stride 1 --workers 1
    longform25/pipeline/fk longform25/gullrock render --shots c07 c08 --workers 1
CUTS use line word cues from global.json. Shared count_at reads words.json.
The GAP begins 150 ms after the onset of “eleven” and continues through c07_n8.
Holt glances toward the door before Arthur's close shot. The four rolled pairs move separately.
The short memory at the end of c08_w1 uses the child rig with Holt's colouring.
Checks completed
Serial /tmp/grD.py previews, all 66 shots at 12/50/92 percent and selected seven-frame runs.
fk qa --shots in stride-one groups. After fixes every affected shot passed, including the revised race.
See WAIVE in each chapter for the crops, foreground occlusion, swan perspective, stair motion,
reverse reach to the bed rail and the memory cut. Pre-render checks are not a full film QA pass.
c07 rendered 3232 frames, inspected 3 frames per shot from output JPEGs.
c08 rendered 2527 frames, inspected 3 frames per shot from output JPEGs.
Weak spots for lead review
c07_n2 uses the revised shared race, with Ben landing back aboard. Pedal insert favours the crank.
c07_n3 has a falling crumb rather than two fully animated hands tearing bread.
c07_n7 pillowcase snag and c07_n10 removal are stylised. No separate latch insert or seconds needle.
c07_n9 Holt's glance is brief. Reset is played as a walk past the line.
c07_n12 uses gallery travel, no leaf from the case. Short sock insert is brisk.
c08_n1 sleep gesture is subtle. c08_n6 sandwiches use toast art. No wristwatch close-up.
c08_n7 bedding is staged front-on. c08_w1 and w3 use voice-driven mouths without speech bubbles.
Not verified with sound, in a full edit, or against future changes to the shared drawings.
Resume verification
11 saved stride-one QA batches cover exactly the 66 assigned IDs. Zero unwaived hits,
zero render errors, no c07/c08 IDs pending. Extra QA samples cover adjoining cuts.
Checked all 5759 JPEG headers for 1920x1080 dimensions. No full pixel decode of every frame.
Refreshed fk sheet --shots c07 c08 -n 3 and revisited the GAP page.
Progress and per-shot checklist in research/durable/grD.md.
