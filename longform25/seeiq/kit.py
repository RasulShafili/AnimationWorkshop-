"""seeiq: cast + the IQ number tags + sharp story props. Imported by sh_a/sh_b/sh_c/sh_d.
Tags live in WORLD coordinates above each head (they follow the head, drawn after it). green ≥120, yellow 90–119, red <90, "?" = Leo."""
from rshlib import *
from slib import idle, debris
from fcast import firework
import qsets  # noqa: registers this film's sets
from sets import SETS
from cast import flashlight

LEO = Ch("LEO", 350, "f2c230", "d8a420", "2c3550", "f2f2f2", "messy", "6a4024", kind="boy", extra={"hoodie": 1})
NIA = Ch("NIA", 340, "1e9a9a", "167a7a", "2b2440", "f4f4f4", "pony", "1e1410", kind="girl", extra={"skirt": "3a3a6a", "glasses": 1, "cardigan": 1})
POPPY = Ch("POPPY", 235, "f07aa8", "d85a8a", "5a4a8a", "f4f4f4", "pigtails", "6a4024", sleeves="short", kind="girl", headk=1.32)
DEX = Ch("DEX", 415, "c8302a", "9a2420", "2c3550", "f4f4f4", "short", "3a2a1a", kind="boy", extra={"jacket": 1})
GUS = Ch("GUS", 378, "5a6a7a", "48566a", "48566a", "2a2a2e", "bald", "d8d8d8", kind="man", extra={"glasses": 1})
VANCE = Ch("VANCE", 402, "f4f4f6", "d8dce2", "eceef2", "e8e8ec", "quiff", "c8c8d0", kind="man", extra={"jacket": 1, "tie": "8ad8ff"})
MAYOR = Ch("MAYOR", 384, "2a3a6a", "1e2a50", "2a2e3a", "2a2a2e", "bun", "3a2416", kind="woman", extra={"cardigan": 1})
ENG = Ch("ENG", 390, "e8902a", "c8721a", "2e3240", "2a2a2e", "short", "1e1e22", kind="man", extra={"glasses": 1, "cap": "f2f2f2"})
NEWS = Ch("NEWS", 380, "2a4ab0", "1e3a90", "2a2a34", "2a2a2e", "bun", "3a2416", kind="woman", extra={"cardigan": 1})
DADQ = Ch("DAD", 395, "4a8a6a", "3a6a52", "2a2e3a", "3a2a20", "short", "2a1c14", kind="man", extra={"glasses": 1, "tie": "3a4a6a"})
MOMQ = Ch("MOM", 385, "c25a7a", "9c4560", "2e3048", "6a4a3a", "bun", "6a3a22", kind="woman", extra={"cardigan": 1})
GUARD = Ch("GUARD", 400, "2a2a30", "1e1e24", "2a2a30", "1a1a1a", "short", "1a1a1a", kind="man", extra={"cap": "1e1e24"})
YF = 1120
NUM = {"LEO": "?", "NIA": 181, "POPPY": 140, "DEX": 72, "GUS": 210, "VANCE": 300, "MAYOR": 85, "ENG": 152, "DAD": 98, "MOM": 124,
       "NEWS": 117, "GUARD": 96}
GREEN, YEL, RED, QC = "4aff7a", "ffd23a", "ff4a4a", "8ad8ff"


def iq_col(v):
    if isinstance(v, str): return QC
    return GREEN if v >= 120 else YEL if v >= 85 else RED


def iq_tag(c, x, y, v, t=0., a=1., s=1., flick=0., seed=0):
    """neon number tag; (x, y) = tip of the down-arrow (just above the head)"""
    if a <= 0: return
    if flick: a *= .55 + .45 * (math.sin(t * 37 + seed) > -.2) * (.6 + .4 * math.sin(t * 13 + seed))
    col = C(iq_col(v)); txt = str(v); c.save(); font(c, 46 * s); w = tw(c, txt) + 34 * s; hh = 58 * s
    yb = y - 20 * s; x0 = x - w / 2; y0 = yb - hh
    glow(c, x, yb - hh / 2, w * .9, iq_col(v), .32 * a)
    c.new_path(); rrect(c, x0, y0, w, hh, hh / 2); c.set_source_rgba(.03, .04, .08, .78 * a); c.fill_preserve()
    c.set_source_rgba(*col, a); c.set_line_width(4 * s); c.stroke()
    c.new_path(); c.move_to(x - 13 * s, yb + 1); c.line_to(x + 13 * s, yb + 1); c.line_to(x, y); c.close_path(); c.set_source_rgba(*col, a); c.fill()
    c.push_group(); text(c, txt, x - (w - 34 * s) / 2, yb - 13 * s, mix(col, (1, 1, 1), .35)); c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()


