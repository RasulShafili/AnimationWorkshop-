"""Heavier, winter crossing. Coordinates in plate pixels. See GORGE.md."""
import math
import random
from functools import lru_cache
import cairo
from filmkit.lib import K, M, A, SL, FX, OB
from la_core import box, rect, poly, oval, line as stroke, grad, halo, sky, label
from PIL import Image

ink, snow, teal, gold, cream = '24354b','fffefa','117678','ffba48','ffefca'
palette = ['b45548','228477','e89d37','9c628c','69934b','ce6b45','784c56']
VIEWS = ('wide','station','ben','line','cabin','land','above','hands','shoes','face')
sin, cos, pi = math.sin, math.cos, math.pi

def parse(key):
    base, _, v = key.partition('+')
    if base.startswith('hv_gorge_'):
        return base[9:].split(':')[0], ('snow' if v=='snow' else base.partition(':')[2] or 'day')
    if base in VIEWS:
        v = base
    v = v or 'wide'
    if v not in VIEWS:
        raise KeyError(key)
    return v, base.partition(':')[2] or ('dusk' if v=='land' else 'snow')

def pine(c,x,y,h):
    for i in range(3):
        b=y-i*h*.23
        w=h*(.27-.045*i)
        for k,col in [(1,'36576a'),(.74,'def6fa')]:
            poly(c,[(x-w*k,b-(1-k)*h*.35),(x,b-h*.54),(x+w*k,b-(1-k)*h*.35)],col,out=False)

def village(c,x,y,fair=False):
    c.save()
    c.translate(x,y)
    if fair:
        for i in range(12):
            a=i*pi/6
            X,Y=295+123*cos(a),-157+123*sin(a)
            stroke(c,[(295,-157),(X,Y)],'885969',5)
            box(c,X-16,Y,32,25,palette[i%7],7,2)
        oval(c,295,-157,119,119,'ffffff',7,.13)
        stroke(c,[(230,0),(295,-157),(356,0)],ink,12)
    for i in range(5):
        X=i*100
        h=64 if fair else (87,132,107,75,120)[i]
        box(c,X,-h,95,h,palette[(i+2)%7],4,3)
        for j in range(3):
            box(c,X+10+27*j,25-h,18,27,'ffda76',2,2)
        for j in range(6):
            poly(c,[(X+47,-h-54),(X-10+j*19,-h+6),(X+9+j*19,-h+6)],snow if not fair or j%2 else 'e67753',out=False)
        stroke(c,[(X-10,6-h),(X+47,-h-54),(X+104,6-h)],ink,4)
    if fair:
        pts=[(i*20,-150+43*abs(sin(i*pi/12))) for i in range(26)]
        stroke(c,pts,ink,4)
        for X,Y in pts:
            halo(c,X,Y,30,30,gold,.85)
            oval(c,X,Y,7,9,'fff8ae',1)
    c.restore()

def cliff(c,x,y,side):
    c.save()
    c.translate(x,y)
    c.scale(side,1)
    poly(c,[(-1200,0),(0,0),(-25,260),(60,430),(140,1420),(-1200,1420)],'53617a')
    for i in range(10):
        X=-100*i
        poly(c,[(X,20),(X-76,15),(X-36,400+i%3*133),(X+64,870)],['707d94','394f68','8592a4'][i%3],out=False)
        oval(c,X-50,6,69,22,'d2e5f5',out=False)
    box(c,-1200,-20,1220,40,snow,20,2)
    c.restore()

