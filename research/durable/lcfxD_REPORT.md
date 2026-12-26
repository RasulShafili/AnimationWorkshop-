# lcfxD • lunchchef c07 and c08
Ready for lead review. Changed longform25/lunchchef/shots_c07.py and shots_c08.py only in source.
Progress and report in research/durable/lcfxD.md and lcfxD_REPORT.md. No shared code edits.
Rendered 32 c07 and 25 c08 shots into out/frames after B skin and C hand and shirts were logged done.
Filmkit updated its output indexes, QA files and JPG sheets. Existing frames retained for seven current cuts.
## Recheck from workspace root
    export FK_WORKERS=2; ulimit -v 1500000; F=longform25/lunchchef
    longform25/pipeline/fk "$F" stale --shots c07 c08 --workers 1 --all
    longform25/pipeline/fk "$F" sheet --shots c07 c08 -n 3
## Lead points
c07 n1 • mixed outfits and detached timer → two numbered strips and referee looking down at wristwatch.
n2_02 • blank snow → two netted goals, perimeter fence, roof and cast shadow, no tracks.
r1 • clipped 40 px bubble → 54 px and repositioned over both angles.
n9_02 • closed eyes and faint mouth → open gaze down at cake, broadening smile.
n10_01 through n11_02 • bite below frame → two line-timed fork lifts, plate, eyes and mouth in view.
n12_03/04 • boot crop → overhead Ben, two tracks together, one turns to the doorstep.
c08 n4_03 and g1 • shock → spoon, swallow, searching eyes, small smile through Sugar.
n7_01 • plaque → folded apron, reading glasses, mug and framed Frank in sequence.
n7_02 onward • outdoor apron and net → plum coat, scarf, curls, no net or reading glasses. Kitchen flashback retains workwear.
n8_02 • silent idle pair → colleague gestures and mouths question, Grubb smiles carrying milk and plates.
## Additional weak shots
c07 n6_01 • comic fall expression → subdued sad face.
n7_01/02 • painted second sleeves → seated rig reaches through dinner push.
n8_02 • party guests in light clothes → puffers and scarves.
n8_03 • loose banner view → closer GOODBYE framing.
b1 • partial guest head beside Ben → cleaner close-up.
c08 n1_03 • date fragment → clear portrait of Crumb.
n1_04 • tiny adult in bib → larger baby head, suit hidden by bib.
n2_02 • cropped folder → inspection folder on visible worktop.
n3_02 • cup handle cropped → centered both cups.
n4_01 • cups mostly out of frame → both rims and Grubb’s gaze visible.
n5_02 • tight plate edge → wider tilt insert.
n5_03 • weak glance → C.floor_look timed to the last words, held down.
n6_02 • rotated closed folder → folding cover over visible paper.
n10_01 • phone beside hand → grip and head turn toward phone.
n10_03 • tiny cropped recipe folder → full book and Sunday stadium notice.
## Checks and limits
Ran leadsheet.py -n 3 -c 6 -w 260 -p 1, fk qa --shots groups --stride 2 then 1 --workers 1, fk render --shots groups --workers 1 --no-overview.
First stale scan accidentally ran film-wide with FK_WORKERS=2. Later scans scoped to c07 c08 with one worker.
One render exited 143 after two shots. Pending shots rerun. Final stale --all sampled 4 frames in each of 64 shots, zero differences or missing frames.
Stride 1 in eight scoped groups covered all 64 shots with zero unwaived hits. Shared --pending included unrelated chapters.
Two new exceptions for Frank in n7_01, POP and FEET_OFF_FLOOR, describe a framed portrait entering the insert. Existing exceptions remain in source.
Inspected rendered sheets, fork contact 19120, smile 18874, packing strip and corrected tracks. No audio, assembly or continuous playback.
Remaining limits include stylised overhead Ben, oversized watch for readability, brief packing beats and approximate hand contact on the dinner slide.
Ben crosses in front of Rosie’s legs. Frank’s photo comes back out between cuts. Milk and plates carry the busy gesture without extra dialogue.
