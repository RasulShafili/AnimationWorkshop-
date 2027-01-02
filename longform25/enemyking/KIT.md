# Enemy King shot kit
Import with `from ek_kit import *`. Use `ns=globals()` in each shots_cNN.py.
`line(ns,'c01_n3',shot1,shot2,cues=['push'])` registers two S objects. cut aliases line. Supply one cue per cut. beat(stage,camera,action,size='medium',dlg=False) is the raw filmkit tuple builder for manual CUTS.
F has f.t shot seconds, f.T film clock, f.p fraction, f.u(a,b) eased fraction, f.word('shoe') seconds since word. Queue f.put(depth,lambda c:...), f.on(who,(x,y),move='idle',d=1,after=callback), f.walk(who,x0,x1,y), f.live(**options). A/B/C are places, P people, T things.
S accepts push=True or factor, pan=(dx,dy,endZoomFactor), tilt=dy, track=lambda local,absolute:(cx,cy), whip=V(...), parallax='lamp'/'branch'/'shoulder' or painter(c), shake=True or hit fraction, mem=True, still=True, live=dict(...), dlg=False. V uses plate width. Chapter light automatic. Chapter changes automatically use the lace. To override, mark last shot transition='out' and next first transition='in'. Speech uses named rigs automatically.
SHOE(big,small,stage,tie=lambda f:f.u(),big_d=-1,x=1200,y=1100,BIG={},SMALL={}) fixes the knot at x. d is facing. Use BIG and SMALL for wardrobe and expression.
BACKSTEP(stage,x=1040,y=1100,steps=3,feet=False,SMALL={},BIG={}) follows Ben and Rufus.
CHAIN(f,people,y,t,crawl=0,pull=0,x=1200,d=-1,k=None,above=False,distance=None,poses={}) queues first person to last, x at first hands. d=-1 red reaches left. d=1 white reaches right. pull moves d*distance plate pixels. Returns [(grip_x,boot_x),...]. Use one k and distance for a common path. Pass poses by name.
LOWWORLD(stage,hero='BEN',people=P.WHITE), CARRY(stage,hero='BEN',people=two_ids) return S. DOMINO(f,x=500,y=1130,n=8,gap=190,h=410,progress=f.p,d=1,z=1300) queues posts.

## Executable shot examples
Run in a loaded film. Each row gives line ID, S, preview fraction. Use the S in line(), never register the whole gallery as a chapter.
```python
from ek_kit import *
def pair(f):LOOKUP(f,'BEN','RUFUS',y=1100)
def plate(f,c):
    wood(c)
    bridge(c,1,-.3)
def links(f):
    CHAIN(f,['RUFUS','RUBY','BAKER','TEACHER'],1050,f.t,x=290,k=.56,crawl=f.p)
def aerial(f):
    CHAIN(f,['RUFUS','RUBY','BAKER','TEACHER'],950,f.t,x=290,k=.56,above=True,pull=f.p,distance=120)
def near(f,c):palm(c,390,860,11,skin='MUM')
cross=CROSS(BR,BR,V(1200,805,1130),pair,pair,order='NO')
match=MATCH(S(BR,V(1200,805,1130),pair),S('ek_bank',V(1200,805,1130),pair))
examples=[
 ('c01_n3',SHOE(tie=lambda f:f.p),.84),
 ('c06_n5',SHOE('RUFUS','BEN',BR),.65),
 ('c07_n26',SHOE('MUM','RUFUS','ek_bank',SMALL=dict(crown=False)),.89),
 ('c08_n8',SHOE('BEN','GIRL','ek_newbridge',big_d=1),.87),
 ('c03_n2',BACKSTEP(),.42),
 ('c03_n5',BACKSTEP(feet=True),.58),
 ('c07_n12',S(BR,V(815,982,1410),links),.48),
 ('c07_n19',S(BR,V(760,950,1550),aerial),.55),
 ('c06_n1',LOWWORLD(),.47),
 ('c03_n6',CARRY(),.52),
 ('c07_n4',S('ek_under',V(1200,900,1900),DOMINO,shake=.5),.51),
 ('c01_k1',PAIR(BR,LOOKUP,y=1100),.56),
 ('c01_n1',IN(BR,V(1200,805,1130),pair,parallax='branch'),.41),
 ('c01_n8',ins(plate),.48),
 ('c07_n18',RACK(BR,V(1200,805,1130),near,pair),.46),
 ('c05_n8',cross[0],.48),('c05_n9',cross[1],.48),
 ('c04_n5',match[0],.42),('c07_n25',match[1],.42),
 ('c02_n1',S(BR,V(1200,805,1130),pair,transition='in'),.01),
 ('c01_n4',S(BR,V(1150,840,1270),pair,whip=V(1290,770,1070),tilt=-30),.55),
 ('c02_n6',PAIR('ek_home',SIDE,'BEN','MUM',x=1200,y=1100),.42)]
```

