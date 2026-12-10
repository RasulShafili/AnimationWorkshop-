"""Render the lighting and blocking contact sheet."""
from pathlib import Path

import cairo
from PIL import Image, ImageDraw, ImageFont

import acting as A
import ifnlib as I
import sets_kit as K


CAST = (I.Ch("stander", "2f7de1"), I.Ch("sitter", "e8842f", hair="curly"))
STAND = dict(kitchen="child", bedroom="right", bakery="left", bank="customer",
             bike_shop="right", grocery_checkout="center", main_street="left",
             warehouse="left", garage="left", studio="left",
             car_interior="aisle", car_exterior="right")
SEAT = dict(kitchen="spare", bedroom="bed", bakery="bench", bank="bench",
            bike_shop="stool", grocery_checkout="stool", main_street="bench",
            warehouse="bench", garage="stool", studio="sofa_right",
            car_interior="driver", car_exterior="bench")


def tile(name, tod):
    opts = {"pile": .68} if name == "warehouse" else {}
    bg = K.bake(name, tod, **opts)
    assert bg is K.bake(name, tod, **opts)
    sf = I.from_pil(bg.convert("RGBA"))
    c = cairo.Context(sf)
    marks = K.MARKS[name]
    point = marks["stand"][STAND[name]]
    if name == "car_interior":
        seat = marks["seats"]["passenger"]
        floor = marks["seat_floors"]["passenger"]
        I.draw_char(c, CAST[0], seat[0], floor, 330,
                    K.seated_pose(seat, floor, 330, dict(I.LAP, emo="smile")))
    else:
        I.draw_char(c, CAST[0], *point, 330, A.hands_on_hips(1, "happy"))
    seat_name = SEAT[name]
    seat = marks["seats"][seat_name]
    floor_y = marks["seat_floors"][seat_name]
    height = 390 if name == "car_interior" else 330
    I.draw_char(c, CAST[1], seat[0], floor_y, height,
                K.seated_pose(seat, floor_y, height,
                              dict(I.LAP, emo="smile")))
    image = I.to_pil(sf).convert("RGB")
    if name == "car_interior":
        image = image.crop((430, 255, 2030, 1155))
    return image.resize((640, 360), Image.Resampling.LANCZOS)


def prop_tile(name, tod):
    if name == "helicopter":
        sf = I.surf(K.W, K.H)
        c = cairo.Context(sf)
        K.sky(c, 0, 0, K.W, K.H, tod)
        K.helicopter(c, 1000, 756, .59, tod=tod, rotor_t=.34, door_open=tod == "day")
    else:
        sf = I.from_pil(K.bake("main_street", tod).convert("RGBA"))
        c = cairo.Context(sf)
        K.crowd_layers(c, 32, 2368, 1232, seed=12, tod=tod,
                       mood="cheer" if tod == "day" else "shock", t=.34)
    return I.to_pil(sf).convert("RGB").resize((640, 360), Image.Resampling.LANCZOS)


def main():
    assert set(K.SETS) == set(STAND) == set(SEAT)
    for name in K.SETS:
        for tod in K.TIMES:
            assert K.bake(name, tod).size == (2400, 1350)
    assert K.bake("warehouse", "night", 3, pile=.55).size == (2400, 1350)
    samples = [(name, tod) for name in K.SETS
               for tod in (("day", "dusk", "night") if name in ("main_street", "bakery", "car_interior") else ("day", "night"))]
    props = ("helicopter", "crowd_layers")
    samples.extend((name, tod) for name in props for tod in ("day", "night"))
    w, h, gap, row, cols = 640, 360, 12, 402, 4
    sheet = Image.new("RGB", (cols*w+(cols+1)*gap, ((len(samples)+cols-1)//cols)*row+gap), "#222331")
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.truetype("DejaVuSans.ttf", 19)
    for i, (name, tod) in enumerate(samples):
        r, col = divmod(i, cols)
        x, y = gap+col*(w+gap), gap+r*row
        render = prop_tile if name in props else tile
        sheet.paste(render(name, tod), (x, y))
        draw.text((x+5,y+h+7), f"{name.replace('_', ' ').title()} / {tod.title()}", font=font, fill="white")
    path = Path(__file__).parent / "out" / "sets_kit_test.jpg"
    path.parent.mkdir(exist_ok=True)
    sheet.save(path, quality=92)
    print(path)


if __name__ == "__main__":
    main()
