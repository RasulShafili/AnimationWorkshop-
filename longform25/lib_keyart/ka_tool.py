"""Art tool: from a spec file to an image job for Codex, to checked and packed pictures.

  python3 ka_tool.py new    <art dir> [LEAD ...]     art.toml with a starter kit (sheet, talk, walk, emotions) per lead
  python3 ka_tool.py job    <art dir> [--retry]      job_1.txt … for Codex: sheets first, then one job per lead, plates
  python3 ka_tool.py check  <art dir>                every picture against its spec → check.txt, retry.txt, sheet.jpg
  python3 ka_tool.py mouth  <art dir> [base]         draw the mouth pictures m1 m2 m3 in code (needs mouth = [u, v, w, deg])
  python3 ka_tool.py pack   <art dir> <film art dir> keyed, cropped to lossless / high quality webp + art.toml, for the repo
  python3 ka_tool.py budget [minutes] [leads] [places]

art.toml:
  [style]  refs = ["ref/1.png"]  block = "…" (default: STYLE below)   mood = "night, orange fire light"
  [cast.BEN]  look = "light skin, messy dark brown spiky hair, …"
  [[image]]  name = "ben_talk"  kind = "cutout"  cast = ["BEN"]  shot = "waist up, three-quarter view, calm, mouth closed"
             crop = "b" (edges where the drawing may be cut: t b l r)  head = [u, v, r]  mouth = [u, v, w, degrees]
             sway = [[u0, v0, u1, v1, width, amp, hz], …]
  [[image]]  name = "ben_talk_half"  of = "ben_talk"  role = "half"  change = "eyes half closed"
  kind = sheet | cutout | plate.   role = half | closed | m1 | m2 | m3 (patches), or none = a pose of the same figure."""
import json
import sys
import tomllib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd

import ka_art as A

STYLE = """hand-drawn 2D TV anime, bold clean ink lines of even weight, two-tone cel shading with hard edges, flat saturated
colours, large expressive eyes, slightly large heads, no 3D render, no painterly blur, no photo texture, no gradients on skin."""
PATCH = ("half", "closed", "m1", "m2", "m3")
MOUTHS = {"m1": "mouth slightly open, relaxed, as in the middle of a word", "m2": "mouth clearly open, upper teeth and tongue visible, as in 'ah'",
          "m3": "mouth small and round, as in 'oh'"}
EYES = {"half": "both eyelids half closed (middle of a blink), brows unchanged", "closed": "both eyes fully closed (blink), brows unchanged"}
PER_JOB = 14


# ------------------------------------------------------------------ new
def new(d, leads):
    d.mkdir(parents=True, exist_ok=True)
    p = d / "art.toml"
    if p.exists():
        raise SystemExit(f"{p} exists")
    o = ['[style]', 'refs = []                      # pictures with the approved look, first one = the style',
         'mood = "neutral daylight, thin warm rim light"', '']
    for n in leads or ["HERO"]:
        o += [f'[cast.{n}]', 'look = "age, skin, hair, eyes, hoodie colour, trousers, shoes, one thing nobody else has"', '']
    for n in leads or ["HERO"]:
        b = n.lower()

        def img(name, shot, crop="", **kw):
            o.append(f'[[image]]\nname = "{b}_{name}"\nkind = "{kw.pop("kind", "cutout")}"\ncast = ["{n}"]\nshot = "{shot}"' + (f'\ncrop = "{crop}"' if crop else "")
                     + "".join(f"\n{k} = {json.dumps(v)}" for k, v in kw.items()) + "\n")

        def var(of, suffix, role=None, change=""):
            o.append(f'[[image]]\nname = "{b}_{of}_{suffix}"\nof = "{b}_{of}"\n' + (f'role = "{role}"\n' if role else "") + f'change = "{change}"\n')
        img("sheet", "character sheet: full body front, three-quarter, side, back; plus five heads: calm, happy, scared, angry, sad", kind="sheet")
        img("talk", "waist up, three-quarter view facing right, calm, arms relaxed, eyes open, mouth closed", "b", head=[.5, .26, .24])
        for r in PATCH:
            var("talk", r, r, (EYES | MOUTHS)[r])
        img("fear", "head and shoulders, three-quarter view facing right, scared, brows up, eyes wide, mouth closed", "b", head=[.5, .4, .34])
        for r in ("closed", "m2"):
            var("fear", r, r, (EYES | MOUTHS)[r])
        img("walk", "full body, side view facing right, walking, front heel just touching the ground")
        var("walk", "b", change="legs passing each other (middle of the step), arms half way")
        var("walk", "c", change="the other foot in front, arms swapped")
        img("back", "full body seen from behind, standing, calm")
        img("act", "full body, side view facing right, running flat out, both feet off the ground")
        var("act", "b", change="the other leg and arm in front")
    o += ['[[image]]\nname = "bg_street"\nkind = "plate"\nshot = "PLACE, eye level, lower third is open ground where people can stand"\n']
    p.write_text("\n".join(o))
    print(p, "written: fill in looks, moods, places")


