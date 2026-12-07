"""seeiq sets (2400x1350, floor line 1080): museum, plaza, office, bank, control_room, basement, contest_hall, vance_lab,
tower_stage, broadcast, mirror_bath. Registered into SETS by `import qsets` (kit.py)."""
from sets import SETS, MID, FLOOR, _wood_floor, _window, _clock, _frame_pic, _plant
from fsets import _grad, _sign, _clouds, _houses
from rsets import _road, _apart
from rlib import *
import random


def _tiles(c, w, h, y, a="d8d4cc", b="c8c4bc", s=120):
    c.rectangle(0, y, w, h - y); fill(c, C(a))
    for x in range(0, w + s, s): line(c, [(x, y), (x - (x - w / 2) * .35, h)], C(b), 3)
    for k in range(1, 6): yy = y + (h - y) * (k / 6) ** 1.4; line(c, [(0, yy), (w, yy)], C(b), 3)


def museum(c, w, h):
    _grad(c, 0, 0, w, FLOOR, "e8eef4", "c8d2dc")
    for x in range(0, w, 400): c.rectangle(x, 0, 30, FLOOR); fill(c, C("d8dee6"))
    for k in range(5):                                         # skylight beams
        c.new_path(); c.move_to(200 + k * 480, 0); c.line_to(320 + k * 480, 0); c.line_to(520 + k * 480, FLOOR); c.line_to(300 + k * 480, FLOOR); c.close_path(); c.set_source_rgba(1, 1, .92, .18); c.fill()
    c.new_path(); c.arc(420, 300, 150, 0, 7); fill(c, C("d8a04a"))      # planet model + rings
    c.new_path(); ell(c, 420, 300, 260, 50, -.25); c.set_source_rgb(*C("b8805a")); c.set_line_width(14); c.stroke()
    line(c, [(420, 0), (420, 150)], C("8a94a4"), 4)
    for k, (x, col) in enumerate(((1650, "3a6ad8"), (1850, "e85a5a"), (2050, "4ab06a"))):     # wall posters
        c.new_path(); rrect(c, x, 180, 160, 220, 8); fill(c, C(col)); c.new_path(); c.arc(x + 80, 260, 44, 0, 7); fill(c, C("f4f4f4"), .7)
    _sign(c, 1000, 120, 520, 90, "SCIENCE MUSEUM", "1a2a4a", "f4f4f4", 48)
    c.new_path(); rrect(c, 1640, 520, 620, 300, 14); fill(c, C("2a3448"))                   # dino skeleton case
    for k in range(9): line(c, [(1700 + k * 60, 760 - 80 * math.sin(k / 3)), (1700 + k * 60, 800)], C("e8e0cc"), 8)
    line(c, [(1690 + k * 60, 760 - 80 * math.sin(k / 3)) for k in range(10)], C("e8e0cc"), 14)
    c.new_path(); rrect(c, 120, 640, 300, 300, 10); fill(c, C("b8c4d4")); c.new_path(); c.arc(270, 640, 120, math.pi, 0); fill(c, C("9ad0ff"), .5)
    _tiles(c, w, h, FLOOR, "e4e6ea", "cdd2da", 160)


def plaza(c, w, h):
    _grad(c, 0, 0, w, 700, "1a1e3a", "6a4a6a")
    rr = random.Random(4)
    for k in range(9):
        x = k * 290 - 40; hh = rr.randint(500, 820); _apart(c, x, 260, FLOOR - hh, FLOOR, ["2a2e44", "34304a", "28344a"][k % 3], floors=8, seed=k)
    c.new_path(); rrect(c, 640, 120, 1120, 560, 16); fill(c, C("0a0c14"))                  # giant screen (contents drawn sharp in shots)
    c.new_path(); rrect(c, 660, 140, 1080, 520, 8); fill(c, C("1a2a4a"))
    line(c, [(1100, 680), (1100, FLOOR)], C("2a2e3a"), 40); line(c, [(1300, 680), (1300, FLOOR)], C("2a2e3a"), 40)
    c.rectangle(0, FLOOR, w, h - FLOOR); fill(c, C("3a3a46"))
    for x in range(0, w, 200): line(c, [(x, FLOOR), (x - (x - w / 2) * .4, h)], C("4a4a58"), 4)
    for x in (150, 2250): line(c, [(x, FLOOR), (x, 560)], C("1e1e26"), 12); glow(c, x, 560, 90, "ffe0a0", .5)


