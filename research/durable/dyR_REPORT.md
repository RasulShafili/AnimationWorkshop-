# dyR · Daisy shared repairs
Ready for builders. Edited only these production modules under longform25/daisy.
- dy_people.py keeps Crow's hand clear through the seated HAND lift, adjusts Remy's window reach and shoulder, separates worker identities and distinguishes KID15 from Lena.
- dy_placesA.py gives six visible reactions across the nearest mixed row.
- dy_placesB.py shares the insert sign, moves its bird crop and clears faces at the fence. crowd=True gives 40 adults, three children, caps and umbrellas on both sides.
- Same file adds stronger sun, a 136 px ball against the 141 px tower door, a driver holding the lever, waving arm outside the rim, clock defaults and matched air masonry.
- dy_placesC.py adds bright glass bevels, a floor shadow following the CROW rig, a thicker wide canteen pencil and a shared pot front.
- dy_things.py uses the red dragon pot, five large weekdays and bowls, smaller plum-sleeved child hands, lettering at the break and shared demolition_sign.
Already in place when checked were Crow's revised proportions, legs, child eyes, Dot's red ties, standing bird, old seat correction and scarf-free rescue hug.

## Use
```python
from dy_kit import *
wide=S('dy_front+motion','wide',lambda f:None,live=dict(state='demolition',crowd=True,clock=(3,55)))
arm=S('dy_air+motion','window',lambda f:None,live=dict(remy=True,pencil=True),air=True)
```
Use +motion for moving workers, dust and changing clock values. Pass clock=(4,10) for the later time. Crowd stays opt-in.
The c07_n22 cut now uses dy_air directly after BALLRIDE. I drew and tested B.tower_edge(c,x,t,y,r,arm,clock) for a custom paint callback.
The optional tower= path inside dy_kit.BALLRIDE still calls its own drawing. dy_kit and chapter edits are outside this assignment.

## Checks and limits
Ran with ulimit -v 1500000, one Python at a time. No render, chapter, kit or waiver edits.
- python3 /tmp/dyR.py and /tmp/dyRsheet.py drew review frames and filmkit.sheet.main pages from real cuts into separate destinations.
- Reviewed research/durable/dyR_*.jpg, including kit, cast, class, old, wide, cab, air, ride, mirror, dust, clocks, snap, near, fit and four chapter sheets. 29 JPEGs checked for size and integrity.
- P.check_cast passed 256 poses. /tmp/dyRcheck.py sampled 101 HAND positions per direction. Checked chain length and clearance at 1,111 swing/lift pairs without impact or lean.
- python3 /tmp/dyRtest.py qa 5 15 passed. Temporary kit_test copy prioritised the test module because builders now register the same line IDs. Isolated worker, crowd and tiny HAND tests passed 36 frames apiece during development.
- python3 /tmp/dyRreal.py sampled nine consecutive stride-one frames per real cut. No hits after repairs for c03_n6_03, n13_03, n14_01, c06_n9_02, c07_n14_02, n18_01/03/04, n22_04 and n23_01/02/03.
- longform25/pipeline/fk longform25/daisy qa --pending --stride 1 had no pending shots. No full-film QA, final timing or audio verification. Chapter samples use the builders' current waivers.
- Static demolition bakes can register crew during initial QA when a live plate replaces them. The c07 builder switched to +motion and the retested cuts passed.
