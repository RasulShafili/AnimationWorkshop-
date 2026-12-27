"""Registration and live scenery dispatcher for Gull Rock."""
import gr_people
import gr_prison as prison, gr_town as town, gr_storm as coast
from filmkit.lib import SL

variants=dict(cell='reverse side bed outside window',hall='board stairs breakfast',
 corridor='gallery bare',yard='intact falling hole fog',rock='cliff landing fog',
 home='door ben rosie window open garden front',tram='hole inside aisle repaired court',
 night='garage bakery tina bedroom piano clock',pier='rain storm cell',
 station='lost radio light helm',sea='moon gold storm fog',
 seawall='storm long crest end after',flood='square street',
 elsie='window tea evening both flood',hill='road dawn fog')

def stage(key):
    if SL.parse(key)[0] not in SL.S.DRAW:raise KeyError(key)
    return key

def bake(key):
    return SL.bake(stage(key))

def live(s,**opts):
    name=SL.parse(s.stage)[0]
    if name.startswith('gr_'):
        module=prison if name in prison.actions else coast if name in coast.places else town
        module.live(s,**opts)

def check():
    from pathlib import Path
    from PIL import Image
    root=Path(__file__).parent
    keys={r.split('|')[2].strip() for r in (root/'storyboard.md').read_text().splitlines() if r.startswith('| c') and '_' in r.split('|')[1]}
    keys.update('gr_'+k+'+'+v for k,vv in variants.items() for v in vv.split())
    keys.update('gr_'+k+':'+t for k in ('cell','yard','rock','corridor','hall') for t in ('day','night','sunrise','storm'))
    keys.update('gr_'+name+'+high' for name in ('home','tram','night','pier','station'))
    keys.update('gr_night:day+bedroom gr_pier:storm+cell gr_station:dusk+light gr_home:day+open gr_sea+moon+withhigh gr_seawall+storm+withhigh gr_flood+square+withhigh gr_elsie+both+withhigh gr_hill+dawn+withhigh'.split())
    im=Image.new('RGB',(1440,162*((len(keys)+4)//5)))
    for j,key in enumerate(sorted(keys)):
        plate=bake(key)
        assert plate.size==(2400,1350),key
        im.paste(plate.resize((288,162)),(288*(j%5),162*(j//5)))
        SL.S.clear_cache()
    im.save(root/'assets/kit_sets.jpg',quality=90)
    print(len(keys),'keys baked')
if __name__=='__main__':check()
