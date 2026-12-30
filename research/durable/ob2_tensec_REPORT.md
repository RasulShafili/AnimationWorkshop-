# ob2_tensec: two rejected pictures fixed
Ready
- c01_n1_01: Ben has one pair of arms, both from his own rig. Clap contact on frame 12, the 10 lights up on the same frame.
- c03_n1_01: Omar holds the ruler in his own arm, from the face down to the paper. No arm from outside.
- c01_n2_01 not touched.
Files: longform25/tensec/shots_c01.py (first_clap + its ins line), shots_c03.py (omar_ruler, omar_arm, plan).
Sheet: research/openings/dec30/tensec_after.jpg. Notes: BUILD_tensec.md, line "FIX:".
Use (lead, from longform25)
    export FK_WORKERS=2
    re-render actions c01_n1_a1 (frames 0-47) and c03_n1_a1 (3642-3791), then the premaster
    python3 pipeline/recut.py tensec
Checked
- 6 full-size (1920x1080) moments per shot looked at: never more than two arms and two hands.
  The spark move came after the full-size look of the clap; that version was seen at 800x450.
- All 48 + 150 frames drawn: one rig per frame, no errors. Largest hand step per frame: 1.6 % of body height (clap), 0.65 % (ruler).
- Shot frame ranges are the old ones. git diff --check clean.
Not verified
- No fk, no motion QA, no render in out/, no sound check against the clap.
- An ELBOW hit from motion QA is possible in c03_n1_a1 around 50-60 % (forearm foreshortened towards the lens); it is intended.
- READ FIRST list: error_audit.md and REGISTRY.md only searched for arm/hand entries; the cartoon-longform SKILL sections were not read.
Worth knowing
- c03_n1_a2 (the paper close-up after it) still has its original arm from the right edge. No body is in that picture, so there is no third arm.
- The far end of the ruler reaches a little past the paper edge at the end.
Missing: nothing from the job.