## Replay the gallery
From longform25/enemyking, in a fresh process after cast or place updates. The preview uses each line’s first registered beat as a timing sample. It writes only assets/kit_0.jpg through kit_5.jpg. The demo cuts exist only in this process.

```bash
ulimit -v 1500000
export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1 PYTHONPATH=../pipeline
python3 - <<'PY'
from filmkit import film,core
film.load('.')
exec(open('KIT.md').read().split('\x60\x60\x60python')[1].split('\x60\x60\x60')[0])
from filmkit import chapters
from dataclasses import replace
from PIL import Image
R=core.registry()
print('cast stand-in:', STANDIN, 'knot:',hasattr(T,'knot'))
print('places:',[getattr(mod,'__name__',None) for mod in (A,B,C)])
m=SimpleNamespace()
chapters.CH.insert(0,m)
images=[]
for i,(lid,g,p) in enumerate(examples):
    ns=vars(m);line(ns,lid,g)
    b=ns['CUTS'][-1][1][0]
    sh=next(s for s in R.shots if s.line['id']==lid)
    sh=replace(sh,stage=b[0],camera=b[1],size=b[2],action=b[3],dialogue=b[4])
    im=core.render_frame(sh.start+int((sh.stop-sh.start)*p),sh)
    images.append(im.resize((800,450)))
    if len(images)==4 or i==len(examples)-1:
        page=Image.new('RGB',(1600,450*((len(images)+1)//2)))
        for j,v in enumerate(images):page.paste(v,(j%2*800,j//2*450))
        page.save(f'assets/kit_{i//4}.jpg',quality=94);images=[]
print('rendered',len(examples))
PY
```

## Builder notes
- Use `PAIR(stage,LOOKUP,'BEN','RUFUS')` for a standing conversation. SIDE supplies two chairs and a table. WALK2 follows the lead stride. Pass a clear patch of floor. Default standing pair y is 1190.
- Live settings pass to the owner of the stage after paint. For a night shoe shot, supply the night stage and state from PLACES_A. The kit adds the chapter tint. Pass BIG and SMALL to preserve the costume from the adjacent cut.
- CHAIN places the first grip on x before motion. Use the returned coordinates to anchor props. The first body extends toward the bank opposite d. Supply a smaller k for a town-wide view. Avoid overriding reach and ankles in poses if you need automatic contact.
- RACK takes near(f,c) in screen pixels and far(f) in set coordinates. CROSS returns a list to unpack into line with one cue per cut. MATCH locks two supplied setups. Frame the matching object in both views.
- Use the speaker’s exact cast ID as the rig name. TALKBOX searches registered head circles. If even the smallest phrase cannot fit it leaves the frame clear. Reframe crowded dialogue and check every phrase.
- Set transition=False to suppress the automatic boundary on an individual shot. Inspect both sides when combining chapter files. Each lace half takes at most 0.55 seconds.
