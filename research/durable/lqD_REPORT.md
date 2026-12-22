# Last Place, chapters 7 and 8
See lqD.md for checkpoints. Findings numbers match lqD_findings.md.

1 Fixed 13199–14119. Carry double, Rosie tears, Ben reaction and invitation. Deposit implied during memory.
2 Fixed 13053–13442 and 15202–15270. X429 in brown suit, crew cut, beard, knees folded, hands clasped at shoulders. Arms overlap in profile.
3 Fixed 12873–13198. Suspended shard reflects running feet as Ben collapses. 14120–14316 Rosie orbits Ben as scripted.
4 Fixed 13053–13198. Follow pink down steps to Ben’s shocked profile. Initial hint partly behind the row.
5 Fixed 14317–14562. Same passenger through both rest shots, seated on swap. Transfer to chair is across a cut.
6 Fixed 12131–12202, 14563–14889, 15331–15441. Teal mesh. Kit removed for passengers. Six riders overlap.
7 Fixed 14563–14764. Hands at grip, walking stance and held camera. Omar is on the landing.
8 Fixed 15894–16025. Gold lens follows actual medal on board. Inscription readable at 320 px in both views. Pink runner visible.
9 Fixed 16026–16202. Eye contact, two chairs, steam, skyline. Parents stand as spoken.
10 Fixed 16417–16767. Moving bleachers, closer grassy rail, elbow and wrist motion. Different shirt for X356.
11 Fixed 16858–17004, 17191–17253. Front arc, jog beside bench, both visible during reply.
12 Fixed 16276–16337. Jog through the snap.
13 Fixed 16768–16857. Larger framed photo and school pennants. Bins remain behind Omar.
14 Fixed 11942–17407. Stride one, also analysed without waivers and reviewed categories. Waivers remain.
15 Checked 11941/11942 and 17407. Intentional crack to race cut. Pigeon airborne in colour at end.
16 Fixed 15654–15771. Rosie cheers beside the coach.
17 Fixed 13570–13680. Rosie faces Ben with tail on her mouth side. Distant pair.
18 Fixed 15245–15255. Elbow below bite. Small food against a big hand.
19 Checked 12616 and 14279. Kept the grass landing and medal. Waivers in c07.
20 Fixed 16203–16416 and 16858–17407. Small pigeon eye confirmed at 17160. Flags behind cast.
21 Fixed 17311–17362. Rosie keeps jogging through the pause and rests at release per L3. This shifts the storyboard stop.
22 Fixed 16301–16416. Raised flags and poles now draw together. Ben waves close to a pole.

Files in longform25/lastplace
shots_c07.py, shots_c08.py, lp_kit.py (passenger basket states), lp_duo.py (optional invisible row culling).
Progress and findings alongside this report. Existing frame files replaced only for selected shots.

Reuse from the film directory for a single-process visual check
    export FK_WORKERS=2
    ulimit -v 1500000
    ../pipeline/fk . sheet

Ran serial filmkit render.write_frame under shot locks, motionqa_run collection in batches,
filmkit.qa.main with --stride 1 --load and chapter IDs, plus PIL and ffmpeg contact sheets.
Used chapter scope because the shared pending list also contains another helper’s work.
Visual sampling covered starts, thirds, ends and targeted details. No continuous playback.
At 17407 a distant walker passes close behind Ben’s hair. The pigeon crosses the fountain.
No audio, assembly, packaging or edits to dialogue, voices or timing.
Final stride 1 after reviewed waivers: c07 49 shots / 3830 frames, c08 21 / 1636. Zero hits in each.