def tag_over(F_, r, v, a=1., s=None, flick=0., seed=0):
    s = s or clamp(r["R"] / 42, .55, 1.6); iq_tag(F_.c, r["head"][0], r["top"] - 14 * s, v, F_.t, a, s, flick, seed)


def who(F_, ch, x, y, p=None, h=None, v=None, a=1., flick=0., glasses=False):
    """draw a cast member + their tag (v=None → the film's number for them, v=False → no tag)"""
    r = F_.ch(ch, x, y, p, h)
    if glasses: score_glasses(F_.c, r, (p or {}).get("face", 0))
    if v is not False: tag_over(F_, r, NUM.get(ch.name, 100) if v is None else v, a, flick=flick, seed=hash(ch.name) % 9)
    return r


def ext_iq(i):
    r = random.Random(i * 7 + 3); k = r.random()
    return r.randint(62, 89) if k < .3 else r.randint(90, 119) if k < .78 else r.randint(120, 158)


def crowd_tags(F_, xs, y, seed=1, h=330, faces=None, expr=None, cheer=0., look=None, tags=1., glasses=0., vals=None, alpha=1., hide=()):
    """row of extras, each with a tag (same person per x → no popping); vals overrides numbers by index"""
    r = random.Random(seed); out = []
    for k, x in enumerate(xs):
        ch = extra(seed * 17 + k, h * r.uniform(.94, 1.04)); f = (faces[k % len(faces)] if faces else r.choice((-1, 0, 1)))
        ph = r.random() * 6; up = cheer > 0 and (k % 3 != 1); xx = x + r.uniform(-12, 12); yy = y + r.uniform(-4, 4)
        p = dict(face=f, expr=expr or r.choice(("neutral", "happy", "shock")), la=(2.6 + .25 * math.sin(F_.t * 7 + ph), .3) if up else DOWN, ra=DOWN,
                 bob=-abs(math.sin(F_.t * 6 + ph)) * 8 * cheer)
        if look is not None: p["look"] = look
        rr = F_.ch(ch, xx, yy, p, alpha=alpha)
        if glasses and r.random() < glasses: score_glasses(F_.c, rr, f)
        v = vals(k) if callable(vals) else (vals[k] if vals and k < len(vals) else ext_iq(seed * 31 + k))
        if tags > 0 and k not in hide: tag_over(F_, rr, v, tags * alpha, s=.8 * rr["R"] / 40)
        out.append((rr, v))
    return out


# ---------------------------------------------------------------- props
def score_glasses(c, r, f=0, a=1.):
    """thin white ScoreGlasses with a cyan lens glint, placed on the eyes"""
    hx, hy = r["head"]; R = r["R"]; ex = hx + R * .34 * f; ey = hy - R * .02; sp = R * .36 * (1 - .25 * abs(f))
    c.save()
    for sd in ((-1, 1) if f == 0 else (f,) if False else (-1, 1)):
        x = ex + sd * sp * (.55 if f else 1)
        c.new_path(); rrect(c, x - R * .27, ey - R * .22, R * .54, R * .42, R * .14); c.set_source_rgba(.55, .9, 1, .22 * a); c.fill_preserve()
        c.set_source_rgba(1, 1, 1, a); c.set_line_width(max(2, R * .07)); c.stroke()
    line(c, [(ex - sp * (.55 if f else 1) + R * .27, ey - R * .05), (ex + sp * (.55 if f else 1) - R * .27, ey - R * .05)], (1, 1, 1, a), max(2, R * .06))
    if f: line(c, [(ex - f * sp * .55 - f * R * .27, ey - R * .05), (hx - f * R * .55, ey - R * .12)], (1, 1, 1, a), max(2, R * .06))
    c.restore()


