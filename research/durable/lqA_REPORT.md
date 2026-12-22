# Last Place independent visual review, chapters 1 and 2

Changes live in longform25/lastplace/shots_c01.py and shots_c02.py only. Findings are in lqA_findings.md and the run log in lqA.md.
The local low_track helper keeps camera-space rig and bubble anchors while lowering the horizon. Use finish=True for feet at the stripe.
Example for the lead, inside shots_c02.py
```python
def track_reply(s):
    with low_track(s, 235, finish=True) as f:
        f.on("BEN", "talk", (1960, 1056), -1, bubble=-1)
```

All 44 shots sampled beside lines at first, thirds and last, including cut into c03. Native crops for busy details. Ranges below include endpoints.
| Finding | Status | Frames checked | Result and residual weakness |
|---|---|---|---|
| 1 L3 | Fixed | 131–218 | Carry starts clear of railing. Ben still small among 130, less roof visible. |
| 2 L3 | Fixed | 559–664, 580/582/603 | Camera follows both from frame one. Stiff posture on turf is intentional until time resumes. |
| 3 | Fixed | 982–1037 | Same airborne drops through eye cut. Reverse angle favours the hand. |
| 4 | Fixed | 1117–1175 | Tight tired walk, sweat, parted lips. Still a short beat. |
| 5 | Fixed | 790–903 | BEN and 2 m visible together. Glass obscures parts of top entries. |
| 6 L1 | Fixed | 1459–1673 | School behind coach and Omar. Stopwatch digits small on phones. |
| 7 L1 | Fixed | 2649–2721 | Kit against occupied stands. Label easiest to read full-size. |
| 8 L1 | Fixed | 3075–3177 | Full medal against spectators, lettering clearest mid-shot. |
| 9 L1/L2 | Fixed | 3176–3436, 3348/3420 | Dusk cleanup, four departing pupils. Hands over rails. Most seats deliberately vacant. |
| 10 L4 | Fixed | 2368–2482 | Seven distinct rear strides. Ben’s sag is subtle from behind. |
| 11 L4 | Fixed | 2980–3076, 3027/28/3048 | Cord and disc retained. Sleeve covers some letters. Entry into embrace still quick. |
| 12 | Fixed | 2015–2169 | Ben passes behind boy, carries to pavement, turns for hat. Balloon briefly crops at top. |
| 13 | Fixed | 1729–1810 | Smoke rises off both ankles. Wisps merge in profile. |
| 14 | Fixed | 1369–1460 | Darker, faster ant. Deliberately exaggerated scale. |
| 15 | Fixed | 663–730 | Pan settles on matched pairs. Clue remains subtle. |

No new waivers. Existing chapter waivers still apply, including custom carry travel. No changes to other chapters, shared code, voices, text or timing.
KIT.md ended at example 10 without a continuity table. Checked NOTES, cast and lp_kit instead.
No audio, assembly, package, uploads or full-speed playback. Unchanged shots received visual checks and adjacent motion samples, not a new full motion pass.

Rendered 19 changed shots only, 1,654 distinct frames. Stride 1 final batches all zero hits. No c01 or c02 shots left pending.
Initial rescue pass found a 328 px jump and the tram driver outside the pedestrian zone. Extended approach and tightened pickup. Both passed on rerun.
Ran Filmkit render --no-overview --shots, qa --stride 1 --shots and stale --shots c01 c02 --samples 2 via temporary /tmp/lqA/fk.py.
Runner uses in-process jobs under ulimit -v 1500000. Used exact IDs because the shared --pending queue included other helpers’ chapters.
Freshness check covered 44 shots, two samples each, zero stale and zero missing. Review JPGs and per-batch QA logs are temporary in /tmp/lqA.
No outstanding numbered fixes. The low-angle lane compression is an approximation. The near finish post drops outside the close framing.
