"""Motion QA: numeric, cross-frame checks from rig data (research/error_audit.md §2–3, built 2026-12-17).

Records every draw_char call (rig points in screen px AND world px via the inverse camera), arm segments, bubbles,
seats (assetlib furniture with a seat line) and registered props while a film renders its frames in qa_preview, then
runs per-frame and temporal checks. Nothing is written to the picture: the hooks only observe (prop hooks draw the
prop through a group, which only matters for the throw-away QA surface).

    import motionqa as M
    M.install(cfg)                      # patch ifnlib/camera/assetlib (+ cfg.PROPS, cfg.SEATS hooks)
    M.begin(frame, shot); render_frame(frame, shot, qa_preview=True); rec = M.end()
    hits = M.analyse(records, shots, cfg)

Film code may also call M.prop(c, name, anchor_xy, held_by=("BEN", "r")) / M.seat(c, x0, x1, top_y); both are no-ops
when not recording. The runner is motionqa_run.py.
"""
import inspect
import math
import sys
from collections import defaultdict
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "pipeline"))      # filmkit.checks

FW, FH = 1920, 1080
SOLE = .0385
_orig = {}
_rec = None
_stack = []                     # arm lists of the draw_char calls in progress
SEV = {"WALK_IN_PLACE": 1, "RUBBER_ARM": 1, "FACE_COVER": 1, "SEAT_MISSING": 1, "PROP_DETACHED": 1, "POP": 1,
       "FLOATING": 1, "FOOT_SLIDE": 2, "CUT_JUMP": 2, "HANDS_LOW": 2, "FROZEN": 2, "EDGE_CUT": 2,
       "SLIDE_NO_STEPS": 2, "BUBBLE_FLIP": 3, "LOOKALIKE": 3,
       # added 2026-12-17 from research/owner_errors/REGISTRY.md (OE ids in the comments of each check)
       "ELBOW": 1, "DOUBLE_DRAW": 1, "ARM_DIR": 2, "DEPTH_SCALE": 2, "EYELINE": 3, "SEAT_TORSO": 2,
       "HEAD_DETACH": 1, "WORLD_LOCK": 1, "BUBBLE_OVER_HEAD": 2, "ELBOW_BACKWARD": 1,
       "FEET_OFF_FLOOR": 1, "ON_PROP": 1, "LID_OFFSET": 1, "HEAD_EDGE": 1}   # FEET_OFF_FLOOR / ON_PROP: film cfg.CHECKS (ninjavalley placeqa)
EXTRAS = {"CROWD", "X", "EXTRA"}


# ------------------------------------------------------------------ camera inverse
def screen_to_world(k, sx, sy):
    import camera as CM
    k = CM.clamp_cam(k)
    dx, dy = sx - CM.OW / 2, sy - CM.OH / 2
    r = k.get("rot", 0.)
    ux, uy = dx * math.cos(r) + dy * math.sin(r), -dx * math.sin(r) + dy * math.cos(r)
    return k["cx"] + ux / k["z"], k["cy"] + uy / k["z"]


# ------------------------------------------------------------------ recording
def _tick():
    _rec["n"] += 1
    return _rec["n"]


def _ctx(args, kwargs):
    import cairo
    for a in list(args) + list(kwargs.values()):
        if isinstance(a, cairo.Context):
            return a
        if isinstance(getattr(a, "c", None), cairo.Context):
            return a.c
    return None


def _draw_char(c, ch, x, y, Hs, p=None, t=0., *a, **kw):
    if _rec is None:
        return _orig["draw_char"](c, ch, x, y, Hs, p, t, *a, **kw)
    arms = []
    _stack.append(arms)
    try:
        r = _orig["draw_char"](c, ch, x, y, Hs, p, t, *a, **kw)
    finally:
        _stack.pop()
    if not r or "head" not in r:
        return r
    p = p or {}
    dev = c.user_to_device
    hx, hy, R = r["head"]
    sx, sy = dev(hx, hy)
    Rs = math.hypot(*[u - v for u, v in zip(dev(hx + R, hy), (sx, sy))])
    if Rs < .5:
        return r
    Hss = Rs / R * Hs
    yaw = p.get("motion_yaw")
    sit = bool(p.get("sit")) or p.get("seat_contact", 0) >= .5
    ux, uy = x, y + p.get("bob", 0.)
    if yaw is not None:
        ux, uy = ux + Hs * p.get("root_x", 0.), uy + Hs * p.get("root_y", 0.)
    if p.get("sit"):
        uy += .127 * Hs
    top = getattr(ch, "top", None)
    _ax, _ay = c.user_to_device_distance(1, 0); _bx, _by = c.user_to_device_distance(0, 1)
    mir = 1. if _ax * _by - _ay * _bx >= 0 else -1.     # a mirrored group flips the facing on screen (determinant:
    #                                                      a body ROTATED past 90° (flip) is not a mirror — ninjavalley v2c)
    face = (p.get("face", 0.) if yaw is None else math.sin(yaw)) * mir
    col_ = r.get("collar")
    _rec["chars"].append(dict(
        name=ch.name, order=_tick(), head=(sx, sy, Rs), Hs=Hss, floor=dev(x, y), hip=dev(ux, uy - .36 * Hs),
        ankles={k_: dev(*v) for k_, v in (r.get("ankles") or {}).items()},
        hands={k_: dev(*v) for k_, v in (r.get("hands") or {}).items()},
        arms=arms, travel=p.get("travel"), stance=tuple(p.get("stance") or ()), yaw=yaw,
        root_y=p.get("root_y", 0.) if yaw is not None else 0., bob=p.get("bob", 0.) * Hss / Hs,
        sit=sit, air=bool(p.get("_mq_air")), hold=p.get("hold"), emo=p.get("emo"),
        col=tuple(round(v, 3) for v in top) if top else None, hair=getattr(ch, "hair", None),
        x_user=x, face=face, collar=dev(*col_) if col_ else None, back=bool(p.get("_mq_back"))))
    return r


def _sleeve(c, ch, sh, el, wr, Hs, lw, front):
    if _rec is not None and _stack:
        _stack[-1].append((c.user_to_device(*sh), c.user_to_device(*el), c.user_to_device(*wr), bool(front)))
    return _orig["sleeve"](c, ch, sh, el, wr, Hs, lw, front)


def _bubble(c, text, shown, x, y, tail_to, *a, **kw):
    if _rec is not None:
        bx, _ = c.user_to_device(x, y)
        tx, ty = c.user_to_device(*tail_to)
        box = None
        try:
            import cairo
            import ifnlib as I
            size = a[1] if len(a) > 1 else kw.get("size", 34)
            maxw = a[2] if len(a) > 2 else kw.get("maxw", 520)
            c.save()
            c.select_font_face(I.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
            lines, cur = [], []
            for w_ in text.split():
                if cur and c.text_extents(" ".join(cur + [w_])).x_advance > maxw:
                    lines.append(cur); cur = [w_]
                else:
                    cur.append(w_)
            lines.append(cur)
            bw = max(c.text_extents(" ".join(l)).x_advance for l in lines) + size * 1.3
            bh = size * 1.22 * len(lines) + size * .75
            c.restore()
            (x0, y0), (x1, y1) = c.user_to_device(x - bw / 2, y - bh / 2), c.user_to_device(x + bw / 2, y + bh / 2)
            box = (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))
        except Exception:
            box = None
        _rec["bubbles"].append(dict(x=bx, tail=(tx, ty), side=1 if bx >= tx else -1, order=_tick(), box=box))
    return _orig["bubble"](c, text, shown, x, y, tail_to, *a, **kw)


