"""loser arena sets (navy + gold nights): stadium (soccer: day / night / +dark = floodlights off; goal, penalty spot,
stands, Rosie's front-row seat, team dugout) and arena (night: boxing ring centre with front ropes in near, giant LED
cube on cables = "cube" layer, front-row seats, TV cameras, crowd tiers; +cracked ring; arena+seats = reverse angle on
the front rows). Both draw their own night (native). Registered into lo_sets."""
import math
import random

import lo_sets as S
from lo_sets import (F, W, H, PPM, CREAM, INK, box, rect, poly, oval, line, grad, halo, label, shadow, asset, lt, dk,
                     crowd, sky, mk, rc, stage, PAL)
from lo_sets_home import P
from longform25.assetlib.school import soccer_goal as GOAL

NAMES = ["stadium", "stadium:night", "stadium:night+dark", "stadium:night+bench", "stadium+bench", "arena", "arena+cracked", "arena+seats"]

NAVY, NAVY2, GOLD, GOLD2 = PAL["navy"], PAL["navy2"], PAL["gold"], PAL["gold2"]
NOBLUE = ("ef8a6b", "f7d77a", "9cbf7a", "c7b2e0", "f4a3b4", "e9e2d0", "c8714f", "9a6b8f", "ffffff", "f2b733")


def stand_tiers(c, y0, y1, rows, col_a, col_b, rng, night, head="1d1a26", gap=None, arms=.1, x0=-30, x1=2430):
    """Banked stand rows (back = y0, front = y1) with a crowd on each row."""
    for i in range(rows):
        u0, u1 = i / rows, (i + 1) / rows
        ya, yb = y0 + (y1 - y0) * u0, y0 + (y1 - y0) * u1
        rect(c, x0, ya, x1 - x0, yb - ya + 1, col_a if i % 2 else col_b)
        line(c, ((x0, yb), (x1, yb)), dk(col_a, .25), 2, .7)
        s = 5 + 9 * u1
        cols = NOBLUE if not night else ("c7963a", "d9a84a", "8a7a9a", "b0a0c0", "e0c080", "9a8aaa", "f2b733")
        crowd(c, x0, x1, yb - s * .2, s, rng, cols=cols, dense=1.05, arms=arms, head=head, gap=gap)


# =================================================================== STADIUM (penalty view)
SD_GOAL = (1200, 880)                    # goal line centre (front view)
SD_SPOT = (1200, 1150)                   # penalty spot (11 m)
SD_ROSIE = (330, 742)                    # Rosie's seat (front row of the stand behind the goal), hip point