# ------------------------------------------------------------------ job
def load(d):
    return tomllib.loads((d / "art.toml").read_text())


def line_of(i, spec, all_):
    n = i["name"]
    if i.get("of"):
        r = i.get("role")
        w = i.get("change") or (EYES | MOUTHS).get(r, "")
        return (f"{n}.png = EDIT of {i['of']}.png. Only this changes: {w}. " +
                ("Everything outside that small area stays pixel-identical." if r in PATCH else
                 "Same size of the figure, same head, clothes and lines, same ground line; the head stays in place."))
    if i["kind"] == "plate":
        return f"{n}.png PLATE, no people: {i['shot']}."
    who = ", ".join(i.get("cast", []))
    crop = i.get("crop", "")
    names = dict(t="top", b="bottom", l="left", r="right")
    cut = f" The figure runs out of the picture ONLY at the {' and '.join(names[c] for c in crop)} edge." if crop else " Whole figure inside, at least 3 % free on every side."
    if i["kind"] == "sheet":
        return f"{n}.png SHEET of {who} on plain light grey: {i['shot']}. All figures the same height, on one ground line, no text."
    ref = [s["name"] for s in all_ if s.get("kind") == "sheet" and set(s.get("cast", [])) & set(i.get("cast", []))]
    return f"{n}.png CUTOUT {who}{' (exactly as in ' + ', '.join(r + '.png' for r in ref) + ')' if ref else ''}: {i['shot']}.{cut}"


