"""Fast motion QA (same runner, same checks, same frames): python3 tools_c1/qa.py c01 c02_n1 ...
Paint-only code that never reaches the rig records is skipped: fire/smoke/trail painters, hair strands, plates."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(HERE.parent / "pipeline"))
from filmkit import film, qa
film.load(HERE)
from filmkit import core
core.modules()
import rz_fx as F, rz_cast as K, rz_kit as KT, sets as S
import cairo
nop = lambda *a, **k: None
for n in ("flame", "smoke", "tornado", "trail", "star", "dot", "halo", "ground_fire", "ice", "berries"):
    setattr(F, n, nop)
K.B._draw_hair = nop
KT.halo = nop
_blank = cairo.ImageSurface(cairo.FORMAT_RGB24, 8, 8)
core.background = lambda *a: _blank
core.background.cache_info = lambda: type("I", (), dict(currsize=0))
core.background.cache_clear = nop
S.surface = lambda *a, **k: None; S.surface.cache_clear = nop
KT._sprite = None; KT.spr = nop
qa.main(["--shots", *sys.argv[1:], "--workers", "1", "--out", str(HERE / "out/c1/qa")])
