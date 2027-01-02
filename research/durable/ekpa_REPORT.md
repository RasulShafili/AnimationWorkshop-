# ekpa REPORT (bridge, under, mill)
READY: longform25/enemyking/ek_placesA.py, PLACES_A.md, assets/placesA_{bridge_main,bridge_ends,bridge_far,bridge_last,under,mill}.jpg.
12 stage keys: ek_bridge, _low, _red, _white, _redend, _whiteend, _side, _high, _last, _above, ek_under, ek_mill.
Lights: morning, gold, sun, rain, night, storm, honey. They follow the chapter of the line.
Live: both crowds with 6 moods, flags, river that runs one way, mist, rain, moon path, gate 0..1, rollers 0..1, posts breaking 0..1, sinking, last post lean and fall 0..1, tongues that bend, missing plank, chain from above, crack 0..1, lantern, mill with helmet or crown going in and a plate coming out.

USE
```python
SHOE(stage='ek_bridge_low+match',live=dict(mood='frozen'))
S('ek_bridge_side+match','medium',lambda f:None,live=dict(rollers=lambda f:.6+.4*f.p,broken=lambda f:f.p))
S('ek_bridge_last+match','red',lambda f:CHAIN(f,[...],A.tongue_y('r',2100,.5),f.t,x=1830,d=-1,k=.45),live=dict(bend=.5))
```
CHECKED: about 30 single frames through the real kit/filmkit path and the six sheets, looked at by eye. Every key: same time gives the same picture, one frame later changes little (no pop); start of the break and five points of it measured the same way. A kit frame takes about 1 to 4 s in a cold process.

NOT CHECKED
- No moving render, only stills and neighbouring frame differences. Motion QA (`fk qa`) not run: there are no shots yet.
- broken, rollers and chain together in one long shot at real speed.
- Not every light on every key. Seen by eye: the combinations on the sheets. morning and rain were also run (no look) on five keys.

GOOD TO KNOW / WEAK
- SHOE on plain ek_bridge shows only planks behind the people (high camera). Use ek_bridge_low. The kit default is still ek_bridge.
- ek_bridge_last: people are small (about 110 px per metre, main view about 258). For faces crop close or use the red / white / post view.
- While the whole town lies down (c07_n12, n17, n19) set crowd=False or crowd='white' / 'red', otherwise the same town also stands behind.
- On _last, Ben must be moved by the shot when the post falls: A.post_frame(lean,fall) gives the place.
- A.steamroller is my own simple drawing; if ek_things has a better one, keep one of them for all shots.
- ek_bridge_high shows the OLD bridge with the line: in c08 use ek_newbridge / ek_hill.
- The chain from above ends at the picture edge; the banks are not in that view.
- Storm water and the view from above are rather plain brown; they live from people and boards in the picture.
