"""Line-locked picture beats. beat = (stage, (cam_x, cam_y, zoom), size, action, dialogue).
register(r): r.cut(line_id, [beats...], cues=[(phrase, fallback_fraction), ...]) — cues pick the cut words.
play(): one painter per stage draws its people by time; walking must travel (walk_dx), never walk in place."""
import ifnlib as I
import sets_kit as K
from filmkit.core import FPS, speaking  # noqa: F401  (speaking(shot, t) → mouth 0..1)

import cast as CA

F = K.FLOOR


def beat(stage, x, y, z, act, size="full", dlg=False):
    return stage, (x, y, z), size, act, dlg


def register(r):
    r.cut("c01_n1", [beat("room", 1200, 675, 1.0, "hero_wakes", "wide")])
    r.cut("c01_h1", [beat("room", 1150, 760, 1.6, "hero_calls", "medium", True)])


def walk_dx(t, u, h, speed=.9, d=1, run=False):
    """Foot-locked distance walked since the shot started (signed by facing)."""
    g = I.run if run else I.walk
    return h * (g(t, speed, facing=d)["travel"] - g(t - u, speed, facing=d)["travel"])


def mouth(shot, t, who):
    return speaking(shot, t) if shot.dialogue and shot.line["who"] == who else 0


def room(c, shot, u, t, rigs):
    rigs["HERO"] = CA.draw(c, "HERO", 1100, F, {"mouth": mouth(shot, t, "HERO")}, t)
    rigs["FRIEND"] = CA.draw(c, "FRIEND", 1500, F, {"face": -.6}, t)


LOC = {"room": room}


def play(c, shot, u, t, rigs):
    LOC[shot.stage](c, shot, u, t, rigs)


def overlay(c, shot, u, t, camera):
    """Screen-space extras after the camera (screens, flashbacks). No captions or title cards."""


def move(cam, shot, u):
    """Camera tweaks per action (shake, follow). The base push-in + drift is automatic."""
    return cam
