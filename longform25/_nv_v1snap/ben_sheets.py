"""Preview sheets for ben_body (owner review 2026-12-18). python3 ben_sheets.py [A B C D E] -> assets/ben_*.png"""
import math, os, random, sys
import cairo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ben_body as B

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
LABELS = ["Day 0", "Year 10", "Year 100", "Year 500", "Year 1000"]


def bg(c, w, h, ground):
    g = cairo.LinearGradient(0, 0, 0, h)
    g.add_color_stop_rgb(0, *B.C("ffe9d6")); g.add_color_stop_rgb(.55, *B.C("fbd3dd")); g.add_color_stop_rgb(1, *B.C("f4c6cf"))
    c.rectangle(0, 0, w, h); c.set_source(g); c.fill()
    sun = cairo.RadialGradient(w * .72, h * .18, 0, w * .72, h * .18, h * .7)
    sun.add_color_stop_rgba(0, 1, .93, .7, .55); sun.add_color_stop_rgba(1, 1, .93, .7, 0)
    c.rectangle(0, 0, w, h); c.set_source(sun); c.fill()
    rnd = random.Random(4)
    for layer, (col, a, base) in enumerate((("e9a9bd", .35, .62), ("dc93ad", .35, .70))):
        c.new_path(); c.move_to(0, h)
        xs = 0; c.line_to(0, h * base)
        while xs < w:
            xs += w * rnd.uniform(.08, .16); c.line_to(xs, h * (base - rnd.uniform(.03, .14)))
        c.line_to(w, h); c.close_path(); c.set_source_rgba(*B.C(col), a); c.fill()
    c.rectangle(0, ground, w, h - ground); c.set_source_rgba(*B.C("f2b9c8"), .55); c.fill()
    for _ in range(40):
        px, py, s = rnd.uniform(0, w), rnd.uniform(0, h), rnd.uniform(5, 11)
        c.save(); c.translate(px, py); c.rotate(rnd.uniform(0, 6)); c.scale(s, s * .6)
        c.arc(0, 0, 1, 0, math.tau); c.restore(); c.set_source_rgba(1, .86, .9, .7); c.fill()


def label(c, x, y, text, size=40, col=(0.36, .2, .3)):
    c.select_font_face(B.I.FONT); c.set_font_size(size)
    e = c.text_extents(text); c.move_to(x - e.width / 2 - e.x_bearing, y)
    c.set_source_rgb(*col); c.show_text(text)


STAGE_FACE = [{"face": .3, "emo": "neutral", "look": (.2, .45)}, {"face": .32, "emo": "smile"},
              {"face": .34, "emo": "smile"}, {"face": .35, "emo": "confident"},
              {"face": .35, "emo": "confident", "hands": {"l": "fist", "r": "fist"}}]
STAGE_X = [195, 595, 1050, 1570, 2125]


def sheet_stages(outfit, path):
    w, h = 2400, 1350
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(sf)
    floor = 1180; bg(c, w, h, floor - 30)
    label(c, w / 2, 80, f"Ben - body stages ({outfit})", 54)
    for i in range(5):
        x = STAGE_X[i]
        B.draw_ben(c, x, floor, 660, dict(STAGE_FACE[i]), stage=i + 1, outfit=outfit)
        label(c, x, floor + 85, LABELS[i], 46)
    sf.write_to_png(path)


def sheet_before_after(path):
    """Day 0 hoodie (weak) vs Year 1000 robe (heroic), same scale, + a 300 px thumbnail of the pair"""
    w, h = 2400, 1350; pw = 1800
    pair = cairo.ImageSurface(cairo.FORMAT_ARGB32, pw, h); c = cairo.Context(pair)
    floor = 1200; bg(c, pw, h, floor - 30)
    B.draw_ben(c, 470, floor, 1000, pose_weak(), stage=1, outfit="hoodie")
    B.draw_ben(c, 1290, floor, 1000, {"face": -.25, "emo": "confident", "hands": {"l": "fist", "r": "fist"}},
               stage=5, outfit="robe")
    label(c, 470, floor + 90, "Day 0", 56); label(c, 1290, floor + 90, "Year 1000", 56)
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(sf)
    c.set_source_rgb(*B.C("f7e3e8")); c.paint()
    c.set_source_surface(pair, 0, 0); c.paint()
    tw = 300; k = tw / pw; th = h * k; tx, ty = pw + (w - pw - tw) / 2, (h - th) / 2
    c.save(); c.translate(tx, ty); c.scale(k, k); c.set_source_surface(pair, 0, 0)
    c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
    c.rectangle(tx - 2, ty - 2, tw + 4, th + 4); c.set_source_rgb(*B.C("5c3348")); c.set_line_width(3); c.stroke()
    label(c, tx + tw / 2, ty - 30, "300 px thumbnail", 30)
    sf.write_to_png(path)