def helmet(c, hx, hy, R, t=0., lights=1., spark=0., broken=0.):
    """silver brain-scanner helmet sitting on a head (hx, hy, R = head centre/radius)"""
    c.save()
    g = cairo.LinearGradient(hx - R, hy - R * 1.2, hx + R, hy); g.add_color_stop_rgb(0, *C("f4f6fa")); g.add_color_stop_rgb(.5, *C("aab4c4")); g.add_color_stop_rgb(1, *C("6a7488"))
    c.new_path(); c.arc(hx, hy - R * .05, R * 1.12, math.pi * 1.02, math.pi * 1.98); c.close_path(); c.set_source(g); c.fill()
    c.new_path(); rrect(c, hx - R * 1.18, hy - R * .18, R * 2.36, R * .26, R * .12); fill(c, C("5a6478"))
    for k in range(5):
        x = hx - R * .8 + k * R * .4; on = lights * (.5 + .5 * math.sin(t * 9 + k * 1.3))
        c.new_path(); c.arc(x, hy - R * .05, R * .07, 0, 7); fill(c, mix(C("2a3a4a"), C("6af0ff"), on)); glow(c, x, hy - R * .05, R * .25, "6af0ff", .3 * on)
    line(c, [(hx + R * .2, hy - R * 1.1), (hx + R * .35, hy - R * 1.55)], C("8a94a4"), max(3, R * .08))
    c.new_path(); c.arc(hx + R * .35, hy - R * 1.6, R * .1, 0, 7); fill(c, C("ff5a5a") if not broken else C("4a4a4a"))
    if spark > 0:
        rr = random.Random(int(t * 24))
        for k in range(7):
            a0 = rr.uniform(3.3, 6.1); L_ = R * rr.uniform(.6, 1.4) * spark; x0, y0 = hx + math.cos(a0) * R * 1.1, hy + math.sin(a0) * R * 1.1
            pts = [(x0, y0)]
            for j in range(3): pts.append((pts[-1][0] + math.cos(a0) * L_ / 3 + rr.uniform(-12, 12), pts[-1][1] + math.sin(a0) * L_ / 3 + rr.uniform(-12, 12)))
            line(c, pts, (.6, .95, 1, .9), 4); glow(c, pts[-1][0], pts[-1][1], 30, "9af0ff", .5)
    if broken:
        line(c, [(hx - R * .3, hy - R * 1.05), (hx - R * .1, hy - R * .7), (hx - R * .35, hy - R * .4)], C("2a2e38"), 4)
    c.restore()


def scanner(c, x, yf, t=0., drop=0., lit=1., broken=0., helmet_on=True):
    """museum exhibit: pedestal console + curved arm; helmet hangs at the arm tip (drop 0..1 lowers it by 150 px)"""
    c.save()
    c.new_path(); rrect(c, x - 120, yf - 420, 240, 420, 20); g = cairo.LinearGradient(x - 120, 0, x + 120, 0); g.add_color_stop_rgb(0, *C("dfe4ec")); g.add_color_stop_rgb(1, *C("9aa4b4")); c.set_source(g); c.fill()
    c.new_path(); rrect(c, x - 90, yf - 380, 180, 120, 12); fill(c, C("0e1424"))
    for k in range(4): line(c, [(x - 70, yf - 350 + k * 24), (x - 70 + (60 + 50 * math.sin(t * 3 + k)) * lit, yf - 350 + k * 24)], C("6af0ff"), 5)
    font(c, 22); text(c, "VANCE LABS", x - tw(c, "VANCE LABS") / 2, yf - 200, C("3a4458"))
    for k in range(3): c.new_path(); c.arc(x - 50 + k * 50, yf - 150, 14, 0, 7); fill(c, C(["ff5a5a", "ffd23a", "4aff7a"][k]))
    line(c, [(x + 80, yf - 400), (x + 120, yf - 640), (x - 60, yf - 790), (x - 260, yf - 790)], C("8a94a4"), 22)
    line(c, [(x + 80, yf - 400), (x + 120, yf - 640), (x - 60, yf - 790), (x - 260, yf - 790)], C("c4ccd8"), 12)
    hy = yf - 640 + 150 * drop
    line(c, [(x - 260, yf - 790), (x - 260, hy - 60)], C("2a2e38"), 5)
    if helmet_on: helmet(c, x - 260, hy, 46, t, lit, 0, broken)
    c.restore(); return (x - 260, hy)


