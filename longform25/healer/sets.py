"""St Wren plates. Resolve aliases before Scene construction."""
from pathlib import Path
from filmkit.lib import SL
import he_people as P
import he_inside as A
import he_outside as B

aliases=dict(P.SETS,flash=P.SETS['old_bedroom'],he_roof='he_out_roof')
def stage(key):
    key=key.replace(":dawn",":sunrise")
    name=SL.parse(key)[0]
    if name in aliases:
        base=aliases[name]
        suffix=key[len(name):]
        key=(base.split(':')[0] if suffix.startswith(':') else base)+suffix
    if SL.parse(key)[0] not in SL.S.DRAW:
        raise KeyError(key)
    return key

def bake(key):
    return SL.bake(stage(key))

def live(s,**opts):
    name=SL.parse(s.stage)[0]
    if name in A.moves:A.live(s,**opts)
    elif name in B.moves:B.live(s,**opts)

def check():
    from PIL import Image
    root=Path(__file__).parent
    keys={r.split('|')[2].strip() for r in (root/'storyboard.md').read_text().splitlines() if r.startswith('| c0')}
    keys.update(A.moves)
    keys.update(k for k in SL.S.DRAW if k.startswith("he_"))
    keys.update(B.moves)
    keys.update('he_bank_sky:dusk he_ward:day+grey he_ward:day+rain he_ward:night+curtain he_ward:night+show he_canteen:day+prize he_out:storm he_street:night+withdoor_open he_out_roof:dusk old_bedroom'.split())
    sheet=Image.new('RGB',(1600,180*((len(keys)+4)//5)))
    for i,key in enumerate(sorted(keys)):
        plate=bake(key)
        assert plate.size==(2400,1350),key
        sheet.paste(plate.resize((320,180)),(320*(i%5),180*(i//5)))
        SL.S.clear_cache()
    sheet.save(root/'assets/kit_sets.jpg',quality=90)
    print(len(keys),'baked')
if __name__=='__main__':check()
