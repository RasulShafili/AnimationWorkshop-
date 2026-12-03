"""iq_alien inserts: extra cuts so a new image lands every ~5 s (house style ~10 cuts/min).
Each insert starts at a word and ends where the next shot starts; some re-enter the main shot (registered again under a new name)."""
from shlib import *
from cast import *
from sets import mothership
from sh_a import play_violin, sky_ship, ELI_KID, c01_nora, c03_shadows
from sh_b import generals, c09_sneak
from sh_c import c12_school


def news_tv(c, w, h, x, y, t, title, sub, col="d83a3a"):
    c.rectangle(x, y + h - 120, w, 120); fill(c, C("15151a")); c.rectangle(x, y + h - 120, 230, 120); fill(c, C(col))
    font(c, 34); text(c, "LIVE", x + 70, y + h - 48, (1, 1, 1)); font(c, 40); text(c, title, x + 260, y + h - 66, (1, 1, 1))
    font(c, 26, False); text(c, sub, x + 260, y + h - 24, (.8, .8, .85))


def pan(c, x, y, ang=0., s=1.):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.new_path(); ell(c, 0, 0, 46, 16); fill(c, C("3a3a40")); c.new_path(); ell(c, 0, -3, 38, 11); fill(c, C("5a5a62"))
    line(c, [(44, -2), (110, -10)], C("2a2a2e"), 10); c.restore()


# ------------------------------------------------------------ c01
@S("c01_n1", "every", n=2, name="i01_armies")
def i01_armies(F):
    c = F.dark((.05, .05, .08))
    def scr(c_, x, y, w, h):
        def ships(cc):
            saucer(cc, 1200 + 40 * math.sin(F.t * .5), 360 + 10 * math.sin(F.t), 1250, F.t, beam=.5)
            saucer(cc, 520, 300 + 8 * math.sin(F.t * 1.3), 520, F.t + 1, beam=.4)
            saucer(cc, 1880, 330 + 8 * math.sin(F.t * 1.1), 600, F.t + 2, beam=.4)
            for k in range(3):                                    # jets fly in and get nowhere
                q = (F.u * .35 + k * .33) % 1; jx, jy = lerp(300, 2100, q), 640 - 60 * k
                cc.save(); cc.translate(jx, jy); cc.new_path(); cc.move_to(40, 0); cc.line_to(-30, -10); cc.line_to(-40, 0); cc.line_to(-30, 10); cc.close_path(); fill(cc, C("2a2e38"))
                cc.new_path(); cc.move_to(0, 0); cc.line_to(-25, -26); cc.line_to(-14, 0); fill(cc, C("2a2e38")); line(cc, [(-40, 0), (-160, 0)], (1, 1, 1, .35), 4); cc.restore()
        mini_scene(c_, x, y, w, h, "city_ship", ships, (1200, 560, 1.15 + .05 * F.p))
        news_tv(c_, w, h, x, y, F.t, "EVERY ARMY HAS LOST", "Day 3 of the invasion  ·  ships over 195 capitals")
    tv_frame(c, scr)
    n = counter_val(F.t, tw_("c01_n1", "every", 2) + .3, tw_("c01_n1", "lost") + .2, 0, 195)
    panel(c, 1340, 40, [("ARMIES DEFEATED", f"{n}/195", "ff5a5a")], w=520)


@S("c01_n3", "three", name="i01_flash")
def i01_flash(F):
    c = F.set("classroom", cu(1300, 1150, 2.1, 345), cu(1300, 1150, 2.2, 345))
    F.ch(NORA, 1300, 1150, dict(face=0, expr="angry", look=(-.7, 0), la=CROSS, ra=CROSS))
    c = F.screen(); c.set_source_rgba(.55, .42, .25, .28); c.paint()           # sepia = flashback
    tag(c, 330, 140, "3 DAYS AGO", "ffd24a", 1, size=40)
    big_word(c, 1450, 300, "HATED YOU", "ff5a5a", fade_in(F.u, .4), size=80)