def paper(c, x, y, grade="F", s=1., ang=0., a=1.):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.new_path(); rrect(c, -95, -125, 190, 250, 6); c.set_source_rgba(.98, .97, .94, a); c.fill()
    for k in range(7): line(c, [(-70, -70 + k * 26), (40 - (k % 3) * 20, -70 + k * 26)], (.6, .64, .7, a), 4)
    col = (.88, .2, .2) if grade[0] in "DF" else (.2, .7, .3)
    font(c, 74); c.push_group(); text(c, grade, 70 - tw(c, grade), -60, col); c.pop_group_to_source(); c.paint_with_alpha(a)
    c.new_path(); c.arc(70 - tw(c, grade) / 2, -88, 52, 0, 7); c.set_source_rgba(*col, .8 * a); c.set_line_width(5); c.stroke()
    c.restore()


def sir_beeps(c, x, yf, s=1., t=0., move=0., wet=0., f=1, eyes="happy", flag=True):
    """team robot: yellow box body, two screen eyes, antenna with a red ball, four short legs on BLACK rubber feet"""
    c.save(); c.translate(x, yf); c.scale(s * f, s)
    st = math.sin(t * 12) * move
    for k, lx in enumerate((-70, -30, 30, 70)):
        ph = st * (1 if k % 2 else -1); line(c, [(lx, -70), (lx + 10 * ph, -18)], C("5a6478"), 12)
        c.new_path(); rrect(c, lx + 10 * ph - 20, -20, 40, 20, 8); fill(c, C("1a1a1e"))
    c.new_path(); rrect(c, -100, -230, 200, 160, 26); fill(c, C("f2c230")); c.new_path(); rrect(c, -100, -100, 200, 30, 12); fill(c, C("d8a420"))
    c.new_path(); rrect(c, -80, -210, 160, 80, 18); fill(c, C("1a2030"))
    for ex in (-38, 38):
        if eyes == "happy": c.new_path(); c.arc(ex, -162, 16, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*C("6af0ff")); c.set_line_width(7); c.stroke()
        else: c.new_path(); c.arc(ex, -170, 14, 0, 7); fill(c, C("6af0ff"))
    line(c, [(0, -230), (0, -290)], C("5a6478"), 6); c.new_path(); c.arc(0, -296, 13, 0, 7); fill(c, C("ff4a4a"))
    c.save(); c.scale(f, 1); font(c, 20); text(c, "SIR BEEPS", -tw(c, "SIR BEEPS") / 2, -112, C("6a4a10")); c.restore()
    if flag: line(c, [(80, -230), (80, -330)], C("8a8a94"), 4); c.new_path(); c.move_to(80, -330); c.line_to(140, -315); c.line_to(80, -300); c.close_path(); fill(c, C("4aff7a"))
    c.restore()


def rival_robot(c, x, yf, s=1., t=0., slip=0., f=-1):
    """the private school's chrome robot (slips and topples on the wet floor when slip → 1)"""
    c.save(); c.translate(x, yf); rot = -1.25 * ease(slip) * f
    c.translate(0, 0); c.rotate(rot); c.scale(s * f, s)
    for lx in (-50, 50): line(c, [(lx, -140), (lx + 18 * slip, -20)], C("8a94a4"), 16); c.new_path(); rrect(c, lx - 28 + 18 * slip, -22, 56, 22, 6); fill(c, C("c4ccd8"))
    g = cairo.LinearGradient(-110, 0, 110, 0); g.add_color_stop_rgb(0, *C("f4f6fa")); g.add_color_stop_rgb(1, *C("8a94a8"))
    c.new_path(); rrect(c, -110, -320, 220, 190, 40); c.set_source(g); c.fill()
    c.new_path(); rrect(c, -80, -290, 160, 60, 24); fill(c, C("1a1e2a")); line(c, [(-55, -260), (55, -260)], C("ff5a5a"), 8)
    c.scale(f, 1); font(c, 20); text(c, "ST. ARGENT", -tw(c, "ST. ARGENT") / 2, -160, C("3a4458"))
    c.restore()


def puddle(c, x, y, w, t=0., a=1.):
    c.new_path(); ell(c, x, y, w, w * .12); c.set_source_rgba(.55, .78, .95, .5 * a); c.fill()
    for k in range(3): c.new_path(); ell(c, x + (k - 1) * w * .4, y, w * .2 * (1 + .3 * math.sin(t * 3 + k)), w * .02); c.set_source_rgba(1, 1, 1, .4 * a); c.set_line_width(2); c.stroke()


