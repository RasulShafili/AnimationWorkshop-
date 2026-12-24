Strongmom helper handoff

Ready in longform25/strongmom
sm_memes.py has M1–M12 and E1–E8. MEMES.md maps shots, words, absolute seconds, lengths, layers, pose notes and requested sounds.
assets/memes_*.jpg contains 20 endpoint/middle sheets plus M2_steps, M12_steps and E7_hold. Each includes 320 px previews.
Progress in research/durable/smmeme.md.

Three lines in a filmkit screen overlay with absolute seconds in t
    import sm_memes as G
    u = (t - 11.66) / 1.40
    if 0 <= u <= 1: G.M1(c, 1320, 480, u, .8)

Checks run with FK_WORKERS=2, ulimit -v 1500000 and one Python at a time
Read production notes and inspected timeline with grep, sed and python3.
Used PYTHONPATH=../pipeline python3 -B with P.bake, P.live, Scene.flush, Cairo and PIL to render stage proofs.
Inspected JPGs including 320 px rows via ffmpeg crops. Checked pigeon contact at three angles on a close crop with sky padding.
Ran python3 -B sweep of 1,100 samples checking transform restoration, clear endpoints and sheet dimensions/size.
M8 fixed vertical motion and clipped bounds need the documented clear lane. Choose the smaller placement above stock crowd.
M2 returns zoom only. M7 and M12 use a cue per impact. M11 follows exact lead copy. E7 holds across cuts and needs headroom at full lean.

Remaining for chapter builders
No chapter shot files present at review. Stage proofs isolate the drawings. Hands, facial poses, actual camera, bubble clearance, cuts and sound sync remain unverified.
No cast or shot edits, fk chapter motion QA or final film sheet. Run those on integrated shots.
Audio cues are notes only. No kit dependency or edits to other films.
