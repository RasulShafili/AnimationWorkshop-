#!/bin/bash
# New film on the shared filmkit pipeline (2026-12-17):   pipeline/newfilm.sh <name>
#   creates longform25/<name>/ with film.toml, lines.py, cast.py, sets.py, shots.py, audio_cfg.py, motionqa_cfg.py,
#   NOTES.md — no engine copies. Then: longform25/pipeline/fk longform25/<name> timeline fake → render --fake-ok → qa.
# Legacy (old 2.5D films only):  pipeline/newfilm.sh <from_project> <new_project>  copies that film's engine.
set -e; cd "$(dirname "$0")/.."
if [ $# -eq 2 ]; then
  F=$1; N=$2; mkdir -p $N/out
  echo "legacy engine copy (prefer the filmkit skeleton: pipeline/newfilm.sh <name>)"
  for f in rlib core show shlib tpl props cast sets timeline audio assemble strips strips2 crop package thumb teaser fsets rsets zsets ssets fcast rcast rshlib slib beasts; do
    [ -f $F/$f.py ] && { [ -f $N/$f.py ] && echo "keep $N/$f.py" || cp $F/$f.py $N/; }; done
  sed -i "s#/longform25/$F#/longform25/$N#g" $N/*.py; echo "engine copied $F → $N"; exit 0
fi
[ $# -eq 1 ] || { echo "usage: pipeline/newfilm.sh <name>"; exit 1; }
N=$1
[[ "$N" =~ ^[a-z][a-z0-9_]*$ ]] || { echo "name: lowercase letters, digits, _"; exit 1; }
[ -e "$N" ] && { echo "longform25/$N exists — not touching it"; exit 1; }
mkdir -p "$N/out" "$N/vo16"

cat > "$N/film.toml" <<EOF
# filmkit config — run: longform25/pipeline/fk longform25/$N <timeline|render|audio|assemble|qa|all>
title = "What If You ...?"
fps = 30

[modules]
lines = "lines.py"
cast = "cast"
sets = "sets"
shots = "shots"            # split by chapter later if it grows: shots.py imports shots_c01.py ...
audio = "audio_cfg"
short = ""                 # Shorts are parked (memory/no-shorts.md)
qa_cfg = "motionqa_cfg"

[timeline]
lead_in = 1.0              # seconds of picture before the first line (cold-open hook)
gap = 0.18
long_gap = 0.36
long_gap_after = []        # line ids followed by a longer breath
dialogue_hold = 1.75
vo_dir = "vo16"

[render]
bubble_right = []          # shot ids whose bubble must sit right of the speaker (avoid: motionqa BUBBLE_FLIP)
key_samples = 5            # qa_preview frames per shot in the incremental-render key
workers = 4

[audio]
sfx_dir = "../../sfx_library/$N"
loudness = -14
score = []                 # { first = "c02_n5", last = "c02_n6", notes = [67, 72, 76, 0, 74] }  (0 = rest)
EOF

cat > "$N/lines.py" <<'EOF'
"""Script: (chapter, line id, speaker or "N" for narration, text). Line ids are the VO file names in vo16/."""
L = [
    ("c01", "c01_n1", "N", "What if you woke up one morning and nobody could see you?"),
    ("c01", "c01_h1", "HERO", "Hello? Can anyone hear me?"),
]
EOF

cat > "$N/cast.py" <<'EOF'
"""Cast on the closed IFNation rig (ifnlib). HERO always wears the house blue; nobody else wears blue.
For the full rig with tailored extras (glasses, jerseys, coats) extend the luck cast like hidden/hd_cast.py."""
import ifnlib as I

PPM = 365 / 1.45                       # px per metre (same world scale as every film)
M = lambda m: round(m * PPM)

CAST = {                               # hair: None, "curly", "cap", "bun", "buns", "long"
    "HERO": I.Ch("HERO", "2879dc", hair="curly", hair_col="583727"),
    "FRIEND": I.Ch("FRIEND", "3fae6a", hair="cap", hair_col="2b1d14"),
}
HEIGHT = {"HERO": M(1.76), "FRIEND": M(1.74)}


def draw(c, who, x, floor, pose=None, t=0., scale=1.):
    """Draw at floor point (x, floor); returns the rig dict (head, hands, collar, ankles) for rigs[who]."""
    return I.draw_char(c, CAST[who], x, floor, HEIGHT[who] * scale, pose or {}, t)
EOF

cat > "$N/sets.py" <<'EOF'
"""Sets: bake(stage) → PIL image of the 2400×1350 world (floor y = sets_kit.FLOOR). Bright, clean, never empty."""
from functools import lru_cache

import cairo
import ifnlib as I
import sets_kit as K

STAGES = {}


def stage(name):
    def wrap(fn):
        STAGES[name] = fn
        return fn
    return wrap


@stage("room")
def room(c):
    K.room(c, "f3e3c8", "e9cfa8")
    K.window(c, 1500, 260, 420, 360, "day")
    K.door(c, 420)


@lru_cache(maxsize=40)
def bake(name):
    surface = I.surf(K.W, K.H)
    STAGES[name](cairo.Context(surface))
    return I.to_pil(surface).convert("RGB")
EOF

cat > "$N/shots.py" <<'EOF'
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
EOF

cat > "$N/audio_cfg.py" <<'EOF'
"""Sound data for filmkit audio. Recordings: sfx_library/<film>/<category>/*.wav|mp3 (real-sfx skill, CC0)."""
CUES = {            # action: [(category, fraction of shot, [seconds]), ...]
    "hero_wakes": [("whoosh", .1, .6)],
}
BED = {             # stage: (ambience category, ...)
    "room": ("roomtone",),          # roomtone is synthesised, needs no file
}
BED_FILE = {}
EOF

cat > "$N/motionqa_cfg.py" <<'EOF'
"""Motion QA config (read only by motionqa_run via `fk <film> qa`). Keys: cartoon-longform SKILL "Motion QA (auto)"."""
import cast as _C

LEADS = set(_C.HEIGHT)
HERO_COL = tuple(_C.CAST["HERO"].top)
PROPS = {}           # {"shots.phone": {}, "shots.badge": {"wear": True}}
AIR_ACTIONS = set()  # actions where people legitimately leave the floor
WAIVE = {}           # {"CHECK": {action or shot id}}  — comment why
EOF

cat > "$N/NOTES.md" <<EOF
# $N — NOTES

Built on the shared filmkit pipeline (longform25/pipeline/filmkit, SKILL cartoon-longform "filmkit").
Film folder holds only: film.toml, lines.py, cast.py, sets.py, shots.py, audio_cfg.py, motionqa_cfg.py, vo16/, out/.

## Commands
    FK=longform25/pipeline/fk; F=longform25/$N
    \$FK \$F timeline fake            # draft timing before voices
    \$FK \$F render --fake-ok         # draft frames (incremental: only changed shots, out/changed.txt)
    \$FK \$F timeline real            # after vo16/<line id>.wav exist
    \$FK \$F render && \$FK \$F qa --changed && \$FK \$F audio && \$FK \$F assemble   # or: \$FK \$F all

## Facts / design choices

## Bugs found
EOF
echo "film skeleton: longform25/$N  (next: pipeline/fk longform25/$N timeline fake)"
