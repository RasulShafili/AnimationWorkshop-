"""Test sheet + numeric checks for acting2 (gravity acting). Run: python3 longform25/ifn/test_acting2.py
→ ifn/test_out/acting2_test.jpg (each pose at 4 phases, facing right on the top row, left below) and asserts:
walk-type poses travel forward, stance feet on the floor, no arm longer than .45 Hs, air poses flagged."""
import math
import sys
from pathlib import Path

import cairo

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ifnlib as I
import acting2 as A2

OUT = HERE / "test_out"
OUT.mkdir(exist_ok=True)
CH = I.Ch("T", "2879dc", hair="curly", hair_col="583727")
H = 300
CASES = [
    ("heavy_walk", lambda v, d: A2.heavy_walk(v * 1.2, d), "t"),
    ("float_walk", lambda v, d: A2.float_walk(v * 1.2, d), "t"),
    ("carry_overhead", lambda v, d: A2.carry_overhead(v * 1.2, d, .5), "t"),
    ("crawl", lambda v, d: A2.crawl(v * 1.2, d, .6), "t"),
    ("crawl slope", lambda v, d: A2.crawl(v * 1.2, d, .6, .55, 1.), "t"),
    ("hop", lambda v, d: A2.hop(v, d, .35, .4), "k"),
    ("float_over", lambda v, d: A2.float_over(v, d, .9, 1.0), "k"),
    ("prone", lambda v, d: A2.prone(v, d), "k"),
    ("strain_hold_up", lambda v, d: A2.strain_hold_up(v, d), "t"),
    ("pinned_sit (front sit)", lambda v, d: dict(A2.pinned_sit(v * 1.3, d), sit=True, **I.LAP), "t"),
]
PH = (0., .33, .55, .85)
CW, RH = 380, 420


def check():
    bad = []
    for d in (1, -1):
        for fn in (A2.heavy_walk, A2.float_walk, A2.crawl):
            a, b = fn(1.0, d)["travel"], fn(1.5, d)["travel"]
            if not (b - a) * d > 0:
                bad.append(f"{fn.__name__} d={d}: travel does not advance ({a:.3f}→{b:.3f})")
            dx = A2.gait_dx(fn, 2.0, 1.0, 400, d=d)
            if dx * d <= 0:
                bad.append(f"{fn.__name__} d={d}: gait_dx sign wrong {dx:.1f}")
        for k in (.5, .6):
            for fn in (A2.hop, A2.float_over):
                if not fn(k, d).get("_mq_air"):
                    bad.append(f"{fn.__name__} k={k}: not flagged airborne")
        for fn in (A2.heavy_walk, A2.float_walk):
            for t in (0, .3, .7, 1.1):
                p = fn(t, d)
                low = max(y for _, y in p["ankles"].values())
                if low < -_tol():
                    bad.append(f"{fn.__name__} t={t}: lowest ankle {low:.3f} off the floor")
    return bad


def _tol():
    return I._SOLE + .01


def rig_arm_lengths(rig):
    cx, cy = rig["collar"]
    return [math.hypot(hx - cx, hy - cy) for hx, hy in rig["hands"].values()]


def sheet():
    W = CW * len(PH)
    sf = I.surf(W * 2, RH * len(CASES))
    c = cairo.Context(sf)
    c.set_source_rgb(.95, .94, .91); c.paint()
    worst = 0
    for row, (name, fn, kind) in enumerate(CASES):
        for side, d in enumerate((1, -1)):
            for j, v in enumerate(PH):
                x0 = side * W + j * CW + CW * (.35 if d > 0 else .65)
                fy = row * RH + RH - 40
                c.set_source_rgb(.72, .68, .62); c.rectangle(side * W + j * CW + 6, fy, CW - 12, 4); c.fill()
                p = fn(v, d)
                x = x0
                rig = I.draw_char(c, CH, x, fy, H, p, .24)
                worst = max(worst, max(rig_arm_lengths(rig)) / H)
                c.set_source_rgb(.2, .2, .25); c.select_font_face("Sans"); c.set_font_size(15)
                c.move_to(side * W + j * CW + 10, row * RH + 20)
                c.show_text(f"{name}  d={d:+d}  {kind}={v:.2f}" + ("  AIR" if p.get("_mq_air") else ""))
    I.to_pil(sf).convert("RGB").resize((1600, round(1600 * RH * len(CASES) / (W * 2)))).save(OUT / "acting2_test.jpg", quality=88)
    return worst


def stairs_sheet(phases=(0., .2, .45, .7, .9, 1.)):
    """stair_crawl_down on a drawn flight (run 48 / rise 61 px at H 443, like heavyhouse): every hand/knee on a tread."""
    Hs, run, rise = 443, 48, 61
    cw, rh = 560, 600
    sf = I.surf(cw * len(phases), rh * 2)
    c = cairo.Context(sf)
    c.set_source_rgb(.95, .94, .91); c.paint()
    bad, worst = [], 0
    for row, d in enumerate((1, -1)):
        for j, n in enumerate(phases):
            x_top = j * cw + (120 if d > 0 else cw - 120)
            y_top = row * rh + 260
            c.set_source_rgb(.85, .62, .35)
            for i in range(-3, 8):                                   # tread i: nosing (x_top+d*i*run, y_top+i*rise)
                nx, ny = x_top + d * i * run, y_top + i * rise
                c.rectangle(min(nx, nx + d * run), ny - 8, run, 8); c.fill()
                c.rectangle(nx + d * run - (2 if d > 0 else 0), ny, 2, rise); c.fill()
            p = A2.stair_crawl_down(n, d, run / Hs, rise / Hs, 1., n * .9)
            b = p["body_n"]
            rig = I.draw_char(c, CH, x_top + d * run * (b + .5), y_top + rise * b - 8, Hs, p, .24)
            worst = max(worst, max(rig_arm_lengths(rig)) / Hs)
            for lab, (hj, kj) in p["_contacts"].items():
                for jj, what in ((hj, "hand"), (kj, "knee")):
                    if jj == int(jj):
                        hx, hy = rig["hands"][lab] if what == "hand" else (None, None)
                        if what == "hand" and abs(hy - (y_top + jj * rise - 8)) > 14:
                            bad.append(f"stair_crawl_down d={d} n={n}: {lab} hand {hy - (y_top + jj * rise - 8):+.0f} px off tread {jj}")
            c.set_source_rgb(.2, .2, .25); c.set_font_size(15); c.move_to(j * cw + 10, row * rh + 20)
            c.show_text(f"stair_crawl_down d={d:+d} n={n:.2f}")
    I.to_pil(sf).convert("RGB").resize((1600, round(1600 * rh * 2 / (cw * len(phases))))).save(OUT / "acting2_stairs.jpg", quality=88)
    return bad, worst


if __name__ == "__main__":
    bad = check()
    worst = sheet()
    sb, sw = stairs_sheet()
    bad += sb; worst = max(worst, sw)
    if worst > .45:
        bad.append(f"rubber arm: collar→hand {worst:.2f} Hs")
    print("\n".join(bad) or "acting2 checks OK", f"(max collar→hand {worst:.2f} Hs)")
    print("sheet:", OUT / "acting2_test.jpg")
    sys.exit(1 if bad else 0)