def boiler(c, x, yf, t=0., steam=1.):
    c.save()
    c.new_path(); rrect(c, x - 150, yf - 560, 300, 560, 60); g = cairo.LinearGradient(x - 150, 0, x + 150, 0)
    g.add_color_stop_rgb(0, *C("8a3a2a")); g.add_color_stop_rgb(.5, *C("c8603a")); g.add_color_stop_rgb(1, *C("6a2a1e")); c.set_source(g); c.fill()
    for yy in (yf - 480, yf - 300, yf - 120): c.rectangle(x - 150, yy, 300, 14); fill(c, C("5a2418"))
    c.new_path(); c.arc(x + 40, yf - 380, 48, 0, 7); fill(c, C("f4f0e4")); c.new_path(); c.arc(x + 40, yf - 380, 48, 0, 7); c.set_source_rgb(*C("3a3a3a")); c.set_line_width(8); c.stroke()
    a0 = -2.4 + .3 * math.sin(t * 2); line(c, [(x + 40, yf - 380), (x + 40 + 34 * math.cos(a0), yf - 380 + 34 * math.sin(a0))], C("c83a2a"), 5)
    c.new_path(); rrect(c, x - 90, yf - 230, 120, 90, 10); fill(c, C("2a1a14")); glow(c, x - 30, yf - 185, 70, "ff8a2a", .5 + .2 * math.sin(t * 7))
    line(c, [(x - 60, yf - 560), (x - 60, yf - 760), (x - 400, yf - 760)], C("6a6e78"), 34)
    line(c, [(x + 150, yf - 420), (x + 300, yf - 420), (x + 300, -100)], C("6a6e78"), 30)
    if steam: smoke(c, x + 300, yf - 440, t, amt=.7 * steam, spread=.6)
    c.restore()


def generator(c, x, yf, t=0., on=0.):
    c.save(); sh = 3 * on * math.sin(t * 60)
    c.new_path(); rrect(c, x - 200 + sh, yf - 260, 400, 260, 20); fill(c, C("3a6a3a")); c.new_path(); rrect(c, x - 170 + sh, yf - 230, 180, 140, 10); fill(c, C("2a4a2a"))
    for k in range(6): line(c, [(x - 160 + sh, yf - 215 + k * 22), (x - 20 + sh, yf - 215 + k * 22)], C("1e3a1e"), 6)
    c.new_path(); c.arc(x + 110 + sh, yf - 160, 50, 0, 7); fill(c, C("d8d8d0"))
    line(c, [(x + 110 + sh, yf - 160), (x + 110 + sh + 40 * math.cos(-2.6 + 2 * on), yf - 160 + 40 * math.sin(-2.6 + 2 * on))], C("c83a2a"), 5)
    c.new_path(); c.arc(x + 160 + sh, yf - 230, 14, 0, 7); fill(c, C("4aff7a") if on > .5 else C("ff4a4a"))
    if on: smoke(c, x - 160, yf - 270, t, amt=.5 * on, spread=.4, col=(.4, .4, .42))
    c.restore()


def big_screen(c, x, y, w, h, draw_fn=None, frame="1a1e2a"):
    """framed giant screen centred at (x, y); draw_fn(c, x0, y0, w, h) paints the inside (clipped)"""
    c.save(); c.new_path(); rrect(c, x - w / 2 - 18, y - h / 2 - 18, w + 36, h + 36, 22); fill(c, C(frame))
    c.new_path(); rrect(c, x - w / 2, y - h / 2, w, h, 10); c.clip()
    c.set_source_rgb(*C("10182a")); c.paint()
    if draw_fn: draw_fn(c, x - w / 2, y - h / 2, w, h)
    g = cairo.LinearGradient(x - w / 2, y - h / 2, x + w / 2, y + h / 2); g.add_color_stop_rgba(0, 1, 1, 1, .12); g.add_color_stop_rgba(.4, 1, 1, 1, 0)
    c.rectangle(x - w / 2, y - h / 2, w, h); c.set_source(g); c.fill(); c.restore()


def black_case(c, x, yf, s=1., opn=0.):
    c.save(); c.translate(x, yf); c.scale(s, s)
    c.new_path(); rrect(c, -130, -110, 260, 110, 14); fill(c, C("16161a")); c.rectangle(-130, -60, 260, 6); fill(c, C("3a3a44"))
    line(c, [(-40, -110), (-40, -140), (40, -140), (40, -110)], C("2a2a30"), 10)
    for lx in (-90, 90): c.rectangle(lx - 10, -70, 20, 18); fill(c, C("b8b8c0"))
    c.restore()


