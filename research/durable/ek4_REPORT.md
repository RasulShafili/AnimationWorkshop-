# Enemy King — Ruby and one lamp

Ready for the lead's render. Filmkit loads both chapter modules automatically.
I created longform25/enemyking/shots_c04.py (28 shots) and shots_c05.py (39 shots).
Progress and decisions are in research/durable/ek4.md. No shared kit edits.

## Three-line check from the workspace root
```bash
ulimit -v 1500000; export FK_WORKERS=2
longform25/pipeline/fk longform25/enemyking qa --shots c04 c05 --workers 1 --stride 1 --out /tmp/ek4-all
python3 longform25/pipeline/dupshots.py longform25/enemyking
```

## What I ran
I ran the QA command in smaller shot groups with separate /tmp/ek4-* outputs.
Every assigned shot passed stride 1 with the chapter exceptions. I reran changed shots.
Exceptions cover sideways sleepers, stairs outside the floor polygon, deliberate crops,
Ruby pointing back, the still reaction on shoulders and two cream coats in the memory.
The shoe contact has no reach waiver. I matched the c01 SHOE camera at y=1112.
I used serial filmkit.core.render_frame with Pillow for midpoint drafts, three-frame
JPG sheets with words and neighbouring-frame strips. draft.py hardcodes four workers.
I checked the pictures against VISUAL_QA and the owner registry and revised weak shots.
The last changes cleared the crown from the boy's eyes, put the blade over the hull,
gave Mum a visibly pregnant silhouette in memory and lifted the whole rig in the toss.

## Decisions and limits
- Split dialogue uses the kit speech capture and filmkit voice envelope.
- The work montage begins under Mum's “worked his way up” so the crossing rule lands on the paint.
- The kit's shot camera stays fixed in the replay. The kneeling hip is .416 H from the lace.
- c04_n4 compresses the displaced family into a shared kitchen set. The handoff cuts on contact.
- c04_n6 is stylised. The prop helmet omits the strap to keep the eyes clear during release.
- c05_n3 cuts from the high cupboard to Mum already holding the helmet.
- I did not verify full-speed pacing, audio sync by ear or final neighbouring chapter transitions.
No film render, audio work, assembly or upload.

## Final checks
Registry covered all 27 lines. Longest shot 4.7 s. Maximum end zoom factor 1.2496.
dupshots.py counted zero repeated actions here and 17 elsewhere in the unfinished film.
I inspected all 67 final triptychs and 19 eight-frame motion strips.
Temporary JPGs are /tmp/ek4final0.jpg through /tmp/ek4final66.jpg and /tmp/ek4strip*.jpg.
The shared kit chooses bubble tails. A few close shots point to the helmet rim or hairline.
