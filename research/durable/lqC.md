# lqC progress (visual QA c05, c06)
- [x] read docs
- [x] look c05
- [x] look c06
- [x] findings written
- [x] c05 code changed (all findings 1-3, 10-20, 32, 33); next: render c05 + qa
- [x] c05 rendered with fixes (26 shots); next qa c05
- [x] c06 patch applied, stills good; chain running: qa c05, render c06, qa c06 (log /tmp/lqc/chain.log)
- [x] qa c05: 1 hit (o2 tail) fixed; RE-RENDER c05_o0 n4 o2 after the c06 chain
- [x] fixes c05
- [x] fixes c06
- [x] qa + re-look
- [x] report

## LEAD FINDINGS (MUST, read before the look)
L1 Track shots (c05): the stands are completely EMPTY and close-ups show only red ground with white lines. A relay race has spectators: seat a varied crowd on the stands (lp_crowd) and frame close-ups lower or wider so that stands, fence, trees or runners are behind the head.
L2 Hospital: Dad in bed (about frames 10601-11650, wide and close-ups). Head turned sideways on a lumpy brown body, sling and arms unreadable, body too short for the bed. He should lie propped on a pillow, torso of normal length, blanket over legs, one clear sling arm, the other arm visible with a hand. Compare with a standing Dad.
L3 Balcony girl on the grass (about 9031): tiny in an empty wall and lawn. Closer framing, balcony piece and people in the picture.
L4 Night street (about 9903-10600): too dark and empty, Ben small. More light pools, lit windows, closer framing; still night.
L5 Frozen relay handover (about 8856): three bodies in one clump. Separate them so that who holds the baton reads at 320 px.
- stale check once ran with 5 workers by default (58 s); FK_WORKERS=1 since
- [x] qa c06 stride 2: 5 hits fixed (n7_01, n8_01 reframed; stumble camera follows + lamplight; soles pull-back waived); re-render of 11 shots running (/tmp/lqc/r7.log), then look, then qa --stride 1
- [x] DONE: qa stride 1 = 0 hits for all 51 shots, stale 0, report written
- L4 lit windows + lamp pools in all night street shots; rendered, qa stride 1 = 0 hits, stale 0; report updated
