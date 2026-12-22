"""python3 nl_places_review.py hall:0,3 = only pictures 0 and 3 to /tmp/nlp_<place>.jpg (quick look after a change).
python3 nl_places_review.py [place ...]: assets/places_<place>.jpg (first picture big, then pairs) and the mark check. No name = all, one after another."""
import sys
import time
from pathlib import Path

from PIL import Image

import nl_places as P

F = (0, 0, 2400, 1350)


def m(k, n, mv="idle", who="BEN", t=.5, **q):
    return P.man(k, n, mv, who, t, **q)


def jobs(n):
    if n == "roofs":
        k, k2, k3 = "roofs:night", "roofs:night+clouds", "roofs:night+train"
        return [(k, F, dict(movers=[m(k, "ridge", "run", travel=False)], extra=dict(train=700))),
                (k, "church", dict(movers=[m(k, "fly", "glide", travel=False)], extra=dict(scroll=2600, speed=500, dark=.6))),
                (k2, F, dict(movers=[m(k2, "lie", "lie_back", sort=920)])),
                (k3, F, dict(movers=[m(k3, "fly", "glide", travel=False, sort=2000)])), (k3, "window", {}),
                ("roofs:dawn", F, dict(movers=[m("roofs:dawn", "fly", "fly_up", travel=False)], extra=dict(scroll=1500, train=None))),
                (k, F, dict(extra=dict(rise=420, scroll=300)))]
    if n == "street":
        k, d, r, w, v = "street:night", "street:day", "street:rain", "street:night+tower", "street:day+vane"
        return [(d, F, dict(on=("wind", "kite"), movers=[m(d, "hero", "walk", travel=False), m(d, "bench_l", "sofa", "GRANNY")], extra=dict(bag=True))),
                (k, F, dict(movers=[m(k, "hero")], extra=dict(dark=.35))),
                (r, F, dict(movers=[m(r, "hero"), m(r, "other", who="OMAR")], extra=dict(clock=(4, 20)))),
                ("street:dusk", "shop", dict(on=("wind",))), (v, "low", dict(extra=dict(bag=True))),
                (w, "clock", dict(extra=dict(clock=(1, 50)), movers=[m(w, "beside", "hover", sort=2000)])), (d + "+tower", F, {}),
                ("street:dusk+sill", F, {}), ("street:rain+sill", "plate", {})]
    import nl_places_jobs as J
    return J.jobs(n, m, F)


def review(n):
    n, _, pick = n.partition(":")
    js = jobs(n)
    if pick:
        js = [js[int(i)] for i in pick.split(",")]
    w = 800
    out = Image.new("RGB", (1600, 900 + -(-(len(js) - 1) // 2) * 450))
    for i, (k, box, kw) in enumerate(js):
        t0 = time.time()
        im = P.picture(k, 1.2, box, width=w if i else 1600, **kw)
        out.paste(im, ((i - 1) % 2 * w, 900 + (i - 1) // 2 * 450) if i else (0, 0))
        print(f"{k:28} {time.time() - t0:.2f} s", flush=True)
    if pick:
        out.save(f"/tmp/nlp_{n}.jpg", quality=88)
        return
    out.save(Path(__file__).parent / "assets" / f"places_{n}.jpg", quality=88)
    key = P.S.parse(P.resolve(n))[0]
    print(n, "marks:", P.SL.check([key])[:5] if key.startswith("nl_") else "library set")


if __name__ == "__main__":
    for q in sys.argv[1:] or list(P.ALIAS):
        review(q)
