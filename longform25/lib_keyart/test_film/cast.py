"""Library people for the normal shots; key-art people live in assets/keyart/art.toml."""
import sys
from pathlib import Path
LF = Path(__file__).resolve().parents[2]
for p in ("lib_anime", "ifn", "lib_keyart"):
    if str(LF / p) not in sys.path:
        sys.path.append(str(LF / p))
