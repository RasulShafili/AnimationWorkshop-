"""Independent review pictures (nothing is written to sheets/; output goes to /tmp/rv).
    python3 review_qa.py set living_room [name ..]     wide + real-size crops of one standing and the seated people + every variant
    python3 review_qa.py moves run:BEN talk:MIA ..     9 cells a sheet row: 3 times x both facings, real size
    python3 review_qa.py group moving:BEN              a move group (GROUPS below) for one person
    python3 review_qa.py pair hug:MOM+ROSIE ..         pair actions, 3 times x both facings
    python3 review_qa.py fx NAME splash@beach fire .. effect or group (sheets fx_NAME_*) at 3 times on a real set with a person beside it
    python3 review_qa.py obj umbrella ..               objects next to / in the hand of a person"""
import sys
from pathlib import Path

import cairo
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "ifn")]
import la_acting as A
import la_cast as K
import la_moves as M
import la_moves_extra as X  # registers the extra moves and pairs
import la_objects as ob
import sets_lib as SL

OUT = Path("/tmp/rv")
FONT = ImageFont.truetype("DejaVuSans-Bold.ttf", 15)


def tag(im, text):
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, d.textlength(text, font=FONT) + 10, 20), fill=(20, 20, 30))
    d.text((5, 1), text, fill="white", font=FONT)
    return im


def save(im, name):
    OUT.mkdir(exist_ok=True)
    p = OUT / f"{name}.jpg"
    im.convert("RGB").save(p, quality=88)
    print(p, im.size, flush=True)


def pil(s):
    s.flush()
    return Image.frombuffer("RGB", (s.get_width(), s.get_height()), bytes(s.get_data()), "raw", "BGRX", s.get_stride(), 1)


# ------------------------------------------------------------------ sets
def stander(key, spot, who, t=.6):
    q = SL.stand(key, spot)
    d = 1 if q["x"] < 1200 else -1

    def f(c):
        r = M.draw(c, "phone_text", who, t=t, d=d, **A.on_floor(SL, key, q["x"], q["y"]))
        ob.hold("phone", c, r, q["ppm"], "r" if d > 0 else "l", view="back")
    return (q["y"], A.layer(f)), (q["x"], q["y"], SL.hs_at(key, q["y"]))


def sitter(key, seat, who, t=.6):
    face = SL.seat(key, seat)["face"]
    kw = A.on_seat(SL, key, seat, who)
    mv = "sofa" if face in ("front", "back") else "sit"
    wear = dict(view="back") if face == "back" else {}
    y = A.seat_y(who, kw)
    return (y, A.layer(lambda c: M.draw(c, mv, who, t=t, wear=wear, **kw))), (kw["seat"][0], y, SL.hs_at(key, y))


def people(key, n=3):
    m = SL.marks(key)
    who = iter(("BEN", "ROSIE", "DAD", "MIA", "OMAR"))
    out = [stander(key, "center", next(who))]
    seen = set()
    seats = list(m.get("seats", {}))
    faces = m.get("seat_face", {})
    for s in sorted(seats, key=lambda s: (s not in ("throne", "desk", "bed_edge"), seats.index(s))):
        f = faces.get(s)
        x = m["seats"][s][0]
        if not 60 < x < 2340 or (f in seen and len(seats) > 3) or len(out) > n:
            continue
        seen.add(f)
        out.append(sitter(key, s, next(who)))
    return out