S("c01_n3", "now", name="c01_nora_now")(c01_nora)


# ------------------------------------------------------------ c02
@S("c02_n1", "ten", name="i02_bored")
def i02_bored(F):
    c = F.set("bedroom", (850, 900, 1.9), (850, 900, 2.05))
    in_bed(F, ELI_KID, 930, 985, 230, dict(expr="bored", look=(0, -1)))
    c = F.screen(); big_word(c, W / 2, 200, "BORED OF EVERYTHING", "ffd24a", fade_in(F.u, .3), size=70)
    for k in range(3):
        if F.u > .6 + k * .5: tag(c, 360, 420 + k * 70, ["ALL BOOKS: READ", "ALL GAMES: SOLVED", "ALL TEACHERS: CORRECTED"][k], "c6ff4a", fade_in(F.u, .6 + k * .5))


@S("c02_n2", "laugh", name="i02_laugh")
def i02_laugh(F):
    c = F.set("hallway", (1300, 860, 1.5))
    F.ch(extra(41), 1550, 1130, dict(face=-1, expr="happy", ra=(1.9, .3)))
    F.ch(ELI, 1150, 1130, dict(face=1, expr="happy" if F.t > tw_("c02_n2", "jokes") else "neutral", mouth="grin" if F.t > tw_("c02_n2", "jokes") else None))
    c = F.screen()
    bubble(c, 1250, 330, "...and the penguin says...", 34, (1, 1), fade_in(F.u, .2))
    if F.t > tw_("c02_n2", "calculated"): panel(c, 80, 40, [("PUNCHLINE PREDICTED", "3 s EARLY", "c6ff4a")], w=760)


# ------------------------------------------------------------ c03
@S("c03_n1", "phones", name="i03_phones")
def i03_phones(F):
    c = F.dark((.16, .16, .21)); dead = F.u > .5
    def scr(c_, x, y, w, h):
        c_.rectangle(x, y, w, h); fill(c_, C("0a0a0e") if dead else C("2a4a8a"))
        if not dead: font(c_, 80); text(c_, "12:01", x + 110, y + 260, (1, 1, 1))
        else:
            c_.new_path(); rrect(c_, x + 150, y + 380, 120, 56, 8); c_.set_source_rgb(.8, .2, .2); c_.set_line_width(5); c_.stroke()
            c_.rectangle(x + 270, y + 396, 10, 24); fill(c_, C("cc3333")); font(c_, 30); text(c_, "0%", x + 188, y + 420, C("cc3333"))
    phone_screen(c, F.t, scr, cx=650)
    if F.t > tw_("c03_n1", "car"):
        q = F.t - tw_("c03_n1", "car"); car(c, 1400, 860, 1.1, -1, "c84a3a", F.t, 0)
        if int(q * 4) % 2: glow(c, 1260, 800, 120, "ffb040", .8); glow(c, 1540, 800, 120, "ffb040", .8)
        big_word(c, 1400, 520, "WEEE-OOO!", "ff5a5a", fade_in(q, 0), size=70, rot=.05)


@S("c03_n2", "shadows", name="i03_shadows")
def i03_shadows(F):
    c = F.dark(C("6a6a70"))
    for k in range(20):
        r = random.Random(k); c.rectangle(r.uniform(0, W), r.uniform(0, H), r.uniform(60, 200), 4); fill(c, (0, 0, 0, .1))
    cx, cy = W / 2 + 100, H / 2
    for k in range(5):
        a = F.t * 1.2 + k * 1.2566; x, y = cx + math.cos(a) * 330, cy + math.sin(a) * 200
        c.new_path(); ell(c, x, y, 120, 60); fill(c, (0, 0, 0, .35))
    c.new_path(); ell(c, cx, cy, 330, 200); c.set_source_rgba(1, 1, 1, .5); c.set_dash([18, 14]); c.set_line_width(4); c.stroke(); c.set_dash([])
    for sx in (-1, 1): c.new_path(); ell(c, 380 + sx * 70, 980, 60, 110); fill(c, C("f2f2f2"))          # your sneakers, top view
    tag(c, cx, 170, "PERFECT CIRCLES", "c6ff4a", fade_in(F.u, .4), size=40)


