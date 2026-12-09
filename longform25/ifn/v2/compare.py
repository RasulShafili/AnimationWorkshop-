"""Render character QA sheets alongside scale-matched reference crops."""
from pathlib import Path
import sys

import cairo
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ifnlib import Ch, draw_char, surf, to_pil

MEAS = HERE.parents[2] / "refs_watch/ifnation/meas"
REF = HERE / "ref"
HERO = Ch("Hero", "296bcd", laces="91b3ed")
FRIEND = Ch("Friend", "8453a0", head="49352f", hair="buns", hair_col="503122")
BG = "#655a58"
FONT = ImageFont.truetype("DejaVuSans.ttf", 15)


def character(ch, height, pose, viewport, size):
    sf = surf(*size)
    c = cairo.Context(sf)
    c.set_source_rgb(.396, .353, .345); c.paint()
    draw_char(c, ch, *viewport, height, pose)
    return to_pil(sf).convert("RGB")


def reference(path, box, measure, target, size):
    """Scale by the measured feature before centering in the viewport."""
    with Image.open(path) as source:
        crop = source.convert("RGB").crop(box)
    ratio = target / measure
    crop = crop.resize((round(crop.width * ratio), round(crop.height * ratio)), Image.Resampling.LANCZOS)
    panel = Image.new("RGB", size, BG)
    panel.paste(crop, ((size[0] - crop.width) // 2, (size[1] - crop.height) // 2))
    return panel


def sheet(title, name, columns, rows, size):
    w, h = size
    stride = h + 27
    canvas = Image.new("RGB", (len(columns) * (w + 8) + 8, len(rows) * stride + 70), "#24212a")
    d = ImageDraw.Draw(canvas)
    d.text((10, 10), title, font=FONT)
    for i, label in enumerate(columns):
        d.text((8 + i * (w + 8), 39), label, font=FONT)
    for j, row in enumerate(rows):
        for i, (panel, label) in enumerate(row):
            x, y = 8 + i * (w + 8), 65 + j * stride
            canvas.paste(panel, (x, y))
            d.text((x + 3, y + h + 3), label, font=FONT)
    canvas.save(HERE / name)


def faces():
    size = (220, 192)
    front_shock = (MEAS / "f_580.5.png", (592, 366, 727, 503), 106)
    side_smile = (MEAS / "detail.png", (18, 0, 272, 230), 210)
    facing = (REF / "f_257.png", (315, 147, 643, 463), 280)
    sad = (MEAS / "f_52.png", (385, 223, 790, 617), 310)
    phone = (REF / "f_166.png", (675, 282, 1110, 692), 353)
    rows = []
    for emo, ref, caption in (
        ("neutral", phone, "Phone reaction"),
        ("smile", side_smile, "Track smile"),
        ("happy", facing, "Porch smile"),
        ("laugh", facing, "Open smile"),
        ("happy + mouth", facing, "Open smile"),
        ("sad", sad, "Lowered eyelids"),
        ("angry", phone, "Eye and brow study"),
        ("shock", front_shock, "Doorway shock"),
        ("cry", sad, "Lowered eyelids"),
        ("talk", facing, "Open smile"),
    ):
        samples = [
            (character(HERO, 520, {"emo": "neutral" if emo == "talk" else emo.split()[0],
                                   "face": f, "mouth": .8 if emo in ("talk", "happy + mouth") else 0},
                       (110, 533), size), emo.capitalize())
            for f in (0, -.9, .9)
        ]
        rows.append(samples + [(reference(*ref, 156, size), caption)])
    sheet("Expressions  |  reference head diameters matched to 156 px",
          "compare_faces.png", ("Front", "Turn left", "Turn right", "Reference"), rows, size)


def holds():
    size = (252, 344)
    rows = [[
        (character(ch, 300, {"face": face, "emo": "smile"}, (126, 321), size), "Standing")
        for ch, face in ((HERO, -.85), (FRIEND, .74))
    ] + [(reference(MEAS / "detail.png", (22, 0, 280, 690), 674, 300, size), "Track proportions")]]
    for hold, ref, caption in (
        ("phone", (REF / "f_166.png", (680, 282, 1380, 1080), 350), "Phone back"),
        ("phone_out", (REF / "f_163.png", (594, 35, 1331, 1026), 936), "Phone screen insert"),
        ("box", (MEAS / "f_1149.png", (904, 207, 1246, 922), 575), "Two-handed teddy grip"),
        ("cup", (REF / "f_257.png", (983, 236, 1435, 1022), 772), "Basket handle grip"),
        ("book", (REF / "f_226.png", (660, 210, 1148, 915), 643), "Instrument carry"),
    ):
        samples = [(character(ch, 300, {"hold": hold, "face": face, "emo": "smile"},
                              (126, 321), size), hold.replace("_", " ").capitalize())
                   for ch, face in ((HERO, 0), (FRIEND, .74))]
        # The phone insert has no body landmark. Match the device height instead.
        target = .42 * .30 * 300 if hold == "phone_out" else (90 if hold == "phone" else 300)
        rows.append(samples + [(reference(*ref, target, size), caption)])
    sheet("Held props  |  matching grip references and object analogues",
          "compare_hold.png", ("Hero", "Friend", "Reference"), rows, size)


if __name__ == "__main__":
    faces()
    holds()