def scenery(c,v,light):
    rng=random.Random(71)
    sky(c,0,0,2400,1350,'dusk' if light=='dusk' else 'day',sun=(1780,310,107))
    if light=='snow':
        rect(c,0,0,2400,1350,'f5f0ff',.22)
    for j,col in enumerate(('b3c9df','849fbf','547693')):
        for i in range(-1,7):
            x=i*470+rng.randrange(240)
            y=140+j*246+rng.randrange(230)
            poly(c,[(x-690,y+690),(x,y),(x+925,y+690),(x+925,1350),(x-690,1350)],col,out=False)
            poly(c,[(x,y),(x+925,y+690),(x+255,y+520)],'52698b',a=.4,out=False)
            poly(c,[(x-233,y+233),(x,y),(x+300,y+224),(x+133,y+149),(x+173,y+242),(x,y+92),(x-130,y+249),(x-94,y+153)],'ecf7ff',out=False)
    for i in range(95):
        x=i*26
        pine(c,x,925+104*sin(x/240)+rng.randrange(65),rng.randrange(54,176))
    grad(c,0,985,2400,365,'7396b3','b2d4dd')
    river=[(1340+145*sin(i*.38)-i*10,990+14*i) for i in range(31)]
    for w,col in [(97,'dcf5fc'),(73,'4cacc3'),(31,'80dfde')]:
        stroke(c,river,col,w)
    for i in range(50):
        x,y=rng.choice(river)
        x+=rng.randrange(-48,48); y+=rng.randrange(-33,33)
        stroke(c,[(x,y),(x+17,y)],snow,3,.7)
    rect(c,0,0,2400,1350,'ffc693' if light=='dusk' else 'eaf7ff',.24)
    if v=='wide':
        for x,y,d in [(489,680,1),(1920,456,-1)]:
            cliff(c,x,y,d)
            village(c,x-490 if d==1 else x,y-18,d==-1)
            for i in range(6):
                pine(c,x-d*rng.randrange(460),y+3,rng.randrange(63,155))
        for x,y in [(564,520),(1850,285)]:
            stroke(c,[(x-55,y+151),(x,y),(x+48,y+151)],ink,20)
            box(c,x-105,y+126,215,26,'9a6246')
            oval(c,x,y,34,34,ink)
            oval(c,x,y,21,21,gold)
    elif v!='cabin':
        village(c,1840,846,True)
        cliff(c,1800,860,-1)


def wire(c,pts,w=14):
    stroke(c,pts,ink,w)
    stroke(c,[(x,y-w*.16) for x,y in pts],'8599a6',w*.22)

