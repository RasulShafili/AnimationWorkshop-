"""Review sheets for asset job F (film heavyhouse). Run from anywhere: python3 review/heavy_review.py [name ...]
Writes review/heavy_*.png (1920x1080). Real cast members (ifnlib via interact) stand next to assets for scale."""
from pathlib import Path
import sys
import cairo
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root.parents[1]))
from longform25.assetlib.core import _box, _grad, _line, _save
from longform25.assetlib import interact as IA
from longform25.assetlib.home import (gravity_dial as DIAL, door_frame_marks as DOOR, squashed_fridge as SQF,
                                      sagging_shelf as SHELF, tile_crack as TILE, heavy_fx as FX, sofa, armchair, tv_stand)
from longform25.assetlib.machines import basement_machine as MACH, basement_room as BASE
from longform25.assetlib.street import lamp_post_bend as LAMP, porch_steps as STEPS, police_tape as TAPE
from longform25.assetlib.vehicles import sinking_car as SCAR, science_van as VAN
from longform25.assetlib.city import (suburban_house as HOUSE, ben_street as STREET, motel_room as MOTEL,
                                      city_night_tv as CITY, tv_news as TV)

OUT = root/"review"
c = s = None


def sheet(base=1010, wall=("e0dbd7", "faf2e6")):
    global c, s
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1920, 1080)
    c = cairo.Context(s)
    _box(c, 0, 0, 1920, 1080, 0, _grad(0, base, *wall))
    _box(c, 0, base-6, 1920, 8, 0, "cfc5b8")
    _box(c, 0, base, 1920, 1080-base, 0, _grad(base, 1080, "b6afb0", "dbcebf"))
    for i in range(-5, 6):
        _line(c, [(960+231*i, base), (960+285*i, 1090)], "b2a5a3", 1.5)


def full():
    global c, s
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 2400, 1350)
    c = cairo.Context(s)


def person(key, x, y, ppm, d=1):
    ch, h = IA._actor(key, None)
    with _save(c):
        c.translate(x, y)
        IA._person(c, ch, h, ppm, d, 0)


def divider(x):
    _box(c, x-3, 0, 6, 1080, 0, "fffaf2")


def save(name, small=False):
    if small:      # set sheets: 2400x1350 world -> 1920x1080
        out = cairo.ImageSurface(cairo.FORMAT_RGB24, 1920, 1080)
        oc = cairo.Context(out)
        oc.scale(.8, .8)
        oc.set_source_surface(s, 0, 0)
        oc.get_source().set_filter(cairo.FILTER_BEST)
        oc.paint()
        out.write_to_png(str(OUT/f"heavy_{name}.png"))
    else:
        s.write_to_png(str(OUT/f"heavy_{name}.png"))


def dial():
    for name, states in (("dial_a", (dict(value=100, glow=.3), dict(value=600, glow=.75, crack=.35))),
                         ("dial_b", (dict(value=1000, glow=1, crack=1, knob="broken", wobble=2),
                                     dict(value=1, glow=0, crack=1, knob="none", tape=False)))):
        sheet(wall=("d7dfe0", "eef0ea"))
        for i, st in enumerate(states):
            DIAL.draw_at(c, 480+i*960, 380, 300, st)
        divider(960)
        save(name)
    # on a kitchen wall at real scale, with Mom, Ben and the knob close-up
    sheet(wall=("cfe0dc", "eef3ea"))
    P = 430
    DIAL.draw(c, 420, 1010, P, 1, dict(value=140, glow=.4, knob_turn=.3))
    person("MOM", 760, 1010, P, -1)
    person("BEN", 190, 1010, P, 1)
    with _save(c):
        c.rectangle(1040, 0, 880, 1080)
        c.clip()
        DIAL.draw_at(c, 1480, 330, 430, dict(value=101, glow=.35, knob_turn=.62))
    divider(1040)
    save("dial_c")


def doorframe():
    sheet(wall=("d8d3e2", "f1ece6"))
    P = 420
    DOOR.draw(c, 480, 1010, P, 1, {})
    person("BEN", 900, 1010, P, -1)
    divider(1000)
    DOOR.draw(c, 1460, 1010, P, 1, dict(extra=[dict(h=1.40, text="MAYA 17", year="2026", side="R")], extra_text="WE DID."))
    save("doorframe")


def damage():
    sheet()
    P = 470
    for i, q in enumerate((0, .5, 1)):
        SQF.draw(c, 260+i*560, 1010, P, 1, dict(squash=q, leak=q*.8))
    person("BEN", 1730, 1010, P, -1)
    save("damage_a")
    sheet(wall=("d6dde4", "f3efe6"))
    P = 560
    for i, sag in enumerate((0, .5, 1)):
        SHELF.draw(c, 300+i*600, 1010, P, 1, dict(sag=sag, length=1.0, mount_h=1.3))
    person("BEN", 1810, 1010, P, -1)
    save("damage_b")
    sheet(base=640)
    P = 330
    for i, a in enumerate((.3, .7, 1)):
        TILE.draw(c, 260+i*620, 850, P*1.4, 1, dict(amount=a, dust=.4 if a == 1 else 0, width_m=1.2))
    FX.sunk(c, 400, 640, P, sofa.draw, .3, None, "wood", seed=4)
    FX.sunk(c, 1000, 640, P, armchair.draw, .45, None, "carpet", seed=6)
    FX.sunk(c, 1560, 640, P, tv_stand.draw, .2, None, "tile", seed=8)
    person("BEN", 715, 640, P, 1)
    save("damage_c")


