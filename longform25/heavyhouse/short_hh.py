"""~44-s Short "Except Ben" reframed from film shots (filmkit short; film.toml [modules] short = "short_hh")."""
from PIL import ImageDraw, ImageFont

NAME = "SHORT - Except Ben (100x Gravity House).mp4"
W, H = 1080, 1920
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
# (film shot, seconds or None = to the end of the line, x centre, y centre, crop height (>1 = band over blur))
EDIT = (
    (("c01_n1_02", None, .50, .50, 1.5),),
    (("c02_n5_02", None, .45, .50, 1.3),),
    (("c01_n1_01", 2.8, .50, .50, 1.5), ("c02_n2_01", 2.8, .50, .50, 1.5), ("c02_n9_02", None, .50, .55, 1.5)),
    (("c02_o1_01", None, .50, .55, 1.4),),
    (("c03_n8_01", 2.4, .50, .50, 1.5), ("c04_n4_01", 2.4, .50, .50, 1.3), ("c04_n4_02", None, .50, .50, 1.2)),
    (("c07_n6_01", 2.2, .50, .50, 1.5), ("c07_n11_01", 2.0, .50, .50, 1.2), ("c07_n9_01", None, .50, .50, 1.4)),
    (("c03_n7_02", None, .50, .50, 1.2),),
)
PAUSES = (.25, .90, .45, .55, .60, .70, 2.35)


def overlay(image, t, tag, end):
    draw = ImageDraw.Draw(image)

    def text(value, y, size, color):
        font = ImageFont.truetype(FONT, size)
        draw.text((W // 2, y), value, anchor="ma", font=font, fill=color, stroke_width=7, stroke_fill="#1d1723")
    if t < 3:
        text("EVERYBODY'S", 205, 80, "white")
        text("NORMAL…", 312, 100, "#ffd448")
    elif tag <= t < tag + 1.55:
        text("…EXCEPT", 210, 102, "white")
        text("BEN.", 328, 125, "#ffd448")
    if t >= end - 3:
        text("FULL VIDEO", 1360, 98, "#ffd448")
        text("ON OUR CHANNEL", 1473, 66, "white")
