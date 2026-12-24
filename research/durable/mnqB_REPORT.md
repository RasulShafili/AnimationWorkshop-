Midnight c03–c04 review for Claude
Files changed in longform25/midnight are shots_c03.py and shots_c04.py. No shared edits.
Records in research/durable are mnqB.md, mnqB_findings.md and mnqB_REPORT.md.
The existing loader picks up the changes. Example from the workspace root
    ulimit -v 1500000; export FK_WORKERS=1
    longform25/pipeline/fk longform25/midnight qa --shots c03 c04 --stride 1
    longform25/pipeline/fk longform25/midnight stale --shots c03 c04 --workers 1

Each row lists global frames sampled, including first and last. Ranges are not continuous playback.
01 MUST fixed 3716–3964. Ben at adult scale, shoulder clear of counter. Price and cold bubbles retargeted.
02 MUST fixed 3716,3965,4768,6328 and exits. Wrist crosses frame, time upright. Some text briefly hidden before reveal.
03 SHOULD fixed 3459–3508. Snowball fills the insert between grin and throw.
04 SHOULD fixed 5113–5162. Isolated Omar's lip bite. Teeth remain small at phone size.
05 SHOULD fixed 3551–3558,3573–3580,3595–3602,3618–3625,3654–3684. Tracking dots. Four fragments after shelter.
06 MUST fixed 5320–5389,5825–5893,5999–6091,6385–6476. Roof clipped inside right pane and behind Ben.
07 MUST fixed 6658–6718,6991–7145,7144–7151. Worried brows, look away, swallow, smile fades. Swallow is a small lift and blink.
08 MUST fixed 5438–5608,5647–5728,6092–6206. Kit finger, thumb, swipe and writing grip. Pen reveals text.
09 SHOULD fixed 6609–6657. Omar raises wet eyes and tilts his head.
10 MINOR fixed 6991–7053. Dog hops closer with grounded shadow. No sit pose.
11 MINOR fixed 6207–6327. Stack ends at 21 sheets on Dec 30.
12 SHOULD fixed 5608–5647. Direct cut from held photo to list.
13 SHOULD fixed 6549–6608,6893–6990. Same roof in visible dusk window.
14 MINOR fixed 6943–6990. Omar raises hand to his own chin.
15 MINOR fixed 3716–3834. Mom grips cart.

Reviewed all 54 shots, boundary shots 56 and 111, four samples with spoken text, eight-frame motion strips and selected native frames or crops. Used Python, filmkit and PIL in /tmp.
Kept the offered pretzel, visible lowered phone, small chess moves with tally close-up and existing retelling CUT_JUMP waiver. No new waivers.
No audio, sound sync check, assembly, package or end-to-end screening. No pixel comparison to the thumbnail.

Ran fk . render --no-overview --shots with full IDs for 31 distinct changed shots (12 c03, 19 c04), FK_WORKERS=1 and 1500000 KiB cap.
Ran fk . qa --shots by chapter and changed IDs at stride 1. Corrected head, elbow, edge and depth hits and retested. Final affected checks zero hits.
A follow-up QA process ended with 143. Retested affected IDs. Final fk . qa --pending --stride 1 found an empty queue.
Ran fk . stale --shots c03 c04 --workers 1. 54 shots checked, 0 stale and 0 missing.
Review used custom JPGs with two shots per page. Full size was selective, including native detail crops. Motion strips target action peaks, not every movement.
