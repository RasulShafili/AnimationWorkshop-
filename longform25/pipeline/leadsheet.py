"""Lead's look at shots by id, any action names, no frame keys touched. python3 longform25/pipeline/leadsheet.py longform25/<film> OUT.jpg <id prefix>... [-n frames per shot=2] [-c columns=6] [-w width=400] [-p processes=2]"""
import sys, os, argparse
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
from PIL import Image, ImageDraw
a = argparse.ArgumentParser(); a.add_argument("film"); a.add_argument("out"); a.add_argument("want", nargs="+")
for k, d in (("-n", 2), ("-c", 6), ("-w", 400), ("-p", 2)): a.add_argument(k, type=int, default=d)
A = a.parse_args()
from filmkit import film, core
film.load(os.path.abspath(A.film)); H = A.w * 9 // 16


def job(f):
    try: return core.render_frame(f).convert("RGB").resize((A.w, H))
    except Exception as e:
        im = Image.new("RGB", (A.w, H), "red"); ImageDraw.Draw(im).text((5, 40), repr(e)[:200], fill="white"); return im


if __name__ == "__main__":
    from multiprocessing import get_context
    from concurrent.futures import ProcessPoolExecutor
    sh = [s for s in core.registry().shots if any(s.id.startswith(w) for w in A.want)]
    ks = [.5] if A.n == 1 else [.1 + .82 * i / (A.n - 1) for i in range(A.n)]
    js = [(s, int(s.start + k * (s.duration * 30 - 1))) for s in sh for k in ks]
    with ProcessPoolExecutor(A.p, mp_context=get_context("fork")) as ex: ims = list(ex.map(job, [f for _, f in js]))
    rows = -(-len(ims) // A.c); o = Image.new("RGB", (A.c * A.w, rows * (H + 15)), "white"); d = ImageDraw.Draw(o)
    for i, (im, (s, f)) in enumerate(zip(ims, js)):
        x, y = i % A.c * A.w, i // A.c * (H + 15); o.paste(im, (x, y + 15)); d.text((x + 3, y + 2), f"{s.id} {s.duration:.1f}s", fill="black")
    o.save(A.out, quality=85); print(len(sh), "shots", o.size)
