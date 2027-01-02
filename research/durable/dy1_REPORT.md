Daisy c01 | helper dy1 | ready for lead render
Chapter source in longform25/daisy/shots_c01.py. Filmkit finds it automatically.
34 distinct shots for the 14 recorded lines. 13 cuts inside the first 30 seconds (26/min).
No shared module edits. No film render, audio, assembly, package or publish.
Use from the workspace root, running one check at a time
    ulimit -v 1500000; export FK_WORKERS=1 OPENBLAS_NUM_THREADS=1
    python3 longform25/pipeline/dupshots.py longform25/daisy | grep '^c01' || true
    longform25/pipeline/fk longform25/daisy qa --shots c01 --stride 1
The first frame reads at 320 px. The two-eye reflection uses the real Crow rig twice.
Side-view ear drawn locally with the 9 cm prop to avoid the front-view pencil on the nose.
c2 uses the kit's aligned TALKBOX across two angles. A dialogue lock would force the entire line onto each angle.
The case reverse has Crow speaking off screen at left. The case front shows him through the glass.
n7 and n8 use moving shoe views. n9 shows the back of Crow as his hand starts up.
Details and decisions in research/durable/dy1.md.

Lead revisions at 22:45
Crew-cut KID6 laughs and apologises. The name is written with the period and the chalk snaps.
Crow's shadow has a round head, spread wings, beak and tail. The ear has an inner contour.
Jam has shine, seeds and a crumb beside the right ear. A matching bitten toast stays on the desk.
The kit keeps the short sentences together. Crow's four-word warning over the class stays in one bubble.

Checks completed
- Ran py_compile and dupshots.py, 34 actions for 34 shots, no c01 duplicates, longest 5.0 s.
- fk qa --shots in serial batches, stride 1, all c01 shots passed after fixes and documented waivers.
- Waivers cover clasped arms during bends, deliberate edge crops and the two tiny reflected images.
- fk qa --pending --stride 1 had no pending list. Used direct render_frame samples in place of missing rendered frames.
- Inspected 3 stills with text and 6 neighbouring frames per shot against VISUAL_QA and the owner checklist.
- FFmpeg silent 30 s sampling clip at 480x270, 6 fps. tools/camera_meter.py measured 28% strong (141 usable pairs).
- Maximum camera push sampled across shots was 1.237x. Case insert was reduced and retested.
- Temporary QA results, JPGs and sampling clip are under /tmp/dy1* on this machine.

Limitations
- c01_c2_02 is dense. The far students are partly hidden by nearer rows. This is the slowest classroom QA shot.
- c01_n7_01 is deliberately at shoe height. Ducking pupils enter the lower corners in close foreground.
- No final-speed continuity or audio playback check. Word cues use the supplied real timing. Final render is the lead's job.