S("c03_n2", "hear", name="c03_shadows_hum")(c03_shadows)


# ------------------------------------------------------------ c04
@S("c04_n2", "neighbor", name="i04_pan")
def i04_pan(F):
    c = F.set("street", (1250, 860, 1.6))
    ln = lt(F, "c04_n2", "drops"); q = clamp((F.u - ln) / .5)
    F.ch(extra(44), 1150, 1130, dict(face=1, expr="shock" if q >= 1 else "neutral", ra=(1.5 - q, .2)))
    px, py = 1290, lerp(890, 1120, q * q); pan(c, px, py, q * 2.5)
    c = F.screen()
    if q >= 1:
        big_word(c, 1300, 360, "CLANG!", "ffffff", 1, size=110, rot=-.05); c.set_source_rgb(.95, .25, .25); c.set_line_width(14)
        line(c, [(1060, 300), (1540, 400)], C("ff4a4a"), 14); tag(c, 1300, 500, "VOLUME: 0 dB", "c6ff4a", fade_in(F.u - ln, .6), size=40)


@S("c04_n3", "to", name="i04_dronecam")
def i04_dronecam(F):
    c = F.dark((.02, .08, .04)); scan = (F.u * .6) % 1
    for i in range(9):
        for j in range(5):
            x, y = 220 + i * 170, 200 + j * 150
            if j == 2 and 3 <= i <= 5: continue
            c.new_path(); rrect(c, x, y, 110, 90, 6); fill(c, (.3, .8, .4, .45)); c.rectangle(x + 30, y + 20, 50, 50); fill(c, (.5, 1, .6, .3))
    c.rectangle(220 + 3 * 170 - 20, 200 + 2 * 150 - 20, 3 * 170 + 20, 130); fill(c, (0, 0, 0, .7))
    font(c, 44); text(c, "NO DATA", 220 + 3 * 170 + 110, 200 + 2 * 150 + 70, (.5, 1, .6))
    c.rectangle(0, scan * H, W, 6); fill(c, (.5, 1, .6, .5))
    for k in range(4): c.rectangle(0, k * 4 + (F.t * 200) % H, W, 2); fill(c, (1, 1, 1, .04))
    font(c, 30); text(c, "DRONE CAM · SCANNING", 60, 70, (.5, 1, .6)); c.new_path(); c.arc(40, 60, 10, 0, 7); fill(c, (1, .2, .2, int(F.t * 2) % 2))


# ------------------------------------------------------------ c05
@S("c05_n4", "smiles", name="i05_smile")
def i05_smile(F):
    c = F.set("garage", cu(1700, 1130, 2.3, 345))
    sour = F.t > tw_("c05_n4", "remembers")
    F.ch(NORA, 1700, 1130, dict(face=-1, expr="angry" if sour else "happy", mouth=None if sour else "smile"))
    c = F.screen()
    if not sour: tag(c, 600, 260, "SMILE DETECTED", "c6ff4a", fade_in(F.u, .3), size=40)
    else: tag(c, 600, 260, "SMILE CANCELLED", "ff5a5a", 1, size=40)