def office_box(c, x, y, s=1.):
    """cardboard box with a plant, a mug and a framed photo sticking out (dad's last day)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    _plant_small(c, -40, -70); c.new_path(); rrect(c, 10, -110, 60, 74, 4); fill(c, C("c8a060")); c.new_path(); rrect(c, 18, -102, 44, 58, 2); fill(c, C("8ab4d8"))
    c.new_path(); rrect(c, 60, -84, 36, 44, 6); fill(c, C("f4f0ea"))
    c.new_path(); c.move_to(-110, -60); c.line_to(110, -60); c.line_to(100, 40); c.line_to(-100, 40); c.close_path(); fill(c, C("c89a5a"))
    c.new_path(); c.move_to(-110, -60); c.line_to(-140, -90); c.line_to(-80, -90); c.line_to(-60, -60); c.close_path(); fill(c, C("b0864a"))
    line(c, [(-100, -20), (100, -20)], C("a87a40"), 4); c.restore()


def _plant_small(c, x, y):
    for k in range(5): a = -2.4 + k * .35; line(c, [(x, y), (x + 50 * math.cos(a), y + 50 * math.sin(a))], C("4a9a4a"), 8)


def fish_bowl(c, x, y, t=0., r=70):
    c.new_path(); c.arc(x, y, r, 0, 7); c.set_source_rgba(.7, .9, 1, .35); c.fill(); c.new_path(); c.arc(x, y, r, 0, 7); c.set_source_rgba(1, 1, 1, .7); c.set_line_width(3); c.stroke()
    c.new_path(); ell(c, x, y - r * .6, r * .7, r * .1); c.set_source_rgba(1, 1, 1, .5); c.stroke()
    fx = x + r * .35 * math.sin(t * 1.3); f = 1 if math.cos(t * 1.3) > 0 else -1
    c.new_path(); ell(c, fx, y + 6, 20, 12); fill(c, C("ff8a2a")); c.new_path(); c.move_to(fx - f * 18, y + 6); c.line_to(fx - f * 36, y - 8); c.line_to(fx - f * 36, y + 20); c.close_path(); fill(c, C("ff8a2a"))
    c.new_path(); c.arc(fx + f * 9, y + 2, 3, 0, 7); fill(c, (0, 0, 0))


def mirror(c, x, y, w=420, h=560):
    c.new_path(); rrect(c, x - w / 2 - 16, y - h / 2 - 16, w + 32, h + 32, 30); fill(c, C("c8a060"))
    g = cairo.LinearGradient(x - w / 2, y - h / 2, x + w / 2, y + h / 2); g.add_color_stop_rgb(0, *C("b8d8e8")); g.add_color_stop_rgb(1, *C("7a9ab0"))
    c.new_path(); rrect(c, x - w / 2, y - h / 2, w, h, 22); c.set_source(g); c.fill()


def vance_logo(c, x, y, s=1., a=1.):
    c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); c.arc(0, 0, 40, 0, 7); c.set_source_rgba(1, 1, 1, a); c.set_line_width(6); c.stroke()
    font(c, 44); c.push_group(); text(c, "V", -tw(c, "V") / 2, 16, (1, 1, 1)); c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()


def glasses_product(c, x, y, s=1., t=0.):
    """ScoreGlasses on a white plinth with a soft glow (ad / product shot)"""
    c.save(); c.translate(x, y); c.scale(s, s); glow(c, 0, 0, 260, "8ad8ff", .35 + .1 * math.sin(t * 2))
    for sd in (-1, 1):
        c.new_path(); rrect(c, sd * 95 - 75, -50, 150, 100, 36); c.set_source_rgba(.55, .9, 1, .25); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(12); c.stroke()
    line(c, [(-20, -18), (20, -18)], (1, 1, 1), 10); line(c, [(-170, -20), (-230, -40)], (1, 1, 1), 10); line(c, [(170, -20), (230, -40)], (1, 1, 1), 10)
    c.restore()


def hat_on(c, r, col="3a5a8a"):
    """beanie pulled down over the head (people trying to hide their numbers)"""
    hx, hy = r["head"]; R = r["R"]; c.new_path(); c.arc(hx, hy - R * .1, R * 1.05, math.pi, 2 * math.pi); c.close_path(); fill(c, C(col))
    c.new_path(); rrect(c, hx - R * 1.1, hy - R * .2, R * 2.2, R * .32, R * .14); fill(c, mix(C(col), (0, 0, 0), .25)); c.new_path(); c.arc(hx, hy - R * 1.15, R * .2, 0, 7); fill(c, mix(C(col), (1, 1, 1), .3))


def countdown_tag(c, x, y, txt, t=0., a=1., s=1.):
    """Poppy's cliffhanger: red digital timer over a head"""
    c.save(); font(c, 40 * s); w = tw(c, txt) + 36 * s; hh = 56 * s; yb = y - 20 * s
    glow(c, x, yb - hh / 2, w, "ff3a3a", .35 * a); c.new_path(); rrect(c, x - w / 2, yb - hh, w, hh, 10 * s); c.set_source_rgba(.06, 0, 0, .85 * a); c.fill_preserve()
    c.set_source_rgba(1, .25, .25, a); c.set_line_width(4 * s); c.stroke(); c.push_group(); text(c, txt, x - (w - 36 * s) / 2, yb - 13 * s, C("ff7a7a")); c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()


