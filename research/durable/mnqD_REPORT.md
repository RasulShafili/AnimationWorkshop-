Midnight c07 | mnqD | 24 changed shots rendered, 13 of 14 findings fixed
Edited longform25/midnight/shots_c07.py. No shared edits. Review log and numbered findings in research/durable/mnqD{,_findings}.md.
Use from longform25/midnight, after exporting FK_WORKERS=1 and setting ulimit -v 1500000.
../pipeline/fk . stale --shots c07 --workers 1
../pipeline/fk . qa --shots c07 --stride 1 --workers 1
../pipeline/fk . sheet --shots c07_n11_02 --big
Ran targeted fk render --no-overview --shots with full IDs, stride-one fk qa and Python/PIL sheets.
Viewed first, 1/3, 2/3 and last with line for 41 shots, both chapter boundaries, native-resolution busy crops and eight-frame strips.
Finding | status | inspected range and remaining limitations
1 | fixed | 13699–14055. Box stays on table out of shot. Ear rises beside whisper, lowers for laugh. Elbow at 13952 retested.
2 | fixed | 12927–13055, strip 13019–26. Smile forms, holds, falls with eyes.
3 | fixed | 13126–13255. Ink spans a third at 320 px. Tight palm crop deliberately excludes fingertips and watch.
4 | fixed | 11458–11652,11918–12067. Closer wet eyes and shoulders. Roof/birthday in preceding two-shot remain gestures.
5 | fixed | 12260–12366, strip 12349–56. Mutual lean and clock until 12351, then eyes. UNPAIR timing unchanged.
6 | fixed | 10952–11095, strip 11055–62. Staggered bows and clear fist. Some small eyes sit close to beards.
7 | fixed | 12564–12716,13256–13342. Shared right reach, left watch. Checked extension at 12570–77 and 13301–08.
8 | fixed | 11258–11305,11853–11917. Mixed listening, clapping and counting. Rear acting remains broad.
9 | fixed | 12367–12563, strips 12448–55 and 12459–66. Family case falls through cut. Grip outside close crop.
10 | fixed | 11458–11652,11918–12067,12927–13255,13622–13698. Shared reverse, plus blurred palm background.
11 | fixed | 11653–11714, strip 11681–88. Brief hand contact. Ben touches Omar with the watch hand.
12 | not fixed | 12612–12716. Kept shared c01 tableau and 3.5 s cut to preserve match and timing. Gold can cross face.
13 | fixed | 11779–11852, strip 11815–22. Panel jumps 11:58:20 to 11:59:50 on “jumps”.
14 | fixed | 10952–11095,11258–11305,11853–11917. Distinct guests. Ben’s bench position stays empty after he leaves.
No audio, playback, assembly or package. Switch to seated pair still uses an audience cutaway.
Stride 1 passed for changed shots in batches. fk . qa --pending --stride 1 passed, final queue empty. No new waivers.
First stale process exited 143. Split retry checked 14 then 27 shots at 4 samples each, zero stale or missing.
No continuous playback or independent full-chapter QA rerun on the 17 unchanged shots.
