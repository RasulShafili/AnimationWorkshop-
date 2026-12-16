"""Hallway doorway with a painted wooden casing, pencil height marks (names, ages, years) and Grandpa's
handwriting on the head casing: "GROW STRONG. STAY TOGETHER." Front view (facing ignored, text never mirrors).
Units mm. Anchor: centre of the threshold.
state: marks  (list of (height_m, label, year, side 'L'|'R') — default Ben + Rosie),
       extra  (list of dicts {h, text, year, side, col} added in another pencil, e.g. Maya's mark),
       extra_text (e.g. "WE DID." written under Grandpa's line), extra_col, beyond ('hall'|'dark'),
       wear 0..1 (paint chips / smudges)."""
import random
from ..core import _save, _box, _grad, _line, _shape, _oval
from .kitchen_counter import _local
from ..props._hand import hand_text, text_width

meta = dict(name="door_frame_marks", size_m=(1.18, 2.30), depth_m=.14, views=("front",),
            contacts={"opening": (0, 0), "opening_size_m": (.9, 2.06), "left_casing_x": -.51, "right_casing_x": .51,
                      "head_text": (0, 2.16)},
            animatable={"extra": "list of marks", "extra_text": "str", "wear": (0, 1)})

OW, OH, CW, HH = 900, 2060, 135, 200      # opening, casing width, head height (mm)
PAINT = ("fbf6ec", "ece3d2", "d4c8b3")
BEN = [(.80, "BEN 3", "2012"), (.91, "BEN 5", "2014"), (1.01, "BEN 7", "2016"), (1.10, "BEN 9", "2018"),
       (1.19, "BEN 11", "2020"), (1.28, "BEN 13", "2022"), (1.36, "BEN 15", "2024"), (1.45, "BEN 17", "2026")]
ROSIE = [(.78, "ROSIE 3", "2015"), (.88, "ROSIE 5", "2017"), (.98, "ROSIE 7", "2019"), (1.07, "ROSIE 9", "2021"),
         (1.16, "ROSIE 11", "2023"), (1.25, "ROSIE 13", "2025"), (1.32, "ROSIE 14", "2026")]
DEFAULT = [(h, t, y, "L") for h, t, y in BEN] + [(h, t, y, "R") for h, t, y in ROSIE]


def _casing(c, x, y, w, h):
    _box(c, x, y, w, h, 6, _grad(y, y+h, *PAINT), "b9ab94", 4)
    _box(c, x+w*.12, y+10, w*.1, h-20, 3, "ffffff99")          # moulding highlight
    _box(c, x+w*.62, y+10, w*.08, h-20, 3, "cfc2ab88")          # moulding groove
    _line(c, [(x+w-4, y+8), (x+w-4, y+h-8)], "c4b69e", 5)


def _mark(c, side, h_m, label, year, col, seed, lw=5):
    """Pencil line across the casing at h_m, text on the casing face."""
    y = -h_m*1000
    if side == "L":
        x0, x1 = -OW/2-CW-30, -OW/2-8
    else:
        x0, x1 = OW/2+8, OW/2+CW+30
    rng = random.Random(seed)
    _line(c, [(x0+rng.uniform(0, 12), y+rng.uniform(-2, 2)), (x1-rng.uniform(0, 10), y+rng.uniform(-2, 2))], col, lw)
    th = 26
    tx = x0+36 if side == "L" else x0+12
    avail = CW-22
    tw = text_width(label, th)
    k = min(1, avail/tw)
    with _save(c):
        c.translate(tx, y-9)
        c.scale(k, 1)
        hand_text(c, label, 0, 0, th, col, width=3.6/k**.3, seed=seed)
    if year:
        yw = text_width(year, 16)
        with _save(c):
            c.translate(tx, y+22)
            c.scale(min(1, avail/yw), 1)
            hand_text(c, year, 0, 0, 15, col, width=2.4, seed=seed+5, alpha=.7)