def _apply(c, k):
    out = _orig["apply"](c, k)
    if _rec is not None and _rec["cam"] is None:
        _rec["cam"] = dict(out)
    return out


def _jump(k):
    pose = _orig["jump"](k)
    pose["_mq_air"] = True
    return pose


def seat(c, x0, x1, top_y, name="seat"):
    """Register a seat (user coords of c). No-op unless recording."""
    if _rec is not None:
        a, b = c.user_to_device(x0, top_y), c.user_to_device(x1, top_y)
        _rec["seats"].append(dict(name=name, x0=min(a[0], b[0]), x1=max(a[0], b[0]), top=(a[1] + b[1]) / 2))


def prop(c, name, anchor, held_by=None, box=None, wear=False, static=False):
    """Register a prop anchor (user coords). held_by=(who, 'l'/'r') or None (= nearest hand when held)."""
    if _rec is not None:
        ax, ay = c.user_to_device(*anchor)
        b = None
        if box:
            p0, p1 = c.user_to_device(box[0], box[1]), c.user_to_device(box[2], box[3])
            b = (min(p0[0], p1[0]), min(p0[1], p1[1]), max(p0[0], p1[0]), max(p0[1], p1[1]))
        _rec["props"].append(dict(name=name, anchor=(ax, ay), box=b or (ax, ay, ax, ay), held_by=held_by,
                                  wear=wear, static=static, order=_tick()))


def layer(name, dx=0., dy=0.):
    """Register where a plate layer (a painted crowd) is drawn this frame: checks.py CROWD_FROZEN. No-op unless recording."""
    if _rec is not None:
        _rec.setdefault("layers", []).append((name, float(dx), float(dy)))


def _rrect(c, x, y, w, h, *a, **kw):
    if _rec is not None:
        p0, p1 = c.user_to_device(x, y), c.user_to_device(x + w, y + h)
        _rec["_panels"].append((min(p0[0], p1[0]), min(p0[1], p1[1]), max(p0[0], p1[0]), max(p0[1], p1[1])))
    return _orig["rrect"](c, x, y, w, h, *a, **kw)


def _text(c, s):
    """Text just drawn at the current point: does it stick out of the last panel painted under its middle?"""
    if _rec is None or not s.strip() or not c.has_current_point():
        return
    e = c.text_extents(s)
    x, y = c.get_current_point()
    q = [c.user_to_device(*p) for p in ((x + e.x_bearing, y + e.y_bearing), (x + e.x_bearing + e.width, y + e.y_bearing + e.height))]
    x0, x1 = sorted((q[0][0], q[1][0])); y0, y1 = sorted((q[0][1], q[1][1]))
    if len(s.strip()) < 3 or y1 - y0 < 9 or x1 < 0 or x0 > FW or y1 < 0 or y0 > FH:
        return
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    for a0, b0, a1, b1 in reversed(_rec["_panels"][-60:]):
        if a0 < mx < a1 and b0 < my < b1 and b1 - b0 > .8 * (y1 - y0):
            over = max(a0 - x0, x1 - a1)
            if over > max(3., .02 * (x1 - x0)):
                _rec["texts"].append((s, over, (x0, y0, x1, y1)))
            return


def _qa_context():
    """cairo.Context that reports show_text (functions that draw text need no change)."""
    import cairo

    class Context(cairo.Context):
        def show_text(self, s):
            _text(self, s)
            return super().show_text(s)
    return Context


class _Cairo:
    """Stands in for the cairo module inside filmkit.core while QA runs."""
    def __init__(self):
        import cairo
        self._m, self.Context = cairo, _qa_context()

    def __getattr__(self, name):
        return getattr(self._m, name)


def _wrap_effect(fn, name, opts):
    """Draw an effect through a group and measure its paint: share outside its circle, straight bottom edge."""
    sig = inspect.signature(fn)

    def wrapped(*args, **kwargs):
        c = _ctx(args, kwargs) if _rec is not None else None
        if c is None:
            return fn(*args, **kwargs)
        c.push_group()
        try:
            out = fn(*args, **kwargs)
        finally:
            pat = c.pop_group()
            c.save(); c.set_source(pat); c.paint(); c.restore()
        ba = sig.bind(*args, **kwargs); ba.apply_defaults()
        circle = opts["circle"](ba.arguments) if opts.get("circle") else None
        q = _measure_fx(c, pat, circle, opts.get("base", True))
        if q:
            _rec.setdefault("fx", []).append(dict(name=name, out=q[0], flat=q[1]))
        return out
    wrapped._mq = True
    return wrapped