def office(c, w, h):
    _grad(c, 0, 0, w, FLOOR, "dfe4ea", "c8d0d8")
    _window(c, 1500, 160, 800, 520, sky=("9ac0e0", "e8eef4"), houses=False)
    for k in range(4): c.rectangle(1520 + k * 200, 220, 120, 460); fill(c, C("8aa0b8"), .5)
    _sign(c, 300, 180, 520, 80, "NOVA CORP - HR", "2a3a5a", "f4f4f4", 40)
    _frame_pic(c, 400, 320, 200, 150, 1); _plant(c, 1300, FLOOR, 1.2)
    c.rectangle(0, 980, w, 20); fill(c, C("9aa6b4"))
    _wood_floor(c, w, h, FLOOR, C("8a7a6a"))


def bank(c, w, h):
    _grad(c, 0, 0, w, FLOOR, "efe6d4", "d8ccb4")
    for x in range(200, w, 500):
        c.rectangle(x, 80, 90, FLOOR - 80); fill(c, C("e8dcc4")); c.rectangle(x - 15, 80, 120, 40); fill(c, C("d0c2a4"))
    _sign(c, 900, 120, 600, 90, "FIRST CITY BANK", "2a4a3a", "f4e8c8", 46)
    c.new_path(); rrect(c, 300, 640, 1800, 440, 10); fill(c, C("7a5a3a")); c.rectangle(300, 640, 1800, 30); fill(c, C("9a7a52"))
    for k in range(4):
        x = 420 + k * 440; c.new_path(); rrect(c, x, 360, 300, 280, 8); c.set_source_rgba(.8, .92, 1, .35); c.fill()
        _sign(c, x + 70, 300, 160, 46, f"WINDOW {k + 1}", "2a4a3a", "f4e8c8", 22)
    _tiles(c, w, h, FLOOR, "e8e0d0", "d0c4b0")


def control_room(c, w, h):
    _grad(c, 0, 0, w, FLOOR, "141824", "1e2434")
    c.new_path(); rrect(c, 300, 100, 1800, 520, 10); fill(c, C("0a0c12"))                  # city grid map wall (dark = blackout)
    rr = random.Random(2)
    for k in range(60):
        x, y = 360 + rr.randint(0, 1680), 140 + rr.randint(0, 440); c.rectangle(x, y, 60, 30); fill(c, C("2a3044"))
    for k in range(12): line(c, [(320 + k * 150, 120), (320 + k * 150, 600)], C("1e2436"), 3)
    _sign(c, 900, 40, 600, 56, "CITY POWER CONTROL", "8a1a1a", "f4f4f4", 32)
    c.rectangle(0, 760, w, 30); fill(c, C("3a4256")); c.rectangle(0, 790, w, 290); fill(c, C("262c3c"))   # console desk
    for x in range(100, w, 220):
        c.new_path(); rrect(c, x, 650, 170, 110, 8); fill(c, C("0e121c")); c.rectangle(x + 10, 660, 150, 90); fill(c, C("1a2a3a"))
        for k in range(5): c.new_path(); c.arc(x + 30 + k * 28, 820, 9, 0, 7); fill(c, C(["ff4a4a", "ffd23a", "ff4a4a", "4a4a5a", "ff4a4a"][k]))
    c.rectangle(0, FLOOR, w, h - FLOOR); fill(c, C("1a1e28"))


