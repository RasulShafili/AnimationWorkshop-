"""Shots module for films on lib_anime: loads every shots_cNN.py of the film (one file per chapter).

The film's shots.py is one line:   from filmkit.chapters import *          (register, play, overlay, move, AIR, WAIVE, NEW_TIME)
A chapter file has
    CUTS = [(line id, [beat, beat ...], [(cue words, fallback 0..1), ...]), ...]     one cue per cut after the first
    def c01_wakes(s): ...            one function per action, s = filmkit.lib.Scene
    AIR = {"c01_flies"}              actions with people off the floor on purpose        (motion QA)
    WAIVE = {"ELBOW": {"c01_x"}}     motion QA hits that are meant, with a comment why
    NEW_TIME = {"c02_n1_01"}         shots after a jump in time in the same set          (motion QA)
    PAN = {"c01_runs": (900, 0)}     camera travel over the shot by action: (dx, dy[, zoom factor at the end[, "ease"]]) in plate px
    def move(camera, shot, u)        optional camera changes;  def overlay(c, shot, u, t, camera)  optional screen drawing
A line without cuts, or an action without a function, is drawn as a loud placeholder, so a draft always renders.
"""
import importlib.util
import sys

from . import film as _film
from .lib import SL, Scene

__all__ = ["register", "play", "overlay", "move", "AIR", "WAIVE", "NEW_TIME"]
CH, AIR, WAIVE, NEW_TIME = [], set(), {}, set()


def beat(stage, camera, action, size="medium", dlg=False):
    """camera = framing name of the set ("wide", "medium", "close", see SL.framings) or (cx, cy, zoom)."""
    return stage, (SL.camera(stage, camera) if isinstance(camera, str) else camera), size, action, dlg


def _load():
    f = _film.current()
    for path in sorted(f.dir.glob("shots_c[0-9]*.py")):
        name = f"{f.dir.name}_{path.stem}"                      # own name per film: two films never share a chapter module
        spec = importlib.util.spec_from_file_location(name, path)
        m = importlib.util.module_from_spec(spec)
        m.beat = beat
        sys.modules[name] = m
        spec.loader.exec_module(m)
        CH.append(m)
        AIR.update(getattr(m, "AIR", ()))
        NEW_TIME.update(getattr(m, "NEW_TIME", ()))
        for k, v in getattr(m, "WAIVE", {}).items():
            WAIVE.setdefault(k, set()).update(v)


_load()


def register(r):
    cuts = {lid: (beats, cues[0] if cues else None) for m in CH for lid, beats, *cues in m.CUTS}
    unknown = set(cuts) - set(r.line_order)
    if unknown:
        raise SystemExit(f"cuts for lines that are not in lines.py: {' '.join(sorted(unknown))}")
    last = "living_room"
    for lid in r.line_order:
        beats, cues = cuts.get(lid, ([beat(last, "medium", f"todo_{lid}")], None))
        if len(beats) > 1 and cues is None:
            raise SystemExit(f"{lid} has {len(beats)} beats: give {len(beats) - 1} cues [(words, fallback), ...]")
        r.cut(lid, beats, cues=cues if len(beats) > 1 else None, min_seconds=1.2)
        last = beats[-1][0]


def _find(name):
    return next((fn for m in CH if (fn := getattr(m, name, None))), None)


def play(c, shot, u, t, rigs):
    fn = _find(shot.action)
    s = Scene(c, shot, u, t, rigs)
    if fn:
        fn(s)
        s.flush()
        return
    c.set_source_rgb(.8, .1, .1)
    c.rectangle(500, 520, 1400, 220); c.fill()
    c.set_source_rgb(1, 1, 1); c.set_font_size(54)
    c.move_to(540, 610); c.show_text(f"TODO {shot.id}  {shot.action}")
    c.set_font_size(36)
    c.move_to(540, 690); c.show_text(shot.line["text"][:70])


def overlay(c, shot, u, t, camera):
    for m in CH:
        if hasattr(m, "overlay"):
            m.overlay(c, shot, u, t, camera)


def move(camera, shot, u):
    for m in CH:
        pan = getattr(m, "PAN", {}).get(shot.action)
        if pan:
            dx, dy, zoom, how = (*pan, *(1., "")[len(pan) - 2:])
            k = min(1., max(0., u / shot.duration))
            k = k * k * (3 - 2 * k) if how else k
            camera = dict(camera, cx=camera["cx"] + dx * k, cy=camera["cy"] + dy * k, z=camera["z"] * (1 + (zoom - 1) * k))
        if hasattr(m, "move"):
            camera = m.move(camera, shot, u)
    return camera