def side(d, near, far):
    """map near/far values to l/r labels for facing d (facing right -> far = r)"""
    return {"l": near, "r": far} if d > 0 else {"l": far, "r": near}


def mirror(d, near, far):
    n = (near[0] * d, near[1]); f = (far[0] * d, far[1])
    return side(d, n, f)


def pose_fight(d):
    # chief fix 2026-12-18: both fists below the chin, outside the face (lead fist forward at shoulder height,
    # rear fist in front of the chest) — same pose the film uses (nv_moves.guard)
    import nv_moves as MV
    return MV.guard(d, 1., 5)


def pose_crossed(d):
    return dict(face=.32 * d, emo="confident", crossed=True, ankles=mirror(d, (-.14, -.036), (.14, -.036)))


def pose_palm(d):
    # lead arm straight forward at chest height, open palm; rear fist pulled back at the hip
    return dict(face=.80 * d, emo="focused", lean=.05 * d, root_y=.06,
                ankles=mirror(d, (-.22, -.036), (.20, -.036)),
                reach=mirror(d, (-.16, -.40), (.56, -.53)), hands=side(d, "fist", "palm"))


def pose_crouch(d):
    return dict(face=.6 * d, emo="focused", lean=.10 * d, root_y=.12, knees="out",
                ankles=mirror(d, (-.21, -.036), (.21, -.036)),
                reach=mirror(d, (.10, -.50), (.34, -.52)), hands=side(d, "fist", "open"))


def pose_weak():
    return dict(face=.25, emo="sad", look=(.25, .6), slouch=1.,
                reach={"l": (.09, -.50)}, ra=(.03, -.05))


def sheet_poses(path):
    w, h = 2400, 1350
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(sf)
    bg(c, w, h, 600)
    items = [("Fighting stance >", pose_fight(1)), ("< Fighting stance", pose_fight(-1)),
             ("Arms crossed >", pose_crossed(1)), ("< Arms crossed", pose_crossed(-1)),
             ("Palm strike >", pose_palm(1)), ("< Palm strike", pose_palm(-1)),
             ("Crouch-ready >", pose_crouch(1)), ("< Crouch-ready", pose_crouch(-1)),
             ("Back (gold dragon)", None), ("Day 0 - weak", "weak")]
    for i, (name, p) in enumerate(items):
        row, col = divmod(i, 5); x = 240 + col * 480; floor = 600 + row * 660
        if isinstance(p, dict) and "palm" in p.get("hands", {}).values():
            x -= (1 if p["face"] > 0 else -1) * 110                # the straight arm needs room in front
        if p is None: B.draw_ben(c, x, floor, 500, {}, stage=5, outfit="robe", view="back")
        elif p == "weak": B.draw_ben(c, x, floor, 500, pose_weak(), stage=1, outfit="hoodie")
        else: B.draw_ben(c, x, floor, 500, p, stage=5, outfit="robe")
        label(c, x, floor + 48, name, 32)
    sf.write_to_png(path)


def sheet_close(path):
    Hs = 1250; ph = 1000; pw = 1000
    combos = [(1, "hoodie"), (1, "robe"), (5, "robe"), (5, "hoodie")]
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, pw * len(combos), ph); c = cairo.Context(sf)
    bg(c, pw * len(combos), ph, ph)
    for i, (st, of) in enumerate(combos):
        c.save(); c.rectangle(i * pw, 0, pw, ph); c.clip()
        top = -1.0 * Hs * B.S[st]["tall"] - 90           # taller stages: keep the hair below the label
        B.draw_ben(c, i * pw + pw / 2, -top + 20, Hs, {"face": .35, "emo": "smile"}, stage=st, outfit=of)
        c.restore()
        label(c, i * pw + pw / 2, 50, f"Stage {st} {of}", 40)
    sf.write_to_png(path)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    which = sys.argv[1:] or ["A", "B", "C", "D", "E"]
    if "A" in which: sheet_stages("robe", os.path.join(OUT, "ben_stages_robe.png"))
    if "B" in which: sheet_stages("hoodie", os.path.join(OUT, "ben_stages_hoodie.png"))
    if "C" in which: sheet_poses(os.path.join(OUT, "ben_hero_poses.png"))
    if "D" in which: sheet_close(os.path.join(OUT, "ben_closeups.png"))
    if "E" in which: sheet_before_after(os.path.join(OUT, "ben_before_after.png"))