def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    st = state or {}
    wear = float(st.get("wear", .6))
    with _local(c, x, ground_y, px_per_m, 1):
        # the hall beyond
        dark = st.get("beyond") == "dark"
        _box(c, -OW/2, -OH, OW, OH, 0, _grad(-OH, 0, *(("2a2733", "1a1820") if dark else ("cfd6dd", "b4bcc6", "9aa3ad"))))
        if not dark:
            _box(c, -OW/2, -260, OW, 260, 0, _grad(-260, 0, "a88f78", "8c745f"))      # far floor
            _box(c, -OW/2, -270, OW, 16, 0, "f1ece3")                                    # skirting
            _box(c, 120, -1260, 70, 110, 8, "f6f2ea", "b7b0a6", 3)                      # light switch
            _box(c, 145, -1230, 20, 50, 4, "dcd5ca")
            _box(c, -OW/2, -1000, OW, 1000-270, 0, _grad(-1000, -270, "b9c3cf", "a3adb9"))       # wainscot
            for wx in range(-OW//2+60, OW//2, 150):
                _box(c, wx, -930, 110, 600, 6, "00000000", "8f99a6", 3)
            _box(c, -OW/2, -1012, OW, 22, 2, "e9edf0", "9aa4ae", 2)                     # chair rail
            _box(c, -380, -1560, 300, 26, 5, "8f6a4a", "6e5038", 3)                     # coat hooks
            for hx, col, dk in ((-340, "e0a34a", "b47a2f"), (-190, "9a5bb5", "713f8a")):
                _oval(c, hx+20, -1530, 7, 9, "6e5038")
                _shape(c, [(hx, -1525), (hx+40, -1525), (hx+70, -1440), (hx+60, -1140), (hx-20, -1140), (hx-30, -1440)],
                       _grad(-1525, -1140, col, dk), dk, 3)
                _line(c, [(hx+20, -1520), (hx+20, -1150)], dk, 3)
            _box(c, -330, -1880, 300, 220, 6, "8f6a4a", "6e5038", 4)                    # far picture
            _box(c, -312, -1862, 264, 184, 3, _grad(-1862, -1678, "a7cfe0", "e9d9a8", "9cc27c"))
            _shape(c, [(-312, -1678), (-250, -1770), (-190, -1720), (-130, -1790), (-48, -1678)], "6f9a5e")
            _box(c, -300, -262, 600, 30, 10, _grad(-262, -232, "b45a4a", "8e3f35"))      # runner rug
        _box(c, -OW/2, -OH, 18, OH, 0, "00000022")                                     # jamb shade
        _box(c, -OW/2, -OH, OW, 20, 0, "00000028")
        # casings
        _casing(c, -OW/2-CW, -OH-HH, CW, OH+HH)
        _casing(c, OW/2, -OH-HH, CW, OH+HH)
        _box(c, -OW/2-CW-24, -OH-HH-36, OW+2*CW+48, 44, 8, _grad(-OH-HH-36, -OH-HH+8, *PAINT), "b9ab94", 4)
        _box(c, -OW/2-CW, -OH-HH, OW+2*CW, HH, 4, _grad(-OH-HH, -OH, *PAINT), "b9ab94", 4)
        _line(c, [(-OW/2-CW+10, -OH-HH+12), (OW/2+CW-10, -OH-HH+12)], "ffffffaa", 5)
        _line(c, [(-OW/2-CW+10, -OH-8), (OW/2+CW-10, -OH-8)], "c4b69e", 5)
        for sx in (-1, 1):                                                             # plinth blocks
            bx = -OW/2-CW-6 if sx < 0 else OW/2-6
            _box(c, bx, -190, CW+12, 190, 4, _grad(-190, 0, "f1ebdf", "d6cab4"), "b0a28a", 4)
        # wear: paint chips + finger smudges by the handle height
        rng = random.Random(4)
        for i in range(int(14*wear)):
            side = rng.choice((-1, 1))
            ex = (-OW/2-CW+6) if side < 0 else (OW/2+CW-6)
            ey = -rng.uniform(300, 1900)
            s = rng.uniform(6, 14)
            _shape(c, [(ex, ey), (ex+side*-s, ey-s*.6), (ex+side*-s*.7, ey+s*.8)], "b79d7d", None)
        for i in range(int(6*wear)):
            _oval(c, OW/2+rng.uniform(20, 90), -rng.uniform(950, 1150), 16, 10, "8a7a6a22")
        # pencil marks
        marks = st.get("marks", DEFAULT)
        for i, (h, label, year, side) in enumerate(marks):
            _mark(c, side, h, label, year, "4d4853", 10+i)
        for i, m in enumerate(st.get("extra", [])):
            _mark(c, m.get("side", "R"), m["h"], m.get("text", ""), m.get("year", ""), m.get("col", "3d4f8f"), 60+i, 6)
        # Grandpa's line on the head casing
        line = "GROW STRONG. STAY TOGETHER."
        th = 44
        tw = text_width(line, th)
        k = min(1, (OW+2*CW-70)/tw)
        with _save(c):
            c.translate(-tw*k/2, -OH-HH/2+th/2-(34 if st.get("extra_text") else 0))
            c.scale(k, 1)
            hand_text(c, line, 0, 0, th, "3f3a45", width=5.5, seed=21, slant=.14)
        et = st.get("extra_text")
        if et:
            eh = 34
            ew = text_width(et, eh)
            with _save(c):
                c.translate(OW/2+CW-ew-40, -OH-22)
                hand_text(c, et, 0, 0, eh, st.get("extra_col", "2f4f9f"), width=6, seed=33, slant=.1)