def car(c,x,y,s,u=0,swing=0,people=None,rosie=8,wave=False,door=0,emo='neutral',listen=False,exit_shift=0,rear_rail=False,stop_wave=False):
    # Local pivot at the cable. Two stepped banks, lower left sliding door.
    c.save()
    c.translate(x,y); c.scale(s,s); c.rotate(swing)
    stroke(c,[(-157,174),(0,16),(157,174)],ink,27)
    box(c,-86,-22,172,51,teal,21,7)
    for X in (-54,54):
        oval(c,X,0,16,16,gold,5)
    box(c,-686,137,1372,811,teal,175,13)
    box(c,-665,168,1330,724,cream,147,7)
    box(c,-618,221,1236,490,'284258',101,8)
    c.save()
    c.new_path()
    c.rectangle(-599,242,1198,455); c.clip()
    people=list(people) if people is not None else [None if i==8 and rosie is None else 'X%d:adult'%i for i in range(12)]
    if rosie is not None and 0<=rosie<len(people):
        people[rosie]='ROSIE'
    if rosie is None and people and len(people)>8 and not people[8]:
        box(c,-191,483,190,222,"4a7c80",30,4)
    for i,who in sorted(enumerate(people),key=lambda pair: (pair[0]//6,pair[1]=="ROSIE")):
        if rear_rail and i==6:
            box(c,-600,482,1200,30,teal,6,4)
        if not who:
            continue
        X=-480+192*(i%6)
        if (wave or stop_wave) and rosie==8 and i>=6:
            X+=(-15,-24,-24,20,15,10)[i-6]
        Y=364+218*(i//6)
        if who=="ROSIE": X-=351*exit_shift
        if who=='ROSIE':
            oval(c,X,Y-39,95,101,'ec76ad',6)
        if stop_wave and who=='ROSIE':
            surf=passenger(who,i,emo,1,stopped=True)
        else:
            surf=passenger(who,i,emo,round(12*u)%60 if wave and who=='ROSIE' else -1)
        c.save()
        if i<6:
            c.rectangle(-610,236,1220,258); c.clip()
        if listen and who=='ROSIE':
            c.translate(2*X,0); c.scale(-1,1)
        c.set_source_surface(surf,X-206,Y-164)
        c.paint()
        c.restore()
    rect(c,-600,240,1200,460,'a7ecff',.07)
    for X in (-568,352,437):
        poly(c,[(X,244),(X+42,244),(X-151,697),(X-193,697)],snow,a=.12,out=False)
    c.restore()
    box(c,-600,693,1200,34,teal,15,5)
    for X in (-526,526):
        oval(c,X,798,39,39,gold,7)
        oval(c,X-7,791,19,19,'fffbd0',out=False)
    for i in range(3):
        stroke(c,[(-116,774+i*19),(116,774+i*19)],teal,9)
    if door:
        # Recessed threshold and interior light.
        box(c,-614,236,407*door,651,'26394a',16,6)
        if door>.16:
            box(c,-601,826,380*door,42,'c98e53',7,4)
            for X in range(3):
                stroke(c,[(-590+X*29,847),(-575+X*29,847)],cream,5)
        stroke(c,[(-614+407*door,234),(-614+407*door,888)],teal,25)
    c.restore()

def crossing(c,v,u=0,t=.5,sag=0,fall=0,cable='tight',whip=0,**kw):
    drop=330*fall+185*sag
    if v=='cabin':
        y=137+drop*.43-88*(t-.5)
        wire(c,[(-40,y-78),(1200,y),(2440,y-180)],27)
        car(c,1200,y,1.05,u,**kw)
        return
    x=564+1286*t
    y=486-235*t+(112+drop)*4*t*(1-t)
    pts=[(564,486),(x,y),(1850,251)]
    if cable=='loose':
        pts=[pts[0],((564+x)/2,(486+y)/2+70+whip),pts[1],((1850+x)/2,(251+y)/2+70-whip*.62),pts[2]]
    wire(c,pts)
    car(c,x,y,.221,u,**kw)

def draw(c,key,u=0,**kw):
    c.save()
    try:
        r=_view(c,key,u,**kw)
        if parse(key)[1]=='snow':
            FX.snow(c,0,0,u*.39,1350,width=2400,k=.37)
        return r
    finally:
        c.restore()

def _view(c,key,u=0,**kw):
    v,light=parse(key)
    if v=='face': return face(c,u,**kw)
    if v=='shoes': return shoes(c,u,**kw)
    if v=='hands': return hands(c,u,**kw)
    if v=="above": return overhead(c,u,**kw)
    if v=="line": return rescue(c,u,**kw)
    scenery(c,v,light)
    if v in ("station","ben"): return station_art(c,v,u,**kw)
    if v=="land": return landing(c,u,**kw)
    crossing(c,v,u,**kw)

def picture(key,u=0,width=800,**kw):
    h=round(width*9/16)
    surf=cairo.ImageSurface(cairo.FORMAT_RGB24,width,h)
    c=cairo.Context(surf); c.scale(width/2400,h/1350)
    draw(c,key,u,**kw)
    return Image.frombytes('RGB',(width,h),bytes(surf.get_data()),'raw','BGRX')

def sheet(name,cases):
    im=Image.new('RGB',(1600,450*((len(cases)+1)//2)))
    for i,(key,kw) in enumerate(cases):
        im.paste(picture(key,**kw),(800*(i%2),450*(i//2)))
    im.save('assets/gorge_'+name+'.jpg',quality=91)

def overhead(c,u=0,t=.5,sag=0,fall=0,cable='tight',**kw):
    grad(c,0,0,2400,1350,'789cb6','c6e3ee')
    path=[(1170+146*sin(i*.24),i*30) for i in range(-3,50)]
    for w,col in [(315,'a7c8d9'),(194,snow),(154,'479fb4'),(116,'79ced6'),(26,'aae6e5')]:
        stroke(c,path,col,w)
    rng=random.Random(18)
    for side in (1,-1):
        c.save()
        if side<0:
            c.translate(2400,0); c.scale(-1,1)
        for j,col in enumerate(('788baa','526981','3a5067',snow)):
            pts=[(850-121*j+rng.randrange(-65,65),i*90) for i in range(17)]
            poly(c,[(0,-50),*pts,(0,1450)],col,out=False)
        for i in range(46):
            pine(c,rng.randrange(410),rng.randrange(1430),rng.randrange(70,174))
        for i in range(11):
            box(c,240,442+i*39,357,39,'b27d54',3)
        oval(c,534,615,57,57,ink)
        oval(c,534,615,36,36,gold)
        c.restore()
    x=534+1332*t
    y=553+80*sag
    wire(c,[(534,553),(x,y),(1866,553)],18)
    car(c,x,y,.28-.105*fall,u,**kw)

def wheel(c,x,y,r,a):
    for dx in (-.84,.84):
        stroke(c,[(x,y),(x+r*dx,y+2.52*r)],ink,43)
    for radius,color in [(1,ink),(.94,'a96441'),(.79,'efae57'),(.73,'444554')]:
        oval(c,x,y,r*radius,r*radius,color,4)
    for i in range(10):
        b=a+i*pi/5
        X,Y=x+.86*r*cos(b),y+.86*r*sin(b)
        stroke(c,[(x,y),(X,Y)],'ce8141',.13*r)
        oval(c,X,Y,.039*r,.039*r,cream,2)
    oval(c,x,y,.27*r,.27*r,'e3aa55',6)
    oval(c,x,y,.13*r,.13*r,ink)

def weight_art(c,x,y,state,u,drop):
    new=state=='new'
    rust='abc7d2' if new else 'b16238'
    broken=state in ('break','falling','gone')
    c.save()
    c.translate(x,y)
    if state=="groaning":
        for d in (-1,1):
            stroke(c,[(d*76,28),(d*108,69),(d*80,112)],ink,10)
        c.rotate(.037*sin(35*u))
    box(c,-37,-30,74,75,rust,9,7)
    def hook(pts):
        stroke(c,pts,ink,44)
        stroke(c,pts,rust,30)
        stroke(c,[(X-4,Y) for X,Y in pts],'f9d8a4',5)
    hook([(0,27),(-42,69),(-46,96)])
    if not broken:
        hook([(-46,96),(-36,126),(0,139),(40,121),(53,83)])
        if not new:
            for i in range(11):
                oval(c,-44+i%3*5,72+i*4,4,5,'743c2b',out=False)
    else:
        for i in range(6):
            a=i*pi/3
            if state!="gone" and drop<.17:
                stroke(c,[(-46+35*cos(a),96+35*sin(a)),(-46+77*cos(a),96+77*sin(a))],gold,8)
    if state!='gone':
        c.translate(0,790*drop**2 if broken else 0)
        if broken:
            hook([(-41,118),(-32,141),(7,152),(44,136),(60,103)])
        stroke(c,[(0,188),(0,108)],ink,36)
        stroke(c,[(0,188),(0,108)],'8198a7',19)
        box(c,-185,170,370,288,'426477' if new else '414455',38,10)
        for b in (180,391):
            box(c,-196,b,392,55,'78949f' if new else '635760',15,6)
            for X in range(-162,180,54):
                oval(c,X,b+25,8,8,'ced2c1',3)
        box(c,-145,252,290,120,'eab860',10,5)
        label(c,'7 TONS',0,312,62,ink)
    c.restore()

def board(c,x,y,w,h,dy,col):
    pts=[(x,y),(x+w*.51,y+dy),(x+w,y)]
    poly(c,[*pts,*[(X,Y+h) for X,Y in reversed(pts)]],col,5)
    for j in range(3):
        stroke(c,[(X,Y+9+j*h*.29) for X,Y in pts],'6f4233',2,.5)
    for X in (x+25,x+w-25):
        oval(c,X,y+h*.52,6,6,'c6ac8a',3)

def platform(c,x,y,s,damage,doors,plank):
    c.save()
    c.translate(x,y); c.scale(s,s)
    bend=damage**2*58
    stroke(c,[(-437,358),(458,358)],ink,43)
    stroke(c,[(458,358),(458,0)],ink,43)
    for i in range(9):
        oval(c,-690+135*i,-150,81,18,snow,out=False)
    for X in (-540,408):
        stroke(c,[(X,-48),(-437,358)],ink,52)
        stroke(c,[(X,-48),(-437,358)],'8b5235',37)
    for i in range(5):
        c.save()
        if i==4 and damage>=.88:
            c.translate(400,65+plank**2*810); c.rotate(-.93*plank); c.translate(-400,-65)
        board(c,-730,-157+i*55,1250,56,bend,['bb7449','dc975f'][i%2])
        c.restore()
    if damage:
        path=[(-10,0),(52,26),(8,41),(103,59),(79,63),(153,66),(251,69)]
        for d in (-1,1):
            stroke(c,[(d*X,Y+bend-15) for X,Y in path[:2+int(5*damage)]],ink,5+10*damage)
            if damage>.47:
                stroke(c,[(d*233,bend-16),(d*369,bend-57),(d*404,bend-48),(d*471*damage,bend-95)],ink,9)
                stroke(c,[(d*103,bend+44),(d*177,bend+36),(d*206,bend+48),(d*384*damage,bend+31)],ink,8)
    for i in range(doors):
        c.save(); c.translate(-375,bend-56-i*29); c.rotate((i-.5)*.09)
        box(c,0,0,761,97,'72452f',8,6)
        box(c,0,-16,761,94,'e6ac65',8,5)
        for X in (32,335):
            box(c,X,0,273,58,'aa693e',6,4)
            box(c,X+10,10,251,39,'cf8a52',5,2)
        oval(c,710,22,17,14,gold,5)
        c.restore()
    c.restore()
    return y+s*(bend-doors*29)

def holder(c,u,x,y,s,tail=False,face=None):
    H=K.height('BEN',s)
    p=M._floor_sit(1,'BEN')
    p.update(emo='focused',no_shadow=True)
    p.update(face or {})
    Y=y-H*(.343+.009*sin(u*5))
    hands=dict(l=(x+.092*H,Y),r=(x+.241*H,Y))
    p=A.touch(p,'BEN',x,y,s,**hands)
    wire(c,[(-40 if tail else x+.03*H,Y),hands['r'],(1374,350)],24)
    return K.draw(c,'BEN',x,y,p,u,s)

def station_art(c,v,u=0,weight='hanging',cable=None,drop=0,damage=0,doors=0,plank=None,
                face=None,turn=0,holder_fn=None,**kw):
    close=v=='ben'
    if cable is None:
        cable='ben' if close else ('loose' if weight in ('break','falling','gone') else 'tight')
    held=cable in ('ben','line')
    if held: weight='gone'
    if plank is None: plank=max(0,(damage-.88)/.12)
    c.save()
    if close:
        c.translate(-886,-492); c.scale(2.05,2.05)
    cliff(c,575,728,1)
    for i in range(6):
        pine(c,i*89,713,315+i%3*113)
    for X in (1200,1870):
        stroke(c,[(X,700),(X,1480)],ink,51)
        stroke(c,[(X,700),(X,1480)],'798796',31)
    for Y in (755,1187):
        box(c,1170,Y,732,43,'465463',6,5)
        for X in range(1190,1900,72):
            oval(c,X,Y+20,6,6,cream,2)
    wheel(c,1540,350,166,turn)
    wire(c,[(1540+166*cos(i*pi/48),350+166*sin(i*pi/48)) for i in range(48,78 if cable=="loose" else 73)]+[(2460,86 if cable!='loose' else 497)],24)
    if not held:
        end=575 if weight!='gone' else 477
        wire(c,[(1374,350),(1374,end)],24)
        weight_art(c,1374,end,weight,u,drop)
    y=platform(c,834,710,.78,damage,doors,plank)
    r=(holder_fn or holder)(c,u,834,y,1.48,cable=='line',face) if held else None
    c.restore()
    return r

def landing(c,u=0,t=0,door=0,bridge=0,**kw):
    cliff(c,780,1050,1)
    stroke(c,[(756,1320),(1000,1050)],ink,46)
    for i in range(8):
        pine(c,i*97,1000,380+110*(i%4))
    for i in range(7):
        board(c,-40,958+i*53,1100,54,0,['bd7548','e4a062'][i%2])
    x=1740+t*2240
    wire(c,[(-40,205),(x,196),(max(2540,x+240),78)],22)
    car(c,x,196,.91,u,door=door,**kw)
    for i in range(3):
        if bridge:
            board(c,948,1000+i*45,477*bridge,46,0,'de9c5b')

def ranks():
    row=[]
    for j in range(100):
        i=99 if j==1 else j-int(j>1)
        z=1/(1+.23*j)
        row.append((i,80+2040*z,195+500*z+95*z*z,round(745*z),1))
    yield row

def depth(i):
    return .44 if i==99 or (i and not i%2) else .62

@lru_cache(maxsize=275)
def puller(i,H,d,active,phase=0,settle=0,chest=False):
    granny=12<=i<=14
    player=i<12
    if i==0:
        who='BROCK' if 'BROCK' in K.CAST else 'TANK'
    elif i==99:
        who='OMAR'
    elif player:
        who=K.extra(211+i,'teen','m')
    elif granny:
        who=K.extra(110+i,'elder','f')
    else:
        who=K.extra(410+i)
    k=H/K.height(who)
    surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,round(H*1.2),round(H*1.6))
    c=cairo.Context(surf)
    c.translate(.6*H,.8*H)
    p=M.pose('pull' if active else 'run',phase*.16,d,who)
    p.update(no_shadow=True,emo=('focused','angry','shout','focused')[i%4])
    floor=(.50 if chest else depth(i))*H
    if active or settle:
        p.update(lean=-d*.245,motion_yaw=d*.78)
        p['ankles']={'l':(-.081+.051*phase,-.0385-.04*max(0,phase)),
                     'r':(.164-.051*phase,-.0385+.04*min(0,phase))}
        a,b=M.lead(d)
        pts={a:(d*.173*H,.016*H),b:(d*.065*H,-.016*H)}
        if i==99:
            pts['l']=(.027*H,.068*H)
        p=A.touch(p,who,0,floor,k,**pts)
        if settle:
            p=A._mix(M.pose('run',phase*.16,d,who),p,settle,who)
            feet=p['ankles']
            lead=max(feet,key=lambda side:feet[side][1])
            feet[lead]=(feet[lead][0],-.0385)
    color='9a3938' if player else palette[i%7]
    r=K.draw(c,who,0,floor,p,0,k,top=color,outfit='varsity' if player else 'hoodie')
    if granny:
        # Crook over the forearm, folded canopy pointing down.
        c.save()
        c.translate(*r['arms'][0][1]); c.scale(H,H); c.rotate(.31)
        stroke(c,[(-.046,0),(-.046,-.036),(0,-.036),(0,.37)],ink,.013)
        poly(c,[(-.05,.079),(.05,.079),(0,.35)],'ab3152',lw=.008)
        stroke(c,[(-.032,.17),(.032,.17)],gold,.016)
        c.restore()
    if i==99:
        shoulder,elbow,wrist,_=next(a for a in r['arms'] if a[2]==r['hands']['l'])
        oval(c,wrist[0]+.03*H,wrist[1]+.008*H,.036*H,.036*H,'a8714c',lw=.007*H)
        stroke(c,[elbow,wrist],ink,H*.081)
        stroke(c,[elbow,wrist],snow,H*.067)
    return surf,H,r['hands']

def spray(c,x,y,h,u):
    for j in range(17):
        f=(u*2+j*.381)%1
        oval(c,x+h*f*(.1+.04*(j%5)),y-h*f*(1-f)*(.24+.15*(j%4)),
             h*.018,h*.012,snow,a=1-f*f,out=False)

def rescue(c,u=0,count=100,slide=0,step=0,state=None,arrival=None,chest=False,slots=None,**kw):
    if state=='grab': step=-.28*(1-min(1,u*3))
    if state=='lean': step=.32*min(1,u*2)
    sky(c,0,0,2400,1350,'day',sun=(1820,135,77))
    grad(c,0,218,2400,1132,'afc9dc','fffefa')
    for i in range(32):
        pine(c,i*81,176+21*sin(i),90+i%4*42)
    if state=='walk_back' and not step: step=min(1,u)
    if state=='slip' and not slide: slide=min(1,u*2)
    row=slots or next(ranks())
    start=(0,195)
    batch=[]
    approaching=[]
    for i,x,y,h,d in reversed(row):
        active=i<count
        if not active and arrival:
            left=arrival(i)-u
            if 0<left and x-left*h*1.85>-.6*h:
                X=x-left*h*1.85
                Y=y+left*h*(.65 if i%2 else .38)
                settle=max(0,1-left/.26) if h>95 else 0
                surf,_,_=puller(i,h,d,False,int(10*(u+left*settle)+i)%4,round(settle*8)/8,chest)
                approaching.append((surf,X,Y,h,i))
        if not active: continue
        shift=(.108*slide-.13*step)*h
        x+=shift
        y+=shift*.33
        phase=round(sin(step*2*pi)*3)/3 if step and h>100 else 0
        surf,H,hands=puller(i,h,d,True,phase,chest=chest)
        oval(c,x,y+(.50 if chest else depth(i))*H,.25*H,.036*H,'516e96',a=.29,out=False)
        grips=[(x+X,y+Y) for side,(X,Y) in hands.items() if i!=99 or side=='r']
        batch.append((surf,x,y,H,grips,(.50 if chest else depth(i))))
    for j in range(0 if arrival else 6):
        h=42+j*7
        x=55+j*87+min(u,2)*42
        y=193+j*6+min(u,2)*12
        surf,_,_=puller(45+j,h,1,False,int(u*6+j)%4)
        oval(c,x,y+depth(45+j)*h,.22*h,.04*h,"516e96",a=.3,out=False)
        c.set_source_surface(surf,x-.6*h,y-.8*h); c.paint()
    prev=start
    for surf,x,y,h,grips,floor in batch:
        if chest:
            first=min(grips)
            if prev==start: lead_wire(c,start,first,.043*h)
            else: wire(c,[prev,first],.043*h)
            prev=first
        c.save()
        c.rectangle(x-.6*h,y-.8*h,1.2*h,1.6*h); c.clip()
        c.set_source_surface(surf,x-.6*h,y-.8*h); c.paint()
        c.restore()
        for X,Y in sorted(grips):
            dx,dy=X-prev[0],Y-prev[1]
            f=min(.42,.036*h/max(1,math.hypot(dx,dy)))
            if chest and prev==(X,Y): pass
            elif prev==start:
                lead_wire(c,start,(X,Y),.043*h)
            else:
                wire(c,[(prev[0]+dx*f,prev[1]+dy*f),(X,Y)],.043*h)
            prev=(X,Y)
            oval(c,X,Y,.045*h,.041*h,'753f2b' if h==745 else '43374a',lw=h*.008)
            stroke(c,[(X-.018*h,Y-.02*h),(X+.016*h,Y-.018*h)],'fbd7b4',.008*h)
        if slide and h>90:
            spray(c,x+.21*h,y+floor*h,h,u)
    if batch:
        wire(c,[(prev[0]+20,prev[1]),(2490,915)],31)
    else:
        lead_wire(c,start,(2490,915),34)
    for surf,X,Y,h,i in approaching:
        oval(c,X,Y+(.50 if chest else depth(i))*h,.20*h,.032*h,"516e96",a=.25,out=False)
        c.set_source_surface(surf,X-.6*h,Y-.8*h); c.paint()

def lead_wire(c,start,end,width):
    x,y=start
    dx,dy=end[0]-x,end[1]-y
    for i in range(36):
        a,b=i/36,(i+1)/36
        def at(t):
            return x+dx*t,y+dy*t-.018*dx*sin(pi*t)
        wire(c,[at(a),at(b)],3+(width-3)*b)

@lru_cache(maxsize=100)
def passenger(who,i,emo,phase,stopped=False):
    surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,412,434)
    c=cairo.Context(surf)
    u=phase/12
    p=M.pose("wave" if phase>=0 else "idle",u+.65,1 if i%6<3 else -1,who)
    p.update(no_shadow=True,emo='happy' if phase>=0 and not stopped else emo)
    if phase>=0:
        p["reach"]["r"]=(.239+.039*sin(13*u),-.89)
    K.draw(c,who,206,523,p,u,455/K.height(who),top='f57cb2' if who=='ROSIE' else palette[i%7])
    return surf

def resolve(key):
    v,light=parse(key)
    return 'hv_gorge_'+v+(':day+snow' if light=='snow' else ':'+light)

def register(v):
    key='hv_gorge_'+v
    points,zone,eye={
        'station':({'center':(520,711),'ben':(834,710),'queue':(307,706)},(301,656,1188,735),1.17),
        'ben':({'center':(824,964),'omar':(271,964)},(90,868,1450,1022),.89),
        'land':({'center':(631,1092),'exit':(1306,1092),'left':(267,1092)},(70,1002,998,1230),2.4),
        'line':({'center':(1200,1230),'brock':(2145,1240),'omar':(1830,1240)},(95,1180,2290,1300),2.54),
    }.get(v,({'center':(1200,1000)},None,2))
    cam=SL.R.Cam(275,eye,1350)
    zones=[]
    if zone:
        x,y,X,Y=zone
        zones=[[cam.world(*p) for p in [(x,y),(X,y),(X,Y),(x,Y)]]]
    SL.R.register(key,cam,{k:cam.world(*p) for k,p in points.items()},zones)
    SL.R.ENGINE_SETS.add(key)
    SL.R.MODULE[key]=__file__
    @SL.S.stage(key,native=True,info='Heavier gorge '+v)
    def paint(L,o):
        light='snow' if o['variant']=='snow' else o['tod']
        c=L.ctx['mid']
        if v=='face': face(c)
        elif v=='shoes': shoes(c)
        elif v=='hands': hands(c)
        elif v=='line':
            grad(c,0,0,2400,1350,'acceea',snow)
        elif v=='above':
            overhead(c,people=[])
        else:
            scenery(c,v,light)
            if v=='station': station_art(c,v)
            elif v=='ben': station_art(c,v,weight='gone',cable='loose')
            elif v=='land': landing(c,people=[])
            else: crossing(c,v,people=[])

for _v in VIEWS:
    register(_v)

def marks(key): return SL.marks(resolve(key))
def walk(key): return SL.walk(resolve(key))
def bake(key): return SL.bake(resolve(key))

def camera(key,name='wide'):
    if name=='wide': return (1200,675,.8)
    return {'hook':(1374,648,1.95),'weight':(1374,805,1.48),'ben':(872,617,1.05),
            'rosie':(1100,740,1.45),'team':(1688,915,1.35),'exit':(1260,799,1.15)}[name]

def live(s,**kw):
    s.put(-100,lambda c:draw(c,s.stage,s.u,**kw))

play=live

def wide(c,u=0,**kw): return draw(c,'wide',u,**kw)
def station(c,u=0,**kw): return draw(c,'station',u,**kw)
def ben(c,u=0,**kw): return draw(c,'ben',u,**kw)
def cabin(c,u=0,**kw): return draw(c,'cabin',u,**kw)
def land(c,u=0,**kw): return draw(c,'land',u,**kw)
def above(c,u=0,**kw): return draw(c,'above',u,**kw)
def line(c,u=0,**kw): return draw(c,"line",u,**kw)
def hands(c,u=0,slide=0,**kw):
    grad(c,0,0,2400,1350,'9abace','f7f8ef')
    c.save()
    c.translate(1190+110*slide,685+13*sin(5*u))
    c.rotate(.19)
    pairs=[]
    for i,(sleeve,glove) in enumerate(zip(('764566','cc8535','ac4549','288779','9b3433'),
                                          ('c45872','6d3f38','ffbd89','ffcf61','91583e'))):
        d=(-1)**i
        for side in (-1,1):
            x=-975+475*i+side*102
            pairs.append((x,d,i,side,sleeve,glove))
            path=[(x-300+side*88,-d*1200),(x-55+side*28,-d*310),(x,-d*86)]
            for col,w in [(ink,184),(sleeve,162)]:
                stroke(c,path,col,w)
            for y in (221,257):
                stroke(c,[(x-105,-d*y),(x+51,-d*(y+21))],cream,13)
            box(c,x-102,-d*146-39,191,78,sleeve,24,9)
            oval(c,x,-d*60,86,88,glove,9)
    stroke(c,[(-955,-300),(-955,-365),(-802,-365),(-778,-278),(-485,-218)],ink,25)
    poly(c,[(-726,-358),(-746,-199),(-510,-225)],"ae2b4b",lw=9)
    stroke(c,[(-659,-319),(-674,-208)],gold,23)
    wire(c,[(-1500,0),(1500,0)],123)
    for j in range(-26,27):
        stroke(c,[(57*j,-51),(57*j-38,51)],'566980',9)
    for x,d,i,side,sleeve,col in pairs:
        c.save()
        c.translate(x,0); c.scale(side,d)
        if i in (0,3):
            box(c,-83,-93,169,164,col,68,10)
            stroke(c,[(-54,-34),(-22,-8),(10,-34),(42,-8),(68,-34)],cream,11)
            if not i:
                for a in range(5):
                    oval(c,25*a-50,-66,7,7,gold,0)
        else:
            for j in range(4):
                box(c,-86+41*j,-86+8*abs(j-1),48,154-12*abs(j-1),col,23,7)
                stroke(c,[(-73+41*j,-47),(-61+41*j,-49)],cream,5,.48)
        oval(c,-69,-57,35,47,col,8)
        c.restore()
    c.restore()


def shoes(c,u=0,slide=0,**kw):
    grad(c,0,0,2400,1350,'90b2d1','c4dcee')
    for i in range(6):
        h=.46+.115*i
        x=73+188*i+24*i*i
        y=410+148*i
        for d in (-1,1):
            c.save()
            c.translate(x+h*d*163,y+d*63*h)
            c.scale(h,h)
            oval(c,14,0,215+slide*190,54,'819ebd',out=False)
            stroke(c,[(-193-180*slide,-5),(143,-5)],'aec8d8',43)
            c.translate(170*slide,-22)
            poly(c,[(-490,-2300),(-230,-2300),(91,-119),(-96,-104)],('40354a','282b3c','5e493f')[i%3],10)
            box(c,-117,-210,215,117,'393749',22,9)
            box(c,-134,-147,260,142,'f3ece1',42,10)
            box(c,-136,-103,358,109,'fffdfa',46,10)
            box(c,-135,-40,351,68,'524458',22,9)
            for j in range(7):
                box(c,-126+49*j,6,34,29,ink,4,2)
            stroke(c,[(-113,-89),(-24,-57),(37,-89)],palette[i],21)
            for j in range(3):
                stroke(c,[(33+j*29,-144+j*14),(26+j*29,-119+j*14)],ink,10)
            for j in range(9):
                oval(c,-129+j*49,43+13*sin(j),55,26+14*cos(j),snow,out=False)
            if slide:
                spray(c,160,-9,930,u+i*.12)
            c.restore()

def face(c,u=0,face=None,damage=0,doors=0,plank=0,**kw):
    scenery(c,'wide','snow')
    wire(c,[(564,520),(1575,595),(1850,285)],17)
    car(c,1575,595,.22,u,swing=.032*sin(3*u),emo='scared')
    x=835
    H=2110
    s=H/K.height('BEN')
    y=H+126+35*damage
    p=M.pose('idle',0,1,'BEN')
    p.update(motion_yaw=0,lean=0,look=(0,0),emo='scared',no_shadow=True)
    p.update(face or {})
    Y=1135+11*sin(5*u)
    p=A.touch(p,'BEN',x,y,s,l=(x-235,Y),r=(x+235,Y))
    r=K.draw(c,'BEN',x,y,p,u,s)
    a,b=sorted(r['hands'].values())
    wire(c,[(-70,a[1]+90),(a[0]-52,a[1])],93)
    wire(c,[(a[0]+52,a[1]),(b[0]-52,b[1])],93)
    wire(c,[(b[0]+52,b[1]),(2450,b[1]+160)],93)
    for X,Y in (a,b):
        for j in range(4):
            box(c,X-60+29*j,Y-44-6*sin(j),34,91,"f5c6a2",16,4)
    return r