def _stadium(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    night = L.tod == "night"
    dark = night and o.get("variant") == "dark"
    rng = random.Random(3)
    if o.get("variant") == "bench":
        return _stadium_bench(L, night, rng)
    if night:
        grad(sk, 0, 0, W, 800, "0b1230", NAVY2)
        for _ in range(120):
            oval(sk, rng.uniform(0, W), rng.uniform(0, 260), 1.5, 1.5, "ffffff", 1, rng.uniform(.3, .8), out=False)
    else:
        sky(sk, 0, 0, W, 800, "day", seed=5)
    # floodlight towers (left + right)
    for tx in (150, 2250):
        line(sk, ((tx, 810), (tx, 70)), "3a4060" if night else "aab6c2", 14)
        box(f, tx - 120, 20, 240, 110, "2a3050" if night else "8a96a8", 8, 3)
        for r in range(2):
            for q in range(4):
                lx, ly = tx - 95 + q * 63, 42 + r * 50
                oval(f, lx, ly, 22, 18, ("fffbe6" if night and not dark else ("5a6080" if night else "e9eef2")), 1.5)
        if night and not dark:
            halo(f, tx, 75, 380, 260, "fff3cf", .55)
            c2 = f
            c2.save(); c2.set_operator(S.cairo.OPERATOR_ADD)
            poly(c2, [(tx - 110, 120), (tx + 110, 120), (1200 + (tx - 1200) * .2 + 500, 1100), (1200 + (tx - 1200) * .2 - 500, 1100)],
                 "2a2a1a", 0, .3, out=False)
            c2.restore()
    lettering = "464c66" if dark else GOLD if night else "fff4dc"
    # stands behind the goal: roof, upper tier, lower tier with front-row seats
    roof_col = "1a2350" if night else "c9d3dc"
    poly(f, [(-40, 120), (2440, 120), (2440, 170), (-40, 190)], roof_col, 3)
    grad(f, -40, 170, 2480, 590, "18214a" if night else "e6dccb", "222c5e" if night else "d8ccb8")
    stand_tiers(f, 190, 470, 6, "26306a" if night else "ef8a6b", "2c3878" if night else "f29a7c", rng, night)
    box(f, -40, 470, 2480, 34, NAVY if night else "2e5e7e", 2, 2)                 # tier balcony band
    for lx in (330, 2070):
        label(f, "CITY CUP FINAL" if night else "CITY STADIUM", lx, 498, 30, lettering)
    stand_tiers(f, 504, 720, 4, "26306a" if night else "f7d77a", "2c3878" if night else "f2c36b", rng, night,
                gap=(SD_ROSIE[0] - 40, SD_ROSIE[0] + 40))
    # front row: empty seat backs left of the goal (Rosie's seat + neighbours) — people there are drawn by shots
    for k in range(-3, 4):
        sx = SD_ROSIE[0] + k * 46
        box(f, sx - 18, 712, 36, 30, GOLD if night else "ef8a6b", 5, 1.5)
    box(f, -40, 742, 2480, 24, "1a2350" if night else "c8714f", 2, 2)               # front wall of the stand
    # advertising boards along the pitch edge
    for k in range(8):
        x0 = k * 300
        box(f, x0, 766, 300, 44, (NAVY2, "2a3a80")[k % 2] if night else ("2e5e7e", "ef8a6b")[k % 2], 0, 2)
        label(f, ("GO CITY", "FINAL", "SUNNY TV", "HONEY BAKERY")[k % 4], x0 + 150, 798, 24, lettering)
    # scoreboard (top centre, under the roof)
    box(f, 960, 130, 480, 70, "11173a", 6, 2.5)
    score = "4 : 5" if dark or o.get("variant") == "final" else "0 : 0"
    label(f, f"HOME {score} AWAY", 1200, 178, 34, GOLD2 if night and not dark else ("6a6a7a" if dark else "fff4dc"))
    # pitch: mown stripes + lines
    pitch_top, pitch_bot = ("2f7a3e", "3d8f48") if (night and not dark) else (("1c3a2c", "234634") if dark else ("74b85a", "8ccc6a"))
    grad(c, 0, 810, W, H - 810, pitch_top, pitch_bot)
    for k in range(9):
        y0 = 810 + (k ** 1.6) * 18
        y1 = 810 + ((k + 1) ** 1.6) * 18
        if k % 2:
            rect(c, 0, y0, W, y1 - y0, lt(pitch_top, .08), .7)
    lc = "e9f3e9" if not dark else "6a7a72"
    gx, gy = SD_GOAL
    line(c, ((0, gy), (W, gy)), lc, 4)                                                     # goal line
    s6 = P(986)                                                                            # 6-yard box (5.5 m)
    sg = P(gy)
    poly(c, [(gx - 9.16 * sg, gy), (gx + 9.16 * sg, gy), (gx + 9.16 * s6, 986), (gx - 9.16 * s6, 986)], "000000", 0, 0, out=False)
    line(c, ((gx - 9.16 * sg, gy), (gx - 9.16 * s6, 986), (gx + 9.16 * s6, 986), (gx + 9.16 * sg, gy)), lc, 4)
    line(c, ((gx - 20.16 * sg, gy), (gx - 20.16 * P(1350), 1350)), lc, 5)                # penalty box sides
    line(c, ((gx + 20.16 * sg, gy), (gx + 20.16 * P(1350), 1350)), lc, 5)
    sx, sy = SD_SPOT
    oval(c, sx, sy, 16, 5, lc, 1, out=False)                                              # penalty spot
    asset(GOAL, c, gx, gy, 1, dict(view="front"), sg)
    if night and not dark:                                             # floodlight pools on the pitch
        for px_ in (500, 1900):
            halo(c, px_, 1050, 700, 180, "fff6d0", .18)
    if dark:                                                           # floodlights off: everything sinks into the night
        rect(f, 0, 0, W, H, "05081a", .45)
        rect(c, 0, 0, W, H, "05081a", .25)


SB = dict(cx=1200, g=980, w=5.0, n=6)        # dugout centre x, ground y, width (m), seats


def _stadium_bench(L, night, rng):
    """Touchline view: the home dugout facing the camera, side stand + crowd behind (Ben on the bench)."""
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    if night:
        grad(sk, 0, 0, W, 400, "0b1230", NAVY2)
    else:
        sky(sk, 0, 0, W, 400, "day", seed=6)
    poly(f, [(-40, 60), (2440, 60), (2440, 110), (-40, 120)], "1a2350" if night else "c9d3dc", 3)
    stand_tiers(f, 110, 640, 9, "26306a" if night else "ef8a6b", "2c3878" if night else "f29a7c", rng, night)
    box(f, -40, 640, 2480, 30, "1a2350" if night else "c8714f", 2, 2)
    for k in range(8):
        x0 = k * 300
        box(f, x0, 670, 300, 46, (NAVY2, "2a3a80")[k % 2] if night else ("2e5e7e", "ef8a6b")[k % 2], 0, 2)
        label(f, ("GO CITY", "FINAL", "SUNNY TV", "HONEY BAKERY")[k % 4], x0 + 150, 703, 24, GOLD if night else "fff4dc")
    pt, pb = ("2f7a3e", "3d8f48") if night else ("74b85a", "8ccc6a")
    grad(c, 0, 716, W, H - 716, pt, pb)
    line(c, ((0, 1090), (W, 1090)), "e9f3e9", 5)                                   # touchline
    cx, g, wm, nn = SB["cx"], SB["g"], SB["w"], SB["n"]
    s = P(g)
    w = wm * s
    x0 = cx - w / 2
    poly(c, [(x0 - .6 * s, g + .15 * s), (x0 + w + .6 * s, g + .15 * s), (x0 + w, g), (x0, g)], "8a8a96", 2)    # slab
    box(c, x0, g - 2.1 * s, w, 2.1 * s, "3a4a6a" if night else "c9dbe8", 4, 2.5, a=.5)               # perspex back
    box(c, x0, g - .95 * s, w, .95 * s, NAVY2 if night else "2e5e7e", 4, 2.5)                         # solid lower back
    poly(c, [(x0 - .7 * s, g - 2.15 * s), (x0 + w + .7 * s, g - 2.15 * s), (x0 + w + .6 * s, g - 2.35 * s),
             (x0 - .6 * s, g - 2.35 * s)], NAVY if night else "2e5e7e", 3)                              # roof
    rect(c, x0 - .7 * s, g - 2.17 * s, w + 1.4 * s, 8, GOLD if night else "ef8a6b")
    for k in (0, 1):
        poly(c, [(x0 + k * w, g - 2.1 * s), (x0 + k * w + (k * 2 - 1) * .6 * s, g - 2.15 * s),
                 (x0 + k * w + (k * 2 - 1) * .6 * s, g + .15 * s), (x0 + k * w, g)], "9fb4c8" if not night else "33405e", 2, .6)
    for k in range(nn):                                                                              # bucket seats
        sx = x0 + (k + .5) * w / nn
        box(c, sx - .22 * s, g - .9 * s, .44 * s, .48 * s, GOLD if night else "ef8a6b", 8, 2)
        box(c, sx - .24 * s, g - .47 * s, .48 * s, .07 * s, lt(GOLD if night else "ef8a6b", .15), 4, 2)
        line(c, ((sx, g - .4 * s), (sx, g)), "8a8a96", 5)
    for k in range(3):                                                                                # bottle crate
        box(c, x0 + w + .7 * s + k * 26, g - 50, 20, 46, "fffdf6", 5, 1.2)
        rect(c, x0 + w + .7 * s + k * 26, g - 50, 20, 11, "ef8a6b")
    box(c, x0 + w + .62 * s, g - 22, 100, 22, "2e5e7e", 3, 1.5)
    for xx in (x0 - .5 * s, x0 + w + .5 * s):                                                         # technical area dashes
        for k in range(5):
            line(c, ((xx, g + 20 + k * 22), (xx, g + 32 + k * 22)), "e9f3e9", 4)


_sd_ds = P(1010)
_sb_s = P(SB["g"])
S.MARKS["stadium+bench"] = mk(1150, dict(touchline=(1200, 1100), coach=(round(SB["cx"] - SB["w"] * _sb_s / 2 - .5 * _sb_s), 1060),
                          left=(300, 1150), right=(2100, 1150)),
               seats={f"bench{k}": (round(SB["cx"] - SB["w"] * _sb_s / 2 + (k + .5) * SB["w"] * _sb_s / SB["n"]),
                                    round(SB["g"] - .47 * _sb_s)) for k in range(SB["n"])},
               seat_floors={f"bench{k}": SB["g"] for k in range(SB["n"])})
S.WALK["stadium+bench"] = dict(floor=[rc(-50, 2450, 990, 1400)], block=[])
stage("stadium",
      marks=mk(1150, dict(spot=SD_SPOT, spot_run=(SD_SPOT[0] - 260, 1230), keeper=(SD_GOAL[0], SD_GOAL[1] + 6),
                          goal_l=(SD_GOAL[0] - 500, 900), goal_r=(SD_GOAL[0] + 500, 900), mid_l=(600, 1060),
                          mid_r=(1800, 1060)),
               seats=dict(rosie=SD_ROSIE, rosie_l=(SD_ROSIE[0] - 46, SD_ROSIE[1]), rosie_r=(SD_ROSIE[0] + 46, SD_ROSIE[1])),
               seat_floors=dict(rosie=764, rosie_l=764, rosie_r=764),
               props=dict(ball_spot=(SD_SPOT[0], SD_SPOT[1] - 8), goal_top=(SD_GOAL[0], round(SD_GOAL[1] - 2.44 * P(SD_GOAL[1]))),
                          floodlights=((150, 75), (2250, 75)), scoreboard=(1200, 165)),
               goal_mouth=(round(SD_GOAL[0] - 3.66 * P(SD_GOAL[1])), round(SD_GOAL[1] - 2.44 * P(SD_GOAL[1])),
                           round(SD_GOAL[0] + 3.66 * P(SD_GOAL[1])), SD_GOAL[1])),
      walk=dict(floor=[rc(-50, 2450, 815, 1400)], block=[]),
      native=True)(_stadium)
# Rosie sits in the stand behind the goal: her size follows the stand's depth (seat floor 764 ≈ ground y 790)
S.MARKS["stadium"]["hs"]["rosie_seat"] = round(S.HREF * (790 - 350) / (F - 350))


# =================================================================== ARENA (night, ring centre, LED cube layer)
AR = dict(x0=520, x1=1880, back=740, front=880, lift=1.0)        # ring ground edges; canvas raised 1.0 m
AR_CUBE = dict(cx=1200, bottom=262, w=560, h=420, side=120)      # LED cube on the plate (bottom face visible from below)


def ring_geo():
    x0, x1, back, front = AR["x0"], AR["x1"], AR["back"], AR["front"]
    lf, lb = AR["lift"] * P(front), AR["lift"] * P(back)
    sb = P(back) / P(front)
    w = x1 - x0
    bx0, bx1 = 1200 - w * sb / 2, 1200 + w * sb / 2
    return dict(fl=(x0, front - lf), fr=(x1, front - lf), bl=(bx0, back - lb), br=(bx1, back - lb),
                gfl=(x0, front), gfr=(x1, front), ph=1.35 * P(front), phb=1.35 * P(back))


_gg = ring_geo()
ST_BEN = (round(_gg["bl"][0] + 60), round(_gg["bl"][1] + 14))      # corner stools on the canvas (feet point)
ST_KR = (round(_gg["br"][0] - 60), round(_gg["br"][1] + 14))


def _arena(L, o):
    sk, f, c, n = L.ctx["sky"], L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    rng = random.Random(8)
    seats_view = o.get("variant") == "seats"
    grad(sk, 0, 0, W, H, "070b22", "121a44")
    if seats_view:
        _arena_seats(L, o, rng)
        return
    # roof truss + spotlight beams
    for k in range(6):
        line(f, ((-40, 40 + k * 6), (2440, 40 + k * 6)), "2a3366", 2, .6)
    for x in range(0, W, 120):
        line(f, ((x, 40), (x + 60, 70)), "2a3366", 2, .5)
    # crowd tiers rising behind the ring (gold seat rows, phone lights)
    stand_tiers(f, 120, AR["back"] + 10, 11, "1c2456", "222b62", rng, True, arms=.06)
    for _ in range(26):                                                # a few camera flashes (4-point sparkles)
        fx_, fy_ = rng.uniform(0, W), rng.uniform(160, AR["back"] - 40)
        halo(f, fx_, fy_, 14, 14, "ffffff", .6)
        line(f, ((fx_ - 7, fy_), (fx_ + 7, fy_)), "ffffff", 1.5)
        line(f, ((fx_, fy_ - 7), (fx_, fy_ + 7)), "ffffff", 1.5)
    for k, x in enumerate((300, 900, 1500, 2100)):                    # aisle stairs
        poly(f, [(x - 14, 120), (x + 14, 120), (x + 30, AR["back"]), (x - 30, AR["back"])], "2c3670", 1.5)
    box(f, -40, AR["back"] - 20, 2480, 34, GOLD, 2, 2)                # gold barrier band
    label(f, "KRUSHER  vs  LOSER BEN", 1200, AR["back"] + 6, 26, NAVY)
    # arena floor (dark navy, gold reflections)
    grad(c, 0, AR["back"] + 14, W, H - AR["back"], "1a2252", "0e1434")
    # spotlight beams from the roof onto the ring
    for bx in (420, 1980):                                             # spotlight beams (soft, from the truss)
        g_ = S.cairo.LinearGradient(bx, 40, 1200, 700)
        g_.add_color_stop_rgba(0, *S.I.C("fff3cf"), .28)
        g_.add_color_stop_rgba(1, *S.I.C("fff3cf"), 0)
        c.move_to(bx - 30, 40); c.line_to(bx + 30, 40); c.line_to(1200 + (bx - 1200) * .25 + 220, 700)
        c.line_to(1200 + (bx - 1200) * .25 - 220, 700); c.close_path(); c.set_source(g_); c.fill()
    # ring
    g = ring_geo()
    fl, fr, bl, br = g["fl"], g["fr"], g["bl"], g["br"]
    gfl, gfr = g["gfl"], g["gfr"]
    poly(c, [fl, fr, gfr, gfl], NAVY2, 3)                                                    # apron (front face)
    rect(c, fl[0], fl[1] + 14, fr[0] - fl[0], 10, GOLD)
    label(c, "WORLD CHAMPIONSHIP", 1200, fl[1] + (gfl[1] - fl[1]) * .72, 44, GOLD2)
    poly(c, [bl, br, fr, fl], "e9e4f2", 3)                                                    # canvas
    halo(c, 1200, (bl[1] + fl[1]) / 2, 520, 60, "ffffff", .35)
    oval(c, 1200, (bl[1] + fl[1]) / 2, 160, 26, GOLD, 2, .9)                                  # centre logo
    label(c, "K", 1200, (bl[1] + fl[1]) / 2 + 12, 34, NAVY)
    if o.get("variant") == "cracked":                                  # cracks clipped to the canvas
        cy_ = (bl[1] + fl[1]) / 2 + 6
        c.save(); c.move_to(*bl); c.line_to(*br); c.line_to(*fr); c.line_to(*fl); c.close_path(); c.clip()
        for a in (-.2, .25, 2.9, 3.4, 1.4, 1.75):
            pts = [(1200, cy_)]
            for k in range(1, 5):
                pts.append((1200 + math.cos(a + .25 * math.sin(k * 2.1)) * 90 * k, cy_ + math.sin(a) * 14 * k + (k % 2) * 6))
            line(c, pts, "3a3050", 3)
        c.restore()
    ph, phb = g["ph"], g["phb"]
    for p, col in ((bl, "d9503f"), (br, NAVY2)):                                             # back posts + pads
        box(c, p[0] - 8, p[1] - phb, 16, phb, "c9d3dc", 4, 2)
        box(c, p[0] - 12, p[1] - phb * .95, 24, phb * .6, col, 5, 1.8)
    ropes = (GOLD, "fffdf6", "d9503f")
    for j, hh in enumerate((.35, .62, .9)):
        line(c, ((bl[0], bl[1] - phb * hh), (br[0], br[1] - phb * hh)), ropes[j], 5)
        line(c, ((bl[0], bl[1] - phb * hh), (fl[0], fl[1] - ph * hh)), ropes[j], 6)
        line(c, ((br[0], br[1] - phb * hh), (fr[0], fr[1] - ph * hh)), ropes[j], 6)
    for (sx_, sy_), col in ((ST_BEN, "d9503f"), (ST_KR, NAVY2)):                             # corner stools (seat .6 m)
        s_ = P(AR["back"] + 20)
        shadow(c, sx_, sy_ + 2, .5 * s_, .3)
        for dx in (-.15, .15):
            line(c, ((sx_ + dx * s_, sy_ - .58 * s_), (sx_ + dx * 1.3 * s_, sy_)), "c9d3dc", 4)
        line(c, ((sx_ - .17 * s_, sy_ - .25 * s_), (sx_ + .17 * s_, sy_ - .25 * s_)), "c9d3dc", 3)
        box(c, sx_ - .22 * s_, sy_ - .64 * s_, .44 * s_, .08 * s_, col, 5, 2)
    for p, col in ((fl, NAVY2), (fr, "d9503f")):                                             # front posts (near)
        box(n, p[0] - 11, p[1] - ph, 22, ph, "c9d3dc", 4, 2)
        box(n, p[0] - 16, p[1] - ph * .95, 32, ph * .6, col, 6, 2)
    for j, hh in enumerate((.35, .62, .9)):
        line(n, ((fl[0], fl[1] - ph * hh), (fr[0], fr[1] - ph * hh)), ropes[j], 7)
    # floor sheen: gold spill around the ring + aisle runner to the camera
    halo(c, 1200, AR["front"] + 40, 900, 70, GOLD, .12)
    poly(c, [(1120, 1052), (1280, 1052), (1420, H + 10), (980, H + 10)], "202a62", 0, out=False)
    for xx in ((1120, 980), (1280, 1420)):
        line(c, ((xx[0], 1052), (xx[1], H + 10)), GOLD, 3, .5)
    # ringside: front-row seat blocks (backs to us) + TV cameras + judges' table
    for side, (x0, x1) in ((-1, (-20, 700)), (1, (1700, 2420))):
        for row, (y, s) in enumerate(((1000, P(1000)), (1110, P(1110)))):
            x = x0 + 30
            while x < x1 - 30:
                seat_back(c, x, y, s)
                x += .62 * s
    jt, jg = 940, 1050                                                # press / judges' table (cloth front)
    for k in range(3):
        box(c, 930 + k * 220, jt - 70, 110, 66, "2a3050", 5, 2)       # monitor backs
        box(c, 975 + k * 220, jt - 6, 20, 8, "2a3050", 2, 1)
    box(c, 860, jt, 680, jg - jt, NAVY2, 6, 2.5)
    rect(c, 860, jt, 680, 12, GOLD)
    label(c, "PRESS", 1200, jt + 72, 40, GOLD2)
    for cx_, d in ((330, 1), (2070, -1)):
        tv_camera(c, cx_, 1250, P(1250), d)
    # LED cube on cables (layer) + cable stubs from the roof (plate)
    cube = L.layer("cube")
    cx, bot, w, h_, sd = AR_CUBE["cx"], AR_CUBE["bottom"], AR_CUBE["w"], AR_CUBE["h"], AR_CUBE["side"]
    top = bot - h_
    for dx in (-w / 2 + 30, w / 2 - 30):
        line(f, ((cx + dx, 0), (cx + dx, 30)), "8a93b0", 4)                                  # stubs at the truss
        line(cube, ((cx + dx, 30), (cx + dx, top)), "8a93b0", 4)
    led_cube(cube, cx, bot, w, h_, sd)


def seat_back(c, x, g, s):
    """Arena seat seen from behind (navy, gold piping); seat .45 m, back top .85 m."""
    poly(c, [(x - .25 * s, g - .45 * s), (x + .25 * s, g - .45 * s), (x + .22 * s, g - .5 * s), (x - .22 * s, g - .5 * s)],
         "34407e", 1.5)                                                # seat pan peeking past the back
    box(c, x - .24 * s, g - .85 * s, .48 * s, .4 * s, NAVY2, 8, 2)
    rect(c, x - .24 * s + 4, g - .85 * s + 4, .48 * s - 8, 6, GOLD)
    box(c, x - .04 * s, g - .45 * s, .08 * s, .45 * s, "3a4270", 2, 1.2)   # pedestal
    box(c, x - .16 * s, g - .04 * s, .32 * s, .04 * s, "3a4270", 2, 1.2)   # foot


def tv_camera(c, x, g, s, d=1):
    """Broadcast camera on a tripod, lens toward the ring (d = +1 looks right)."""
    for k in (-1, 0, 1):
        line(c, ((x, g - 1.2 * s), (x + k * .35 * s, g)), "3a3f55", 5)
    box(c, x - .3 * s, g - 1.55 * s, .6 * s, .35 * s, "2a2f45", 10, 2.5)
    box(c, x + d * .3 * s - (0 if d > 0 else .25 * s), g - 1.5 * s, .25 * s, .25 * s, "1a1f30", 6, 2)
    oval(c, x + d * .55 * s, g - 1.375 * s, .05 * s, .1 * s, "4a6ab0", 1.5)
    rect(c, x - .22 * s, g - 1.5 * s, .2 * s, .12 * s, "d9503f")
    label(c, "TV", x - .12 * s, g - 1.41 * s, .09 * s, "fffdf6")
    line(c, ((x - d * .3 * s, g - 1.45 * s), (x - d * .6 * s, g - 1.3 * s)), "3a3f55", 4)


def led_cube(c, cx, bot, w, h_, sd):
    """Giant LED scoreboard cube seen from slightly below: front face, right face, bottom face."""
    top = bot - h_
    poly(c, [(cx - w / 2, bot), (cx + w / 2, bot), (cx + w / 2 + sd, bot - 34), (cx - w / 2 + sd * .3, bot - 20)],
         "141a3a", 2.5)                                                                      # underside
    poly(c, [(cx + w / 2, top), (cx + w / 2 + sd, top + 30), (cx + w / 2 + sd, bot - 34), (cx + w / 2, bot)], "1c2350", 3)
    box(c, cx - w / 2, top, w, h_, "1a2050", 6, 3)
    sx, sy, sw, sh = cx - w / 2 + 18, top + 18, w - 36, h_ - 36
    grad(c, sx, sy, sw, sh, "1e2c78", "0f1640")
    rect(c, sx, sy, sw, 6, GOLD)
    rect(c, sx, sy + sh - 6, sw, 6, GOLD)
    label(c, "LIVE", sx + 70, sy + sh - 34, 30, "ffffff")
    oval(c, sx + 26, sy + sh - 44, 10, 10, "d9503f", 1.5)
    label(c, "KRUSHER vs BEN", cx + 50, sy + sh - 34, 32, GOLD2)
    poly(c, [(cx + w / 2 + 12, top + 30), (cx + w / 2 + sd - 10, top + 52), (cx + w / 2 + sd - 10, bot - 52),
             (cx + w / 2 + 12, bot - 24)], "24308a", 2)                                       # side screen
    for k in range(6):
        oval(c, cx - w / 2 + 40 + k * (w - 80) / 5, bot + 4, 8, 4, "fff3cf", 1, out=False)   # rim lights
        S.halo(c, cx - w / 2 + 40 + k * (w - 80) / 5, bot + 8, 30, 18, "fff3cf", .4)


def _arena_seats(L, o, rng):
    """Reverse angle from the ring: two front rows facing the camera, crowd tiers rising behind, cameras."""
    f, c, n = L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    for k in range(6):
        line(f, ((-40, 40 + k * 6), (2440, 40 + k * 6)), "2a3366", 2, .6)
    stand_tiers(f, 90, 740, 10, "1c2456", "222b62", rng, True, arms=.08)
    for _ in range(22):                                                # a few camera flashes (4-point sparkles, as in "arena")
        fx_, fy_ = rng.uniform(0, W), rng.uniform(130, 700)
        halo(f, fx_, fy_, 14, 14, "ffffff", .6)
        line(f, ((fx_ - 7, fy_), (fx_ + 7, fy_)), "ffffff", 1.5)
        line(f, ((fx_, fy_ - 7), (fx_, fy_ + 7)), "ffffff", 1.5)
    box(f, -40, 740, 2480, 156, "0d1232", 2, 2)                       # ringside boarding wall below the tiers (dark: seats pop)
    rect(f, -40, 740, 2480, 10, GOLD)
    rect(f, -40, 884, 2480, 12, GOLD)
    for k in range(6):
        label(f, ("WORLD CHAMPIONSHIP", "LIVE", "SUNNY TV")[k % 3], 200 + k * 400, 790, 30, GOLD2)
    grad(c, 0, 896, W, H - 896, "1a2252", "0e1434")
    for row, g in enumerate(SEATS_ROWS):
        s = P(g)
        for k, x in enumerate(_seat_xs(g)):
            seat_front(c, x, g, s, gold=(row == 0 and k == ROSIE_K))
    halo(c, 1200, 1300, 900, 120, GOLD, .15)
    # near: ring apron edge + bottom rope at the very bottom of the frame (we look out from the ring)
    rect(n, 0, 1290, W, 60, NAVY2)
    rect(n, 0, 1290, W, 8, GOLD)
    for j, (yy, col) in enumerate(((1190, "fffdf6"), (1236, "d9503f"))):           # two ring ropes we look out through
        line(n, ((-10, yy), (W + 10, yy + 8)), dk(col, .3), 16)
        line(n, ((-10, yy), (W + 10, yy + 8)), col, 11)
    box(n, 60, 1150, 34, 200, "c9d3dc", 5, 2)                                     # corner post + pad
    box(n, 52, 1160, 50, 120, "d9503f", 8, 2)


SEATS_ROWS = (1000, 1160)
ROSIE_K = 3


def _seat_xs(g):
    s = P(g)
    n_ = int(2300 / (.62 * s))
    x0 = 1200 - (n_ - 1) * .62 * s / 2
    return [x0 + k * .62 * s for k in range(n_)]


def seat_front(c, x, g, s, gold=False):
    """Arena seat facing the camera; seat .45 m."""
    col = GOLD if gold else "33428c"
    line(c, ((x - .2 * s, g - .4 * s), (x - .2 * s, g)), "3a4270", 4)
    line(c, ((x + .2 * s, g - .4 * s), (x + .2 * s, g)), "3a4270", 4)
    box(c, x - .24 * s, g - .9 * s, .48 * s, .45 * s, col, 8, 2)
    box(c, x - .25 * s, g - .47 * s, .5 * s, .07 * s, lt(col, .1), 4, 2)


_g = ring_geo()
_ar_canvas_y = round((_g["bl"][1] + _g["fl"][1]) / 2)
_ar = mk(AR["front"], dict(ring_l=(1000, _ar_canvas_y + 10), ring_r=(1400, _ar_canvas_y + 10), ring_c=(1200, _ar_canvas_y),
                           ropes_front=(1200, round(_g["fl"][1]) - 6), cam_l=(330, 1250), cam_r=(2070, 1250),
                           aisle=(1200, 1200), front_row_l=(400, 1050), front_row_r=(2000, 1050)),
         seats={f"front{r}_{k}": (round(x), round(g - .45 * P(g)))
                for r, g in enumerate((1000, 1110))
                for k, x in enumerate([xx for xx in [-20 + 30 + i * .62 * P(g) for i in range(40)] if xx < 670] +
                                      [xx for xx in [1700 + 30 + i * .62 * P(g) for i in range(40)] if xx < 2390])},
         props=dict(cube=(AR_CUBE["cx"], AR_CUBE["bottom"]), cube_screen=(AR_CUBE["cx"] - AR_CUBE["w"] // 2 + 18,
                    AR_CUBE["bottom"] - AR_CUBE["h"] + 18, AR_CUBE["w"] - 36, AR_CUBE["h"] - 36), krusher_stool=ST_KR, ben_stool=ST_BEN),
         ring={k: tuple(round(v) for v in p) for k, p in _g.items() if isinstance(p, tuple)},
         rosie_seat="front0_3")
_ar["seat_floors"] = {k: (1000 if k.startswith("front0") else 1110) for k in _ar["seats"]}
for _k, (_x, _y) in (("krusher_stool", ST_KR), ("ben_stool", ST_BEN)):     # stools on the raised canvas
    _ar["seats"][_k] = (_x, round(_y - .64 * P(AR["back"] + 20)))
    _ar["seat_floors"][_k] = _y
    _ar["hs"][_k] = round(S.HREF * (AR["back"] + 20 - 350) / (F - 350))
# fighters stand on the raised canvas: size by the ground depth under them (canvas y + lift)
for _k in ("ring_l", "ring_r", "ring_c"):
    _x, _y = _ar["stand"][_k]
    _yg = _y + AR["lift"] * P(_y + 120)
    _ar["hs"][_k] = round(S.HREF * (_yg - 350) / (F - 350))
_ar_seats = mk(1160, dict(aisle_l=(150, 1240), aisle_r=(2250, 1240)),
               seats={f"row{r}_{k}": (round(x), round(g - .45 * P(g))) for r, g in enumerate(SEATS_ROWS)
                      for k, x in enumerate(_seat_xs(g))},
               rosie_seat=f"row0_{ROSIE_K}")
_ar_seats["seat_floors"] = {f"row{r}_{k}": g for r, g in enumerate(SEATS_ROWS) for k in range(len(_seat_xs(g)))}
stage("arena", marks=_ar,
      walk=dict(floor=[rc(-50, 2450, AR["front"] + 4, 1400)],
                block=[("ring", AR["x0"], AR["x1"] + 160, AR["back"], AR["front"] + 4), ("judges", 860, 1540, 1000, 1052),
                       ("seats_l", -20, 700, 940, 1115), ("seats_r", 1700, 2420, 940, 1115),
                       ("cam_l", 230, 430, 1230, 1255), ("cam_r", 1970, 2170, 1230, 1255)],
                ring=[(round(_g["bl"][0]) + 30, round(_g["bl"][1]) + 6), (round(_g["br"][0]) - 30, round(_g["br"][1]) + 6),
                      (round(_g["fr"][0]) - 30, round(_g["fr"][1]) - 6), (round(_g["fl"][0]) + 30, round(_g["fl"][1]) - 6)]),
      native=True, tod="night")(_arena)
S.MARKS["arena+seats"] = _ar_seats
S.WALK["arena+seats"] = dict(floor=[rc(-50, 2450, 1180, 1290)], block=[])