def basement(c, w, h):
    _grad(c, 0, 0, w, FLOOR, "4a4038", "3a322c")
    for y in range(0, FLOOR, 60):
        for x in range(-(y // 60 % 2) * 60, w, 120): c.rectangle(x + 2, y + 2, 116, 56); fill(c, C("5a4e44") if (x + y) % 240 else C("524840"))
    for x in (600, 1700): line(c, [(x, 0), (x, FLOOR)], C("6a6e78"), 26)
    line(c, [(0, 160), (w, 160)], C("7a7e88"), 22); line(c, [(0, 220), (w, 220)], C("5a5e68"), 14)
    c.new_path(); rrect(c, 1880, 520, 400, 560, 8); fill(c, C("6a5038"))                   # tool shelf
    for k in range(4):
        c.rectangle(1880, 600 + k * 120, 400, 12); fill(c, C("4a3624"))
        for j in range(5): c.rectangle(1900 + j * 74, 540 + k * 120, 50, 60); fill(c, C(["c83a2a", "3a6ad8", "e8c040", "6a6e78", "4a9a4a"][(j + k) % 5]))
    c.new_path(); rrect(c, 120, 360, 420, 300, 8); fill(c, C("c8c0a8"))                   # rocket blueprints pinned up
    for k in range(4): line(c, [(150, 400 + k * 60), (500, 400 + k * 60)], C("3a5a9a"), 3)
    c.new_path(); c.move_to(330, 400); c.line_to(370, 470); c.line_to(370, 600); c.line_to(290, 600); c.line_to(290, 470); c.close_path(); c.set_source_rgb(*C("3a5a9a")); c.set_line_width(4); c.stroke()
    glow(c, 1200, 120, 200, "ffd890", .5); line(c, [(1200, 0), (1200, 90)], C("2a2a2a"), 3); c.new_path(); c.arc(1200, 100, 20, 0, 7); fill(c, C("fff4d0"))
    c.rectangle(0, FLOOR, w, h - FLOOR); fill(c, C("5a5650"))
    for k in range(8): c.new_path(); ell(c, 200 + k * 300, FLOOR + 140 + (k % 3) * 40, 70, 12); fill(c, C("4a4640"))


def contest_hall(c, w, h):
    _grad(c, 0, 0, w, h, "1a2040", "2a3060")
    for k in range(20): x = (k * 173) % w; glow(c, x, 60 + (k * 41) % 120, 40, ["3a8af0", "f05a8a", "c6ff4a"][k % 3], .3)
    _sign(c, 700, 90, 1000, 110, "CITY ROBOT CONTEST", "f2c230", "1a1a1a", 60)
    for row in range(3):                                         # bleachers with people
        y = 360 + row * 130; c.rectangle(0, y + 90, w, 40); fill(c, C("3a3a5a"))
        for x in range(30 + row * 25, w, 70):
            col = C(["c8503a", "3a6ad8", "e8c040", "4a9a6a", "9a5ad0"][(x // 70 + row) % 5])
            c.new_path(); c.arc(x, y + 20, 20, 0, 7); fill(c, C("101018")); c.rectangle(x - 22, y + 40, 44, 52); fill(c, col)
    c.rectangle(0, 760, w, 320); fill(c, C("3a4060"))
    c.rectangle(0, FLOOR, w, h - FLOOR); fill(c, C("c8ccd8"))                                 # arena floor
    for x in range(0, w, 240): line(c, [(x, FLOOR), (x - (x - w / 2) * .3, h)], C("b0b6c4"), 3)
    line(c, [(0, FLOOR + 6), (w, FLOOR + 6)], C("f2c230"), 10)


def vance_lab(c, w, h):
    _grad(c, 0, 0, w, FLOOR, "0e1220", "1a2238")
    for x in range(0, w, 240): line(c, [(x, 0), (x, FLOOR)], (.4, .8, 1, .06), 3)
    c.new_path(); rrect(c, 200, 140, 900, 500, 14); fill(c, C("060a14"))                    # brain scan screen
    for k in range(6): c.new_path(); ell(c, 650, 390, 80 + k * 50, 60 + k * 36); c.set_source_rgba(.4, .85, 1, .5 - k * .06); c.set_line_width(4); c.stroke()
    font(c, 34); text(c, "SCAN: LEO", 520, 600, C("6af0ff"))
    c.new_path(); rrect(c, 1360, 140, 840, 500, 14); fill(c, C("060a14"))                   # glasses blueprint
    for sd in (-1, 1): c.new_path(); rrect(c, 1780 + sd * 170 - 140, 300, 280, 180, 60); c.set_source_rgba(.6, .9, 1, .7); c.set_line_width(5); c.stroke()
    font(c, 34); text(c, "SCOREGLASSES", 1420, 600, C("6af0ff"))
    c.rectangle(0, 860, w, 20); fill(c, C("2a3450")); c.rectangle(0, 880, w, 200); fill(c, C("1a2034"))
    c.rectangle(0, FLOOR, w, h - FLOOR); fill(c, C("10141e"))
    for x in range(0, w, 200): line(c, [(x, FLOOR), (x - (x - w / 2) * .4, h)], C("1e2436"), 3)


def tower_stage(c, w, h):
    _grad(c, 0, 0, w, h, "0a0c1a", "1e1430")
    for k in range(8):                                           # spotlight beams
        x = 150 + k * 300; c.new_path(); c.move_to(x - 30, 0); c.line_to(x + 30, 0); c.line_to(x + 260 * (1 if k % 2 else -1) + 120, 1000); c.line_to(x + 260 * (1 if k % 2 else -1) - 120, 1000); c.close_path(); c.set_source_rgba(.6, .8, 1, .07); c.fill()
    c.new_path(); rrect(c, 520, 80, 1360, 640, 16); fill(c, C("06080e"))                    # stage screen (contents in shots)
    c.new_path(); rrect(c, 540, 100, 1320, 600, 8); fill(c, C("12203a"))
    c.rectangle(0, 860, w, 220); fill(c, C("1e1e2c")); c.rectangle(0, 850, w, 14); fill(c, C("8ad8ff"))
    c.rectangle(0, FLOOR, w, h - FLOOR); fill(c, C("e8eaf0"))
    for x in range(0, w, 200): line(c, [(x, FLOOR), (x - (x - w / 2) * .3, h)], C("ccd0da"), 3)


def tower_ext(c, w, h):
    _grad(c, 0, 0, w, h, "0a0e22", "3a2a5a")
    rr = random.Random(9)
    for k in range(80): c.new_path(); c.arc(rr.randint(0, w), rr.randint(0, 600), rr.uniform(1, 3), 0, 7); fill(c, (1, 1, 1), .6)
    for k in range(10): x = k * 260 - 60; hh = rr.randint(300, 560); _apart(c, x, 240, FLOOR - hh, FLOOR, ["1e2238", "262a40"][k % 2], floors=6, seed=k + 3)
    c.new_path(); c.move_to(1060, FLOOR); c.line_to(1120, 140); c.line_to(1200, 40); c.line_to(1280, 140); c.line_to(1340, FLOOR); c.close_path(); fill(c, C("e8ecf4"))
    for y in range(180, FLOOR, 50): line(c, [(1120 - (y - 140) * .06, y), (1280 + (y - 140) * .06, y)], C("8ad8ff"), 4)
    glow(c, 1200, 60, 160, "8ad8ff", .6)
    c.rectangle(0, FLOOR, w, h - FLOOR); fill(c, C("2a2a38"))


def broadcast(c, w, h):
    _grad(c, 0, 0, w, FLOOR, "1a1e28", "242a36")
    for k in range(3):                                           # racks of servers
        x = 160 + k * 300; c.new_path(); rrect(c, x, 220, 240, 860, 8); fill(c, C("0e1018"))
        for j in range(14): c.rectangle(x + 16, 250 + j * 58, 208, 40); fill(c, C("1a1e2a")); c.new_path(); c.arc(x + 200, 270 + j * 58, 5, 0, 7); fill(c, C(["4aff7a", "ffd23a", "4aff7a"][j % 3]))
    for k in range(6):                                           # wall of monitors
        x, y = 1180 + (k % 3) * 360, 200 + (k // 3) * 220; c.new_path(); rrect(c, x, y, 330, 190, 8); fill(c, C("0a0c12")); c.rectangle(x + 10, y + 10, 310, 170); fill(c, C("1a3a6a"))
    _sign(c, 1520, 80, 520, 60, "BROADCAST - ON AIR", "c83a3a", "f4f4f4", 32)
    for k in range(9): line(c, [(1000 + k * 40, 0), (1000 + k * 40 + 60 * math.sin(k), 700)], C(["c83a3a", "3a6ad8", "e8c040"][k % 3]), 5)   # cables
    c.rectangle(1150, 760, 1200, 30); fill(c, C("3a4256")); c.rectangle(1150, 790, 1200, 290); fill(c, C("262c3c"))
    c.rectangle(0, FLOOR, w, h - FLOOR); fill(c, C("1a1e28"))


def mirror_bath(c, w, h):
    _grad(c, 0, 0, w, FLOOR, "dfe8e8", "c8d4d4")
    for y in range(0, FLOOR, 80):
        for x in range(0, w, 80): c.rectangle(x + 2, y + 2, 76, 76); fill(c, C("d4dede") if (x // 80 + y // 80) % 2 else C("ccd8d8"))
    c.new_path(); rrect(c, 860, 760, 680, 120, 14); fill(c, C("f4f4f4")); c.rectangle(940, 880, 520, 200); fill(c, C("b8c4c8"))
    c.new_path(); ell(c, 1200, 800, 160, 30); fill(c, C("dfe6ea")); line(c, [(1200, 760), (1200, 720), (1240, 720)], C("a8b0b8"), 12)
    c.new_path(); rrect(c, 300, 380, 240, 40, 8); fill(c, C("c8c0b0")); c.new_path(); rrect(c, 330, 250, 50, 130, 10); fill(c, C("7ac0e8")); c.new_path(); rrect(c, 410, 290, 40, 90, 8); fill(c, C("e88a8a"))
    c.rectangle(1900, 300, 40, 500); fill(c, C("c8c0b0")); c.new_path(); rrect(c, 1860, 360, 120, 300, 20); fill(c, C("e8a0b8"))
    _tiles(c, w, h, FLOOR, "e8eef0", "d0d8dc", 100)


def car_night(c, w, h):
    """inside dad's car, parked in the dark driveway: dashboard, wheel, windshield with a street lamp"""
    _grad(c, 0, 0, w, h, "0a0c16", "141826")
    c.new_path(); rrect(c, 200, 120, 2000, 640, 60); fill(c, C("1a2236"))
    _houses(c, 700, n=7, seed=5, night=True, sc=.9, x0=200)
    glow(c, 1800, 300, 260, "ffd890", .35)
    c.rectangle(0, 760, w, h - 760); fill(c, C("101218"))
    c.new_path(); rrect(c, 0, 740, w, 120, 30); fill(c, C("1e2028"))
    for x in (500, 1100): c.new_path(); c.arc(x, 800, 34, 0, 7); fill(c, C("2a2e3a")); glow(c, x, 800, 40, "6af0ff", .2)


SETS.update(museum=museum, plaza=plaza, office=office, bank=bank, control_room=control_room, basement=basement, contest_hall=contest_hall,
            vance_lab=vance_lab, tower_stage=tower_stage, tower_ext=tower_ext, broadcast=broadcast, mirror_bath=mirror_bath, car_night=car_night)


def _arena(c, w, h, lit):
    _grad(c, 0, 0, w, h, "06080e" if not lit else "0e1430", "10141e" if not lit else "2a3050")
    rr = random.Random(7)
    for row in range(6):                                          # stands packed with fans
        y = 220 + row * 95; c.rectangle(0, y + 70, w, 30); fill(c, C("1a1e2a") if not lit else C("3a4060"))
        for x in range(20 + (row % 2) * 30, w, 60):
            col = C(rr.choice(["c8503a", "3a6ad8", "e8c040", "4a9a6a", "f2f2f2"])); col = col if lit else mix(col, (0, 0, 0), .8)
            c.new_path(); c.arc(x, y + 22, 18, 0, 7); fill(c, C("0a0a10")); c.rectangle(x - 20, y + 40, 40, 34); fill(c, col)
            if not lit and rr.random() < .25: glow(c, x + 14, y + 30, 22, "f4f4ff", .6); c.rectangle(x + 10, y + 22, 9, 15); fill(c, C("f4f4ff"))
    for x in (200, 2200):
        line(c, [(x, 0), (x, 200)], C("3a3a44"), 14); c.rectangle(x - 90, 20, 180, 70); fill(c, C("f4f4e8") if lit else C("2a2a30"))
        if lit: glow(c, x, 55, 520, "ffffe8", .45)
    c.rectangle(0, 860, w, h - 860); fill(c, C("2e5a2e") if lit else C("0e160e"))
    for x in range(0, w, 220): c.rectangle(x, 860, 110, h - 860); fill(c, C("336633") if lit else C("101a10"))
    line(c, [(0, 900), (w, 900)], (1, 1, 1, .5 if lit else .08), 6)


def stadium_dark(c, w, h): _arena(c, w, h, False)
def stadium_lit(c, w, h): _arena(c, w, h, True)


def city_dark(c, w, h):
    """skyline at night with every window black (blackout); city_lit = same skyline lit"""
    _city(c, w, h, 0.)


def city_lit(c, w, h): _city(c, w, h, 1.)


def _city(c, w, h, lit):
    _grad(c, 0, 0, w, h, "05070e", "141a2a")
    rr = random.Random(21)
    for k in range(11):
        x = k * 230 - 60; hh = rr.randint(380, 760); bw = rr.randint(180, 240); col = ["161a26", "1a1e2c", "12161e"][k % 3]
        c.rectangle(x, FLOOR - hh, bw, hh); fill(c, C(col))
        for fy in range(FLOOR - hh + 30, FLOOR - 40, 56):
            for fx in range(x + 20, x + bw - 30, 46):
                r_ = rr.random(); on = lit and r_ < .8; c.rectangle(fx, fy, 26, 32); fill(c, C("ffd890") if on else C("0c0e14"))
    c.rectangle(0, FLOOR, w, h - FLOOR); fill(c, C("101218"))


SETS.update(stadium_dark=stadium_dark, stadium_lit=stadium_lit, city_dark=city_dark, city_lit=city_lit)
