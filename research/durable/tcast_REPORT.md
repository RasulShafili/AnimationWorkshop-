# tcast handoff to Claude

Ready in longform25/tensec
- ts_people.py registers six named humans and 24 town extras. Round hands, stage bow, Omar's cord, Bell's removable cap and moustache.
- ts_things.py supplies the returning inserts, loose props, orange cat, pickup and van. Use driver=True to clip Bell into the cab.
- CAST.md documents signatures, anchors and set toggles. The lead's ts_kit already imports both modules.
- 23 assets/cast_*.jpg proofs. Start with cast_catch, cast_fair, cast_hook, cast_wheel and cast_home.
- Checklist and decisions in research/durable/tcast.md.

Example in a queued painter
```py
import ts_people as P, ts_things as T
rb, rr, ri = P.rescue(c, 1195, 1095, t, 1, 1.13, u, ida=True)
T.count(c, 1050, 1150, 4, .8, -.12)
```

Checks run with ulimit -v 1500000, OPENBLAS_NUM_THREADS=1, one Python at a time
- PYTHONPATH=../pipeline python3 ts_people.py with individual groups and their _strip variants. Also ran T.review().
- Inspected both facings, the inserts and motion strips. Fixed car contact, pocket and rim arms, piano angle, Ida reach, sock contact, watch sleeves and grip timing.
- Inline Cairo tests used A.check on 22 scenarios × two facings × ten samples, zero issues. Checked 30 people clapping at four phases.
- Checked 52 additional rescue grips and 26 released wrestling poses. Verified size and integrity of all 23 JPEGs.
- longform25/pipeline/fk longform25/tensec qa --pending --stride 1 returned 0 with an empty queue. No chapter waivers added.
- fk longform25/tensec sheet produced missing-frame placeholders once the timeline and chapter IDs were available.
- Rendered selected shot IDs directly with filmkit.core.render_frame. Inspected the hook, kitchen, fair, car, stairs, rim and tower. The c07_n12_03 reaching override left a gap at first. Rechecked approach, joined grip and pull after the fix.

Limits
- Full film motion QA, all-frame rendering and coverage of later shot edits remain with the lead. Other helpers were changing chapters during review.
- The car turn switches library angles. Keep the pivot quick. The tree passes briefly in front of Ben's face on its way up.
- Chapter overrides can move hands away from their targets. Use released=True for the separate Ida exit. Disable duplicate live props as documented.
- No missing cast API known. No edits to other films, chapters, shared engine, audio or script.