def s_set(name):
    ppl = people(name)
    big = SL.paint(name, [p for p, _ in ppl], t=1.)
    sheet = Image.new("RGB", (1600, 675), "white")
    sheet.paste(tag(big.resize((1200, 675), Image.LANCZOS), name), (0, 0))
    for i, (x, y, h) in enumerate([q for _, q in ppl][-2:] or [ppl[0][1]]):
        w, hh = h * 1.35, h * 1.35 * 337 / 400
        w, hh = max(w, 300), max(hh, 253)
        b = [int(v) for v in (x - w / 2, y + .1 * h - hh, x + w / 2, y + .1 * h)]
        sheet.paste(tag(big.crop(b).resize((400, 337), Image.LANCZOS), "crop"), (1200, i * 338))
    keys = [f"{name}:{t}" for t in ("day", "dusk", "night", "red") if t != SL.S.DEFAULT_TOD.get(name)] + [name + "+empty"]
    keys += [k for g in SL.GROUPS.values() for k in g if SL.parse(k)[0] == name and k != name]
    tiles = []
    for k in dict.fromkeys(keys):
        try:
            tiles.append(tag(SL.paint(k, [p for p, _ in people(k)]).resize((400, 225), Image.LANCZOS), k))
        except (ValueError, KeyError) as e:
            print(k, type(e).__name__, e)
    out = Image.new("RGB", (1600, 675 + 225 * -(-len(tiles) // 4)), "white")
    out.paste(sheet, (0, 0))
    for i, q in enumerate(tiles):
        out.paste(q, (i % 4 * 400, 675 + i // 4 * 225))
    save(out, "set_" + name)


# ------------------------------------------------------------------ moves
GROUPS = dict(moving=("walk", "sad_walk", "march", "sneak", "run", "run_scared", "sprint"))
_names = list(M.MOVES)


def group(g):
    marks = ("walk", "idle", "surprised", "kneel", "phone_text", "throw", "sit", "fall_back", "bike", "levitate")
    names = ("moving", "standing", "feelings", "low", "things", "fighting", "sitting", "falling", "vehicles", "flying")
    i = names.index(g)
    a = _names.index(marks[i])
    b = _names.index(marks[i + 1]) if i + 1 < len(marks) else _names.index("tumble") + 1
    return _names[a:b]


def cell(w, h, fn, text):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h)
    c = cairo.Context(s)
    c.set_source_rgb(.91, .93, .89); c.paint()
    c.rectangle(0, h - 34, w, 34); c.set_source_rgb(.78, .83, .76); c.fill()
    try:
        bad = fn(c)
    except Exception as e:                                       # a crash is a finding too
        bad = f"{type(e).__name__}: {e}"[:60]
    im = tag(pil(s), text)
    if bad:
        ImageDraw.Draw(im).text((4, 20), str(bad)[:46], fill=(200, 0, 0), font=FONT)
    return im


def move_cell(name, who, d, t, w=262, h=290):
    mv = M.MOVES[name]
    wide = mv.seat in ("bed", "floor") or mv.air or name in ("raft", "fall_land", "fall_back", "pull_cart", "push_cart", "pull_cord")

    def f(c):
        s = (h - 80) / K.height(who, 1.) * (.62 if wide else .86)
        fl = h - (90 if mv.air and name not in ("jump", "bike", "climb", "zipline", "fall_land") else 22)
        r = M.draw(c, name, who, w / 2 - d * 20 * bool(mv.prop), fl, t, d, s, props=True, travel=False)
        return "; ".join(A.check([r]))
    return cell(w, h, f, f"{name} {who} {t:.2f}")


def times(mv):
    return [mv.dur * u for u in ((.12, .42, .78) if mv.loop else (.2, .5, 1.))]


def s_moves(items, name="moves"):
    rows = []
    for it in items:
        n, who = (it.split(":") + ["BEN"])[:2]
        rows += [[move_cell(n, who, d, t) for d in (1, -1) for t in times(M.MOVES[n])]]
    for i in range(0, len(rows), 4):                             # 4 rows a sheet, 6 cells each
        chunk = rows[i:i + 4]
        im = Image.new("RGB", (6 * 264, len(chunk) * 292), "white")
        for y, r in enumerate(chunk):
            for x, q in enumerate(r):
                im.paste(q, (x * 264, y * 292))
        save(im, f"{name}_{i // 4}")


WIDE = dict(piggyback=(.55, -60), tug_of_war=(.42, 0), wrist_catch=(.40, 0), castle_fall=(.34, 0), twins_lift=(.36, 0), swoop_grab=(.40, -60), air_catch=(.42, 0), carry_heavy=(.5, 0),
            push_wheelchair=(.45, -120), catch_head=(.5, 0), chair_grab=(.45, -120), bed_ride=(.45, -120), baton_pass=(.5, 0), hand_slap=(.5, 0))   # scale, start x: 3 wide cells a row


def s_pairs(items):
    rows = []
    for it in items:
        n, who = (it.split(":") + [""])[:2]
        mv = A.PAIRS[n]
        who = tuple(who.split("+")) if who else None
        sc, dx = WIDE.get(n, (.58, 0))
        w, hh = (526, 300) if n in WIDE else (262, 300)
        fl = 200 if n == "wrist_catch" else 276
        kw = dict(props=True) if "props" in mv.fn.__code__.co_varnames else {}
        r = [cell(w, hh, lambda c, d=d, t=t: "; ".join(A.check(A.pair(c, n, w / 2 + d * dx, fl, t, d, sc, who=who, **kw))), f"{n} {t:.2f}") for d in (1, -1) for t in times(mv)]
        rows += [r[:3], r[3:]] if n in WIDE else [r]
    for i in range(0, len(rows), 4):
        im = Image.new("RGB", (6 * 264, len(rows[i:i + 4]) * 302), "white")
        for y, r in enumerate(rows[i:i + 4]):
            for x, q in enumerate(r):
                im.paste(q, (x * (q.width + 2), y * 302))
        save(im, f"pairs_{i // 4}")


# ------------------------------------------------------------------ effects on a real set, beside a real person
def s_fx(items):
    import la_fx as fx
    import la_fx_extra as XF
    import test_la_extra as TX
    import test_la_fx as T
    T.DEMO.update(TX.FX_DEMO)
    out, items = items[0], items[1:]                             # first word = name of the sheets
    where = dict(fire="stadium_landing:red", smoke="city_street", water="beach", weather="house_street:storm", wind="park_lake", light="rooftop:dusk", magic="castle_hall:night",
                 fun="grand_lobby", info="classroom")
    items = [i for a in items for i in ([n for n, v in T.DEMO.items() if v[0] == a] or [n for n in TX.FX_DEMO if a == "extra"] or [a])]
    rows = []
    for it in items:
        n = it.split("@")[0]
        g, x, y, size, kw, ts = T.DEMO[n]
        key = it.split("@")[1] if "@" in it else where.get(g, "hallway")
        q = SL.stand(key, "center")
        plate = SL.bake(key)
        z = 1.25 * q["hs"] / 330.                                # demo cells are 800 x 600, floor line at 500
        x0, y0 = q["x"] - 400 * z, q["y"] - 500 * z
        x0, y0 = min(max(x0, 0), 2400 - 800 * z), min(max(y0, 0), 1350 - 600 * z)
        bg = plate.crop((int(x0), int(y0), int(x0 + 800 * z), int(y0 + 600 * z))).resize((800, 600), Image.LANCZOS).convert("RGBA")
        fl = (q["y"] - y0) / z
        nt = int("night" in key or "red" in key)
        r = []
        for t in ts:
            def f(c):
                c.scale(.662, .662)
                s = cairo.ImageSurface.create_for_data(bytearray(bg.tobytes("raw", "BGRa" if False else "BGRA")), cairo.FORMAT_ARGB32, 800, 600)
                c.set_source_surface(s, 0, 0); c.paint()
                M.draw(c, "idle", "OMAR", 150 if x > 250 else 690, fl, t, 1 if x > 250 else -1, q["hs"] / z / 1.71 / K.PPM)
                getattr(fx if hasattr(fx, n) else XF, n)(c, x, y + (fl - 500 if y >= 440 else 0), t, size, night=nt, **kw)
            r.append(cell(530, 397, f, f"{n} t={t} {key}"))
        rows.append(r)
    for i in range(0, len(rows), 3):
        im = Image.new("RGB", (1596, len(rows[i:i + 3]) * 399), "white")
        for yy, r in enumerate(rows[i:i + 3]):
            for xx, q in enumerate(r):
                im.paste(q, (xx * 532, yy * 399))
        save(im, f"fx_{out}_{i // 3}")


def s_obj(items):
    """9 x 3 cells a sheet; hand things in the right hand (both facings), standing things on the floor beside a 1.40 m teen"""
    out, items = items[0], items[1:]
    import la_fx_extra  # registers the extra objects
    names = [n for n in ob.REG if n in items or ob.REG[n]["group"] in items or not items]
    cells = []
    for n in names:
        o = ob.REG[n]
        hand, (w, h) = o["anchor"] != "base", o["size_m"]
        for d in ((1, -1) if hand else (1,)):
            def f(c, n=n, d=d):
                big = max(w * .8, h, 1.7 if not hand else 1.75)
                m = 215 / big
                if hand:
                    r = M.draw(c, "point", "BEN", 131 - d * 25, 268, .4, d, m / K.PPM)
                    ob.hold(n, c, r, m, "r" if d > 0 else "l", d=d)
                else:
                    r = M.draw(c, "idle", "BEN", 32 + .14 * m, 268, .4, 1, m / K.PPM)
                    getattr(ob, n)(c, 32 + .36 * m + w * m / 2, 268, m) if hasattr(ob, n) else o["fn"](c, 32 + .36 * m + w * m / 2, 268, m)
            wd = 262 if w * 215 / max(w * .8, h, 1.7) < 170 else 526
            cells.append(cell(wd, 290, f, f"{n}"))
    rows, x = [[]], 0
    for q in cells:
        if x + q.width > 1590:
            rows.append([]); x = 0
        rows[-1].append((x, q)); x += q.width + 2
    for i in range(0, len(rows), 5):
        im = Image.new("RGB", (1584, len(rows[i:i + 5]) * 292), "white")
        for y, r in enumerate(rows[i:i + 5]):
            for x, q in r:
                im.paste(q, (x, y * 292))
        save(im, f"obj_{out}_{i // 5}")


if __name__ == "__main__":
    cmd, a = sys.argv[1], sys.argv[2:]
    if cmd == "set":
        for n in a:
            s_set(n)
    elif cmd == "moves":
        s_moves(a)
    elif cmd == "group":
        for g in a:
            g, who = (g.split(":") + ["BEN"])[:2]
            ws = who.split("+")
            s_moves([f"{n}:{ws[i % len(ws)]}" for i, n in enumerate(group(g))], f"g_{g}")
    elif cmd == "pair":
        s_pairs(a)
    elif cmd == "obj":
        s_obj(a)
    elif cmd == "fx":
        s_fx(a)
