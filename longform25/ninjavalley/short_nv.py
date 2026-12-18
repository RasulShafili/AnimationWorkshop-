"""~47-s Short "Except Ben" reframed from film shots (filmkit short; film.toml [modules] short = "short_nv").
Lines: short/lines.py (town line opens and closes; film lines reused), VO short/vo16 (silence-trimmed, see NOTES)."""
from PIL import ImageDraw, ImageFont

NAME = "SHORT - Except Ben (Dragon Warrior).mp4"
W, H = 1080, 1920
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
# (film shot, seconds or None = to the end of the line, x centre, y centre, crop height (>1 = band over blur))
EDIT = (
    (("c01_n0_02", 2.8, .45, .50, 2.0), ("c02_n8_02", None, .60, .50, 1.4)),          # s1_n1 town line: beard → gate in snow
    (("c02_n9_01", None, .56, .55, 1.8),),                                              # s1_n2 Except Ben. (Ben + gate)
    (("c04_n2_01", None, .52, .50, 1.9),),                                              # s2_n1 beard question
    (("c01_b1_01", None, .64, .50, 2.0),),                                              # s2_b1 "Yes. One thousand years." (bubble)
    (("c03_n5_01", 2.9, .58, .50, 1.9), ("c03_n8_01", 2.8, .50, .50, 2.4),             # s3 years: petal, lake run,
     ("c03_n9_01", 1.8, .50, .50, 1.1), ("c03_n9_02", None, .50, .50, 1.4)),           #    waterfall split
    (("c04_n6_01", 1.7, .40, .50, 2.0), ("c04_n6_02", None, .48, .50, 1.9)),           # s4 dodgeballs
    (("c04_tv_01", None, .56, .50, 2.4),),                                              # s5_tv news (bubble, film-synced)
    (("c05_n4_01", None, .46, .55, 2.0),),                                              # s5_n1 CTA on the face-off (cliffhanger)
    (("c04_n7_02", 3.3, .52, .55, 1.8), ("c01_n5_01", 3.3, .55, .50, 1.4),             # s6 closing town line: strong Ben (v2: hallway, c04_n7b cut),
     ("c03_n1_01", None, .50, .50, 1.4)),                                               #    gate, Ben walks into the light
)
PAUSES = (.25, .45, .15, .40, .30, .30, .25, .40, 1.50)


def overlay(image, t, tag, end):
    draw = ImageDraw.Draw(image)

    def text(value, y, size, color):
        font = ImageFont.truetype(FONT, size)
        draw.text((W // 2, y), value, anchor="ma", font=font, fill=color, stroke_width=7, stroke_fill="#1d1723")
    if t < 3.4:
        text("ONE NIGHT =", 205, 86, "white")
        text("1,000 YEARS", 318, 108, "#ffd448")
    elif t < tag:
        text("NOBODY OPENS", 205, 84, "white")
        text("THE GATE…", 318, 108, "#ffd448")
    elif t < tag + 1.55 or t >= end - 2.9:
        text("…EXCEPT", 210, 102, "white")
        text("BEN.", 328, 125, "#ffd448")
    if t >= end - 3:
        text("FULL VIDEO", 1360, 98, "#ffd448")
        text("ON OUR CHANNEL", 1473, 66, "white")
