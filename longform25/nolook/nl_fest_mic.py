"""No Look: festival+mic, the stage from the front, close at the microphone. Behind it the open sky, the church tower and the torn balloon."""
from nl_fest_parts import *
from nl_fest_parts import CR, Z

MIC = HillCam(690, 1.45, 1500)                         # eye 1.45 m above the boards
ZB = 7.6                                               # back edge of the stage


@view("nl_fest_mic", MIC, dict(mic=(0, 4.0), hero=(-.32, 4.2), left=(-1.15, 4.35), right=(1.15, 4.35), door=(-3.3, 5.2), far=(2.2, 5.8)), floor=[R.box_floor(3.4, 3.2, 7.2)],
      framings=dict(talk=(1130, 830, 1150), face=(1100, 790, 620), hand=(1200, 925, 420), two=(1200, 720, 1500), tv=(552, 733, 760)),
      info="stage from the front: microphone, TV monitor, tower with the torn balloon behind")
def mic(L, c, tod):
    """The stage from the front, sky and tower behind."""
    sky(L, tod, 760, seed=9, moon=(420, 190, 58), clouds=[(300, 640, 620, 170), (1240, 690, 520, 130), (2150, 620, 640, 190)])
    treeline(c, 60, -60, 60, seed=5, hm=4.6, step=2.4)

    def back():
        town(c, 735, tod, k=.9); treeline_px(c, 752, tod)
    lit(L, back)
    m = L.ctx["mid"]
    y1 = MIC.pt(0, 0, ZB)[1]
    rect(m, -20, y1, W + 40, H - y1 + 20, "b9774c")                    # boards
    grad(m, -20, y1, W + 40, 150, "8a5438", "b9774c")
    for i in range(-26, 27):
        line(m, (MIC.pt(i * .34, 0, ZB), MIC.pt(i * .34, 0, 2.2)), "8a5438", 3)
    rng = random.Random(3)
    for _ in range(50):
        x, z = rng.uniform(-4, 4), rng.uniform(3, 7.4); a = MIC.pt(round(x / .34) * .34 + .17, 0, z); line(m, (a, (a[0] + 30, a[1])), "9c6242", 2)
    p = MIC.pz(ZB)
    for x in (-3.0, -1.5, 0, 1.5, 3.0):                               # low rail at the back so nobody falls
        a = MIC.pt(x * 1.45, 0, ZB); line(m, (a, (a[0], a[1] - .62 * p)), "56505e", .06 * p)
    for h in (.32, .62):
        line(m, (MIC.pt(-6, h, ZB), MIC.pt(6, h, ZB)), "6f6878", .05 * p)
    K.pennants(m, -5.6, 5.6, ZB - .05, .60, cols=(TURQ, GOLD, BERRY, CREAM), sag=.12, size=.2)
    for s in (-1, 1):                                                 # truss towers and speakers
        for w in (-.22, .22):
            line(m, (MIC.pt(s * 3.75 + w, 0, 6.6), MIC.pt(s * 3.75 + w, 5, 6.6)), "8d94a6", 17)
        for i in range(12):
            line(m, (MIC.pt(s * 3.75 - .22 * (-1) ** i, .38 * i, 6.6), MIC.pt(s * 3.75 + .22 * (-1) ** i, .38 * (i + 1), 6.6)), "737b90", 9)
    y = 6
    for dy in (0, 74):
        line(m, ((-20, y + dy), (W + 20, y + dy)), "8d94a6", 16)
    for i in range(33):
        line(m, ((i * 76 - 20, y + (0 if i % 2 else 74)), (i * 76 + 56, y + (74 if i % 2 else 0))), "737b90", 8)
    K.fshadow(m, 2.95, 6.1, 1.2)
    for k, (hh, r) in enumerate(((0, .33), (.86, .27))):               # speaker stack
        x0, y0 = MIC.pt(2.5, hh + .86, 6.0); q = MIC.pz(6.0); S.box(m, x0, y0, .92 * q, .86 * q, "35394c", 10, 4)
        oval(m, x0 + .46 * q, y0 + .46 * q, r * q, r * q, "4c5168", 4); oval(m, x0 + .46 * q, y0 + .46 * q, r * .45 * q, r * .45 * q, "272a3a", 3)
    x, yb = MIC.pt(-2.55, 0, 5.9); q = MIC.pz(5.9)                     # table of the monitor
    for dx in (-.55, .55):
        line(m, ((x + dx * q, yb), (x + dx * q, yb - .72 * q)), "4a4f62", 14)
    S.box(m, x - .72 * q, yb - .80 * q, 1.44 * q, .10 * q, "565c72", 6, 3.5); S.box(m, x - .10 * q, yb - .95 * q, .20 * q, .16 * q, "2c3144", 3, 3)
    for i, u in enumerate((420, 860, 1540, 1980)):                     # lamps on the truss
        S.box(m, u - 34, y + 76, 68, 62, "2f3446", 10, 4)

    def lamps():
        for i, u in enumerate((420, 860, 1540, 1980)):
            col = ("ffe3a0", "ffb39a", "9fe8dd", "ffe3a0")[i]; oval(m, u, y + 140, 31, 12, "fffbe8", 2)
            tx = 1200 + (u - 1200) * .35
            m.save(); m.set_operator(cairo.OPERATOR_SCREEN); g = cairo.LinearGradient(u, y + 140, tx, 1150); g.add_color_stop_rgba(0, *I.C(col), .30 if tod == "night" else .16); g.add_color_stop_rgba(1, *I.C(col), 0)
            m.new_path(); m.move_to(u - 26, y + 142); m.line_to(u + 26, y + 142); m.line_to(tx + 300, 1150); m.line_to(tx - 300, 1150); m.close_path(); m.set_source(g); m.fill(); m.restore()
        m.save(); m.translate(1200, MIC.zy(4.2)); m.scale(1, .16); halo(m, 0, 0, 760, 760, "ffd9a0", .42 if tod == "night" else .2); m.restore()
    lit(L, lamps)