def _measure_fx(c, pat, circle, flat_too=True):
    import numpy as np
    g = pat.get_surface()
    k = g.get_device_scale()[0] or 1
    ox, oy = g.get_device_offset()
    al = np.frombuffer(g.get_data(), np.uint8).reshape(g.get_height(), g.get_stride() // 4, 4)[:, :g.get_width(), 3]
    solid = al > 60
    if solid.sum() < 30:
        return None
    ys, xs = np.nonzero(solid)
    out = 0.
    if circle:
        x, y, rx, *ry = circle
        (dx, dy), ex, ey = c.user_to_device(x, y), c.user_to_device_distance(rx, 0), c.user_to_device_distance(0, (ry or [rx])[0])
        rx_, ry_ = math.hypot(*ex) * 1.04, math.hypot(*ey) * 1.04
        d = (((xs - ox) / k - dx) / rx_) ** 2 + (((ys - oy) / k - dy) / ry_) ** 2
        out = float((d > 1).mean())
    flat = 0.
    if flat_too:
        strong = al > 110
        rows = np.nonzero(strong.any(1))[0]
        low = rows[-1] if len(rows) else 0
        if len(rows) > 6 and (low + 1 - oy) / k < FH - 2 and low + 1 < al.shape[0]:      # the bottom is inside the picture
            run = lambda y: int(strong[y].sum())
            wide = np.nonzero(strong.any(0))[0]
            w = wide[-1] - wide[0] + 1
            if run(low) >= .9 * run(low - 2) and run(low) > .3 * w and run(low) / k > 60:
                flat = run(low) / k
    return out, flat


def lid(c, who, side, centre, eyes):
    """v4 (ninjavalley E10): register an eyelid overlay — centre (user coords of c) vs the eye the face code drew
    (ifnlib.LAST_EYES: (side, x, y, rx) device px). analyse() flags LID_OFFSET when the lid centre is more than
    .25 eye radii from its eye. No-op unless recording."""
    if _rec is not None:
        lx, ly = c.user_to_device(*centre)
        e = [q for q in eyes if q[0] == side]
        if e:
            _rec.setdefault("lids", []).append(dict(who=who, side=side, d=math.dist((lx, ly), e[0][1:3]) / e[0][3]))


def _ink_box(pattern):
    """Bounding box (screen px) of what a group pattern painted."""
    import numpy as np
    g = pattern.get_surface()
    sc = g.get_device_scale()[0] or 1
    ox, oy = g.get_device_offset()
    a = np.frombuffer(g.get_data(), np.uint8).reshape(g.get_height(), g.get_stride() // 4, 4)[:, :g.get_width(), 3]
    ys, xs = np.nonzero(a > 40)
    if not len(xs):
        return None
    return ((xs.min() - ox) / sc, (ys.min() - oy) / sc, (xs.max() + 1 - ox) / sc, (ys.max() + 1 - oy) / sc)


def _wrap_prop(fn, name, opts):
    def wrapped(*args, **kwargs):
        c = _ctx(args, kwargs) if _rec is not None else None
        if c is None:
            return fn(*args, **kwargs)
        c.push_group()
        try:
            out = fn(*args, **kwargs)
        finally:
            pat = c.pop_group()
            c.save(); c.set_source(pat); c.paint(); c.restore()
        b = _ink_box(pat)
        if b:
            anchor = ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
            _rec["props"].append(dict(name=name, anchor=anchor, box=b, held_by=None,
                                      wear=opts.get("wear", False), static=opts.get("static", False), order=_tick()))
        return out
    wrapped._mq = True
    return wrapped


def _wrap_seat(fn, name, spans):
    """spans(bound_args) -> list of (x0, x1, top_y) in user coords."""
    sig = inspect.signature(fn)

    def wrapped(*args, **kwargs):
        out = fn(*args, **kwargs)
        if _rec is not None:
            c = _ctx(args, kwargs)
            try:
                ba = sig.bind(*args, **kwargs); ba.apply_defaults()
                for x0, x1, top in spans(ba.arguments):
                    seat(c, x0, x1, top, name)
            except Exception:
                pass
        return out
    wrapped._mq = True
    return wrapped


def _asset_spans(meta):
    """Seat lines of an assetlib meta (keys with 'seat' or 'mattress'): spans(args) -> [(x0, x1, top_user)]."""
    heights = set()
    for k, v in (meta.get("contacts") or {}).items():
        if "seat" not in k and k != "mattress":
            continue
        vals = [v] if isinstance(v, (int, float)) else ([v] if isinstance(v[0], (int, float)) else list(v))
        for q in vals:
            heights.add(round(float(q if isinstance(q, (int, float)) else q[1]), 3))
    if not heights:
        return None
    w = (meta.get("projected_size_m") or meta.get("size_m") or (1., 1.))[0]

    def spans(args):
        vals = list(args.values())
        x, ground, ppm = vals[1], vals[2], vals[3]
        return [(x - .6 * w * ppm, x + .6 * w * ppm, ground - h * ppm) for h in sorted(heights)]
    return spans


def _hook(path, wrap):
    """Replace "module.function" by wrap(function) in every loaded module, also where it was imported by name."""
    mod, fname = path.rsplit(".", 1)
    old = getattr(sys.modules.get(mod), fname, None)
    if old is None:
        raise SystemExit(f"motionqa_cfg names {path}, but there is no such function (or its module is not loaded)")
    if getattr(old, "_mq", False):
        return
    new = wrap(old, fname)
    for m in list(sys.modules.values()):
        for attr, v in list(getattr(m, "__dict__", {}).items()):
            if v is old:
                setattr(m, attr, new)


def install(cfg=None):
    """Patch the engine. cfg: module/obj with optional PROPS {"mod.func": {...}}, SEATS {"mod.func": spans_fn}."""
    import camera as CM
    import ifnlib as I
    if not _orig:
        _orig.update(draw_char=I.draw_char, sleeve=I._sleeve, bubble=I.bubble, apply=CM.apply, jump=I.jump, rrect=I.rrect)
    swap = {_orig["draw_char"]: _draw_char, _orig["bubble"]: _bubble, _orig["apply"]: _apply, _orig["jump"]: _jump,
            _orig["rrect"]: _rrect}
    for m in list(sys.modules.values()):
        for attr in ("draw_char", "bubble", "apply", "jump", "rrect"):
            f = getattr(m, attr, None)
            if callable(f) and f in swap:
                try:
                    setattr(m, attr, swap[f])
                except Exception:
                    pass
    I._sleeve = _sleeve
    core = sys.modules.get("filmkit.core")
    if core is not None and not isinstance(core.cairo, _Cairo):
        core.cairo = _Cairo()
    import importlib
    from pathlib import Path
    try:                                                   # import every asset so lazily imported ones get patched too
        import longform25.assetlib as AL
        for root in AL.__path__:
            for py in sorted(Path(root).glob("*/*.py")):
                if not py.stem.startswith("_") and py.parent.name not in ("review", "jobs", "test_astra", "done_jobs"):
                    try:
                        importlib.import_module(f"longform25.assetlib.{py.parent.name}.{py.stem}")
                    except Exception:
                        pass
    except ImportError:
        pass
    for mname, m in list(sys.modules.items()):           # furniture with a seat line
        if mname.startswith("longform25.assetlib") and isinstance(getattr(m, "meta", None), dict) \
                and (callable(getattr(m, "draw", None)) or callable(getattr(m, "draw_base", None))):
            spans = _asset_spans(m.meta)
            if spans:
                for fname in [n for n in vars(m) if n == "draw" or n.startswith("draw_base")]:
                    if not getattr(getattr(m, fname), "_mq", False):
                        setattr(m, fname, _wrap_seat(getattr(m, fname), m.meta.get("name", mname), spans))
    for path, opts in (getattr(cfg, "PROPS", None) or {}).items():
        _hook(path, lambda fn, name: _wrap_prop(fn, name, opts))
    for path, spans in (getattr(cfg, "SEATS", None) or {}).items():
        _hook(path, lambda fn, name: _wrap_seat(fn, name, spans))
    for path, opts in (getattr(cfg, "EFFECTS", None) or {}).items():
        _hook(path, lambda fn, name: _wrap_effect(fn, name, opts))
    for path, where in (getattr(cfg, "LAYERS", None) or {}).items():
        _hook(path, lambda fn, name: _wrap_layer(fn, where))


def _wrap_layer(fn, where):
    sig = inspect.signature(fn)

    def wrapped(*args, **kwargs):
        if _rec is not None:
            ba = sig.bind(*args, **kwargs); ba.apply_defaults()
            q = where(ba.arguments)
            if q:
                layer(*q)
        return fn(*args, **kwargs)
    wrapped._mq = True
    return wrapped


def begin(frame, shot):
    global _rec
    _rec = dict(frame=frame, shot=shot.id, stage=shot.stage, cam=None, chars=[], bubbles=[], seats=[], props=[], n=0,
                texts=[], _panels=[])


def end():
    """Finish the frame: add world coords, key duplicate names, return a plain dict."""
    global _rec
    rec, _rec = _rec, None
    if rec is None:
        return None
    k = rec.pop("cam") or dict(cx=FW / 2, cy=FH / 2, z=1.)
    rec["z"] = k["z"]
    rec["cam"] = (k["cx"], k["cy"], k["z"])
    rec.pop("_panels", None)
    seen = defaultdict(int)
    for i, ch in enumerate(rec["chars"]):
        n = seen[ch["name"]]; seen[ch["name"]] += 1
        ch["layer"] = any(o["name"] == ch["name"] and math.dist(o["head"][:2], ch["head"][:2]) < .3 * ch["head"][2]
                          for o in rec["chars"][:i])           # same person drawn twice in place = cross-fade layer
        ch["key"] = ch["name"] if n == 0 else f"{ch['name']}#{n}"
        ch["w_floor"] = screen_to_world(k, *ch["floor"])
        ch["w_head"] = screen_to_world(k, *ch["head"][:2])
        ch["w_hip"] = screen_to_world(k, *ch["hip"])
        ch["w_pts"] = [screen_to_world(k, *q) for q in
                       [ch["head"][:2]] + list(ch["hands"].values()) + list(ch["ankles"].values())]
        ch["w_ankles"] = {s: screen_to_world(k, *q) for s, q in ch["ankles"].items()}
        ch["Hw"] = ch["Hs"] / k["z"]
    for pr in rec["props"]:
        pr["w_anchor"] = screen_to_world(k, *pr["anchor"])
    rec.pop("n")
    return rec


# ------------------------------------------------------------------ geometry
def _cross(hx, hy, R, a, b, rad):
    """Distance/R if segment a-b passes THROUGH the face (closest point inside rad·R and not at the segment's end:
    a hand that only touches or rests on the face is a gesture, an arm lying across it is the error)."""
    ax, ay = a; bx, by = b
    vx, vy = bx - ax, by - ay
    L = vx * vx + vy * vy
    if L < 1e-9:
        return None
    s = ((hx - ax) * vx + (hy - ay) * vy) / L
    if not .15 < s < .85:
        return None
    d = math.hypot(hx - ax - s * vx, hy - ay - s * vy) / R
    return d if d < rad else None


def _box_dist(p, b):
    dx = max(b[0] - p[0], 0, p[0] - b[2]); dy = max(b[1] - p[1], 0, p[1] - b[3])
    return math.hypot(dx, dy)


def _box_circle(b, c, r):
    return _box_dist(c, b) < r


def _visible(ch, margin=0):
    hx, hy, R = ch["head"]
    return R + margin < hx < FW - R - margin and R + margin < hy < FH - R - margin


def _on_screen(ch):
    hx, hy, R = ch["head"]
    return -R < hx < FW + R and -R < hy < FH + R


def _elbow_issue(arms, face, head_y, Hs):
    """autoqa ELBOW rule on (sh, el, wr, front) screen segments; face = signed screen facing (sin yaw or face)."""
    f = math.copysign(1, face)
    for sh, el, wr, _front in arms:
        vx, vy = wr[0] - sh[0], wr[1] - sh[1]; L = math.hypot(vx, vy) or 1e-9
        ux, uy = vx / L, vy / L
        ex, ey = el[0] - sh[0], el[1] - sh[1]; pr = ex * ux + ey * uy
        bx, by = ex - pr * ux, ey - pr * uy; bm = math.hypot(bx, by)
        if bm < .03 * Hs or wr[1] < head_y:          # straight arm, or hand over the head (elbow out is fine)
            continue
        if bx * f > .6 * bm and by < .2 * bm:
            return "elbow bent forward"
        if vx * f < 0 and bx * f < 0 and vy > .15 * Hs:                 # the back swing of a walk: hand low behind him, elbow behind it
            continue
        if by < -.6 * bm and wr[1] > sh[1] - .05 * Hs:
            return "elbow pointing up"
    return None


def torso_down(ch):
    """torso axis (screen vector shoulders-midpoint → hip); the head may sit forward of the body (slouch)"""
    a = ch.get("arms") or []
    if len(a) == 2:
        mx_, my_ = (a[0][0][0] + a[1][0][0]) / 2, (a[0][0][1] + a[1][0][1]) / 2
    else:
        mx_, my_ = ch["head"][0], ch["head"][1]
    return (ch["hip"][0] - mx_, ch["hip"][1] - my_)


def elbow_backward(arms, face, Hs, back=False, tol=12., fold=155., down=None):
    """ELBOW_BACKWARD (owner 2026-12-18, ninjavalley v2): an anatomically impossible elbow.
    Turned view (|face| > .25): the forearm must turn from the upper arm in the FLEXION sense for that facing
    (facing right = screen-counter-clockwise in y-down coords, i.e. cross(upper, fore) < 0); a turn the other way by
    more than `tol` degrees = hyperextension ("arm folds backward"). Any view: flexion past `fold` degrees.
    Front view: the elbow pokes inward past BOTH the shoulder and the hand (wing bent the wrong way).
    The rule is rotation-invariant (lying / rotated bodies) and mirror-safe (face is recorded with the mirror sign);
    the shoulder band is measured against the torso axis `down` (head → hip, screen vector) when given.
    Returns [(arm index, degrees, why)]."""
    out = []
    if back:
        return out
    for i, (sh, el, wr, _front) in enumerate(arms):
        ux, uy = el[0] - sh[0], el[1] - sh[1]; vx, vy = wr[0] - el[0], wr[1] - el[1]
        lu, lv = math.hypot(ux, uy), math.hypot(vx, vy)
        if lu < .03 * Hs or lv < .03 * Hs:                 # foreshortened toward the camera: no readable bend
            continue
        ang = math.degrees(math.atan2(ux * vy - uy * vx, ux * vx + uy * vy))
        if abs(face) > .25:
            flex = -math.copysign(1, face) * ang
            if down is not None:                                  # torso frame: rotate so head→hip = +y
                dl = math.hypot(*down) or 1.; cx_, sy_ = down[1] / dl, down[0] / dl
                ux_, uy_ = ux * cx_ - uy * sy_, ux * sy_ + uy * cx_
            else:
                ux_, uy_ = ux, uy
            th = math.degrees(math.atan2(ux_ * math.copysign(1, face), uy_))   # upper arm: 0 down, + forward
            if flex < -tol:
                out.append((i, -flex, f"bends backward {-flex:.0f}°"))
            elif -155 < th < -80 and uy_ < 0:          # rig band is -165..-70 (ben_body SH_EXT/SH_FLEX)
                out.append((i, -th, f"upper arm thrown back {-th:.0f}° (shoulder can't)"))
            elif flex > fold:
                out.append((i, flex, f"folded {flex:.0f}° (> {fold:.0f})"))
        else:
            if abs(ang) > fold:
                out.append((i, abs(ang), f"folded {abs(ang):.0f}°"))
            sd = 1 if sh[0] >= (arms[1 - i][0][0] if len(arms) == 2 else sh[0]) else -1
            if wr[1] > sh[1] and (el[0] - sh[0]) * sd < -.05 * Hs and (el[0] - wr[0]) * sd < -.05 * Hs:
                out.append((i, 0., "elbow points inward (front view)"))
    return out


# ------------------------------------------------------------------ analysis
class Hits:
    def __init__(self):
        self.raw = defaultdict(list)      # (shot, code, who) -> [(frame, value, detail)]

    def add(self, shot, code, who, frame, value, detail):
        self.raw[(shot, code, who)].append((frame, value, detail))

    def grouped(self, gap, worst=max):
        out = []
        for (shot, code, who), items in self.raw.items():
            items.sort()
            runs, cur = [], [items[0]]
            for it in items[1:]:
                if it[0] - cur[-1][0] <= gap:
                    cur.append(it)
                else:
                    runs.append(cur); cur = [it]
            runs.append(cur)
            for run in runs:
                w = worst(run, key=lambda i: i[1])
                out.append(dict(shot=shot, check=code, who=who, sev=SEV.get(code, 3), frames=[run[0][0], run[-1][0]],
                                n=len(run), value=round(w[1], 3), detail=w[2], worst_frame=w[0]))
        out.sort(key=lambda h: (h["sev"], h["shot"], h["frames"][0]))
        return out


def _waived(waive, code, shot):
    """cfg.WAIVE = {"CODE": {shot id, shot-id prefix or action, ...}} — deliberate cases, keep a comment why."""
    keys = waive.get(code, ())
    return shot.id in keys or shot.action in keys or any(shot.id.startswith(k) for k in keys if k.endswith("_"))


def _is_lead(name, cfg):
    leads = getattr(cfg, "LEADS", None)
    return name in leads if leads else name not in EXTRAS


def analyse(records, shots, cfg=None, stride=2, fps=30):
    """records: list of end() dicts (any order). shots: hdcore Shot list in film order."""
    T = dict(walk_ratio=.35, slide_lo=.6, slide_hi=1.6, rubber=.58, prop_px=.05, held=.12, float_=.045,
             seat_dy=.07, floor_sit=.22, cut_px=200, cut_h=.4, cut_zoom=1.3, cut_same_line=True, frozen_s=3., frozen_px=2., edge_lo=.15, edge_hi=.85, face_r=.6, min_hs=80,
             arm_dir=.24, depth_k=.85, depth_dy=25, torso_lo=.62, torso_hi=.95, neck_dev=.04, eyeline_f=.3,
             lock_px=3.)
    T.update(getattr(cfg, "THRESH", None) or {})
    allow_face = getattr(cfg, "ALLOW_FACE", lambda ch, shot: False)
    waive = getattr(cfg, "WAIVE", {}) or {}
    static_seats = getattr(cfg, "STATIC_SEATS", {}) or {}
    air_actions = set(getattr(cfg, "AIR_ACTIONS", ()) or ())
    heights = getattr(cfg, "HEIGHTS", None) or {}           # nominal standing heights by name (DEPTH_SCALE)
    H = Hits()
    by_shot = defaultdict(list)
    for r in records:
        by_shot[r["shot"]].append(r)
    for v in by_shot.values():
        v.sort(key=lambda r: r["frame"])
    shot_of = {s.id: s for s in shots}

    def valid(r):
        s = shot_of[r["shot"]]
        return s.start + 2 <= r["frame"] < s.stop - 2

    # ---------------- per frame
    for sid, recs in by_shot.items():
        shot = shot_of[sid]
        for r in recs:
            if not valid(r):
                continue
            f = r["frame"]
            chars = r["chars"]
            for ld in r.get("lids", ()):                    # v4: eyelid overlay off its eye (ninjavalley E10)
                if ld["d"] > .25 and not _waived(waive, "LID_OFFSET", shot):
                    H.add(sid, "LID_OFFSET", ld["who"], f, ld["d"], f"lid {ld['d']:.2f} eye radii off the eye")
            seats = list(r["seats"])
            wseats = static_seats.get(shot.stage, ())
            for ch in chars:
                if not _on_screen(ch):
                    continue
                Hs, hx, hy, R = ch["Hs"], *ch["head"]
                lead = _is_lead(ch["name"], cfg)
                # HEAD_EDGE (opt-in cfg.HEAD_EDGE, ninjavalley v5): circle cut by a frame edge; also only the chin in the picture (proof 2026-12-22)
                if getattr(cfg, "HEAD_EDGE", False) and lead and Hs >= T["min_hs"] and 0 < hx < FW and -R * .9 < hy < FH + R * .5 \
                        and not _waived(waive, "HEAD_EDGE", shot):
                    side = max(R - hx, hx + R - FW) if ch["travel"] is None else 0.      # somebody walks in or out: EDGE_CUT looks at the shot's end
                    out_ = max(R - hy, hy + R - FH, side) / R
                    if out_ > .12:
                        H.add(sid, "HEAD_EDGE", ch["key"], f, round(out_, 2), f"head {out_:.0%} of R past the frame edge")
                # RUBBER_ARM
                for sh, el, wr, front in ch["arms"]:
                    reach = math.hypot(wr[0] - sh[0], wr[1] - sh[1]) / Hs
                    if reach > T["rubber"]:
                        H.add(sid, "RUBBER_ARM", ch["key"], f, reach, f"|hand-shoulder| {reach:.2f}·Hs")
                fs = ch.get("face") or 0.
                # ELBOW (OE arm-pose-check, owner 2026-12-10/11): elbow bent toward the face side, or pointing up
                # with the hand below the head, in a turned view (autoqa rule on the recorded arm segments)
                if abs(fs) > .25 and not _waived(waive, "ELBOW", shot):
                    why = _elbow_issue(ch["arms"], fs, hy, Hs)
                    if why:
                        H.add(sid, "ELBOW", ch["key"], f, abs(fs), why)
                # ELBOW_BACKWARD (opt-in cfg.ELBOW_BACKWARD = True): hyperextended / over-folded / inward elbow
                if getattr(cfg, "ELBOW_BACKWARD", False) and not _waived(waive, "ELBOW_BACKWARD", shot):
                    fb = fs if (ch.get("yaw") is not None or ch["name"] == "BEN") else 0.   # body facing
                    dn = torso_down(ch)
                    for i_, deg, why in elbow_backward(ch["arms"], fb, Hs, ch.get("back", False), down=dn):
                        H.add(sid, "ELBOW_BACKWARD", ch["key"], f, deg, f"arm {i_}: {why}")
                # ARM_DIR (OE parentskid #2): the face looks one way, an arm reaches far to the other side
                if lead and abs(fs) > .3 and not ch["stance"] and ch["travel"] is None \
                        and not _waived(waive, "ARM_DIR", shot):            # gait arm swing behind is natural
                    for sh, el, wr, front in ch["arms"]:
                        dx = wr[0] - sh[0]
                        if abs(dx) > T["arm_dir"] * Hs and dx * fs < 0 and wr[1] > hy - R and wr[1] < ch["hip"][1]:
                            H.add(sid, "ARM_DIR", ch["key"], f, abs(dx) / Hs,
                                  f"faces {'right' if fs > 0 else 'left'}, hand reaches {abs(dx) / Hs:.2f}·Hs the other way")
                            break
                # SEAT_TORSO (OE seated-torso, owner 2026-12-14): seated head height vs standing height
                if ch["sit"] and not _waived(waive, "SEAT_TORSO", shot):
                    k_ = (ch["floor"][1] - (hy - R)) / Hs
                    if not T["torso_lo"] <= k_ <= T["torso_hi"]:
                        H.add(sid, "SEAT_TORSO", ch["key"], f, k_,
                              f"seated head top at {k_:.2f}·Hs above the floor "
                              f"({'shrunk' if k_ < T['torso_lo'] else 'as tall as standing'})")
                # FACE_COVER: own front arms, other people's arms drawn later
                if not allow_face(ch, shot):
                    for other in chars:
                        if other is ch:
                            segs = [(sh, el, wr) for sh, el, wr, front in other["arms"] if front]
                        elif other["order"] > ch["order"]:
                            segs = [(sh, el, wr) for sh, el, wr, front in other["arms"]]
                        else:
                            continue
                        if other is not ch and not lead:          # only faces of named characters count
                            continue
                        for sh, el, wr in segs:
                            d = _cross(hx, hy, R, el, wr, T["face_r"]) if other is ch else \
                                min(_cross(hx, hy, R, sh, el, T["face_r"]) or 9, _cross(hx, hy, R, el, wr, T["face_r"]) or 9)
                            if d and d < 9:
                                who = ch["key"] if other is ch else f"{other['key']}->{ch['key']}"
                                H.add(sid, "FACE_COVER", who, f, 1 - d, f"arm crosses the face at {d:.2f}·R from its centre")
                                break
                    for pr in r["props"]:
                        if pr["wear"] or pr["order"] < ch["order"]:
                            continue
                        if _box_circle(pr["box"], (hx, hy), T["face_r"] * R):
                            H.add(sid, "FACE_COVER", f"{pr['name']}->{ch['key']}", f, 1.,
                                  f"prop box {tuple(round(v) for v in pr['box'])} over face")
                # FLOATING
                if not ch["sit"] and not ch["air"] and shot.action not in air_actions \
                        and not _waived(waive, "FLOATING", shot):
                    fy = ch["floor"][1]
                    if ch["ankles"]:
                        low = max(a[1] for a in ch["ankles"].values()) + SOLE * Hs
                        gap = (fy - low) / Hs
                    else:
                        gap = -ch["bob"] / Hs
                    if gap > T["float_"]:
                        H.add(sid, "FLOATING", ch["key"], f, gap, f"lowest foot {gap:.2f}·Hs above its floor point")
                # SEAT_MISSING
                if ch["sit"] and not _waived(waive, "SEAT_MISSING", shot):
                    px, py = ch["hip"]
                    floor_sit = (ch["floor"][1] - py) / Hs < T["floor_sit"]      # kneeling / sitting on the floor
                    if -50 < px < FW + 50 and py < FH + 50 and not floor_sit:
                        ok = any(s["x0"] <= px <= s["x1"] and abs(s["top"] - py) <= T["seat_dy"] * Hs for s in seats)
                        wx, wy = ch["w_hip"]
                        ok = ok or any(x0 <= wx <= x1 and abs(top - wy) <= T["seat_dy"] * ch["Hw"]
                                       for x0, x1, top in wseats)
                        if not ok:
                            near = min((abs(s["top"] - py) / Hs for s in seats if s["x0"] <= px <= s["x1"]),
                                       default=None)
                            H.add(sid, "SEAT_MISSING", ch["key"], f, 1 if near is None else near,
                                  "no seat under hips" if near is None else f"nearest seat top {near:.2f}·Hs off")
            # DOUBLE_DRAW (OE adults 3-4 arms, nevermiss duplicate): a named person drawn twice in one frame
            if not _waived(waive, "DOUBLE_DRAW", shot):
                for ch in chars:
                    if "#" in ch["key"] and not ch["layer"] and _is_lead(ch["name"], cfg) and _on_screen(ch) \
                            and ch["Hs"] >= T["min_hs"]:
                        H.add(sid, "DOUBLE_DRAW", ch["key"], f, ch["Hs"], f"{ch['name']} drawn twice in one frame")
            # DEPTH_SCALE (OE luck giants / scale): someone nearer the camera drawn smaller than someone behind
            if heights and not _waived(waive, "DEPTH_SCALE", shot):
                std = [c_ for c_ in chars if heights.get(c_["name"]) and not c_["sit"] and not c_["air"]
                       and abs(c_["root_y"]) < .05 and _visible(c_) and c_["Hs"] >= T["min_hs"] and not c_["layer"]]
                for a_ in std:
                    for b_ in std:
                        if a_["floor"][1] > b_["floor"][1] + T["depth_dy"]:
                            sa, sb = a_["Hs"] / heights[a_["name"]], b_["Hs"] / heights[b_["name"]]
                            if sa < T["depth_k"] * sb:
                                H.add(sid, "DEPTH_SCALE", f"{a_['key']}<{b_['key']}", f, sb / sa,
                                      f"{a_['key']} in front is drawn at {sa:.2f} vs {b_['key']} behind at {sb:.2f}")
            # EYELINE (OE discipline sister's back, mafia back to desk): the speaker faces away from everyone in shot
            who = (shot.line or {}).get("who")
            if who and not _waived(waive, "EYELINE", shot):
                sp = [c_ for c_ in chars if c_["name"] == who and _visible(c_) and c_["Hs"] >= T["min_hs"]]
                others = [c_ for c_ in chars if c_["name"] != who and _is_lead(c_["name"], cfg) and _visible(c_)
                          and c_["Hs"] >= T["min_hs"]]
                if len(sp) == 1 and others and abs(sp[0].get("face") or 0) > T["eyeline_f"]:
                    s_ = sp[0]; fs = s_["face"]
                    if all((o["head"][0] - s_["head"][0]) * fs < -.5 * s_["head"][2] for o in others):
                        H.add(sid, "EYELINE", who, f, abs(fs),
                              f"speaker faces {'right' if fs > 0 else 'left'}, all listeners are on the other side")
            # HANDS_LOW via autoqa.check
            try:
                import autoqa as Q
                qch = [dict(name=ch["name"], head=ch["head"], foot=ch["floor"], Hs=ch["Hs"], nominal=None,
                            sit=ch["sit"], root_y=ch["root_y"], elbow=None,
                            hands_rel=[((q[0] - ch["floor"][0]) / ch["Hs"], (q[1] - ch["floor"][1]) / ch["Hs"])
                                       for q in ch["hands"].values()])
                       for ch in chars if _on_screen(ch)]
                for code, detail in Q.check(dict(label=sid, wide=True, chars=qch, bubbles=[], allow=set(),
                                                 size=(FW, FH))):
                    if code == "HANDS_LOW":
                        H.add(sid, "HANDS_LOW", detail.split()[0], f, 1., detail)
            except ImportError:
                pass
            # PROP_DETACHED (explicit held_by)
            for pr in r["props"]:
                if pr["held_by"]:
                    who, side = pr["held_by"]
                    ch = next((c_ for c_ in chars if c_["name"] == who), None)
                    if ch and side in ch["hands"]:
                        d = math.dist(ch["hands"][side], pr["anchor"]) / ch["Hs"]
                        if d > T["prop_px"]:
                            H.add(sid, "PROP_DETACHED", f"{pr['name']}@{who}.{side}", f, d,
                                  f"anchor {d * ch['Hs']:.0f}px ({d:.2f}·Hs) from hand")
            # LOOKALIKE
            leads = [c_ for c_ in chars if _is_lead(c_["name"], cfg) and c_["col"]]
            for ex in chars:
                if _is_lead(ex["name"], cfg) or not ex["col"] or not _on_screen(ex) or ex["Hs"] < T["min_hs"] \
                        or _waived(waive, "LOOKALIKE", shot):
                    continue
                for ld in leads:
                    dc = max(abs(a - b) for a, b in zip(ex["col"], ld["col"])) * 255
                    if dc < 40 and ex["hair"] == ld["hair"]:
                        H.add(sid, "LOOKALIKE", f"extra~{ld['key']}", f, dc, f"{ex['key']}: hoodie ΔRGB {dc:.0f}, same hair")
                hero = getattr(cfg, "HERO_COL", None)
                if hero and max(abs(a - b) for a, b in zip(ex["col"], hero)) * 255 < 40:
                    H.add(sid, "LOOKALIKE", "extra~hero", f, 0, f"{ex['key']} wears the hero's blue")

        # ---------------- held props drift (auto: props near a hand most of the shot)
        props = defaultdict(list)
        for r in recs:
            if not valid(r):
                continue
            hands = [(c_["key"], s, q, c_["Hs"]) for c_ in r["chars"] if _is_lead(c_["name"], cfg)
                     for s, q in c_["hands"].items()]
            for pr in r["props"]:
                if pr["wear"] or pr["held_by"] or not hands:
                    continue
                best = min(((_box_dist(q, pr["box"]) / hs, key, s, hs) for key, s, q, hs in hands))
                props[pr["name"]].append((r["frame"], best))
        for name, items in props.items():
            held = [it for it in items if it[1][0] <= T["held"]]
            if len(held) < .6 * len(items):
                continue
            for frame, (d, key, s, hs) in items:
                if d > T["prop_px"]:
                    H.add(sid, "PROP_DETACHED", name, frame, d, f"{d * hs:.0f}px ({d:.2f}·Hs) from nearest hand ({key}.{s})")

        # ---------------- WORLD_LOCK (OE youtuber: finish line/tires travel with the karts, text on paper slides):
        # a prop registered static (cfg PROPS {"static": True} or M.prop(..., static=True)) must keep its world
        # position inside a shot; only boxes fully inside the frame count (an edge-clipped ink box shifts its centre)
        if not _waived(waive, "WORLD_LOCK", shot):
            fixed = defaultdict(list)
            for r in recs:
                if valid(r):
                    for pr in r["props"]:
                        b = pr["box"]
                        if pr.get("static") and pr.get("w_anchor") and b[0] > 1 and b[1] > 1 and b[2] < FW - 1 \
                                and b[3] < FH - 1:
                            fixed[pr["name"]].append((r["frame"], pr["w_anchor"], r.get("z") or 1.))
            for name, items in fixed.items():
                x0, y0 = items[0][1]
                for frame, (x, y), z in items[1:]:
                    d = math.hypot(x - x0, y - y0)
                    if d * z > T["lock_px"]:
                        H.add(sid, "WORLD_LOCK", name, frame, d, f"static prop moved {d:.1f} world px since f{items[0][0]}")

        # ---------------- temporal, per track
        tracks = defaultdict(list)
        for r in recs:
            if valid(r):
                for ch in r["chars"]:
                    tracks[ch["key"]].append((r["frame"], ch))
        win = max(2, round(fps / stride))                 # samples per second
        air_shot = shot.action in air_actions
        for key, tr in tracks.items():
            # WALK_IN_PLACE / FOOT_SLIDE over 1-s windows of gait samples
            steps = []
            for (f0, a), (f1, b) in zip(tr, tr[1:]):
                if f1 - f0 != stride or a["travel"] is None or b["travel"] is None or not a["stance"]:
                    steps.append(None); continue
                dtr = b["travel"] - a["travel"]
                if abs(dtr) < 1e-6 or abs(dtr) > .5 * stride:
                    steps.append(None); continue
                exp = dtr * b["Hw"]
                act = b["w_floor"][0] - a["w_floor"][0]
                slip = [abs(b["w_ankles"][s][0] - a["w_ankles"][s][0]) for s in a["stance"]
                        if s in b["stance"] and s in a["w_ankles"] and s in b["w_ankles"]]
                steps.append((f0, exp, act, max(slip) / stride if slip else None, b["Hw"]))
            for i in range(0, len(steps) - win + 1, max(1, win // 2)):
                w = steps[i:i + win]
                if any(s is None for s in w):
                    continue
                exp = sum(s[1] for s in w); act = sum(s[2] for s in w); hw = w[-1][4]
                if abs(exp) < .25 * hw:
                    continue
                ratio = act / exp
                slips = [s[3] for s in w if s[3] is not None]
                slip = max(slips) if slips else 0
                if ratio < T["walk_ratio"]:
                    H.add(sid, "WALK_IN_PLACE", key, w[0][0], 1 - ratio,
                          f"root moved {act:+.0f}px, steps say {exp:+.0f}px (ratio {ratio:.2f}); stance slip {slip:.1f}px/f")
                elif ratio < T["slide_lo"] or ratio > T["slide_hi"]:
                    H.add(sid, "FOOT_SLIDE", key, w[0][0], abs(1 - ratio),
                          f"root {act:+.0f}px vs steps {exp:+.0f}px (ratio {ratio:.2f}); stance slip {slip:.1f}px/f")
            # SLIDE_NO_STEPS
            run = []
            for (f0, a), (f1, b) in zip(tr, tr[1:]):
                moving = (not air_shot and f1 - f0 == stride and a["travel"] in (None, 0.) and b["travel"] in (None, 0.)
                          and not a["sit"] and not b["sit"] and not a["air"] and b["Hs"] >= T["min_hs"]
                          and abs(b["w_floor"][0] - a["w_floor"][0]) / stride > max(2., .006 * b["Hw"]))
                if moving:
                    run.append((f0, abs(b["w_floor"][0] - a["w_floor"][0]) / stride))
                else:
                    if len(run) * stride >= 6:
                        H.add(sid, "SLIDE_NO_STEPS", key, run[0][0], max(v for _, v in run),
                              f"root slides {max(v for _, v in run):.1f}px/f for {len(run) * stride} f with no gait")
                    run = []
            if len(run) * stride >= 6:
                H.add(sid, "SLIDE_NO_STEPS", key, run[0][0], max(v for _, v in run),
                      f"root slides {max(v for _, v in run):.1f}px/f for {len(run) * stride} f with no gait")
            # HEAD_DETACH (OE youtuber "heads detach in camera moves"): head-to-collar distance must stay constant
            necks = [(fr_, math.dist(c_["head"][:2], c_["collar"]) / c_["Hs"]) for fr_, c_ in tr
                     if c_.get("collar") and _on_screen(c_) and c_["Hs"] >= T["min_hs"] and not c_["layer"]]
            if len(necks) >= 3 and not _waived(waive, "HEAD_DETACH", shot):
                med = sorted(v for _, v in necks)[len(necks) // 2]
                for fr_, v in necks:
                    if abs(v - med) > T["neck_dev"]:
                        H.add(sid, "HEAD_DETACH", key, fr_, abs(v - med),
                              f"head-collar {v:.3f}·Hs vs shot median {med:.3f}·Hs")
            # POP: track gap inside the shot while its head was well inside the frame
            frames_present = {f for f, _ in tr}
            allf = [r["frame"] for r in recs if valid(r)]
            for f0, f1 in zip(allf, allf[1:]):
                if (f0 in frames_present) != (f1 in frames_present):
                    ch = next(c_ for f, c_ in tr if f in (f0, f1))
                    if _visible(ch, 20) and ch["Hs"] > 60 and not ch["layer"]:
                        H.add(sid, "POP", key, f1, ch["Hs"],
                              ("disappears" if f0 in frames_present else "appears") +
                              f" at head ({ch['head'][0]:.0f},{ch['head'][1]:.0f})")
        # FROZEN: whole named cast still for > frozen_s
        leads = [k_ for k_ in tracks if _is_lead(tracks[k_][0][1]["name"], cfg)]
        if leads:
            frames = [r["frame"] for r in recs if valid(r)]
            pos = {r["frame"]: {c_["key"]: c_["w_pts"]
                                for c_ in r["chars"] if c_["key"] in leads and _visible(c_) and c_["Hs"] >= T["min_hs"]}
                   for r in recs if valid(r)}
            n = round(T["frozen_s"] * fps / stride)
            i = 0
            while i + n <= len(frames):
                fr = frames[i:i + n]
                move = 0.
                for key in leads:
                    seq = [pos[f].get(key) for f in fr]
                    if all(s is None for s in seq):
                        continue
                    if any(s is None for s in seq) or len({len(s) for s in seq}) > 1:
                        move = 99; break
                    for j in range(len(seq[0])):
                        xs = [s[j][0] for s in seq]; ys = [s[j][1] for s in seq]
                        move = max(move, max(xs) - min(xs), max(ys) - min(ys))
                shown = sorted({k_ for f in fr for k_ in pos[f]})
                if shown and move < T["frozen_px"]:
                    H.add(sid, "FROZEN", "+".join(shown), fr[0], move,
                          f"no rig point moved > {move:.1f}px for {T['frozen_s']:.0f}s (f{fr[0]}-{fr[-1]})")
                    i += n
                else:
                    i += max(1, n // 6)
        # BUBBLE side flip inside a shot
        sides = [(r["frame"], r["bubbles"][0]) for r in recs if r["bubbles"]]
        for (f0, a), (f1, b) in zip(sides, sides[1:]):
            if a["side"] != b["side"]:
                H.add(sid, "BUBBLE_FLIP", shot.line.get("who") or "?", f1, abs(a["tail"][0] - b["tail"][0]),
                      "bubble side flips inside the shot")
        # BUBBLE_OVER_HEAD: the speech bubble box over another character's head circle (owner round 4, heavyhouse)
        worst = None
        who = shot.line.get("who")
        for r in recs:
            for bub in r["bubbles"][:1]:
                if not bub.get("box"):
                    continue
                x0, y0, x1, y1 = bub["box"]
                for ch in r["chars"]:
                    if ch["name"] == who or ch["name"] in EXTRAS or ch.get("layer"):
                        continue
                    hx, hy, R = ch["head"]
                    d = math.hypot(min(max(hx, x0), x1) - hx, min(max(hy, y0), y1) - hy)
                    if d < 1.15 * R and (worst is None or d / R < worst[2]):
                        worst = (r["frame"], ch["name"], d / R)
        if worst:
            H.add(sid, "BUBBLE_OVER_HEAD", worst[1], worst[0], round(worst[2], 2),
                  f"speech bubble box within {worst[2]:.2f} R of {worst[1]}'s head")
        # EDGE_CUT at shot end
        last = [r for r in recs if valid(r)]
        if last:
            r = last[-1]
            for ch in r["chars"]:
                hx, hy, R = ch["head"]
                xs = [hx - R, hx + R] + [q[0] for q in ch["hands"].values()] + [q[0] for q in ch["ankles"].values()]
                xs += [ch["floor"][0] - .08 * ch["Hs"], ch["floor"][0] + .08 * ch["Hs"]]
                x0, x1, y0, y1 = min(xs), max(xs), hy - R, ch["floor"][1]
                if x1 - x0 < 2 or y1 - y0 < 2:
                    continue
                if not (-.5 * R < hx < FW + .5 * R and 0 < hy < FH) or ch["Hs"] < T["min_hs"]:
                    continue                             # head out of frame = exit, tiny = background
                ix = max(0, min(x1, FW) - max(x0, 0))
                frac = 1 - ix / (x1 - x0)                # side cuts only: the frame bottom cutting legs is normal
                if T["edge_lo"] <= frac <= T["edge_hi"] and _is_lead(ch["name"], cfg):
                    H.add(sid, "EDGE_CUT", ch["key"], r["frame"], frac, f"{frac:.0%} of body box outside at shot end")

    # ---------------- across cuts
    for a, b in zip(shots, shots[1:]):
        if a.id not in by_shot or b.id not in by_shot:
            continue
        ra = [r for r in by_shot[a.id] if valid(r)]
        rb = [r for r in by_shot[b.id] if valid(r)]
        if not ra or not rb:
            continue
        la, fb = ra[-1], rb[0]
        za = (la.get("z") or 1) / (fb.get("z") or 1)
        same_time = a.line["id"] == b.line["id"] or not T["cut_same_line"]     # a new line may be a new beat/time
        if a.stage == b.stage and same_time and max(za, 1 / za) < T["cut_zoom"] and not _waived(waive, "CUT_JUMP", b):
            ca = {c_["key"]: c_ for c_ in la["chars"]}
            for ch in fb["chars"]:
                o = ca.get(ch["key"])
                if o and _is_lead(ch["name"], cfg) and (_on_screen(o) or _on_screen(ch)):
                    dx = abs(ch["w_floor"][0] - o["w_floor"][0])
                    if dx > max(T["cut_px"], T["cut_h"] * ch["Hw"]):
                        H.add(b.id, "CUT_JUMP", ch["key"], fb["frame"], dx,
                              f"world x jumps {dx:.0f}px from {a.id} (same stage {a.stage})")
        ba = next((r for r in reversed(by_shot[a.id]) if r["bubbles"]), None)
        bb = next((r for r in by_shot[b.id] if r["bubbles"]), None)
        if ba and bb and a.line.get("who") and a.line.get("who") == b.line.get("who"):
            x, y = ba["bubbles"][0], bb["bubbles"][0]
            if x["side"] != y["side"] and abs(x["tail"][0] - y["tail"][0]) < 300:
                H.add(b.id, "BUBBLE_FLIP", b.line["who"], bb["frame"], abs(x["tail"][0] - y["tail"][0]),
                      f"bubble side {x['side']:+d}->{y['side']:+d} after {a.id}, speaker moved "
                      f"{abs(x['tail'][0] - y['tail'][0]):.0f}px")
    # film-specific checks (cfg.CHECKS = [fn(by_shot, shot_of, add, T)], add(shot, code, who, frame, value, detail);
    # e.g. ninjavalley placeqa FEET_OFF_FLOOR / ON_PROP against the set's walkable zones, 2026-12-18)
    for fn in getattr(cfg, "CHECKS", None) or ():
        fn(by_shot, shot_of, H.add, T)
    from filmkit import checks                              # the checks of 2026-12-22 (continuity at cuts, bubbles, text, …)
    SEV.update(checks.SEV)
    checks.run(by_shot, shots, cfg, H.add, stride, fps)
    # cfg.WAIVE applies to EVERY check (2026-12-17): checks without their own _waived() call are filtered here
    by_id = {s.id: s for s in shots}
    blink = lambda h: h["check"] == "ELBOW" and stride == 1 and h["n"] <= 2      # one or two frames of a pose blend
    return [h for h in H.grouped(fps + 2 * stride)
            if not blink(h) and not (h["shot"] in by_id and _waived(waive, h["check"], by_id[h["shot"]]))]
