"""Cast sheets for la_cast (part B1).
    python3 tools_b/face_sheet.py [WHO ...]     → out/la_cast/faces_<WHO>.png (5 facings × emotions, head + chest)
    python3 tools_b/face_sheet.py --lineup      → out/la_cast/lineup.png (everyone at true height, 3 facings + back)
Also runs motionqa's lid recorder: prints LID_OFFSET (lid/glasses centre vs drawn eye, > .25 eye radii)."""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / "ifn"))
import cairo                                   # noqa: E402
from PIL import Image, ImageDraw               # noqa: E402
import ifnlib as I                             # noqa: E402
import motionqa as MQ                          # noqa: E402
import la_cast as CA                           # noqa: E402

OUT = HERE / "out" / "la_cast"
OUT.mkdir(parents=True, exist_ok=True)
YAWS = (-1.25, -.65, 0., .65, 1.25)
EMOS = ("neutral", "smile", "happy", "laugh", "sad", "cry", "angry", "shock", "blush", "focused", "confident")


def cell(who, yaw, emo, size=200, extra=None):
    h = 900.
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, size, size); c = cairo.Context(sf)
    c.set_source_rgb(*I.C("f4ede4")); c.paint()
    k = size / (.62 * h)
    c.scale(k, k); c.translate(.31 * h, .03 * h)
    p = {"motion_yaw": yaw, "emo": emo}
    if emo in ("laugh",):
        p["mouth"] = .8
    if extra:
        p.update(extra)
    MQ._rec = {"lids": []} if MQ._rec is None else MQ._rec
    rig = CA.draw(c, who, 0, h * CA.HEIGHT[who] / CA.HEIGHT["BEN"] if False else h, p, 0., scale=h / CA.HEIGHT[who])
    return Image.frombuffer("RGBA", (size, size), bytes(sf.get_data()), "raw", "BGRA", 0, 1).convert("RGB")


def faces(who, extra_rows=()):
    rows = list(EMOS) + list(extra_rows)
    S = 200
    sh = Image.new("RGB", (S * 5 + 90, S * len(rows)), "white")
    dr = ImageDraw.Draw(sh)
    MQ._rec = {"lids": []}
    for r, emo in enumerate(rows):
        ex = None
        if isinstance(emo, tuple):
            emo, ex = emo
        for col, yaw in enumerate(YAWS):
            sh.paste(cell(who, yaw, emo, S, ex), (90 + col * S, r * S))
        dr.text((4, r * S + S // 2), (emo + (" " + ",".join(ex) if ex else ""))[:14], fill=(30, 30, 30))
    bad = [l for l in MQ._rec.get("lids", []) if l["d"] > .25]
    MQ._rec = None
    sh.save(OUT / f"faces_{who}.png")
    return len(bad), max((l["d"] for l in bad), default=0)


def lineup():
    order = ["BEN", "ROSIE", "OMAR", "MAYA", "MOM", "DAD", "KIM", "LILY", "COACH", "HOST", "KYLE", "FRESHMAN",
             "GIRL", "GIRL_MOM", "TEACHER", "PILOT", "ANCHOR_M", "ANCHOR_F"]
    W_, H_ = 2400, 2000
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, W_, H_); c = cairo.Context(sf)
    c.set_source_rgb(*I.C("f4ede4")); c.paint()
    for row, (yaw, view) in enumerate(((.65, "front"), (0., "front"), (-.65, "front"), (0., "back"))):
        fl = 470 + row * 500
        c.set_source_rgb(*I.C("d9c8b0")); c.rectangle(0, fl, W_, 6); c.fill()
        for i, who in enumerate(order):
            x = 70 + i * 130
            CA.draw(c, who, x, fl, {"motion_yaw": yaw, "emo": "smile"}, 0., scale=.42, view=view)
    for i, who in enumerate(order):
        c.set_source_rgb(.2, .2, .2); c.select_font_face("Sans"); c.set_font_size(18)
        c.move_to(20 + i * 130, 1990); c.show_text(who[:9])
    Image.frombuffer("RGBA", (W_, H_), bytes(sf.get_data()), "raw", "BGRA", 0, 1).convert("RGB").save(OUT / "lineup.png")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--lineup" in sys.argv:
        lineup(); print("lineup ok")
    if "--compact" in sys.argv:
        rows = ("neutral", "smile", "sad", "shock", "angry")
        for who in args:
            EMOS = rows
            globals()["EMOS"] = rows
            n, w = faces(who, (("shock", {"glasses_dy": .28}),) if who == "KIM" else ())
            print(f"{who}: LID_OFFSET {n}")
        from PIL import Image as _I
        ims = [_I.open(OUT / f"faces_{w}.png") for w in args]
        big = _I.new("RGB", (sum(i.width for i in ims[:3]), max(i.height for i in ims) * ((len(ims) + 2) // 3)), "white")
        for i, im in enumerate(ims):
            big.paste(im, ((i % 3) * ims[0].width, (i // 3) * ims[0].height))
        big = big.resize((big.width * 1600 // big.width, big.height * 1600 // big.width))
        big.save(OUT / "faces_compact.png"); args = []
    for who in args:
        extra = ()
        if who == "BEN":
            extra = (("focused", {"blindfold": 1.}), ("neutral", {"blindfold": .4}))
        if who == "KIM":
            extra = (("shock", {"glasses_dy": .28}),)
        n, worst = faces(who, extra)
        print(f"{who}: LID_OFFSET {n} (worst {worst:.2f})")
