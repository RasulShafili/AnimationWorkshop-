"""Shot registry and 1920×1080 frame renderer shared by every film (generalised from hidden/hdcore.py).

The film's shots module provides:
    register(r)                      r.cut(line_id, beats, cues=..., min_seconds=...) for every line
    play(c, shot, u, t, rigs)        draw people/props; fill rigs[name] = {"head": (x, y, r), ...}
    overlay(c, shot, u, t, camera)   screen-space drawing after the camera (optional)
    move(camera, shot, u)            camera tweaks (optional)
    LANG {line_id: tag}, lang_tag(c, tag, bx, by)   (optional)
The sets module provides bake(stage) -> PIL image of the world (2400×1350).
New shot code imports `from filmkit.core import registry, speaking, FPS`.
"""
from bisect import bisect_right
from dataclasses import dataclass, replace
from functools import lru_cache
import json
import math

import cairo

from . import film as _film

W, H = 1920, 1080


def __getattr__(name):                 # FPS / OUT follow the loaded film
    if name == "FPS":
        return _film.current().fps
    if name == "OUT":
        return _film.current().out
    raise AttributeError(name)


def _fps():
    return _film.current().fps


@dataclass(frozen=True)
class Shot:
    id: str
    line: dict
    start: int
    stop: int
    stage: str
    camera: tuple
    size: str
    action: str
    drift: int
    dialogue: bool

    @property
    def duration(self):
        return (self.stop - self.start) / _fps()


