"""Build the delivery sheet serially from the finished shot frames."""
from pathlib import Path
from PIL import Image
import json
out = Path(__file__).resolve().parents[1] / "out"
shots = {s["action"]:s for s in json.loads((out/"d/shots.json").read_text())}
sheet = Image.new("RGB",(1600,900))
for i, action in enumerate("""
c01_land c02_cake_face c02_watch_x100 c03_bus_lift
c03_tank_cake c04_bingo c04_groom c05_soft_kick
c06_bird_palm c06_bubble_stays cx_contact cx_cube_save
cx_slide cx_hug cx_cake cx_ten
""".split()):
    shot = shots[action]
    fraction = {"c05_soft_kick":.3, "cx_cake":.87, "cx_ten":.8}.get(action,.54)
    n = int(shot["start"] + (shot["stop"]-shot["start"])*fraction)
    with Image.open(out/f"frames/{n:05d}.jpg") as frame:
        sheet.paste(frame.resize((400,225),Image.Resampling.LANCZOS),(i%4*400,i//4*225))
sheet.save(out/"d/package/final_sheet.jpg",quality=94,subsampling=0)