def ui_card(c, x, y, w, h, col="1a1e2e", a=1., r=24):
    c.new_path(); rrect(c, x, y, w, h, r); c.set_source_rgba(*C(col), .92 * a); c.fill()


# ---------------------------------------------------------------- shot helpers
from slib import rewind


def wk(F_, ch, x0, x1, t0=0., t1=None, v=None, run=False, y=YF, h=None, **p):
    """walker + its tag (v=False → no tag)"""
    r, x = walker(F_, ch, x0, x1, y, run=run, t0=t0, t1=t1, h=h, **p)
    if v is not False: tag_over(F_, r, NUM.get(ch.name, 100) if v is None else v)
    return r, x


def pedestrians(F_, y, n=8, seed=3, speed=95, tags=1., h=330, glasses=0., span=(-300, 2700), hats=0.):
    """extras walking left/right along a street; position from FILM time → continuous across cuts, wrap off-screen"""
    rr = random.Random(seed); L_ = span[1] - span[0]; out = []
    for k in range(n):
        ch = extra(seed * 13 + k, h * rr.uniform(.93, 1.05)); d = 1 if rr.random() < .5 else -1; v = speed * rr.uniform(.8, 1.2)
        x = span[0] + (rr.uniform(0, L_) + d * v * F_.t) % L_; yy = y + rr.uniform(-10, 10)
        p = walk_pose(v * F_.t, d, ch.h, expr=rr.choice(("neutral", "happy", "neutral"))); r = F_.ch(ch, x, yy, p)
        if glasses and rr.random() < glasses: score_glasses(F_.c, r, d)
        if hats and rr.random() < hats: hat_on(F_.c, r, rr.choice(("3a5a8a", "8a3a3a", "4a6a3a")))
        if tags > 0: tag_over(F_, r, ext_iq(seed * 29 + k), tags, s=.8 * r["R"] / 40)
        out.append(r)
    return out


def pop(F_, lid, word, d=.25, n=1):
    """0→1 as the word is spoken (for tags popping in)"""
    return fade_in(F_.u, lt(F_, lid, word, n), d)


def hand_mouth(r):
    hx, hy = r["head"]; return (hx + r["R"] * .2, hy + r["R"] * .55)


def laptop(c, x, y, s=1., t=0., code=True, f=1):
    """open laptop standing on a surface at (x, y = surface line)"""
    c.save(); c.translate(x, y); c.scale(s * f, s)
    c.new_path(); rrect(c, -90, -12, 180, 12, 4); fill(c, C("9aa4b4"))
    c.new_path(); c.move_to(-80, -12); c.line_to(-60, -130); c.line_to(80, -130); c.line_to(70, -12); c.close_path(); fill(c, C("3a4258"))
    c.new_path(); c.move_to(-70, -20); c.line_to(-54, -122); c.line_to(72, -122); c.line_to(62, -20); c.close_path(); fill(c, C("0e1424"))
    if code:
        for k in range(6):
            w_ = 30 + (k * 37 + int(t * 6)) % 70; line(c, [(-50 + 2 * k, -108 + k * 15), (-50 + 2 * k + w_, -108 + k * 15)], C(["4aff7a", "8ad8ff", "ffd23a"][k % 3]), 4)
    c.restore()


