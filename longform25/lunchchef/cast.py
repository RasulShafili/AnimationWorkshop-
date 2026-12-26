"""Continuity at the end of each line. A stage disambiguates memory cuts."""
from lines import L
import lc_people as C
from filmkit.lib import K
LEADS=tuple(C.PEOPLE)
HEIGHT=K.HEIGHT
ORDER={r[1]:i for i,r in enumerate(L)}
FIRST={r[0]:r[1] for r in reversed(L)}
EMPTY="FOR WHEN YOU CAN'T SAY IT"
REPLY="I MISS YOU, STUPID"

def state(line,stage=''):
    lid=line if isinstance(line,str) else line['id']
    i=ORDER[lid]
    def since(k):return i>=ORDER[k]
    ch=int(lid[1:3])
    key=stage.split(':')[0].split('+')[0]
    preview=lid=='c01_n7' and key in ('','lc_stadium')
    memory=lid in ('c02_n7','c02_n8')
    snow=ch<=2 or lid=='c06_n9' or (ch>=7 and lid!='c07_n1' and not since('c13_n3'))
    world=('amber' if not since('c05_n4') else 'blue') if ch<=5 else {
        6:'drained',7:'drained',8:'steel',9:'lamp',10:'stadium',11:'stadium',12:'blue',13:'spring'}[ch]
    if memory:world='blue'
    if preview:world='stadium'
    sat=1.
    if world=='drained':
        sat=1-.65*min(1,(i-ORDER['c06_n1'])/(ORDER['c06_n9']-ORDER['c06_n1']))
    lunches=600 if ch<4 else 900 if lid=='c04_n1' else 2000 if not since('c06_n9') else 6000
    if ch==13:lunches=600
    days=0 if preview or 10<=ch<=12 else {7:9,8:3,9:1}.get(ch)
    if ch==4 and since('c04_n9'):days=28
    net=(key in ('lc_kitchen','lc_cafeteria') if key else ch not in (7,)) or 10<=ch<=12
    if key=='lc_omar' or memory:net=False
    if not key and (lid=='c09_n10' or ch==6 and not since('c06_n6') or ch==13 and not since('c13_n5')):net=False
    apron=net and since('c02_n9')
    coats=()
    if ch in (10,11,12):coats=('OMAR','ROSIE')
    if snow and key in ('lc_omar','lc_gate','lc_town','lc_field','lc_hill','lc_station'):
        coats=('OMAR','ROSIE') if net else ('BEN','OMAR','ROSIE')
    spoon='BEN' if since('c08_n9') and not since('c11_n8') else 'GRUBB'
    ring='BELL' if since('c11_n6') else 'bag' if since('c05_n11') else 'bench' if lid=='c05_n10' else None
    box=REPLY if since('c13_n7') else EMPTY if since('c09_n5') else None
    day=('Nov 3','Nov 3','Nov 4–13','Nov 13–23','Nov 24','Nov 24–Dec 9',
         'Dec 4–11','Dec 17','Dec 19','Dec 20','Dec 20','Dec 20–21','January–spring')[ch-1]
    if preview:day='Dec 20'
    if memory:day='four winters ago'
    if ch==7:day='Dec 11' if since('c07_n8') else 'Dec 4' if lid=='c07_n1' else 'Dec 5–11'
    if ch==6:day='Dec 1–9' if since('c06_n6') else 'Nov 24–30'
    return dict(day=day,world=world,saturation=round(sat,3),snow=snow,lunches=None if memory else lunches,
        days=days,hairnet=net,apron=apron,coats=coats,spoon=spoon,ring=ring,box=box,
        contents='bad' if since('c13_n7') else 'cheese' if since('c09_n9') else None,
        labels=('SLEEPY','BRAVE','WASP','CALM','GRANDMA','ANNOYED') if ch>=3 else (),
        disguise=ch in (10,11),wedding=lid=='c13_n2' or (lid=='c05_n9' and key!='lc_cafeteria'))

def clothes(who,line,stage=''):
    a=state(line,stage)
    if who=='BEN' and a['hairnet']:return 'kitchen' if a['apron'] else 'net'
    if who=='GRUBB' and a['disguise']:
        lid=line if isinstance(line,str) else line['id']
        return 'reveal' if ORDER[lid]>=ORDER['c11_n8'] else 'disguise'
    if a['wedding'] and (who=='BELL' or who=='GUS' and a['world']=='spring'):return 'wedding'
    if who in a['coats']:return 'winter'
    return None

C.VERSIONS['GRUBB','reveal']=dict(C.VERSIONS['GRUBB','disguise'],shades=False)
C.VERSIONS['BEN','net']=dict(net=True)

# lc_people draws Ben's bib whenever net=True. Separate the two on opening day.
def _opening_shirt(c,ch,p,*args):
    if p['_who']=='BEN' and p['_s'].get('net') and p['_s'].get('costume')!='apron':
        return C._shirt(c,ch,p,*args)
    return C.garment(c,ch,p,*args)
K._garment=_opening_shirt
