"""python3 nl_places_test.py [part/parts]: every storyboard key of these places and every variant draws; marks, seats and framings are usable. About a minute in all."""
import re
import sys
import cairo
import nl_places as P
from nl_places_core import _hi

OTHERS = ("festival", "lawn", "tower_air")                          # nl_fest
sb = (P.HERE / "storyboard.md").read_text()
keys = {k for k in re.findall(r"\|\s*([a-z_0-9]+:[a-z]+(?:\+[a-z_]+)*)\s*\|", sb) if k.split(":")[0] not in OTHERS}
miss = sorted(k for k in keys if not P.mine(k))
keys -= set(miss)
for n, vs in dict(roofs=("clouds", "train"), street=("tower", "vane", "sill"), garden=("above", "top"), hall=("mic", "rows", "air"), class2=("desk",), school_roof=("below",), ben_room=("pillow",)).items():
    keys |= {f"{n}:{P.S.DEFAULT_TOD.get('nl_' + n, 'day')}+{v}" for v in vs}
keys |= {"hatch:day", "bus:day", "max_room:night", "max_room:day", "school_roof:dusk", "rosie_room:dusk", "ben_room:dusk"}
keys = sorted(keys)
i, n = map(int, (sys.argv[1] if len(sys.argv) > 1 else "0/1").split("/"))
bad = [f"storyboard key without a place: {k}" for k in miss] if i == 0 else []
done = 0
for k in keys[i::n]:
    try:
        sf = cairo.ImageSurface(cairo.FORMAT_RGB24, 960, 540)
        c = cairo.Context(sf); c.scale(.4, .4)
        P.Scene(k).draw(c, 1.0)
        b = bytes(sf.get_data())
        if len(set(b[::997])) < 12:
            bad.append(f"{k}: flat picture")
        mk = P.marks(k)
        for q in mk["stand"]:
            P.at(k, q)
        for q in mk.get("seats", {}):
            P.sit(k, q, "BEN")
        for q in _hi(k):
            P.at(k, q)
        for q in P.framings(k):
            P.camera(k, q)
        done += 1
    except Exception as e:                                         # noqa: BLE001
        bad.append(f"{k}: {type(e).__name__} {e}"[:200])
print(f"{done} of {len(keys[i::n])} keys draw;", "PROBLEMS:" if bad else "no problems")
print("\n".join(bad))
