# Bodyguard c04 and c05
Scope is longform25/bodyguard/shots_c04.py and shots_c05.py.
Progress is in research/durable/bg4.md. No changes to kit, plates, cast, voice or timing.
58 registered shots across all 24 lines, 5,149 frames on the real timeline.
Filmkit automatically loads both chapters.

Three-line QA example from the project root
    ulimit -v 1500000
    export FK_WORKERS=2
    longform25/pipeline/fk longform25/bodyguard qa --workers 1 --stride 1 --shots c04_n7 c05_g1 --out /tmp/bg4_check

Checks
- Used draft.job serially with 12/50/92 percent frames, the line, and six neighbouring frames for fast beats.
- Checked against VISUAL_QA and owner registry. Temporary JPGs under /tmp/bg4p* and /tmp/bg4c0*s*.
- Checked c04_n7_a2 camera against current c01_n3_a1. View, pan, push and seats match.
- Checked all c05_g1 camera values identical. No zoom exceeds 1.25. Shake only at the spoon.
- Used fk qa plus Filmkit's same QA entry point in groups with a serial jobs.run generator to stay within RAM.
- Chapter comments explain cached bank seat/pop/overlap alerts and people crossing the camera edge.
- Kept the receipt back towards us during pickup so Toby's signature gets its own reveal.

Limits
- No film render, audio playback, rendered sheets, assembly or package. Lead owns final playback.
- c04_n8 uses Brock's left grip, gaze and sandwich offset with reach fitted to the shorter seated rig.
- c05_n7 uses the widest existing cafe plate for the distant view. The memories restage the stares.
- c05_k1 uses local aligned speech on Brock then a paper insert. Only the opening words need a bubble.
- c04_n3 shoe uses a low footrest. c04_n5 hat polishing is small in the two-shot.
- Otis's bubble is above his curls. The room scan deliberately moves past Ben.
- The coat change cuts from undoing the coat to the folded coat on Greta's arm.

Final result
All ten stride-one QA batches exited 0 with no reported hits or frame errors after documented waivers.
Temporary QA logs are /tmp/bg4done0.txt through /tmp/bg4done9.txt.
The 27 six-frame strips and 3-frame sheets include revised shots on separate follow-up pages.
