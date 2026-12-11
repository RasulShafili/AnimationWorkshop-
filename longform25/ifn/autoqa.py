"""Auto-QA for IFNation frames (engine sprint step 5, 2026-12-10).

Catches the layout errors the owner keeps finding, BEFORE a human looks:
  HEAD_CUT     head top above the frame in a shot that is not a close-up
  FACE_CLASH   two heads overlap (faces glued together) — pass allow_touch for hugs
  BUBBLE_FACE  a speech bubble covers a face          BUBBLE_OUT  bubble leaves the frame
  SUBJECT_LOST no face inside the frame (camera framed the wrong spot)
  HANDS_LOW    both hands together low in front of a standing person (reads obscene when they move)
  TINY_CAST    the biggest character is tiny in a non-wide shot
  DEPTH_SCALE  someone nearer the camera (lower feet) is drawn smaller than a person behind (same nominal height)
  ELBOW        an elbow bent FORWARD (toward the face direction) or pointing UP with the hand below the head
               in a turned view — reads as a reversed / swapped arm (owner 2026-12-11, money film)
  STATIC       (clips) a 1-s window with almost no motion — "motion every second" rule
Usage:
    import autoqa as Q
    Q.watch(ifnlib, my_shot_module, heights=HT)     # patches draw_char/bubble in those modules
    Q.begin("c16", wide=False); render the frame; issues = Q.end()
    Q.static_check(list_of_PIL_frames, fps=30)
Screen coords come from cairo's user_to_device, so any camera/zoom is handled. Frame size defaults to 1920×1080.
"""
import math

FW, FH = 1920, 1080
_orig = {}
_rec = None
HEIGHTS = {}
EXTRAS = {"CROWD", "X", "EXTRA"}   # background people: skipped by the checks


def watch(*modules, heights=None):
    import ifnlib as I
    if heights:
        HEIGHTS.update(heights)
    if not _orig:
        _orig["draw_char"], _orig["bubble"], _orig["sleeve"] = I.draw_char, I.bubble, I._sleeve
        I._sleeve = _sleeve
    for m in (I,) + modules:
        if hasattr(m, "draw_char"):
            m.draw_char = _draw_char
        if hasattr(m, "bubble"):
            m.bubble = _bubble


_arms = None


def _sleeve(c, ch, sh, el, wr, Hs, lw, front):
    if _arms is not None:
        _arms.append(tuple(c.user_to_device(*q) for q in (sh, el, wr)))
    return _orig["sleeve"](c, ch, sh, el, wr, Hs, lw, front)


def _elbow_issue(arms, yaw, head_y, Hs):
    """Return a reason if one IK arm bends forward / up in a turned view."""
    if yaw is None or abs(math.sin(yaw)) <= .25:
        return None
    f = math.copysign(1, math.sin(yaw))
    for sh, el, wr in arms:
        vx, vy = wr[0] - sh[0], wr[1] - sh[1]; L = math.hypot(vx, vy) or 1e-9
        ux, uy = vx / L, vy / L
        ex, ey = el[0] - sh[0], el[1] - sh[1]; pr = ex * ux + ey * uy
        bx, by = ex - pr * ux, ey - pr * uy; bm = math.hypot(bx, by)
        if bm < .03 * Hs or wr[1] < head_y:          # straight arm, or hand over the head (elbow out is fine)
            continue
        if bx * f > .6 * bm and by < .2 * bm:
            return "elbow bent forward"
        if by < -.6 * bm and wr[1] > sh[1] - .05 * Hs:
            return "elbow pointing up"
    return None


def _draw_char(c, ch, x, y, Hs, p=None, t=0., *a, **k):
    global _arms
    _arms = [] if _rec is not None else None
    r = _orig["draw_char"](c, ch, x, y, Hs, p, t, *a, **k)
    arms, _arms = _arms, None
    if _rec is not None and r and "head" in r:
        hx, hy, R = r["head"]
        sx, sy = c.user_to_device(hx, hy)
        fx, fy = c.user_to_device(x, y)
        ux, _ = c.user_to_device(hx + R, hy)
        _rec["chars"].append(dict(name=ch.name, head=(sx, sy, abs(ux - sx)), foot=(fx, fy),
                                  Hs=abs(ux - sx) / R * Hs, nominal=HEIGHTS.get(ch.name),
                                  sit=bool((p or {}).get("sit")), root_y=(p or {}).get("root_y", 0.),
                                  elbow=_elbow_issue(arms or [], (p or {}).get("motion_yaw"), sy,
                                                     abs(ux - sx) / R * Hs),
                                  hands_rel=[((hx_ - x) / Hs, (hy_ - y) / Hs) for hx_, hy_ in r.get("hands", {}).values()]))
    return r