@S("c05_n6", "nine", name="i05_pets")
def i05_pets(F):
    c = F.dark((.05, .05, .09))
    for k in range(6):
        x, y = 260 + (k % 3) * 480, 170 + (k // 3) * 360; c.new_path(); rrect(c, x, y, 420, 300, 14); fill(c, C("1e2030"))
        c.save(); c.rectangle(x, y, 420, 300); c.clip()
        c.rectangle(x + 40, y + 160, 200, 18); fill(c, C("8a6a4a"))                                   # shelf
        ph = ((F.u + k * .37) % 1.6) / 1.6; fx = x + 200 + ph * 80; fy = y + 150 + max(0, ph - .3) ** 2 * 400
        c.save(); c.translate(fx, fy); c.rotate(max(0, ph - .3) * 6)
        c.scale(1.6, 1.6); c.new_path(); ell(c, 0, 0, 34, 26); fill(c, C(["9ae07a", "e07ab0", "7ab0e0"][k % 3]))
        for ex in (-10, 10): c.new_path(); c.arc(ex, -6, 7, 0, 7); fill(c, (1, 1, 1)); c.new_path(); c.arc(ex, -6, 3, 0, 7); fill(c, (0, 0, 0))
        c.restore(); c.restore()
        c.new_path(); c.move_to(x + 190, y + 130); c.line_to(x + 230, y + 150); c.line_to(x + 190, y + 170); fill(c, (1, 1, 1, .25))
    panel(c, 1340, 900, [("ALIEN PET FAILS", counter_val(F.u, 0, 1.5, 0, 9000), "ffd24a")], w=520)


# ------------------------------------------------------------ c06
@S("c06_n2", "paperclip", name="i06_clip")
def i06_clip(F):
    c = F.dark((.03, .06, .05)); on = F.u > 1.2
    c.new_path(); c.arc(W / 2, H / 2 - 40, 360, 0, 7); fill(c, C("0a1a12")); c.set_source_rgba(.3, 1, .5, .4 if on else .1); c.set_line_width(3)
    for r in (120, 240, 360): c.new_path(); c.arc(W / 2, H / 2 - 40, r, 0, 7); c.stroke()
    if on:
        a = F.u * 3; line(c, [(W / 2, H / 2 - 40), (W / 2 + math.cos(a) * 360, H / 2 - 40 + math.sin(a) * 360)], (.4, 1, .6, .9), 5)
        for k in range(5): bx, by = W / 2 + math.cos(k * 1.3) * (150 + k * 40), H / 2 - 40 + math.sin(k * 1.3) * (150 + k * 40); glow(c, bx, by, 26, "8affb0", .8)
    c.save(); c.translate(W / 2 + 420, H / 2 + 160); c.rotate(-.5)                                    # the paperclip
    c.set_source_rgb(.8, .82, .88); c.set_line_width(9); c.new_path(); c.move_to(0, 0); c.line_to(0, -150); c.arc(30, -150, 30, math.pi, 0); c.line_to(60, -20); c.arc(40, -20, 20, 0, math.pi); c.line_to(20, -120); c.stroke(); c.restore()
    panel(c, 1340, 40, [("RADAR", "ONLINE ✓" if on else "BROKEN", "c6ff4a" if on else "ff5a5a"), ("FIX TIME", "4 s", "ffd24a")], w=500)


@S("c06_n3", "calculate", name="i06_polite")
def i06_polite(F):
    c = F.set("bunker", (1200, 820, 1.25))
    x, d = walk_x(F, 500, 1500)
    for k, sx in enumerate((800, 1150, 1500)):
        F.ch(SOLDIER(k), sx, 1130, dict(face=-1 if x > sx else 1, expr="happy", ra=(2.6, .4) if abs(x - sx) < 220 else (.12, .08)))
    F.ch(NORA, x, 1130, walk_pose(d, 1, NORA.h, expr="happy"))
    c = F.screen()
    bubble(c, (x - 1200) * 1.25 + 960, 330, "Good morning! Lovely helmet!", 34, (0, 1), fade_in(F.u, .3))
    tag(c, 300, 170, "METHOD: POLITE ✓", "c6ff4a", fade_in(F.u, .8), size=36)


# ------------------------------------------------------------ c07
@S("c07_n5", "you", n=4, name="i07_fix")
def i07_fix(F):
    c = F.set("bunker", cu(1200, 1130, 2.2))
    F.ch(ELI, 1200, 1130, dict(face=1, expr="determined", look=(1, .7), la_to=(1330, 1000), ra_to=(1360, 990)))
    c.new_path(); rrect(c, 1300, 980, 160, 60, 14); fill(c, C("6a9a6a")); c.rectangle(1440, 995, 60, 30); fill(c, C("3a3a40"))
    for k in range(3):
        if int(F.t * 5 + k) % 3 == 0: glow(c, 1320 + k * 40, 990, 30, "ffe08a", .9)
    c = F.screen(); tag(c, 500, 240, "NOTICED NORA: NO", "ff5a5a", fade_in(F.u, .3), size=36)


# ------------------------------------------------------------ c08
@S("c08_n3", "water", name="i08_water")
def i08_water(F):
    c = F.dark((.03, .03, .07))
    c.new_path(); c.arc(560, 520, 230, 0, 7); fill(c, C("a8603a"))                                  # their dead world: dry and cracked
    for k in range(7): a = k * .9; line(c, [(560, 520), (560 + math.cos(a) * 200, 520 + math.sin(a) * 200)], C("6a3a22"), 5)
    q = ramp(F.u, .3, 1.2); c.new_path(); c.arc(1380, 520, 230, 0, 7); fill(c, C("2a6ad8"))
    for (dx, dy, rx, ry) in ((-60, -60, 80, 50), (70, 40, 90, 60), (-20, 120, 50, 30)): c.new_path(); ell(c, 1380 + dx, 520 + dy, rx, ry); fill(c, C("3a9a5a"))
    glow(c, 1380, 520, 330, "6ab0ff", .3)
    c.set_source_rgba(1, 1, 1, q); c.set_line_width(8); c.new_path(); c.move_to(820, 520); c.line_to(820 + 300 * q, 520); c.stroke()
    font(c, 40); text(c, "NO WATER", 440, 830, (1, .5, .4)); big_word(c, 1380, 860, "WATER", "6ab0ff", q, size=90, rot=0)


# ------------------------------------------------------------ c09
@S("c09_n2", "breathing", name="i09_breath")
def i09_breath(F):
    c = F.set("stadium", (1640, 380, 2.4))
    alien(c, 1650, 1130, 800, F.t, dict(face=-1, expr="neutral"), skin="5a4a90", armor="1a1c28")
    for k in range(3):
        q = (F.u * .7 + k / 3) % 1; c.new_path(); c.arc(1560 - q * 160, 400 + math.sin(q * 6) * 10, 20 + q * 40, 0, 7); fill(c, (1, 1, 1, .3 * (1 - q)))
    c.save(); c.push_group()                                                                             # Eli under the coat: a shimmer 1 m away
    F.ch(ELI, 1350, 1130, dict(face=1, expr="worried")); c.pop_group_to_source(); c.paint_with_alpha(.18); c.restore()
    c = F.screen(); tag(c, 500, 900, "DISTANCE: 1 METER", "ffd24a", fade_in(F.u, .4), size=36)


S("c09_n2", "brain", name="c09_sneak_steps")(c09_sneak)


@S("c09_n4", "nora", name="i09_scream")
def i09_scream(F):
    c = F.dark((.08, .06, .14))
    for k in range(14): r = random.Random(k); y = r.uniform(100, 1000); x = (r.uniform(0, W) - F.u * 2600) % (W + 400) - 200; line(c, [(x, y), (x + 260, y)], (1, 1, 1, .25), 4)
    F.ch(NORA, 900, 760, dict(face=1, expr="shock", mouth="open", rot=(-1.45, (900, 600)), la=(2.6, .2), ra=(2.4, .3)), 520)
    F.ch(ELI, 1350, 700, dict(face=1, expr="determined", rot=(-1.45, (1350, 540)), ra_to=(1700, 520)), 520)
    c = F.screen(); big_word(c, 760, 220, "AAAAAAAA!", "ff8ac0", 1, size=110, rot=-.04); panel(c, 1340, 40, [("SPEED", "80 KM/H", "ffd24a")], w=440)


# ------------------------------------------------------------ c10
@S("c10_n4", "hand", name="i10_sheet")
def i10_sheet(F):
    c = F.set("roof", cu(1500, 960, 2.3, 345))
    shake = math.sin(F.t * 40) * 4
    F.ch(NORA, 1500 + shake, 960, dict(face=-1, expr="worried", la_to=(1380, 830), ra_to=(1400, 860)))
    q = ramp(F.u, .2, .9); sx = lerp(1150, 1360, q)
    c.save(); c.translate(sx, 810); c.rotate(-.08); c.new_path(); rrect(c, -70, -90, 140, 180, 4); fill(c, C("f8f6f0"))
    for k in range(5): line(c, [(-55, -60 + k * 26), (55, -60 + k * 26)], C("2a2a30"), 2); c.new_path(); c.arc(-40 + k * 22, -60 + k * 26 - (k % 2) * 13, 7, 0, 7); fill(c, C("2a2a30"))
    c.restore()
    c = F.screen(); tag(c, 500, 220, "HANDS: SHAKING", "ff5a5a", fade_in(F.u, .3), size=36)


# ------------------------------------------------------------ c11
@S("c11_n1", "whole", name="i11_city")
def i11_city(F):
    c = F.set("city_ship", (1200, 640, 1.0), (1200, 600, 1.08))
    q = ramp(F.u, 0, .8); beam_up(c, 1500, 1000, 1500, 160, 30 * q, 120 * q, q, (.7, 1, 1))
    glow(c, 1500, 1000, 300 * q, "c8ffff", .8 * q); glow(c, 1500, 180, 500 * q, "8af0e8", .6 * q)
    crowd_row(F, (300, 520, 760, 2000, 2200), 1240, seed=7, h=330, look=(.3, -1), phones=.6)
    c = F.screen(); tag(c, W / 2, 140, "VISIBLE FROM: THE WHOLE CITY", "c6ff4a", fade_in(F.u, .5), size=36)


@S("c11_n4", "softly", name="i11_ocean")
def i11_ocean(F):
    c = F.set("ocean", (1200, 640, 1.0))
    for k in range(3):
        x = 500 + k * 700; q = ramp(F.u, k * .4, k * .4 + 1.6); y = lerp(300, 690, q)
        mothership(c, x, y, 520, .3 + .5 * (1 - q))
        if q >= 1:
            for r in range(3): rr = ((F.u - k * .4 - 1.6) * 120 + r * 60) % 260; c.new_path(); ell(c, x, 700, 260 + rr, 20 + rr * .1); c.set_source_rgba(1, 1, 1, .4 * (1 - rr / 260)); c.set_line_width(3); c.stroke()
    c = F.screen(); tag(c, W / 2, 140, "LANDED: ON THE OCEAN", "6ab0ff", fade_in(F.u, .5), size=36)


# ------------------------------------------------------------ c12
@S("c12_n1", "terrible", name="i12_football")
def i12_football(F):
    c = F.set("playground", (1200, 820, 1.2))
    for k, x in enumerate((700, 1000, 1450)):
        alien(c, x, 1150, 300, F.t + k, dict(face=1, expr="neutral", la=(2.6, .3) if k == 1 else (.2, .1)), skin=["9a7ae0", "7ab0e0", "7ae0b0"][k])
    q = (F.u * .5) % 1; football(c, lerp(500, 1900, q), 1100 - math.sin(q * math.pi) * 420, 26, F.u * 8)
    c = F.screen(); tag(c, W / 2, 180, "FOOTBALL: ✗", "ff5a5a", fade_in(F.u, .3), size=40)


S("c12_n1", "music", name="c12_school_music")(c12_school)