class Registry:
    def __init__(self, timeline):
        self.lines = {line["id"]: line for line in timeline["lines"]}
        self.line_order = list(self.lines)
        self.total = timeline["total"]
        self.real = timeline["mode"] == "real"
        self.shots = []
        self.starts = []

    def cut(self, lid, beats, *, min_seconds=2, cues=None):
        """Divide the line among its authored beats, including the following pause.
        cues: [(phrase, fallback_fraction[, offset_s]), ...] — one per cut after the first."""
        FPS = _fps()
        line = self.lines[lid]
        following = self.line_order[self.line_order.index(lid) + 1:]
        stop = round((self.lines[following[0]]["t0"] if following else self.total) * FPS)
        start = round(line["t0"] * FPS) if self.shots else 0
        count = max(math.ceil((stop - start) / (5 * FPS)), min(len(beats), (stop - start) // round(min_seconds * FPS)))
        boundaries = None
        if cues is not None:
            words = line["words"]
            cursor = 0
            boundaries = [start]
            for phrase, fallback, *offset in cues:
                phrase = phrase.split() if phrase else None
                tokens = [word.lower().strip(".,!?…") for _, _, word in words]
                match = next((i for i in range(cursor, len(tokens))
                              if phrase and tokens[i:i+len(phrase)] == phrase), None)
                target = start + round((stop-start)*fallback)
                if match is not None:
                    target = math.ceil((words[match][0] + (offset[0] if offset else 0))*FPS)
                    cursor = match if offset and offset[0] < 0 else match + len(phrase)
                boundaries.append(min(stop-1, max(boundaries[-1]+1, target)))
            boundaries.append(stop)
            count = len(beats)
            if self.real:
                minimum = min(round(min_seconds * FPS), (stop - start) // count)
                minimums = [minimum] * count
                if sum(minimums) > stop - start:
                    raise ValueError(f"Not enough time for the authored cuts in {lid}")
                for index in range(1, count):
                    earliest = max(boundaries[index - 1] + minimums[index - 1],
                                   stop - (count - index) * 5 * FPS)
                    latest = min(stop - sum(minimums[index:]),
                                 boundaries[index - 1] + 5 * FPS)
                    boundaries[index] = min(latest, max(earliest, boundaries[index]))
            if len(boundaries) != count+1:
                raise ValueError(f"Cue count for {lid}")
        if count != len(beats) and not (line["who"] and len(beats) == 1):
            beats = tuple(beats[min(i, len(beats) - 1)] for i in range(count))
        count = len(beats)
        for index, (stage, camera, size, action, dialogue) in enumerate(beats):
            a = start + round((stop - start) * index / count)
            b = start + round((stop - start) * (index + 1) / count)
            if boundaries is not None:
                a, b = boundaries[index:index+2]
            if self.shots and a != self.shots[-1].stop:
                raise ValueError(f"Gap or overlap before {lid}")
            self.starts.append(a)
            self.shots.append(Shot(f"{lid}_{index + 1:02}", line, a, b, stage,
                                   camera, size, action, (-1) ** index, dialogue))

    def lock_picture(self):
        """Meet cut minimums while holding spoken dialogue on its speaker."""
        FPS = _fps()
        cuts = self.shots
        bounds = [s.start for s in cuts] + [cuts[-1].stop]
        min_frames = [36 if s.line["who"] and not s.dialogue else 48 for s in cuts]
        latest = [bounds[-1]] * len(bounds)
        for i in range(len(cuts) - 1, -1, -1):
            latest[i] = latest[i + 1] - min_frames[i]
            if cuts[i].dialogue:
                latest[i] = min(latest[i], round(cuts[i].line["t0"] * FPS))
        for i, shot in enumerate(cuts):
            earliest = bounds[i] + min_frames[i]
            if shot.dialogue:
                earliest = max(earliest, math.ceil((shot.line["t1"] - .05) * FPS))
            if earliest > latest[i + 1]:
                raise ValueError(f"Cannot protect dialogue timing around {shot.id}")
            bounds[i + 1] = max(earliest, min(bounds[i + 1], latest[i + 1]))
        self.starts = bounds[:-1]
        self.shots = [replace(s, start=a, stop=b) for s, a, b in zip(cuts, bounds, bounds[1:])]

    def at(self, frame):
        index = bisect_right(self.starts, frame) - 1
        if index < 0 or frame >= self.shots[-1].stop:
            raise IndexError(frame)
        return self.shots[index]


def modules():
    """(cast, sets, shots) film modules, imported in this order (cast first: it may set up sys.path)."""
    f = _film.current()
    return f.module("cast"), f.module("sets"), f.module("shots")


@lru_cache(maxsize=1)
def registry():
    path = _film.current().out / "global.json"
    if not path.exists():
        raise SystemExit(f"{path} is missing: run `fk <film> timeline fake` (draft) or `timeline real` (after the voices) first")
    _, _, shots = modules()
    result = Registry(json.loads(path.read_text()))
    shots.register(result)
    if result.real:
        result.lock_picture()
    return result


@lru_cache(maxsize=1)
def envelopes():
    path = _film.current().out / "env.json"
    return json.loads(path.read_text()) if path.exists() else {}


def speaking(shot, t):
    """Mouth opening 0..1 for the shot's speaker at time t (VO envelope, else a fake flap)."""
    import ifnlib as I
    line = shot.line
    if not line["who"] or not line["t0"] <= t < line["t1"]:
        return 0
    index = int((t - line["t0"]) * _fps())
    envelope = envelopes().get(line["id"])
    if envelope is not None:
        return I.clamp((envelope[min(index, len(envelope) - 1)] - .1) * 1.6)
    return .18 + .65 * abs(math.sin(index * .64))


@lru_cache(maxsize=36)
def background(stage, size, zoom):
    from PIL import ImageFilter
    import camera as CM
    _, S, _ = modules()
    image = S.bake(stage)
    blur = CM.depth_blur(size) / zoom
    if blur > .3:
        image = image.filter(ImageFilter.GaussianBlur(blur))
    data = bytearray(image.tobytes("raw", "BGRX"))
    return cairo.ImageSurface.create_for_data(data, cairo.FORMAT_RGB24, image.width, image.height)


def _aligned_visible(line, t):
    word_count = len(line["text"].split())
    # The aligner sometimes emits a second transcript after the spoken line: use the first occurrence of each
    # consecutive script word.
    aligned = []
    script = [word.casefold().strip(".,!?…") for word in line["text"].split()]
    for start, end, word in line["words"]:
        if len(aligned) == word_count:
            break
        if word.casefold().strip(".,!?…") == script[len(aligned)]:
            aligned.append(start)
    if len(aligned) == word_count:
        visible = sum(start <= t + .10 for start in aligned)
    else:
        spoken = sum(start <= t + .06 for start, _, _ in line["words"])
        visible = math.ceil(spoken / max(1, len(line["words"])) * word_count)
    if t >= line["t1"] - .25:
        visible = word_count
    return visible, word_count


def _bubble_size():
    """(text px, max line px) of speech bubbles: film.toml [render] bubble_size, default 40."""
    n = _film.current().cfg["render"].get("bubble_size", 40)
    return n, round(475 * n / 40)


def _bubble_half():
    """Half width of the widest bubble + margin: 310 px at the default size 40 (older films stay pixel-equal)."""
    n, w = _bubble_size()
    return 310 if n == 40 else round(w / 2 + .65 * n + 24)


def _bubble_box(c, text, size=None, maxw=None):
    """(w, h) of ifnlib.bubble for this text (same wrapping)."""
    if size is None: size, maxw = _bubble_size()
    import cairo
    import ifnlib as I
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
    return bw, bh


def _bubble_clear(c, text, px, py, prad, side, pinned, others, W, H, face=False):
    """Bubble centre that keeps the bubble off every other head on screen (render.bubble_avoid): lift it above the
    heads it would cover, else (when the side is not pinned by bubble_left/right) take the other side, else push it
    outward. Returns (bx, by, side)."""
    import ifnlib as I
    bw, bh = _bubble_box(c, text)
    pad, half = 18, _bubble_half()

    me = [(px, py, prad)]
    top_lim = 100 if bh < 160 else bh / 2 + 20
    M = 1.3                                             # head circle + hair / buns margin (owner round 4)

    def over(bx, by, heads):
        """heads whose circle (×M, +pad) the bubble box touches."""
        x0, x1, y0, y1 = bx - bw / 2 - pad, bx + bw / 2 + pad, by - bh / 2 - pad, by + bh / 2 + pad
        return sum(1 for hx, hy, r in heads
                   if (I.clamp(hx, x0, x1) - hx) ** 2 + (I.clamp(hy, y0, y1) - hy) ** 2 < (r * M) ** 2)

    def place(sd, push=0.):
        if sd == 0:                                     # straight above the speaker's own head
            bx = I.clamp(px, half, W - half)
            by = I.clamp(py - prad * M - bh / 2 - pad - (3 if face else 0), top_lim, H - 110)
            return bx, by
        bx = I.clamp(px + sd * (prad + half + 5 + push), half, W - half)
        by = I.clamp(py - 200, top_lim, H - 110)
        if over(bx, by, list(others) + me):
            # lift above the covered heads (and the speaker's own head)
            tops = [hy - r * M for hx, hy, r in list(others) + me
                    if bx - bw / 2 - pad < hx + r * M and hx - r * M < bx + bw / 2 + pad]
            if tops:
                by = I.clamp(min(by, min(tops) - bh / 2 - pad), top_lim, H - 110)
        return bx, by

    def above_other(bx, by):                            # bubble sitting right above someone else's head
        return sum(1 for hx, hy, r in others
                   if abs(hx - bx) < bw / 2 + r * .6 and by < hy and hy - by < bh / 2 + 3.2 * r)

    sides = [side] if pinned else [side, -side, 0]
    best = None
    for push in (0., 160., 320.):
        for sd in sides:
            bx, by = place(sd, push)
            tail = math.hypot(I.clamp(px, bx - bw / 2, bx + bw / 2) - px, I.clamp(py, by - bh / 2, by + bh / 2) - py)
            score = (100 * over(bx, by, others) + 30 * over(bx, by, me) + 8 * above_other(bx, by)
                     + tail / 120 + (5 if face and sd == -side else 1.5) * (sd != side) + .5 * (push > 0))
            if best is None or score < best[0]:
                best = (score, bx, by, sd or side)
    return best[1], best[2], best[3]


_BUBBLE_REF = {}


def _shot_camera(shot, frame):
    import camera as CM
    _, _, shots = modules()
    FPS = _fps()
    u = (frame - shot.start) / FPS
    cx, cy, zoom = shot.camera
    camera = CM.push(CM.cam(cx, cy, zoom), u, shot.duration, .03)
    camera["cx"] += 60 * shot.drift * u / zoom
    move = getattr(shots, "move", None)
    if move:
        camera = move(camera, shot, u)
    return CM.clamp_cam(camera)


def _bubble_ref(shot, c, side, pinned):
    """(side, dx, dy) of the bubble centre from the speaker's head, decided on ONE reference frame of the shot (mid
    dialogue) so every frame / worker agrees: off every other head (lifted above them, else other side, else pushed)."""
    key = shot.id
    if key in _BUBBLE_REF:
        return _BUBBLE_REF[key]
    import camera as CM
    import ifnlib as I
    _, _, shots = modules()
    FPS = _fps()
    line = shot.line
    f0 = max(shot.start, math.ceil(line["t0"] * FPS))
    f1 = min(shot.stop - 1, math.floor(line["t1"] * FPS))
    f = (f0 + max(f0, f1)) // 2
    camera = _shot_camera(shot, f)
    try:
        import motionqa as MQ
    except ImportError:
        MQ = None
    saved = MQ._rec if MQ is not None else None
    if MQ is not None:
        MQ._rec = None                                   # this scratch render must not enter the QA records
    drawn = []                                           # every draw_char head (extras too, not only rigs{})
    orig_dc = I.draw_char

    def _dc(*a, **kw):
        rig = orig_dc(*a, **kw)
        if isinstance(rig, dict) and rig.get("head"):
            drawn.append(rig["head"])
        return rig
    I.draw_char = _dc
    try:
        surface = I.surf(240, 135)
        surface.set_device_scale(.125, .125)
        sc = cairo.Context(surface)
        sc.save(); CM.apply(sc, camera)
        rigs = {}
        shots.play(sc, shot, (f - shot.start) / FPS, f / FPS, rigs)
        sc.restore()
    finally:
        I.draw_char = orig_dc
        if MQ is not None:
            MQ._rec = saved
    if line["who"] not in rigs:
        _BUBBLE_REF[key] = None
        return None
    hx, hy, radius = rigs[line["who"]]["head"]
    face = bool(not pinned and _film.current().cfg["render"].get("bubble_face") and rigs[line["who"]].get("d"))
    if face:
        side = 1 if rigs[line["who"]]["d"] > 0 else -1       # the bubble hangs in front of the face, not behind the head
    px, py = CM.world_to_screen(camera, hx, hy)
    rx, _ = CM.world_to_screen(camera, hx + radius, hy)
    others = []
    mine = rigs[line["who"]]["head"]
    heads = [rig["head"] for who, rig in rigs.items() if who != line["who"] and isinstance(rig, dict) and rig.get("head")]
    heads += [h_ for h_ in drawn if math.dist(h_[:2], mine[:2]) > .5 * mine[2] and h_ not in heads]
    for ox, oy, orad in heads:
        sx, sy = CM.world_to_screen(camera, ox, oy)
        sr = abs(CM.world_to_screen(camera, ox + orad, oy)[0] - sx)
        if -200 < sx < W + 200 and -200 < sy < H + 200:
            others.append((sx, sy, sr))
    bx, by, sd = _bubble_clear(c, line["text"], px, py, abs(rx - px), side, pinned, others, W, H, face)
    _BUBBLE_REF[key] = (sd, bx - px, by - py)
    return _BUBBLE_REF[key]


def render_frame(frame, shot=None, *, qa_preview=False):
    """One frame as a PIL RGB image (qa_preview: quarter size, same 1920×1080 geometry for QA hooks)."""
    import camera as CM
    import ifnlib as I
    _, _, shots = modules()
    FPS = _fps()
    shot = shot or registry().at(frame)
    u = (frame - shot.start) / FPS
    t = frame / FPS
    cx, cy, zoom = shot.camera
    camera = CM.push(CM.cam(cx, cy, zoom), u, shot.duration, .03)
    camera["cx"] += 60 * shot.drift * u / zoom
    move = getattr(shots, "move", None)
    if move:
        camera = move(camera, shot, u)
    camera = CM.clamp_cam(camera)
    rigs = {}
    scale = .25 if qa_preview else 1
    surface = I.surf(round(W * scale), round(H * scale))
    surface.set_device_scale(scale, scale)
    c = cairo.Context(surface)
    c.save()
    CM.apply(c, camera)
    c.set_source_surface(background(shot.stage, shot.size, zoom))
    c.paint()
    shots.play(c, shot, u, t, rigs)
    c.restore()
    over = getattr(shots, "overlay", None)
    if over:
        over(c, shot, u, t, camera)
    line = shot.line
    if shot.dialogue and line["who"] in rigs and line["t0"] <= t:
        visible, _ = _aligned_visible(line, t)
        if visible:
            hx, hy, radius = rigs[line["who"]]["head"]
            px, py = CM.world_to_screen(camera, hx, hy)
            rx, _ = CM.world_to_screen(camera, hx + radius, hy)
            rcfg = _film.current().cfg["render"]
            right, left = rcfg["bubble_right"], rcfg.get("bubble_left", [])
            side = -1 if shot.id in left else 1 if shot.id in right or px <= W * .5 else -1
            half = _bubble_half()
            bx = I.clamp(px + side * (abs(rx - px) + half + 5), half, W - half)
            by = I.clamp(py - 200, 100, H - 110)
            if rcfg.get("bubble_avoid"):
                ref = _bubble_ref(shot, c, side, shot.id in left or shot.id in right)
                if ref is not None:                  # decided once per shot (no flips): offsets from the speaker's head
                    side, dbx, dby = ref
                    bx = I.clamp(px + dbx, half, W - half)
                    by = I.clamp(py + dby, 100, H - 110)
            tip = (px + side * abs(rx - px) * .84, py + 12)
            if rcfg.get("bubble_face"):              # on the hair under a bubble that hangs above the head, else on the cheek
                r_ = abs(rx - px)
                above = abs(bx - px) < .9 * r_ + 110
                tip = (px + side * .35 * r_, py - 1.12 * r_) if above else (px + side * .92 * r_, py + .62 * r_)
            I.bubble(c, line["text"], visible, bx, by, tip,
                     (t - max(line["t0"], shot.start / FPS)) * FPS, *_bubble_size())
            tag = getattr(shots, "LANG", {}).get(line["id"])
            if tag:
                shots.lang_tag(c, tag, bx, by)
    return I.to_pil(surface).convert("RGB")