def machine():
    sheet(wall=("8d8a94", "b4afb6"))
    P = 300
    MACH.draw(c, 900, 1010, P, 1, dict(lever=0, glow=1, pulse=.25, steam=.7, steam_t=1.3, recorder=True))
    person("DAD", 1720, 1010, P, -1)
    person("BEN", 1860, 1010, P, -1)
    save("machine_a")
    sheet(wall=("8d8a94", "b4afb6"))
    MACH.draw(c, 960, 1010, P, -1, dict(lever=1, glow=0, photo=True, recorder=False))
    person("BEN", 140, 1010, P, 1)
    save("machine_b")
    for name, fold in (("basement_a", 0), ("basement_b", .55), ("basement_c", 1)):
        full()
        BASE.draw_set(c, dict(fold=fold, bulb=1 if fold < 1 else .7, swing=6*fold, cracks=fold,
                              machine=dict(glow=1 if fold < 1 else .4, pulse=.3, recorder=fold > 0, steam=fold*.8,
                                           steam_t=2, lever=0)))
        person("DAD", 980, 1120, BASE.PPM, 1)
        person("BEN", 1160, 1120, BASE.PPM, -1)
        save(name, True)


def street_items():
    sheet(base=1000, wall=("cfe2ee", "eef4f2"))
    P = 150
    LAMP.draw(c, 80, 1000, P, 1, dict(bend=0, on=0))
    LAMP.draw(c, 520, 1000, P, 1, dict(bend=.5, dir=1, on=1))
    LAMP.draw(c, 1060, 1000, P, 1, dict(bend=1, dir=1, on=0, crack=1))
    LAMP.draw(c, 1870, 1000, P, -1, dict(bend=.35, dir=-1, on=1))
    person("BEN", 1640, 1000, P, -1)
    save("lamp")
    sheet(base=1020, wall=("cfe2ee", "eef4f2"))
    P = 150
    _box(c, 0, 560, 1920, 4, 0, "cfc5b8")
    SCAR.draw(c, 470, 560, P, 1, dict(depth_m=.9, colour="silver"))
    SCAR.draw(c, 1420, 560, P, -1, dict(depth_m=.4, colour="red"))
    SCAR.draw(c, 470, 1020, P, 1, dict(depth_m=1.0, view="3/4", colour="blue", material="asphalt"))
    SCAR.draw(c, 1300, 1020, P, 1, dict(pop=.5, view="3/4", colour="silver"))
    person("DAD", 1830, 1020, P, -1)
    save("car")
    sheet(base=1000, wall=("e7e0d4", "f6f0e4"))
    P = 300
    STEPS.draw(c, 330, 1000, P, 1, dict(view="front"))
    STEPS.draw(c, 930, 1000, P, 1, dict(view="front", crack=1, sink=.8))
    STEPS.draw(c, 1350, 1000, P, 1, dict(view="side", crack=.7))
    person("BEN", 1820, 1000, P, -1)
    save("steps")
    sheet(base=1000, wall=("cfe2ee", "eef4f2"))
    P = 230
    _box(c, 0, 700, 1920, 4, 0, "cfc5b8")
    VAN.draw(c, 640, 700, P*.92, 1, dict(lights=1))
    TAPE.draw(c, 1250, 700, P*.92, 1, dict(length_m=2.8, stakes=3))
    TAPE.draw(c, 120, 1000, P, 1, dict(length_m=4, stakes=3, broken=True, flutter=.4))
    person("DAD", 1180, 1000, P, 1)
    person("BEN", 1310, 1000, P, 1)
    VAN.draw(c, 1600, 1000, P*.5, -1, {})
    save("van_tape")


def house():
    sheet(base=1000, wall=("a9d3f0", "e6f2f6"))
    _box(c, 960, 0, 960, 1000, 0, _grad(0, 1000, "0e1636", "33407a"))
    _box(c, 0, 1000, 1920, 80, 0, "7fbf5f")
    HOUSE.draw(c, 475, 1000, 96, 1, dict(number="12"))
    HOUSE.draw(c, 1445, 1000, 96, 1, dict(style="front_gable", number="14", time="night", heavy=1, dial_glow=1))
    person("DAD", 960, 1000, 96, 1)
    save("house")


def sets():
    for name, st in (("street_a", dict(time="day")), ("street_b", dict(time="dusk", pull=.6, dial_glow=.6)),
                     ("street_c", dict(time="night", pull=1, tape=True, dial_glow=1))):
        full()
        STREET.draw_set(c, st)
        person("MOM", 520, 1120, STREET.PPM, 1)
        person("DAD", 680, 1120, STREET.PPM, 1)
        person("BEN", 830, 1120, STREET.PPM, 1)
        save(name, True)
    full()
    MOTEL.draw_set(c, dict(suitcases=4))
    person("DAD", 1380, 1120, MOTEL.PPM, -1)
    person("BEN", 820, 1120, MOTEL.PPM, 1)
    save("motel", True)
    full()
    CITY.draw_set(c, dict(t=.2))
    person("BEN", 820, 1120, CITY.PPM, 1)
    person("MOM", 1480, 1120, CITY.PPM, -1)
    save("city_tv", True)
    sheet(wall=("2a2f44", "3a4058"))
    TV.draw_screen(c, 60, 60, 1120, 630, dict(headline="THE STREET THAT EATS CARS", picture="street",
                                               picture_state=dict(pull=.8, time="day")))
    TV.draw(c, 1560, 1010, 560, 1, dict(headline="THE HEAVIEST HOUSE ON EARTH", viewers="4,000,000 WATCHING",
                                        picture="house", picture_state=dict(pull=1, time="night", dial_glow=1)))
    save("tv_news")


JOBS = dict(dial=dial, doorframe=doorframe, damage=damage, machine=machine, street_items=street_items, house=house,
            sets=sets)
if __name__ == "__main__":
    for k in (sys.argv[1:] or JOBS):
        JOBS[k]()
        print("done", k)
