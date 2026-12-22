"""Storyboard aliases. Resolve before filmkit looks up cameras, walk zones or layers."""
import importlib
from importlib.util import find_spec
from functools import lru_cache
from filmkit.lib import SL

FEST = {"festival":"assembly_hall", "tower_air":"rooftop", "lawn":"front_yard"}
PLACES = dict(roofs="rooftop", school_roof="rooftop", corridor="hallway",
              cafeteria="cafeteria", class2="classroom", garden="front_yard",
              street="city_street", alder="house_street", hall="assembly_hall",
              rosie_room="kids_room", ben_room="bedroom", bus="classroom", max_room="kids_room")
FALLBACK = {**FEST, **PLACES}
MISSING = set()

def optional(name):
    return importlib.import_module(name) if find_spec(name) else None

fest = optional("nl_fest")
places = optional("nl_places")
if not places:
    places = optional("nl_places_core")
    if places:
        for name in PLACES:
            optional("nl_places_"+name)

def stage(key):
    name,tod,*_=SL.parse(key)
    if name.startswith("nl_"):
        return key
    if name in FEST and fest:
        real=fest.resolve(key)
        if SL.parse(real)[0] in SL.S.DRAW:
            return real
    if name not in FEST and places:
        real=places.resolve(key)
        target=SL.parse(real)[0]
        if target in SL.S.DRAW and (name not in PLACES or target!=name or name in places.ALIAS):
            return real
    if name not in FALLBACK:
        return key
    if name not in ("corridor","cafeteria","class2","hall","school_roof","rosie_room","ben_room"):
        MISSING.add(key)
    tod={"dawn":"sunrise","rain":"storm"}.get(tod,tod)
    return FALLBACK[name]+":"+tod+("+empty" if name=="school_roof" else "")

def bake(key):
    real=stage(key)
    if real.startswith("nl_fest_"):
        return fest.bake(real)
    if real.startswith("nl_") or places and SL.parse(real)[0] in getattr(places,"LIVE",{}):
        return places.bake(real)
    return SL.bake(real)

@lru_cache(maxsize=1)
def _scene(key):
    return places.Scene(key)

def live(s,**options):
    """Consume Scene queue once, in the moving set's own depth order."""
    if s.stage.startswith("nl_fest_"):
        fest.play(s,**options)
    elif s.stage.startswith("nl_") or places and SL.parse(s.stage)[0] in getattr(places,"LIVE",{}):
        items,s.q.items=s.q.items,[]
        movers=[(y,lambda c,f=f:f()) for y,_,_,f in sorted(items)]
        _scene(s.stage).draw(s.c,s.u,movers=movers,**options)
