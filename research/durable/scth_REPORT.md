# Scared props and inserts | scth
Ready in longform25/scared/sc_things.py. THINGS.md lists line IDs, anchors and options.
All 19 requested inserts plus ins_string_knot for c08_n9, hand props, tabletop objects and four dust effects are implemented.

```python
from sc_kit import T, ins, held
door_video = ins(lambda f,c: T.ins_phone_video(c,f.p,f.t))
with_bag = held('suitcase',hand='r')
```

Use 1920 × 1080 insert coordinates, action progress u and shot clock t. For props use pixels per metre.
Phone uses sc_people's sleeping knock, teal door 12, contacts at .30 .60 .90. Keep u continuous across reaction cuts.
Map reveal=1 gives eight X marks. Animate walk first, then circle for the centred match cut.
Cereal includes sleepy Milo by default. Use milo=False for the object alone.
Lead fixes applied and seen on sheets. Digital time below dial, Juno skin 9a6142, scissors between posts with hoodie sleeve.
Grandpa and the phone use sc_people. The swaddled baby is hand-drawn. Two adult cast rigs play the miners in sepia.

## Checks performed
Read project references with head, grep and sed. Ran inline python3 with PYTHONPATH=../pipeline, FK_WORKERS=2 and ulimit -v 1500000.
Rendered 21 previews per insert at 480 × 270. Every preview was opaque and distinct within its insert. Cairo transforms were preserved.
Drew one 1920 × 1080 sample per insert. Tested sc_kit.held with three actors, six knock_with props, sc_placesC.wall_clues and tower.
Inspected assets/things_{breakfast,motion,paper,props,story,string,thread}.jpg individually. Verified JPEGs, width and size.
Progress in research/durable/scth.md. No film or engine files outside the assigned scope were edited.

## Remaining checks for the lead
No requested prop or insert is outstanding. Chapter integration, audio sync, final camera crops and all-frame contacts remain unverified.
No chapter shots or cast files assigned. Did not run film-wide fk qa or fk sheet, which write outside the assigned files.