FLEET = [(170, 420, 13, 0), (640, 300, 9, 1), (930, 420, 7, 3), (1220, 250, 11, 2), (1480, 470, 7, 5), (2260, 560, 12, 6), (2320, 250, 8, 4)]


@live("nl_fest_mic", "sky")
def behind(c, t, o):
    fleet(c, t, FLEET, o["tod"], seed=2)


@live("nl_fest_mic", "under")
def tower(c, t, o):
    """torn=True (default at night): Rosie's balloon hangs on the tower; torn=False before 9:08"""
    q = church(c, 1800, 770, 14.5, o["tod"], hm=38, clock=o.get("clock", (21, 8) if o["tod"] == "night" else (20, 10)))
    if o.get("torn", o["tod"] == "night"):
        b = caught(c, q["vane"][0] - 10, q["vane"][1] + 26, 13.5, t, o["tod"])
        if o.get("rosie", True):
            tiny_rosie(c, b["rim"], 1., t, o["tod"])


@live("nl_fest_mic", round(MIC.zy(5.92)))
def tv(c, t, o):
    """screen = torn / sky (default by torn=) / grass / black / fn(c, x, y, w, h)"""
    x, y = MIC.pt(-2.55, 1.28, 5.9)
    glow(c, x, y, 300, "9fc4ff", .35)
    monitor(c, x, y, 1.20 * MIC.pz(5.9), o["tod"], o.get("screen") or ("torn" if o.get("torn", o["tod"] == "night") else "sky"), t)


@live("nl_fest_mic", round(MIC.zy(4.0)))
def stand(c, t, o):
    """mic = "stand" (default), "hand" (the stand without the microphone), "none" """
    k = o.get("mic", "stand")
    if k != "none":
        x, y = MIC.pt(0, 0, 4.0); mic_stand(c, x, y, MIC.pz(4.0), mic=k == "stand")


GRIP = (MIC.pt(0, 0, 4.0)[0], MIC.pt(0, 0.76, 4.0)[1])        # plate point where a hand closes round the microphone