def job(d, retry=False):
    spec = load(d)
    st, images = spec.get("style", {}), spec.get("image", [])
    reasons = {}
    if retry:
        for l in (d / "retry.txt").read_text().splitlines():
            n, _, why = l.partition(": ")
            reasons[n] = why
        todo = [i for i in images if i["name"] in reasons]
    else:
        art = A.Art(d)
        todo = [i for i in images if not art.has(i["name"])]
    if not todo:
        return print("nothing to draw")
    head = f"""Draw key art for an animated film with your built-in image generation tool. Never ask questions. Work only in {d}; no git, no
uploads, no other file changes. If a file already exists and is not in the list below, leave it alone.
STYLE for every image, no exception: {'exactly the look of ' + ', '.join(st['refs']) + ': ' if st.get('refs') else ''}{st.get('block', STYLE).strip()}
LIGHT: {st.get('mood', 'neutral daylight, thin warm rim light')}.
CAST: """ + "\n".join(f"{n} = {c['look']}." for n, c in spec.get("cast", {}).items()) + """
FORMAT: landscape 16:9, the largest size the tool offers (at least 1536 px wide). No text, letters, logos, watermark, borders or frames.
CUTOUT: the figure alone on a perfectly flat pure green #00FF00 background (no shadow, glow, gradient or ground; no green on the
figure or in its clothes, no see-through parts), clean closed ink outline all round, hair in solid clumps (no single thin hairs).
PLATE: no people, no animals; keep the lower third open; fill the whole picture up to every edge.
EDIT variants: load the named picture and EDIT it. Position, size, clothes and lines stay the same. Flip between both pictures; redo when
the head or body jumps.
CHECK every image at full size: hands with five fingers, two arms, two legs, the same face, hair and clothes as in the sheet. At most
3 tries each. Save as PNG with the exact names. After each image add one honest line to REPORT.md in the same folder.
IMAGES, in this order:
"""
    # families stay together: a base and its variants in one job; sheets come first
    fam, order = {}, []
    for i in todo:
        k = i.get("of") or i["name"]
        fam.setdefault(k, []).append(i)
    order = sorted(fam, key=lambda k: (fam[k][0].get("kind") != "sheet", fam[k][0].get("kind") == "plate", str(fam[k][0].get("cast", next((x.get("cast", "") for x in images if x["name"] == k), "")))))
    jobs, cur = [], []
    for k in order:
        kind = fam[k][0].get("kind")
        if cur and (len(cur) + len(fam[k]) > PER_JOB or (cur[-1].get("kind") == "sheet") != (kind == "sheet")):
            jobs.append(cur); cur = []
        cur = cur + fam[k]
    jobs.append(cur)
    for old in d.glob("job_*.txt"):
        old.unlink()
    for n, js in enumerate(jobs, 1):
        body = "\n".join(line_of(i, spec, images) + (f" REDO, the last try failed: {reasons[i['name']]}." if i["name"] in reasons else "") for i in js)
        (d / f"job_{n}.txt").write_text(head + body + "\n")
        print(f"job_{n}.txt: {len(js)} images ({js[0]['name']} … {js[-1]['name']})")
    print("Run the sheet job first and look at the sheets: every later picture copies them.")


# ------------------------------------------------------------------ check
def look(art, name, item):
    """→ list of problems of one picture ('!' in front = redo it)."""
    out = []
    with Image.open(art.path(name)) as im:
        w, h = im.size
        rgba = im.mode == "RGBA" and np.asarray(im)[..., 3].min() < 200
        rgb = np.asarray(im.convert("RGB"))
    kind = item.get("kind") or art.kind(name)
    if w < 1536:
        out.append(f"! only {w}x{h}, need 1536 px width")
    if abs(w / h - 16 / 9) > .06 and not rgba:
        out.append(f"! shape {w}x{h} is not 16:9")
    x = rgb.astype(np.int16)
    ex = x[..., 1] - np.maximum(x[..., 0], x[..., 2])
    if kind in ("plate", "sheet"):
        for e, r in (("top", rgb[:6]), ("bottom", rgb[-6:]), ("left", rgb[:, :6]), ("right", rgb[:, -6:])):
            if r.std() < 1.2 and kind == "plate":
                out.append(f"  flat {e} edge (letterbox bar?)")
        if (ex > 170).mean() > .02:
            out.append("! green screen in a plate")
        return out
    if not rgba:
        e = np.concatenate([ex[:3].ravel(), ex[:, :3].ravel(), ex[:, -3:].ravel()])
        bg = e[e > 90]
        if len(bg) < .25 * len(e):
            out.append("! background is not green")
        elif np.percentile(bg, 95) - np.percentile(bg, 5) > 45:
            out.append("! green background is not flat (gradient or shadow)")
    k = np.asarray(art.keyed(name))
    al = k[..., 3]
    if not (al > 128).any():
        return out + ["! empty"]
    solid = nd.binary_erosion(al > 128, iterations=9)
    see = solid & (al < 235)
    if see.sum() > 400:
        out.append(f"! {int(see.sum())} half see-through pixels inside the figure (green in the clothes?)")
    c = k[..., :3].astype(np.int16)
    g = (c[..., 1] - np.maximum(c[..., 0], c[..., 2]) > 26) & (al > 60) & ~nd.binary_erosion(al > 128, iterations=5)
    if g.sum() > 250:
        out.append(f"! green fringe: {int(g.sum())} px")
    p = art.poses(name)
    ok = item.get("crop", "") + (art.items.get(item.get("of"), {}).get("crop", ""))
    for e, share in p["open"].items():
        if e not in ok:
            out.append(f"! cut at the {dict(t='top', b='bottom', l='left', r='right')[e]} edge" + (" (or allow it: crop)" if not item else ""))
    lab, n = nd.label(al > 128)
    size = np.sort(np.bincount(lab.ravel())[1:])[::-1]
    if n > 1 and len(item.get("cast", ["x"])) == 1 and size[1] > .06 * size[0]:
        out.append("  a second big separate piece (lost limb or extra figure?)")
    base = art.base_of(name)
    if name != base:
        dx, dy = p["shift"]
        if max(abs(dx), abs(dy)) > 12:
            out.append(f"  moved by {dx},{dy} px (corrected by the engine)")
        m, inside, share = A.patch_region(np.asarray(art.keyed(base)), k)
        if share < .0008:
            out.append("! same picture as its base")
        elif item.get("role") in PATCH and m is None:
            out.append(f"! {share:.0%} of the figure changed, only the {'eyes' if item['role'] in EYES else 'mouth'} may")
        elif item.get("role") in PATCH and inside < .6:
            out.append(f"  only {inside:.0%} of the change is in one place (line drift; the patch hides it)")
        elif not item.get("role") and item:
            a, b = p["basebox"], p["box"]
            r = (b[3] - b[1]) / (a[3] - a[1])
            if not .9 < r < 1.1:
                out.append(f"  height is {r:.2f} of the base: check the size of the head")
    return out


