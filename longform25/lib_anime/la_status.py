"""la_status — which library items passed the visual review. The four find() functions and the indexes read it.
approved = looked at in pictures, fine | weak = usable, read the note | broken = find() never returns it | unreviewed = added later, nobody looked.
python3 la_status.py                                   counts, and everything that is not plainly approved
python3 la_status.py set move NAME weak "why"          change one entry (kinds: move pair fx object screen set cast)
After changing how an item LOOKS: render it (review_qa.py), look, then set it again."""
import json
import sys
from pathlib import Path

FILE = Path(__file__).resolve().parent / "la_status.json"
KINDS = ("move", "pair", "fx", "object", "screen", "set", "cast")
LEVELS = ("approved", "weak", "broken")
_t = json.loads(FILE.read_text()) if FILE.exists() else {}


def of(kind, name):
    """(status, note)"""
    e = _t.get(kind, {}).get(name)
    return ("unreviewed", "") if e is None else (e, "") if isinstance(e, str) else tuple(e)


def fields(kind, name):
    """what the indexes store: status, and the note if there is one"""
    s, n = of(kind, name)
    return dict(status=s, **({"status_note": n} if n else {}))


def keep(kinds, names):
    """find() results: broken out, weak and unreviewed after the approved ones, order kept. kinds = kind, or fn(name) -> kind"""
    k = kinds if callable(kinds) else lambda n: kinds
    s = [(of(k(n), n)[0], n) for n in names]
    return [n for q, n in s if q == "approved"] + [n for q, n in s if q not in ("approved", "broken")]


def put(kind, name, status, note=""):
    assert kind in KINDS and status in LEVELS, (kind, status)
    assert status == "approved" or note, "say why"
    _t.setdefault(kind, {})[name] = [status, note] if note else status


def save():
    FILE.write_text(json.dumps(_t, indent=0, ensure_ascii=False))


def registries():
    """every name that exists now, by kind"""
    sys.path[:0] = [str(FILE.parent), str(FILE.parent.parent / "ifn")]
    import la_acting as A, la_cast as K, la_fx as fx, la_fx_extra, la_moves as M, la_moves_extra, la_objects as ob, sets_lib as SL  # noqa: F401,E401
    return dict(move=list(M.MOVES), pair=list(A.PAIRS), fx=list(fx.REG), object=list(ob.REG), screen=list(ob.COMP), set=list(SL.NAMES), cast=list(K.NAMED))


if __name__ == "__main__":
    if sys.argv[1:2] == ["set"]:
        put(*sys.argv[2:6]); save()
    reg = registries()
    for k, names in reg.items():
        c = {}
        for n in names:
            c[of(k, n)[0]] = c.get(of(k, n)[0], 0) + 1
        gone = [n for n in _t.get(k, {}) if n not in names]
        print(k, c, f"| no longer in the code: {gone}" if gone else "")
    for k, names in reg.items():
        for n in names:
            s, note = of(k, n)
            if s != "approved" or note:
                print(f"  {k}:{n}  {s}  {note}")
