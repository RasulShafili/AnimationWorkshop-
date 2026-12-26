"""Register Lunchchef plates before Filmkit resolves any camera."""
import lc_people
import lc_school as school, lc_town as town, lc_final as final
from filmkit.lib import SL

def stage(key):
    if SL.parse(key)[0] not in SL.S.DRAW:
        raise KeyError(key)
    return key

def bake(key):
    return SL.bake(stage(key))

def live(s, **opts):
    name=SL.parse(s.stage)[0]
    if not name.startswith('lc_'): return
    module=(school if name in school.actions else final if name in
            ('lc_bus','lc_station','lc_train','lc_stadium') else town)
    module.live(s,**opts)
def check():
    from pathlib import Path
    from PIL import Image
    rows=(Path(__file__).parent/"storyboard.md").read_text().splitlines()
    keys=sorted({r.split("|")[2].strip() for r in rows if r.startswith("| c") and "_" in r.split("|")[1]})
    im=Image.new("RGB",(1440,162*((len(keys)+4)//5)))
    for j,key in enumerate(keys):
        plate=bake(key)
        assert plate.size==(2400,1350)
        im.paste(plate.resize((288,162)),(288*(j%5),162*(j//5)))
    im.save(Path(__file__).parent/"assets/kit_sets.jpg",quality=90)
    print(len(keys),"keys baked")
if __name__=="__main__":check()
