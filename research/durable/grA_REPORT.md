# Gull Rock c01 and c02 • grA
Files created in longform25/gullrock are shots_c01.py and shots_c02.py.
Progress and handoff are research/durable/grA.md and grA_REPORT.md.
Shared engine, cast, sets, script, timeline and sound unchanged by grA.

From the project root
    export FK_WORKERS=1 OPENBLAS_NUM_THREADS=1 && ulimit -v 1500000
    longform25/pipeline/fk longform25/gullrock qa --shots c01 c02 --stride 1 --workers 1
    longform25/pipeline/fk longform25/gullrock sheet --shots c01 c02 -n 3

c01 passed stride 1 after documented exceptions, rendered 1511 JPEGs with fk render --shots c01 --workers 1.
Inspected all five 3-frame rendered sheets at 320 px per frame. Clicker changes 209 through 212.
28 compositions in 27 registered shots. The third ledge angle cuts on “breaking” inside c01_n1_02.
Nine 48-frame narration shots cannot fit before the recorded question at 13.50 seconds.
c02 has 43 registered shots. Stride 1 passed in 16 batches. Rendered 3117 frames with fk render --shots c02 --workers 1.
Drew single-process contact sheets for both chapters, inspected every row and six-frame strips for 16 motions.
QA waivers in the chapters explain deliberate crops, reverse perspective, tram skids, bench positions, table descent and judge eyeline.
Limitations
- c01_n1 clock and grip take priority over seeing the sea. Thumbs are clearest in the reverse.
- c01_n2 uses POV hands and cuts directly to the oil. No pocket retrieval.
- c01_n3 jar lid and gull egg are small. Jam appears between shots. No tongue animation or Holt reaction insert.
- c02_n1 and n3 show representative guards and passengers. No literal forty or sixty in view.
- c02_n4 police viewpoint uses the broken bank interior. No separate police or reporter rigs.
- c02_n7 keeps the regular cast and striped costume for the wedding recollection. No separate young variants.
- Count and Arthur's warning use offscreen speech over inserts. No sound, assembly or upload checks.
- c02_n2_03 shows the tram through the wall without an animated bell. The brake close-up follows the word by about one second.
- c02_n9 shows the flame catching without animating Elsie's fingers on the wick. The last shot uses the full LINE.
- Reviewed stills and consecutive strips, not continuous real-time playback or the assembled soundtrack.

Final verification
- fk sheet --shots c02 -n 3 produced eight pages. Inspected all eight and the c01 to c02 transition.
- Final combined fk qa --shots c01 c02 --stride 1 --workers 1 passed, exit 0, after documented waivers.
- 4629 frames checked including one adjacent cut sample. Both assigned chapters cleared the shared pending list.
- Scoped by chapter because the global pending list included concurrent builders' work.
- Verified all 4628 JPEG headers, dimensions and end markers, 00000.jpg through 04627.jpg in out/frames.
- 1920×1080. Largest JPEG 739990 bytes. No other film, audio, assembly, package or publishing work.
