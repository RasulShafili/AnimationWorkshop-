"""Film context: reads <film>/film.toml, sets sys.path and legacy module aliases, holds paths.

Every other filmkit module reads the active film from `film.current()`. `load()` must run before core/registry use
(`python3 -m filmkit` does it). Config keys and defaults: see DEFAULTS below and the cartoon-longform SKILL "filmkit".
"""
import importlib
import os
import sys
import tomllib
from pathlib import Path

LONGFORM = Path(__file__).resolve().parents[2]          # .../longform25
WORKSHOP = LONGFORM.parent                               # .../Animations (for `import longform25.x`)
IFN = LONGFORM / "ifn"

DEFAULTS = {
    "title": "",
    "fps": 30,
    "modules": {"lines": "lines.py", "cast": "cast", "sets": "sets", "shots": "shots", "qa_cfg": "motionqa_cfg",
                "audio": "", "short": "", "aliases": {}},
    "timeline": {"lead_in": 1.0, "gap": .18, "long_gap": .36, "long_gap_after": [], "dialogue_hold": 1.75,
                 "vo_dir": "vo16", "whisper": "base.en"},
    "render": {"bubble_right": [], "bubble_left": [], "min_shot": 1.6, "min_narr_shot": 1.2, "key_samples": 5, "workers": 4,
               "quality": 90},
    "audio": {"sfx_dir": "", "loudness": -14, "score": []},
    "voice": {"engine": "kokoro", "speed": 1.0, "kokoro": {}, "eleven": {}},
    "short": {"lines": "short/lines.py", "vo_dir": "short/vo16", "min_s": 36, "max_s": 50},
}
_FILM = None


def _merge(base, extra):
    out = dict(base)
    for k, v in extra.items():
        out[k] = _merge(base[k], v) if isinstance(v, dict) and isinstance(base.get(k), dict) and k != "aliases" else v
    return out


class Film:
    def __init__(self, folder, out=None):
        self.dir = Path(folder).resolve()
        path = self.dir / "film.toml"
        if not path.exists():
            raise FileNotFoundError(f"{path} missing (make one with pipeline/newfilm.sh)")
        self.cfg = _merge(DEFAULTS, tomllib.loads(path.read_text()))
        self.fps = int(self.cfg["fps"])
        self.out = Path(out).resolve() if out else self.dir / "out"
        self.frames = self.out / "frames"
        self.mod = self.cfg["modules"]

    def module(self, key):
        """Import a film module named in [modules] (cast, sets, shots, audio, short, qa_cfg)."""
        name = self.mod.get(key)
        if not name:
            return None
        m = importlib.import_module(name)
        mine = self.dir / f"{name}.py"
        if mine.exists() and Path(m.__file__).resolve() != mine:       # another film's cast.py came first on sys.path
            raise ImportError(f"'{name}' was loaded from {m.__file__}, not from {self.dir.name}/: do not import other films")
        return m

    def has_module(self, key):
        name = self.mod.get(key)
        return bool(name) and (self.dir / f"{name}.py").exists()


def load(folder, out=None):
    """Activate a film: paths, aliases (legacy names such as hdcore → filmkit.core)."""
    global _FILM
    film = Film(folder, out)
    _FILM = film
    d = str(film.dir)
    # filmkit is imported already: drop the launcher dirs (cwd, pipeline/) so their files cannot shadow film modules.
    for p in {d, "", os.getcwd(), str(Path(__file__).resolve().parents[1])}:
        while p in sys.path:
            sys.path.remove(p)
    sys.path.insert(0, d)
    for p in (str(WORKSHOP), str(IFN)):
        if p not in sys.path:
            sys.path.append(p)
    from . import timeline
    timeline.bind(film)
    for legacy, target in film.mod.get("aliases", {}).items():
        sys.modules[legacy] = importlib.import_module(f"filmkit.{target}")
    return film


def current():
    if _FILM is None:
        raise RuntimeError("filmkit: no film loaded (filmkit.film.load(<film_dir>))")
    return _FILM
