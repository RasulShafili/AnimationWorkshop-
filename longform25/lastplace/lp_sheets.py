"""Review sheets of the lp_* sets with people: python3 lp_sheets.py <name[:cell,cell] ...>  -> assets/sheet_<name>.jpg (1600 px wide)
One function per set: the pictures show how a shot is put together with Scene, Crowd, Seated and M.draw."""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

import lp_sets
import lp_world as LP
import lp_crowd as CR
import la_moves as M
import la_acting as A
import la_cast as C
import la_fx_extra as XF
import la_objects as ob

HERE = Path(__file__).resolve().parent
OUT = HERE / "assets"
SH, PICK = {}, []


def sheet(fn):
    SH[fn.__name__] = fn
    return fn


def board(name, cells, cols=2):
    """cells [(label, fn(width) -> PIL, wide?)]: a wide cell takes the full width"""
    if PICK:                                               # name:2,5 -> only these cells, to /tmp/lps
        for i in PICK:
            cells[i][1](1600).save(f"/tmp/lps/{name}_{i}.jpg", quality=88)
        return
    w, x, y, row = 1600, 0, 0, 0
    pos = []
    cells = [(lab, fn(w if wide else w // cols), wide) for lab, fn, wide in cells]
    for lab, im, wide in cells:
        cw = w if wide else w // cols
        ch = round(im.height * cw / im.width)
        if x + cw > w:
            x, y, row = 0, y + row, 0
        pos.append((x, y, cw, ch)); x += cw; row = max(row, ch)
    o = Image.new("RGB", (w, y + row), "white"); d = ImageDraw.Draw(o)
    f = ImageFont.load_default(20)
    for (lab, im, _), (x, y, cw, ch) in zip(cells, pos):
        o.paste(im.resize((cw, ch), Image.LANCZOS), (x, y)); b = d.textbbox((x + 8, y + 5), lab, font=f)
        d.rectangle((b[0] - 5, b[1] - 3, b[2] + 5, b[3] + 4), fill="#15151d"); d.text((x + 8, y + 5), lab, fill="white", font=f)
    p = OUT / f"sheet_{name}.jpg"; o.save(p, quality=86); print(p, o.size, p.stat().st_size // 1024, "KB", flush=True)


def shot(key, frame=None, t=.3, clock=None, **kw):
    """fn(width) -> picture of a named framing (LP.framings) or of a box (cx, cy, w)"""
    box = (0, 0, LP.W, LP.H)
    if isinstance(frame, str):
        box = LP.framings(key)[frame]
    elif frame:
        cx, cy, w = frame; h = w * 9 / 16; box = (cx - w / 2, cy - h / 2, w, h)
    return lambda width: LP.picture(key, t, clock, box=box, width=width, **kw)


def person(move, who, key, place, t=.3, d=1, **kw):
    """(feet_y, painter) of somebody on a named stand, a seat, or (xm, z)"""
    m = LP.marks(key)
    if isinstance(place, str) and place in m["seats"]:
        s = LP.seat(key, place)
        return s["floor"], lambda c: M.draw(c, move, who, t=t, d=d, seat=(s["x"], s["y"]), scale=s["ppm"] / C.PPM, **kw)
    if isinstance(place, str) and place not in m["stand"]:
        q = LP.high(key, place)
        if M.MOVES[move].seat not in ("chair", "sofa"):
            q.pop("seat")
    elif isinstance(place, str):
        q = LP.at(key, place)
    elif len(place) == 3:
        q = LP.at3(key, *place)
    else:
        x, y = LP.pt(key, *place); q = LP.on_floor(key, x, y)
    return q["floor"], lambda c: M.draw(c, move, who, t=t, d=d, **q, **kw)


@sheet
def track():
    import lp_sets_track as T
    k = "track:day"
    stand = CR.Seated(k, T.stand_spots(), "race", 1)
    run = CR.Crowd(k, [dict(zip("xy", LP.pt(k, x, T.lane_z(i))), xm=x, z=T.lane_z(i)) for i, x in zip(range(7, 0, -1), (-.6, .2, -1.2, .9, -.2, .5, -.9))], "race", 4, d=1, ages=("teen",))
    clk = LP.Clock([(0, None)])
    ben = person("jog", "BEN", k, (-3.2, T.lane_z(8)))
    crew = [person("point", "COACH", k, "coach", d=-1)]
    cells = [("track:day  race + stand", shot(k, still=stand.items(.3, False) + run.items(0, False) + crew, movers=[person("tired_walk", "BEN", k, (-4.4, T.lane_z(8)))], extra=dict(bunting=1)), True),
             ("track:stop  Ben jogs, all others hang", shot("track:stop", still=stand.items(.3) + run.items(0), movers=[ben]), True),
             ("the snap, .12 s", shot(k, t=1.12, clock=LP.Clock([(1, None)]), still=stand.items(1) + run.items(0), movers=[ben], snap_at=(530, 900)), False),
             ("track:dusk", shot("track:dusk", still=[person("carry", "ROSIE", k, (2., 13.), props=False)], movers=[person("idle", "BEN", k, "lane6")]), False)]
    k = "track+start"
    run = CR.Crowd(k, [dict(zip("xy", LP.pt(k, T.SX + 1.2 + .25 * (i % 3), T.lane_z(i))), xm=0, z=T.lane_z(i)) for i in range(1, 8)], "race", 4, d=1, ages=("teen",))
    cells += [("track+start  second step", shot("track:stop+start", still=run.items(0), movers=[person("pant", "BEN", k, (T.SX - .5, T.lane_z(8)))]), False),
              ("track+start framing 'start'", shot("track:day+start", "start", movers=[person("start_block", "BEN", k, (T.SX - .45, T.lane_z(8)))]), False),
              ("track+down", shot("track:day+down", movers=[person("pant", "BEN", "track+down", "center")]), False)]
    k = "track+bench"
    cells += [("track+bench", shot("track:day+bench", "bench", still=[person("point", "COACH", k, "coach", d=-1)], movers=[person("sofa", "OMAR", k, "omar")]), False)]
    board("track", cells)


@sheet
def arena():
    k = "arena:night"
    board("arena", [
        ("City Final / night", shot(k, movers=[person("idle", "BEN", k, "lane8")]), True),
        ("Frozen / high", shot("arena:stop+high+withhole", still=CR.Grass("arena+high").items(), movers=[person("jog", "BEN", "arena+high", "grass")]), False),
        ("Dusk / crack", shot("arena:dusk+withcrack"), False),
        ("Looking up", shot("arena:stop+roof+withhole"), False),
        ("Day / scoreboard", shot("arena:day", "board"), False)])


@sheet
def arena_stand():
    import lp_sets_arena as bowl
    k = "arena_stand"
    seats = CR.Seated(k, bowl.near_spots(), "gasp", seed=8)
    walkers = CR.Crowd(k, CR.rows(k, (4.2, 6.2), -4, 4, step=2, skip=((0, 5, 1.65),)), seed=3)
    q = LP.at(k, "center")
    pair = (q["floor"], lambda c: CR.carry(c, "BEN", "OMAR", t=0, **q))
    board(k, [
        ("Frozen concourse", shot(k+":stop+withhole", still=seats.items(0)+walkers.items(0), movers=[person("jog", "BEN", k, "center")]), True),
        ("Night", shot(k+":night", still=seats.items(.3, False, state="watch"), movers=[person("idle", "BEN", k, "left")]), False),
        ("Rescue", shot(k+":stop+withhole", "ben", still=seats.items(0), movers=[pair]), False),
        ("Dusk", shot(k+":dusk+withcrack", "aisle"), False),
        ("After impact", shot(k+":night+withhole", extra=dict(glass=1)), False)])


def library(name, tod, mark, seat):
    key = LP.resolve(name + ":" + tod)[0]
    who = "OMAR"
    q = A.on_seat(LP.SL, key, seat, who)
    move = "sofa" if LP.seat(key, seat)["face"] == "front" else "sit"
    seated = (A.seat_y(who, q), lambda c: M.draw(c, move, who, t=.4, **q))
    board(name, [
        (key, shot(key, still=[seated], movers=[person("idle", "BEN", key, mark)]), True),
        ("Time stopped", shot(key+"+stop", still=[seated], movers=[person("jog", "BEN", key, mark)]), True)])


@sheet
def sickroom():
    library("sickroom", "night", "foot", "chair")


@sheet
def cafeteria():
    library("cafeteria", "day", "aisle", "t1_far1")


@sheet
def classroom():
    library("classroom", "day", "board", "r1c2")


@sheet
def arena_gate():
    k = "arena_gate"
    seated = person("sofa", "OMAR", k, "bench", d=-1)
    board(k, [("Plaza", shot(k+":night", still=[seated], movers=[person("idle","BEN",k,"center")]), True),
              ("Day", shot(k+":day"), False), ("Dusk", shot(k+":dusk+withcrack"), False),
              ("Frozen", shot(k+":stop+withhole", still=[seated], movers=[person("jog","BEN",k,"center")]), False),
              ("Entrance", shot(k+":night","entry"), False)])


if __name__ == "__main__":
    if any(":" in arg for arg in sys.argv[1:]):
        Path("/tmp/lps").mkdir(exist_ok=True)
    for n in sys.argv[1:] or list(SH):
        n, _, p = n.partition(":")
        PICK[:] = [int(q) for q in p.split(",") if q]
        SH[n]()
