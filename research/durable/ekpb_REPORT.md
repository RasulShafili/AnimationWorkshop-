# ekpb · Enemy King places B and C

Ready for shot authors. Importing ek_kit registers all eight places. The kit adds the live layers once.
The keys, controls, marks, depth order and extra crops are indexed in longform25/enemyking/PLACES_B.md and PLACES_C.md.
Use +evening or :dusk and +morning or :day. The shared engine rejects :evening.

```python
from ek_kit import *
reveal = S('ek_home:night','cupboard',lambda f:f.on('MUM',(1675,986)),live=dict(cupboard=lambda f:f.u()))
map_move = S('ek_whitetown+map','room',lambda f:f.on('BERTRAM','map',d=-1),live=dict(roll=lambda f:f.u()))
```

Files under longform25/enemyking
- ek_placesB.py and PLACES_B.md cover whitetown, redtown, hill, bank and newbridge.
- ek_placesC.py and PLACES_C.md cover home, bedroom and boat.
- assets/placesB_{whitetown,redtown,hill,bank,newbridge}.jpg and assets/placesC_{home,bedroom,boat}.jpg are cast previews.
- Progress and report are research/durable/ekpb.md and research/durable/ekpb_REPORT.md.

Checks performed
- Used cat, sed, grep, ls, wc, git status and inline python3 with ulimit -v 1500000, FK_WORKERS=2 and one Python at a time.
- Loaded filmkit, SL.bake, Scene, ek_people and ek_kit. Tested 58 views, 62 floor marks, six seats and 32 live scene draws.
- Rendered the eight JPG sheets with Cairo and Pillow. Inspected them individually, using ffmpeg for smaller in-memory previews on rechecks.
- Rechecked the clover shelf, stair seat, empty chair, three seated actors, night doorway, plate fade, map count, five terrace states, boot support and scratched letters.
- Tested actual SHOE on newbridge. Ran both guides' Python examples through Scene.flush. Pillow verified all eight JPGs at width 1600 and under 4 MB.
- Corrected initial cupboard clipping, low child seat, hidden letters, map height and sleeping poses. A transient incomplete ek_things import cleared while the props helper worked.

Boundaries
- Sets only. No shots_c*.py existed at handoff. No chapter fk qa, fk sheet, voice sync or final movie verification.
- Shots control row continuity and timing, foreground performers, held-object handoffs, the rescue slide and any additional crowds.
- Opt-in cast helpers include pillows, mixed coats, sleeping poses and the seven boats with 41 travellers. Omit those options when drawing your own people.
- Preview actors demonstrate scale and blocking. The sheets are independent tests, not final story cuts.
