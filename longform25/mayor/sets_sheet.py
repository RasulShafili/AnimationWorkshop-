"""Render the nine Park/Maple Street sets for visual blocking review."""
from pathlib import Path

import cairo
from PIL import Image, ImageDraw

from sets import SETS
from isets import I, KITCHEN_SEAT, SET_NAMES, VAN_ROOF_Y
from rlib import bake, surf, to_pil

HERE = Path(__file__).resolve().parent
LEO = I.Ch("Leo", "3285db", head="5c433e")
THEO = I.Ch("Theo", "e08842", head="805643", hair="curly")
MOM = I.Ch("Mom", "c5575b", head="9c6e53", hair="bun")
BLOCKING = {
    "park_kitchen": ((650, 1162, 496), (1870, 1188, 510)),
    "park_kitchen_night": ((650, 1162, 496), (1870, 1188, 510)),
    "park_living": ((956, 1228, 495), (1570, 1208, 510)),
    "park_living_tv": ((1124, 1198, 495), (1683, 1206, 510)),
    "leo_room": ((1081, 1209, 485), (1432, 1173, 495)),
    "guest_room": ((1081, 1209, 485), (1460, 1173, 495)),
    "maple_museum": ((1081, 1209, 485), (1432, 1173, 495)),
    "maple_street_day": ((789, 1221, 390), (1647, 1218, 389)),
    "maple_street_night": ((492, VAN_ROOF_Y, 370), (1013, 1230, 395)),
}


def panel(name):
    world = surf(2400, 1350)
    c = cairo.Context(world)
    c.set_source_surface(bake(SETS[name], blur=0, sat=1, bright=1))
    c.paint()
    leo, theo = BLOCKING[name]
    I.draw_char(c, LEO, *leo, {"face": .18})
    I.draw_char(c, THEO, *theo, {"face": -.28})
    if name.startswith("park_kitchen"):
        I.draw_char(c, MOM, *KITCHEN_SEAT, {"sit": True, **I.LAP})
    return to_pil(world).convert("RGB").resize((496, 279), Image.Resampling.LANCZOS)


def main():
    sheet = Image.new("RGB", (1512, 936), "#272933")
    draw = ImageDraw.Draw(sheet)
    for index, name in enumerate(SET_NAMES):
        x, y = 8+index%3*500, 8+index//3*309
        sheet.paste(panel(name), (x, y))
        draw.text((x+3, y+284), name, fill="#f5e9d5")
    out = HERE / "out" / "sets1.jpg"
    out.parent.mkdir(exist_ok=True)
    sheet.save(out, quality=93, subsampling=0)
    print(f"{out.name} {sheet.width}x{sheet.height} ({len(SET_NAMES)} sets)")


if __name__ == "__main__":
    main()
