"""Key-art shots inside a filmkit film, mixed freely with library shots.

sets.py of the film:     bake(stage):  if stage == ka_filmkit.STAGE: return ka_filmkit.blank()
shots.py of the film:
    KS = KeyArt(HERE / "assets/keyart")
    @KS.shot("ben_talks")
    def _(k): k.cam(...); k.plate(...); k.put("ben_face_a", ..., who="BEN", blink=True, talk=True); k.grade("fire")
    r.cut("c01_b1", [KS.beat("ben_talks", dialogue=True)])          # in register(r)
    def play(c, shot, u, t, rigs):
        if KS.play(c, shot, u, t, rigs): return
        ... library shots as always

The core draws the speech bubble beside the head of who=<speaker of the line>. Put the art under <film>/assets/, then
filmkit's incremental render sees a changed picture."""
import gc
import sys
import zlib
from pathlib import Path

import cairo
import numpy as np

HERE = str(Path(__file__).resolve().parent)
if HERE not in sys.path:
    sys.path.append(HERE)

from ka_art import Art  # noqa: E402
from ka_engine import H, W, K  # noqa: E402

STAGE = "keyart"


def blank():
    from PIL import Image
    return Image.new("RGB", (2400, 1350), (12, 10, 18))


class KeyArt:
    def __init__(self, folder, cache=None, budget=4):
        self.art, self.shots, self.notes = Art(folder, cache), {}, {}
        self._last, self._seen, self.budget = None, 0, budget
        self._frame = (None, None)

    def shot(self, name):
        def add(fn):
            if name in self.shots:
                raise ValueError(f"two key-art shots are called {name}")
            self.shots[name] = fn
            return fn
        return add

    def beat(self, action, dialogue=False, size="wide"):
        if action not in self.shots:
            raise KeyError(f"no key-art shot {action}")
        return (STAGE, (1200, 675, .8), size, action, dialogue)

    def frame(self, action, u, dur, t, scale=1., line=None, env=None, sid=""):
        """One finished frame → (uint8 RGB, K)."""
        words = line["words"] if line and line.get("who") else ()
        k = K(self.art, u, dur, t, scale, seed=zlib.crc32((sid or action).encode()) % 997, words=words, env=env)
        if words:
            k.speaker, k.words_t0 = line["who"], line["t0"]
        self.shots[action](k)
        im = k.finish()
        for n in k.notes:
            self.notes.setdefault(sid or action, set()).add(n)
        return im, k

    def play(self, c, shot, u, t, rigs):
        """Draw the shot if it is a key-art shot; returns False for every other action."""
        if shot.action not in self.shots:
            return False
        if self._last != shot.id:                              # memory: pictures of older shots leave
            self._last, self._seen = shot.id, self._seen + 1
            if self._seen % self.budget == 0:
                self.art.clear()
                gc.collect()
        from filmkit import core
        s = c.get_target().get_device_scale()[0]
        im, k = self.frame(shot.action, u, shot.duration, t, s, shot.line if shot.dialogue else None,
                           core.envelopes().get(shot.line["id"]), shot.id)
        h, w = im.shape[:2]
        buf = np.empty((h, w, 4), np.uint8)
        buf[..., :3], buf[..., 3] = im[..., ::-1], 255
        sf = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_RGB24, w, h)
        sf.set_device_scale(w / W, h / H)
        c.save()
        c.identity_matrix()
        c.set_source_surface(sf)
        c.get_source().set_filter(cairo.FILTER_NEAREST)
        c.paint()
        c.restore()
        c.get_target().flush()
        z = c.user_to_device_distance(1, 0)
        z = (z[0] ** 2 + z[1] ** 2) ** .5
        for who, (x, y, r) in k.heads.items():
            rigs[who] = {"head": (*c.device_to_user(x, y), r / z)}
        return True

    def check(self, film_frames=5, durations=None, dur=3.):
        """Notes of every shot on a few small frames: {shot: {problem, …}} — empty = nothing found."""
        self.notes = {}
        for name in self.shots:
            for i in range(film_frames):
                D = (durations or {}).get(name, dur)
                self.frame(name, D * i / film_frames, D, 10 + i, .25)
        return self.notes
