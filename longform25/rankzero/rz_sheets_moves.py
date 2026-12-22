"""rzK move sheets (called by rz_sheets.py): every move x its first user (or every user), both facings, 2 times."""
import math

import rz_cast as K
import rz_moves as M
from rz_sheets import surface, label, OUT, W

I = K.I


def cell(c, x0, y0, w, h, alt):
    c.rectangle(x0 + 2, y0 + 2, w - 4, h - 4); c.set_source_rgb(*I.C("e4ebf3" if alt else "eae6f1")); c.fill_preserve(); c.clip()


def moves(names, out, who=None, fig=390, rows=2):
    """rows of 4 cells (→ t1, → t2, ← t1, ← t2), 2 moves per row."""
    cw, rh = W / 8, 500
    n = math.ceil(len(names) / 2)
    sf, c = surface(W, n * rh)
    for i, nm in enumerate(names):
        nm, w = nm if isinstance(nm, tuple) else (nm, who or M.MOVES[nm].who[0])
        mv = M.MOVES[nm]
        s = fig / K.height(w)
        H = K.height(w, s)
        for j, (d, u) in enumerate(((1, .15), (1, .65), (-1, .15), (-1, .65))):
            x0, y0 = ((i % 2) * 4 + j) * cw, (i // 2) * rh
            t = u * mv.dur
            c.save(); cell(c, x0, y0, cw, rh, (i + j // 2) % 2)
            fl = y0 + rh - 40
            K._line(c, [(x0, fl), (x0 + cw, fl)], "b9bec8", 1.5)
            p = mv.fn(t, d=d, who=w)
            x = x0 + cw / 2 - d * cw * .12
            if mv.travel:
                x -= H * p.get("travel", 0.)
                if p.get("_off") and nm != "fall_land":
                    x = x0 + cw / 2 - H * p["_off"][0]; fl -= H * p["_off"][1]
            if mv.air:
                fl -= 25
            M.draw(c, nm, w, x, fl, t, d, scale=s, p=p)
            c.restore(); label(c, x0 + 6, y0 + 18, f"{nm} {w} {'→' if d > 0 else '←'} {t:.2f}", 12)
    sf.write_to_png(str(OUT / out))


def wide(names, out, fig=250):
    """one row per move, 4 cells of 400 px: → t1, → t2, ← t1, ← t2."""
    rh = 420
    sf, c = surface(W, len(names) * rh)
    for i, nm in enumerate(names):
        nm, w = nm if isinstance(nm, tuple) else (nm, M.MOVES[nm].who[0])
        mv, s = M.MOVES[nm], fig / K.height(w)
        H = K.height(w, s)
        for j, (d, u) in enumerate(((1, .15), (1, .65), (-1, .15), (-1, .65))):
            t, x0, y0 = u * mv.dur, j * 400, i * rh
            c.save(); cell(c, x0, y0, 400, rh, (i + j // 2) % 2)
            fl = y0 + rh - 40
            if not mv.air:
                K._line(c, [(x0, fl), (x0 + 400, fl)], "b9bec8", 1.5)
            p = mv.fn(t, d=d, who=w)
            ox, oy = p.get("_off", (0, 0))
            M.draw(c, nm, w, x0 + 200 - H * (p.get("travel", 0.) + ox) + (d * 75 if nm == "kit_pull" else -d * 60 if "kit" in nm or nm == "pull_cord" else 0),
                   fl - H * oy - (40 if mv.air else 0), t, d, scale=s, p=p)
            c.restore(); label(c, x0 + 6, y0 + 18, f"{nm} {w} {'→' if d > 0 else '←'} {t:.2f}", 12)
    sf.write_to_png(str(OUT / out))


def fly_sheet(out="moves_fly_path.png"):
    """loop, fall and dive drawn as multi-exposure paths."""
    sf, c = surface(W, 1500)
    s = 170 / K.height("ROSIE")
    for i, (nm, d) in enumerate((("loop", 1), ("loop", -1), ("fall_land", 1), ("fall_land", -1))):
        x0, y0 = (i % 2) * 800, (i // 2) * 750
        c.save(); cell(c, x0, y0, 800, 750, i % 2)
        n = 7
        for j in range(n):
            t = M.MOVES[nm].dur * j / n if nm == "loop" else (0, .45, .75, .95, 1.03, 1.2, 1.9)[j]
            w = "ROSIE" if nm == "loop" else "S3"
            x = x0 + 400 if nm == "loop" else x0 + 80 + j * 105
            M.draw(c, nm, w, x, y0 + (560 if nm == "loop" else 700), t, d, scale=s * (1.25 if nm == "loop" else .78))
        c.restore(); label(c, x0 + 8, y0 + 20, f"{nm} {'→' if d > 0 else '←'}")
    sf.write_to_png(str(OUT / out))


def pairs(name, out=None, fig=None):
    pr = M.PAIRS[name]
    ks = pr.key
    n = len(ks)
    cw, rh = W / n, 620 if n < 4 else 700
    sf, c = surface(W, 2 * rh)
    base = {"castle_fall": 88, "swoop_grab": 128, "wrist_catch": 215, "finale": 190, "little_hug": 290, "write_sorry": 420, "twins_lift": 170, "hug": 300}[name]
    s = base / K.PPM
    for r, d in enumerate((1, -1)):
        for j, t in enumerate(ks):
            x0, y0 = j * cw, r * rh
            c.save(); cell(c, x0, y0, cw, rh, (r + j) % 2)
            fl = y0 + rh - 40
            x = x0 + cw / 2
            if name == "wrist_catch":
                fl = y0 + rh - 190
            elif name == "swoop_grab":
                x += d * 55; K._line(c, [(x0, fl), (x0 + cw, fl)], "b9bec8", 1.5)
            else:
                K._line(c, [(x0, fl), (x0 + cw, fl)], "b9bec8", 1.5)
            if name == "finale":
                x -= d * 105
            if name == "wrist_catch":
                x -= d * 70
            M.pair(c, name, x, fl, t, d, s)
            c.restore(); label(c, x0 + 6, y0 + 18, f"{name} {'→' if d > 0 else '←'} t={t:.2f}", 13)
    sf.write_to_png(str(OUT / (out or f"moves_pair_{name}.png")))


SHEETS = {
    "talk": ["angry_talk", "cruel_regret", "shame", "relief", "wave", "clap"],
    "stand": ["cheer", "proud", "toss", "think", "point", "surprised"],
    "gait": [("walk", "BLAZE"), ("run", "ROSIE"), ("walk", "VALE"), "run_band", ("walk", "JUNE"), ("run_scared", "S9")],
    "capes": ["fold_cape", "carry_capes", "hold_breath", "shoebox", "tiny_cast", "stop_filming"],
    "sit": ["sad_sofa", "table", "table_talk", ("table_talk", "OMAR")],
    "kit": ["measure", "show_tape", "kit_wear", "kit_pull", "kit_push", "pull_cord"],
    "power": ["scanner", "scanner_aim", "fireball", "fire_loop", "sneeze", "stare_hands", "ice_panic", "strawberry"],
    "air": ["hover", "hover_low", "hover_teach", "cruise", "fly_up", "dive", "fall_land", "curl"],
}


def main(what, names):
    if what == "moves":
        for n in [q for q in names if q in SHEETS] or ([] if names else SHEETS):
            moves(SHEETS[n], f"moves_{n}.png", fig={"kit": 270, "air": 300, "sit": 390}.get(n, 390))
        if not names or "path" in names:
            fly_sheet()
        if not names or "wide" in names:
            wide(["cruise", "fly_up", "dive", "curl"], "moves_wide_air.png")
            wide(["kit_wear", "kit_pull", "kit_push", "pull_cord", "measure"], "moves_wide_kit.png")
    elif what == "path":
        fly_sheet()
    elif what == "pairs":
        for n in names or M.PAIRS:
            pairs(n)