def trophy(c, x, y, s=1., shine=0.):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); rrect(c, -40, -30, 80, 30, 4); fill(c, C("5a3a24")); c.rectangle(-12, -80, 24, 50); fill(c, C("d8a830"))
    c.new_path(); c.move_to(-60, -190); c.curve_to(-60, -90, 60, -90, 60, -190); c.close_path(); fill(c, C("f2c230"))
    for sd in (-1, 1): c.new_path(); c.arc(sd * 66, -160, 22, 0, 7); c.set_source_rgb(*C("d8a830")); c.set_line_width(8); c.stroke()
    if shine: glow(c, 0, -150, 120, "fff0a0", .5 * shine)
    c.restore()


def mic_stand(c, x, yf, h=300):
    line(c, [(x - 40, yf), (x, yf - 10), (x + 40, yf)], C("2a2a30"), 6); line(c, [(x, yf - 10), (x, yf - h)], C("3a3a44"), 6)
    c.new_path(); ell(c, x, yf - h - 16, 14, 22); fill(c, C("1a1a1e"))


def trash_bin(c, x, yf, s=1.):
    c.save(); c.translate(x, yf); c.scale(s, s)
    c.new_path(); c.move_to(-70, -200); c.line_to(70, -200); c.line_to(56, 0); c.line_to(-56, 0); c.close_path(); fill(c, C("5a6a5a"))
    for k in range(4): line(c, [(-40 + k * 27, -180), (-34 + k * 23, -20)], C("4a5a4a"), 5)
    c.new_path(); rrect(c, -80, -214, 160, 20, 6); fill(c, C("6a7a6a")); c.restore()


def motor(c, x, y, s=1., spin=0.):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); rrect(c, -40, -26, 80, 52, 10); fill(c, C("7a8494")); c.rectangle(40, -6, 26, 12); fill(c, C("c4ccd8"))
    for k in range(3): line(c, [(-30 + k * 20, -26), (-30 + k * 20, 26)], C("5a6474"), 4)
    line(c, [(-40, 10), (-70, 30)], C("c83a2a"), 4); line(c, [(-40, 16), (-70, 40)], C("2a2a30"), 4); c.restore()


def rubber_pad(c, x, y, s=1.):
    c.new_path(); rrect(c, x - 26 * s, y - 10 * s, 52 * s, 20 * s, 8 * s); fill(c, C("1a1a1e"))
    for k in range(3): line(c, [(x - 18 * s + k * 18 * s, y - 6 * s), (x - 18 * s + k * 18 * s, y + 6 * s)], C("3a3a40"), 2)


def bulb(c, x, y, s=1., a=1.):
    glow(c, x, y, 90 * s, "fff0a0", .6 * a); c.new_path(); c.arc(x, y, 30 * s, 0, 7); c.set_source_rgba(1, .95, .55, a); c.fill()
    c.rectangle(x - 14 * s, y + 26 * s, 28 * s, 22 * s); c.set_source_rgba(.6, .6, .65, a); c.fill()


def traffic_light(c, x, yf, on=True, t=0.):
    line(c, [(x, yf), (x, yf - 520)], C("2a2e38"), 14); c.new_path(); rrect(c, x - 40, yf - 700, 80, 190, 14); fill(c, C("1a1c22"))
    for k, col in enumerate(("ff4a4a", "ffd23a", "4aff7a")):
        lit = on and k == int(t / 2) % 3; c.new_path(); c.arc(x, yf - 668 + k * 60, 22, 0, 7); fill(c, C(col) if lit else C("2a2c34"))
        if lit: glow(c, x, yf - 668 + k * 60, 50, col, .5)


def tablet(c, hand, s=1., t=0., rows=None):
    x, y = hand; c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); rrect(c, -80, -110, 160, 120, 12); fill(c, C("1a1e2a")); c.rectangle(-70, -100, 140, 100); fill(c, C("0e1830"))
    for k, rw in enumerate(rows or []):
        font(c, 16); text(c, rw, -60, -78 + k * 22, C("8ad8ff"))
    c.restore()


def cuq(x, z=2.3, h=360, yf=YF):
    """close-up that leaves room for the tag above the head"""
    return (x, yf - .8 * h, z)


def flat_paper(c, x, y, w=110):
    """sheet lying flat on a desk top (seen edge-on from the front)"""
    c.new_path(); c.move_to(x - w / 2, y); c.line_to(x + w / 2, y); c.line_to(x + w / 2 - 14, y - 12); c.line_to(x - w / 2 + 14, y - 12); c.close_path(); fill(c, C("f6f2e6"))