def _bubble(c, text_full, words_shown, x, y, tail_to, t_in, size=34, maxw=520):
    if _rec is not None:
        import cairo
        c.save()
        c.select_font_face("Nunito", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
        words = text_full.split(); lines, cur = [], []
        for w in words:
            test = " ".join(cur + [w])
            if cur and c.text_extents(test).x_advance > maxw:
                lines.append(cur); cur = [w]
            else:
                cur.append(w)
        lines.append(cur)
        bw = max(c.text_extents(" ".join(l)).x_advance for l in lines) + size * 1.3
        bh = size * 1.22 * len(lines) + size * .75
        x0, y0 = c.user_to_device(x - bw / 2, y - bh / 2)
        x1, y1 = c.user_to_device(x + bw / 2, y + bh / 2)
        c.restore()
        _rec["bubbles"].append(dict(text=text_full, box=(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))))
    return _orig["bubble"](c, text_full, words_shown, x, y, tail_to, t_in, size, maxw)


def begin(label, wide=False, allow_touch=(), size=(FW, FH)):
    """allow_touch: pairs of names allowed to overlap heads (hug), e.g. {("OWEN", "MOM")}."""
    global _rec
    _rec = dict(label=label, wide=wide, chars=[], bubbles=[], allow={frozenset(p) for p in allow_touch}, size=size)


def end():
    global _rec
    rec, _rec = _rec, None
    return check(rec) if rec else []


def check(rec):
    W, H = rec["size"]
    out = []
    chars = [ch for ch in rec["chars"] if ch["name"] not in EXTRAS]
    for ch in chars:
        hx, hy, R = ch["head"]
        if R < .2 * H and hy - R < -2 and -R < hx < W + R:
            out.append(("HEAD_CUT", f"{ch['name']} head top {hy - R:.0f}px above frame"))
    for i, a in enumerate(chars):
        for b in chars[i + 1:]:
            (ax, ay, ar), (bx, by, br) = a["head"], b["head"]
            if frozenset((a["name"], b["name"])) in rec["allow"]:
                continue
            if math.hypot(ax - bx, ay - by) < .92 * (ar + br):
                out.append(("FACE_CLASH", f"{a['name']} + {b['name']} heads overlap"))
    for bb in rec["bubbles"]:
        x0, y0, x1, y1 = bb["box"]
        if x0 < 0 or y0 < 0 or x1 > W or y1 > H:
            out.append(("BUBBLE_OUT", f"'{bb['text'][:24]}' leaves frame"))
        for ch in chars:
            hx, hy, R = ch["head"]
            nx, ny = min(max(hx, x0), x1), min(max(hy, y0), y1)
            if math.hypot(hx - nx, hy - ny) < .8 * R and 0 < hx < W:
                out.append(("BUBBLE_FACE", f"'{bb['text'][:24]}' covers {ch['name']}"))
    for ch in chars:                                   # owner 2026-12-10: hands together low in front read as obscene
        hr = ch.get("hands_rel") or []
        if (len(hr) == 2 and not ch["sit"] and abs(ch["root_y"]) < .05 and abs(hr[0][0] - hr[1][0]) < .13
                and all(-.47 < hy_ < -.22 and abs(hx_) < .16 for hx_, hy_ in hr)):
            out.append(("HANDS_LOW", f"{ch['name']} both hands together low in front (groin height) — raise to chest"))
    for ch in chars:
        if ch.get("elbow"):
            out.append(("ELBOW", f"{ch['name']} {ch['elbow']} (reversed-looking arm) — fix reach/elbow"))
    vis = [ch for ch in chars if 0 < ch["head"][0] < W and 0 < ch["head"][1] < H]
    if chars and not rec["wide"] and not any(ch["head"][2] * .6 < ch["head"][1] < H - ch["head"][2] * .6
                                             and 0 < ch["head"][0] < W for ch in chars):
        out.append(("SUBJECT_LOST", "no face fully inside the frame"))
    if vis and not rec["wide"] and max(ch["Hs"] for ch in vis) < .30 * H:
        out.append(("TINY_CAST", f"biggest character {max(ch['Hs'] for ch in vis):.0f}px (< 30% of frame)"))
    std = [ch for ch in vis if ch["nominal"] and not ch["sit"] and abs(ch["root_y"]) < .05]
    for a in std:
        for b in std:
            if a["foot"][1] > b["foot"][1] + 25:                  # a is nearer the camera
                sa, sb = a["Hs"] / a["nominal"], b["Hs"] / b["nominal"]
                if sa < .85 * sb:
                    out.append(("DEPTH_SCALE", f"{a['name']} in front is smaller ({sa:.2f}) than {b['name']} behind ({sb:.2f})"))
    return sorted(set(out))


def static_check(frames, fps=30, thresh=.6):
    """frames: PIL images of one shot. Returns (second, mean diff) for 1-s windows that barely move."""
    import numpy as np
    small = [np.asarray(f.convert("L").resize((240, 135)), dtype=np.float32) for f in frames]
    bad = []
    for s in range(0, max(1, len(small) - fps + 1), fps):
        win = small[s:s + fps]
        if len(win) < 2:
            break
        d = max(float(np.abs(win[-1] - win[0]).mean()), max(float(np.abs(b - a).mean()) for a, b in zip(win, win[1:])) * len(win) / 4)
        if d < thresh:
            bad.append((s / fps, round(d, 2)))
    return bad
