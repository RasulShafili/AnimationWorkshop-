"""Build the delivery sheet serially from the finished shot frames."""
from pathlib import Path
from PIL import Image
import json
out = Path(__file__).resolve().parents[1] / "out"
shots = {s["action"]:s for s in json.loads((out/"d/shots.json").read_text())}
sheet = Image.new("RGB",(1600,900))
for i, action in enumerate("""
c01_sleep c02_deck_selfie c02_storm_tilt c03_fire_focus_genius
c03_treehouse_invent c03_zip_ride c03_crown c04_kai_chair
c04_dam_invent c05_radio c06_paper c07_flood
c07_fold c07_rock c08_ship c08_gift
""".split()):
    shot = shots[action]
    fraction = .54
    n = int(shot["start"] + (shot["stop"]-shot["start"])*fraction)
    with Image.open(out/f"frames/{n:05d}.jpg") as frame:
        sheet.paste(frame.resize((400,225),Image.Resampling.LANCZOS),(i%4*400,i//4*225))
sheet.save(out/"d/package/final_sheet.jpg",quality=94,subsampling=0)
