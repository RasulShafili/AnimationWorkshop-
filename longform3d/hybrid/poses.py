import sys, math
sys.path.insert(0, "/home/rasul/Desktop/Animations/longform25/ifn")
import ifnlib as I, acting as A
REST = {"l": (-.125, -.40), "r": (.125, -.40)}
def stand(d=1, yaw=.0, **kw): return A._base(d, yaw, reach=dict(REST), **kw)
def lerp(a, b, k):
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool): return a + (b - a) * k
    if isinstance(a, tuple) and isinstance(b, tuple) and len(a) == len(b): return tuple(lerp(x, y, k) for x, y in zip(a, b))
    if isinstance(a, dict) and isinstance(b, dict):
        return {key: (lerp(a[key], b[key], k) if key in a and key in b else (a.get(key) if k < .5 else b.get(key)))
                for key in set(a) | set(b) if (key in a and key in b) or (key in a and k < .5) or (key in b and k >= .5)}
    return a if k < .5 else b
def blend(a, b, k):
    k = I.ease(k)
    if k <= 0: return dict(a)
    if k >= 1: return dict(b)
    return lerp(a, b, k)
