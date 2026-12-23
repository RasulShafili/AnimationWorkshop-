"""Set keys of storyboard.md -> real stages. stage(key) before filmkit looks up cameras; live(s, **options) paints the moving part once.

harbour:* -> sn_harbour_* (HARBOUR.md) · kitchen bakery studio town sports_hall chess zoo fire_engine -> sn_* (PLACES.md)
bus field cinema -> sn_extra_* (EXTRA.md) · corridor class home_front rosie_room -> library · page -> drawn here."""
import cast                                                   # noqa: F401  (film people first)
from filmkit.lib import SL
from la_core import line, rect

R, S = SL.R, SL.S
MISSING = {}                                                  # key -> stand-in that was used


def _try(name):
    import importlib
    try:
        return importlib.import_module(name)
    except Exception as e:                                    # a helper's file in the middle of an edit must not stop the film
        MISSING[name] = f"{type(e).__name__}: {e}"
        return None


places = _try("sn_places")
harbour = _try("sn_harbour")
extra = _try("sn_extra")                                    # bus, field, cinema
extra_moves = _try("sn_extra_moves")                          # M: sn_tread sn_band sn_pushup sn_pole

PLACES = dict(kitchen="sn_kitchen", bakery="sn_bakery", studio="sn_studio", town="sn_town", sports_hall="sn_gym", chess="sn_chess", zoo="sn_zoo",
              fire_engine="sn_engine")
LIBRARY = {"corridor": "hallway", "class": "classroom", "home_front": "front_yard", "rosie_room": "kids_room"}
STAND_IN = dict(sn_kitchen="kitchen", sn_bakery="cafeteria", sn_front="city_street", sn_studio="news_studio", sn_town="city_street", sn_gym="gym",
                sn_chess="classroom", sn_zoo="campus_yard", sn_engine="city_street", sn_harbour="beach", sn_extra_bus="classroom", sn_extra_cinema="assembly_hall", sn_extra_field="campus_yard")
OWN = dict(page="sn_page", bus="sn_extra_bus", cinema="sn_extra_cinema", field="sn_extra_field")
VIEW_OF = {"stairs": "stairs"}                                # +view of the storyboard that is only a camera


def stage(key):
    """storyboard key or real key -> real key"""
    base, *opts = key.split("+")
    name, _, tod = base.partition(":")
    if name in SL.S.DRAW and name not in LIBRARY and name not in PLACES or name.startswith("sn_"):
        return key
    if name == "harbour":
        opts = ["fishing" if o == "fish" else o for o in opts]
        if harbour:
            return harbour.resolve("+".join([base] + opts))
        MISSING[key] = STAND_IN["sn_harbour"]
        return "beach:" + (tod or "day")
    if name in PLACES:
        real = "sn_front" if name == "bakery" and "front" in opts else PLACES[name]
        if real not in SL.S.DRAW:
            MISSING[key] = STAND_IN[real]
            real = STAND_IN[real]
    elif name in OWN:
        real = OWN[name]
        if real not in SL.S.DRAW:
            MISSING[key] = STAND_IN[real]
            real = STAND_IN[real]
    elif name in LIBRARY:
        real = LIBRARY[name]
    else:
        return key
    opts = [o for o in opts if o not in ("front", *VIEW_OF)]
    return "+".join([real + (":" + tod if tod else "")] + opts)


def view(key):
    """camera name that the storyboard's +view means (harbour views are stages of their own)"""
    return next((VIEW_OF[o] for o in key.split("+")[1:] if o in VIEW_OF), None)


def is_harbour(key):
    return key.startswith(("sn_harbour", "harbour"))


def bake(key):
    real = stage(key)
    return harbour.bake(real) if harbour and is_harbour(real) else SL.bake(real)


def live(s, **options):
    """moving part of the set: harbour(water, wave, crowd, things ...), kitchen(boxes, frame), bakery(rolls), front(light, blind, inside),
    studio(lamp_fall, smiling), town(people, fire, lost), zoo(pose), engine(driver), bus(speed px/s, driver, face, pedal), field(score)"""
    if harbour and is_harbour(s.stage):
        return harbour.play(s, **options)
    name = SL.parse(s.stage)[0]
    if name.startswith("sn_extra"):
        return extra.live(s, **options)
    if places and name in places.LIVE:
        return places.live(s, **options)
    if options:
        raise TypeError(f"{s.stage} has no moving part, it cannot take {sorted(options)}")


# ================================================================ the table under the page


def place(name, cam, marks, seats=None, blocks=(), hw=8, far=5., views=None, tod="day", native=False):
    def add(fn):
        key = "sn_" + name
        R.register(key, cam, marks, [R.box_floor(hw, 1.3, far)], blocks, seats, framings=views or {})
        R.ENGINE_SETS.add(key); R.MODULE[key] = __file__
        S.stage(key, tod=tod, native=native, info=fn.__doc__ or name)(fn)
        return fn
    return add


# ---------------------------------------------------------------- page: a wooden table, the book is live (kit: q.page)
PC = R.Cam(-400, 3., 1500)


@place("page", PC, dict(center=(0, 3.)), views=dict(full=(1200, 675, 2400), line=(1200, 800, 1400), end=(1500, 800, 1000)), native=True)
def _page(L, o):
    """table top seen from above; q.page() paints the No Book on it"""
    c = L.ctx["mid"]
    night = o["tod"] in ("night", "storm")
    a, b, d = ("3a2a2c", "46343a", "281c22") if night else ("b9754a", "c88656", "9a5c3a")
    rect(c, 0, 0, 2400, 1350, a)
    for i in range(7):
        y = i * 200 - 20
        rect(c, 0, y, 2400, 196, b if i % 2 else a); line(c, [(0, y), (2400, y)], d, 5)
        for k in range(9):
            x = (k * 331 + i * 173) % 2400
            line(c, [(x, y + 40 + (k * 37) % 120), (x + 190, y + 46 + (k * 37) % 120)], d, 3, .35)