def check(d):
    art = A.Art(d)
    items = art.items or {p.stem: {} for p in sorted(d.glob("*.png")) if "." not in p.stem}
    have = [n for n in items if art.has(n)]
    art.prepare([n for n in have if art.kind(n) == "cutout"])
    with ThreadPoolExecutor(4) as ex:
        res = dict(zip(have, ex.map(lambda n: look(art, n, items[n]), have)))
    for n in items:
        res.setdefault(n, ["! missing"])
    rep, retry = [], []
    for n in items:
        rep.append(f"{'REDO' if any(p[0] == '!' for p in res[n]) else 'ok  '} {n}" + "".join(f"\n       {p}" for p in res[n]))
        bad = [p[2:] for p in res[n] if p[0] == "!"]
        if bad:
            retry.append(f"{n}: {'; '.join(bad)}")
    (d / "check.txt").write_text("\n".join(rep) + "\n")
    (d / "retry.txt").write_text("\n".join(retry) + ("\n" if retry else ""))
    sheet(art, items, res, d / "sheet.jpg")
    print("\n".join(rep))
    print(f"{len(items) - len(retry)} of {len(items)} fine; retry list: {d / 'retry.txt'} (job text: ka_tool.py job {d} --retry)")
    return retry


def sheet(art, names, res, path):
    """Contact sheet: cutouts keyed on two greys, problems in red."""
    cw, ch, col = 316, 200, 5
    names = list(names)
    S = Image.new("RGB", (cw * col, ch * -(-len(names) // col)), "#1b1b22")
    dr = ImageDraw.Draw(S)
    for i, n in enumerate(names):
        x, y = i % col * cw, i // col * ch
        if art.has(n):
            if art.kind(n) == "cutout":
                im = Image.fromarray(np.asarray(art.keyed(n)), "RGBa").resize((cw - 6, ch - 22), Image.Resampling.BOX).convert("RGBA")
                bg = Image.new("RGBA", im.size, "#e9e9ee")
                bg.paste("#55555f", (im.width // 2, 0, im.width, im.height))
                im = Image.alpha_composite(bg, im).convert("RGB")
            else:
                im = Image.open(art.path(n)).convert("RGB")
                im.thumbnail((cw - 6, ch - 22))
            S.paste(im, (x, y))
        dr.text((x + 3, y + ch - 18), n, fill="#ff6a5a" if any(p[0] == "!" for p in res[n]) else "#d8ffd8")
    S.save(path, quality=88)


# ------------------------------------------------------------------ mouths drawn in code
def mouth(d, only=None):
    """m1 m2 m3 for every base with mouth = [u, v, w, degrees] (middle and width of the closed mouth, parts of the figure box)."""
    import cairo
    art = A.Art(d)
    for n, i in art.items.items():
        if i.get("of") or not i.get("mouth") or only and n != only:
            continue
        u, v, wd, deg = i["mouth"]
        x0, y0, x1, y1 = art.poses(n)["basebox"]
        x, y, w = x0 + u * (x1 - x0), y0 + v * (y1 - y0), wd * (x1 - x0)
        a = np.array(art.keyed(n))
        h_, w_ = a.shape[:2]
        Y, X = np.mgrid[:h_, :w_].astype(np.float32)
        t = np.radians(deg)
        p, q = (X - x) * np.cos(t) + (Y - y) * np.sin(t), -(X - x) * np.sin(t) + (Y - y) * np.cos(t)
        near = (np.hypot(p / (w * .8), q / (w * .5)) < 1) & (a[..., 3] > 250)
        lum = a[..., :3].astype(np.float32).mean(-1)
        skin = np.median(a[near & (lum >= np.percentile(lum[near], 45))], 0)
        line = near & (np.hypot(p / (w * .72), q / (w * .24)) < 1) & (np.abs(a[..., :3].astype(np.float32) - skin[:3]).max(-1) > 12)
        clean = a.copy()
        clean[nd.binary_dilation(line, iterations=2)] = skin
        for role, (mw, mh, off) in (("m1", (.36, .15, .02)), ("m2", (.43, .42, .06)), ("m3", (.23, .31, .06))):
            buf = clean[..., (2, 1, 0, 3)].copy(order="C")
            sf = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, w_, h_)
            c = cairo.Context(sf)
            c.translate(x, y); c.rotate(t); c.translate(0, off * w); c.scale(w, w)

            def shape():
                c.new_path(); c.move_to(-mw, 0)                                  # corners level: neither a smile nor a frown
                c.curve_to(-mw * .6, -mh * .72, mw * .6, -mh * .72, mw, 0)
                c.curve_to(mw * .9, mh * .8, mw * .45, mh, 0, mh); c.curve_to(-mw * .45, mh, -mw * .9, mh * .8, -mw, 0); c.close_path()
            shape(); c.set_source_rgb(.30, .06, .08); c.fill_preserve()
            c.save(); c.clip()
            if role != "m1":
                c.save(); c.translate(0, mh * .95); c.scale(mw * .62, mh * .62); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(.86, .36, .36); c.fill()
            if role == "m2":
                c.rectangle(-mw, -mh, 2 * mw, mh * .72); c.set_source_rgb(.98, .96, .94); c.fill()
            c.restore()
            shape(); c.set_source_rgb(.13, .05, .06); c.set_line_width(.05); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
            sf.flush()
            Image.fromarray(buf[..., (2, 1, 0, 3)].copy(), "RGBa").convert("RGBA").save(d / f"{n}_{role}.webp", lossless=True, exact=True)
        have = {r: k for k, r in ((k, j.get("role")) for k, j in art.items.items() if j.get("of") == n)}
        with open(d / "art.toml", "a") as f:
            for r in ("m1", "m2", "m3"):
                if r not in have:
                    f.write(f'\n[[image]]\nname = "{n}_{r}"\nof = "{n}"\nrole = "{r}"\nmade = "code"\n')
        print(n, "mouths drawn")


# ------------------------------------------------------------------ pack
def pack(d, to, names=None):
    """Cutouts: keyed, transparent, lossless webp; plates: webp q92. Rows of art.toml are copied by hand or by `cp`."""
    art = A.Art(d)
    to.mkdir(parents=True, exist_ok=True)
    total = 0
    for p in sorted(d.iterdir()):
        n = p.stem
        if p.suffix not in (".png", ".webp") or "." in n or names and n not in names:
            continue
        q = to / f"{n}.webp"
        if art.kind(n) == "cutout":
            Image.fromarray(np.asarray(art.keyed(n)), "RGBa").convert("RGBA").save(q, lossless=True, quality=70, method=4)
        elif art.kind(n) == "plate":
            Image.open(p).convert("RGB").save(q, quality=92, method=4)
        else:
            continue
        total += q.stat().st_size
        print(f"{q.name:28} {q.stat().st_size / 1e6:.2f} MB")
    if (d / "art.toml").exists() and not (to / "art.toml").exists():
        (to / "art.toml").write_text((d / "art.toml").read_text())
    print(f"total {total / 1e6:.1f} MB")


# ------------------------------------------------------------------ budget
# recipe: (share of shots in a rankzero-like film, pictures per lead, per place, per film) — see README "Shot recipes"
RECIPES = {
    "dialogue": (.34, 6, 0, 0, "talk base + half, closed, m1, m2, m3 (0 mouth pictures with ka_tool mouth)"),
    "reaction": (.18, 6, 0, 0, "2 emotions x (base, closed, m2)"),
    "walk": (.08, 3, 0, 0, "contact, passing, other contact; mirrored for the other way"),
    "run": (.05, 2, 0, 0, "two halves of the cycle"),
    "from behind": (.05, 1, 0, 0, "one back view + ground, ring, light"),
    "fight / power": (.09, 3, 0, 1, "wind-up, hit, hurt; everything else is code"),
    "fly / fall": (.04, 2, 0, 0, "fly, fall (only leads who do it)"),
    "crowd": (.05, 0, 0, 4, "two groups x two halves, mirrored, tinted, in rows"),
    "place / reveal": (.08, 0, 2, 0, "wide plate + a second angle; crops of it give close backgrounds"),
    "insert": (.04, 0, 0, 6, "hands, phone, badge, door"),
}


def budget(minutes=9., leads=4, places=8, sec=2.3):          # rankzero: 243 shots in 556 s
    shots = round(minutes * 60 / sec)
    print(f"{minutes:g} min = about {shots} shots of {sec:g} s; {leads} leads, {places} places")
    total = leads
    print(f"  {'sheets':15} {'':>9} {leads:4} pictures   one character sheet per lead")
    main = min(leads, 2)
    for n, (share, a, b, c, why) in RECIPES.items():
        full = a * main + round(a * .5) * (leads - main) + b * places + c      # side leads get half the poses
        total += full
        print(f"  {n:15} {round(share * shots):4} shots {full:4} pictures   {why}")
    print(f"  total {total} pictures, {shots / total:.1f} shots per picture; with one retry in four: {round(total * 1.25)} generations")
    return total


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("new", "job", "check", "mouth", "pack", "budget"):
        raise SystemExit(__doc__)
    cmd, rest = a[0], [x for x in a[1:] if not x.startswith("--")]
    if cmd == "budget":
        budget(*[float(rest[0])] if rest else (), *[int(v) for v in rest[1:3]])
    else:
        D = Path(rest[0]).resolve()
        if cmd == "new":
            new(D, rest[1:])
        elif cmd == "job":
            job(D, "--retry" in a)
        elif cmd == "check":
            sys.exit(1 if check(D) else 0)
        elif cmd == "mouth":
            mouth(D, *rest[1:2])
        else:
            pack(D, Path(rest[1]).resolve(), rest[2:] or None)
