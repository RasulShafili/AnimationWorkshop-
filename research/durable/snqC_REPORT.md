snqC · sayno · c05, c06 · independent visual QA and fixes (2026-12-23)
Findings with numbers: snqC_findings.md. "old" = before, all seconds inside the shot.

| nr | shot | result |
|---|---|---|
| 1 | c05_n3_02 | fixed: he pulls the "?" into his mouth facing her, bows, then leaves |
| 2 | c05_n4_01 | fixed: numbers 1-11 as in c03, two loose rows, closer, nod readable |
| 3 | c05_n4_02/03 | fixed: a real boy (PUPIL1) |
| 4 | c05_n6_01, c06_n1_03 | fixed: hand with fingers over the mouth (ins.hush) |
| 5 | c05_n6_02 | fixed (lead): hall, door closes on Rosie, light and her two feet under it, Ben lifts his hand and does not knock |
| 6 | c05_n10_01 | fixed: boat in front of the rock, water at the edge, Omar keeps the rod |
| 7 | c05_n9_01, c06_n7_02 | fixed: thumb grows from the palm, words free, whole phone in the picture |
| 8 | c06_n4_01 | fixed: dancing, a hug, the policeman throws his cap; no tears until "a minute" |
| 9 | c06_n5_01-03 | fixed: the audience really smiles (q.seal was missing) and claps at the chest |
| 10 | c06_n5 | fixed: seats behind the cameraman are free |
| 11 | c06_n7_01 | fixed: two firemen behind the windscreen, the cafe burns behind them |
| 12 | c06_n9_01 | fixed: every tower touches the ceiling, Ben and Kevin free |
| 13 | c06_n9_02, n10_02, r1 | fixed: knees and lap visible, both hands at the book |
| 14 | c06_n10_01 | fixed: raincoat on a coat stand |
| 15 | c06_n11_02 | fixed: the kitchen's own wall clock, Ben looks up at it |
| 16 | c06_n11_03 | fixed (lead): MON TUE TODAY THU FRI, waves move, today's leaves its box |
| 17 | c05_n2_02, c06_n10_02 | fixed: no piece of Kevin at the edge |
| 18 | c05_n3_01 | fixed: cold tint and cloud rim, reads as imagined |
| 19 | c05_n4_03 | fixed: no half passenger |
| 20 | c05_n7_02, b1, o1, b2 | fixed: no boat hull cut by the upper edge |
| 21 | c05_n7_03 | fixed: sea and sky of the same day |
| 22 | c05_n8_01 | fixed: he flinches, the packet sinks, slow push |
| 23 | c05_b2_01 | fixed: open palm "stay" |
| 24 | c05_n9_02 | fixed: long car with real wheels, open rear door |
| 25 | c05_n10_02 | fixed: water comes evenly from dry stone to over the shoes |
| 26 | c06_n2_02 | fixed: Ben sits upside down in the lens, in the gold chair, big |
| 27 | c06_b1_01 | fixed: only Ben and the bubble |
| 28 | c06_n3_01 | fixed: nine people in depths look up at the windows, toks one after another |
| 29 | c06_n5_03 | fixed: close on the smiling rows, Ben turned to them |
| 30 | c06_n6_02 | fixed: shop burns inside and at the awning, the owner (OWNER, as in c08) waves at the fire |
| 31 | c06_n6_03 | fixed: hair in the picture, no shock lines on other faces |
| 32 | c05_n1_02, c06_n1_03 | improved: laugh with the whole body; bigger monitors on a control desk |
| 36 | c05_n2_01 | fixed: nearly still camera, Kevin and the poster whole to the end |
| 37 new | c06_n5_01 | the lamp had no impact: short lines, dust, he jolts and goes on smiling; Ben sits facing us until it falls |
| 33 | c05_n5_01 | not fixed: Rosie has no homework (minor) |
| 34 | c05_r1_01 | not fixed: long bubble tail over her hair (engine places it) |
| 35 | c05_n8_02 | improved, the float is just off the rock |

**Ready:** all 54 shots of c05 and c06 rendered from the current code. Motion QA at stride 1 over all 54 shots: 0 hits, 0 render errors. `fk stale`: 0 shots.
**Looked at:** 4 frames of every shot before; after the last change 4 frames of every changed shot, more where hands or falls move.
**New:** `sn_inserts.py`. Shared `sn_kit.py`, additive: `insert_shake(sky=)`, `feel(tears=)`, `"tears"` in `Frame.FACE`.
**How to use:**
```python
import sn_inserts as ins
f.on(R, at=p, after=lambda c, r: ins.hush(c, r, k))   # k 0..1: her hand comes over the mouth
f.put(1345, lambda c: ins.dream(c, (1360, 801, 3.7))) # cloud rim; same numbers as the shot's camera
```
**Waived, on purpose:** c05_n6_02 CUT_SIZE + ON_PROP (door), c05_n4_03 CUT_JUMP (he sat down), c06_n9_01 TEXT_OUT (3 px, 40 px book).
**Still weak:** bubble text is small and some tails long (engine); his fist covers the CRISPS label; the float hangs just off the rock (c05_n8_02); Ben's shock lines stay on for all of c06_n9_02.
**Not verified:** no playback in real time, no sound, cuts judged from still frames only.
**For the lead:** the policeman of c06_n4_01 is `COP`, added here because the cast has none. If c03 gets a policeman, name him POLICE, COP, OFFICER or POLICEMAN in cast.py and c06 uses that man (then render c06_n4_01 again).
**Tool bug, not changed:** `ifn/motionqa.py` `_measure_fx` crashes when an effect lies wholly outside the picture (RENDER ERROR "bytes-like ... NoneType").
**Missing:** audio, assembly and package (not part of the job).
