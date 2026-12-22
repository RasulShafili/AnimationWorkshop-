"""Storyboard aliases, live layers and library plates for Last Place."""

from filmkit.lib import SL
import lp_world as LP
import lp_sets

import lp_places


def stage(key):
    """A filmkit stage must also work with SL.camera, SL.layers and walk_zone."""
    real,stop = LP.resolve(key)
    return real + ("+withstop" if stop else "")


def bake(key):
    key = key.replace("+withstop","+stop")
    real,stop = LP.resolve(key)
    if real.startswith("lp_") or stop:
        return LP.bake(key)
    return SL.bake(real)
