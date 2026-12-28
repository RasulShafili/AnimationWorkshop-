"""Saltby sets. Import before resolving stages. Queue live once per Scene."""
from math import sin,cos
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import box,rect,oval,line,poly,grad,halo,label,plant,floor_lines
R,S=SL.R,SL.S
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
ink,cream,teal,gold,red,wood='29334c','fff4d7','247b79','ffc054','de5547','89473c'
lens=R.Cam(510,1.85,1080)
actions={}

def stage(name,points,seats=None,views=None,zones=((0,930,2400,1350),),native=False):
    key='dr_'+name
    floor=[[lens.world(x,y) for x,y in [(a,b),(d,b),(d,e),(a,e)]] for a,b,d,e in zones]
    R.register(key,lens,{k:lens.world(*v) for k,v in points.items()},floor,
               seats={k:(*lens.world(x,y),'left' if face<0 else 'right') for k,(x,y,face) in (seats or {}).items()},
               framings=dict(high=(1200,800,1780),**(views or {})))
    R.ENGINE_SETS.add(key)
    R.MODULE[key]=__file__
    return S.stage(key,native=native,info='Saltby '+name)

def live(s,**options):
    name,tod=SL.parse(s.stage)[:2]
    if name in actions:
        actions[name](s.put,s.u,tod,**options)

def room(c,wall='f8daa6',trim=teal):
    grad(c,0,0,2400,920,wall,cream)
    rect(c,0,626,2400,300,trim)
    for x in range(0,2400,60): rect(c,x,626,5,300,ink,.22)
    box(c,-5,606,2410,28,wood)
    grad(c,0,920,2400,430,'ad7156','f7bd83')
    floor_lines(c,920,1350,wood)
    box(c,-8,890,2416,38,wood)

def glass(c,x,y,w,h,night=False):
    box(c,x-20,y-20,w+40,h+40,wood)
    grad(c,x,y,w,h,*(['22305a','b67185'] if night else ['77b9d7','fbe4ad']))
    c.save()
    c.rectangle(x,y,w,h); c.clip()
    for i in range(0,w,112):
        b=y+h*.62+60*sin(i)
        rect(c,x+i,b,112,y+h-b,'465578' if night else 'b78372')
        poly(c,[(x+i,b),(x+i+54,b-68),(x+i+112,b)],ink)
        for j in (18,66): rect(c,x+i+j,b+21,24,44,gold if night else cream)
    for i in range(0,w,225):
        line(c,[(x+i,y),(x+i,y+h)],cream,15)
        line(c,[(x+i+34,y+124),(x+i+95,y+30)],cream,11,.38)
    rect(c,x,y+h*.28,w,12,cream)
    c.restore()
    box(c,x-30,y+h,w+60,26,cream)

def lamp(c,x,y):
    line(c,[(x,-5),(x,y)],ink,9)
    halo(c,x,y+68,265,248,gold,.48)
    oval(c,x,y+61,40,38,cream)
    poly(c,[(x-44,y),(x+44,y),(x+100,y+66),(x-100,y+66)],red)
    oval(c,x,y+66,99,12,'ffdc87')

def chair(c,x,y,d=1,tilt=0):
    c.save()
    c.translate(x,y); c.rotate(tilt); c.scale(d,1)
    for a in (-62,62):
        line(c,[(a,0),(a*.8,-97)],ink,22)
        line(c,[(a,0),(a*.8,-97)],wood,15)
    for a in (-68,64):
        box(c,a-8,-249,16,155,wood)
    box(c,-85,-257,168,57,'bd593c',18)
    box(c,-83,-113,166,29,wood)
    box(c,-82,-120,164,25,red,12)
    c.restore()

def tide(c,t,w):
    y=1350-392*w
    grad(c,0,y,2400,1350-y,'488895','214d69')
    for i in range(80):
        x=(i*223+32*sin(i+t))%2500-80
        b=y+(i*71%385)*w
        line(c,[(x,b),(x+37,b+4),(x+96,b-2)],cream if i%4 else gold,6,.36)
    line(c,[(x,y+4*sin(x*.024+t*3)) for x in range(0,2421,20)],'bceee2',12)

def flood(put,t,tod,state='dry',water=None,drift=None,street=False,cat=False,crest=None):
    w=max(0,min(1,dict(floating=1,flooding=.5,flooded=1).get(state,0) if water is None else water))
    if drift is None:drift=.55 if street and w else 0
    if w:
        put(1400,lambda c:tide(c,t,w))
    if street and w:
        height=(sin(w*3.14159)**2 if crest is None else crest)
        if height>.001: put(1398,lambda c:breaker(c,t,w,height))
    if cat and not street:
        import dr_ink
        put(870,lambda c:dr_ink.draw(c,"cat",445,704,245,t=t,view="wave",mic=False))
    if not street and tod=="night":
        for x in (310,1120,1790):
            put(800,lambda c,x=x:halo(c,x,195,302,285,gold,.65))
    if state=="good":
        put(800,lambda c:plant(c,817,704,.52))
    if state=='wet':
        for i in range(8):
            put(900,lambda c,i=i:oval(c,160+i*316,995+i*43%285,166,24,'82c6cd',0,.62))
    for i,x in enumerate((252,516,785,1570,1840,2110)):
        y=1110 if i in (1,4) else 1160
        if street and not w: continue
        def draw(c,x=x,y=y,i=i):
            if street:
                x=2660+i*350
            a=min(1,max(0,(w-.42)*3))
            x-=drift*4350
            if not a:
                oval(c,x,y,117,19,ink,0,.2)
            b=(1350-392*w+76+i%3*48 if street else min(y,1350-392*w+130+i%3*53))+a*8*sin(t*3+i)
            c.save()
            if a:
                c.rectangle(x-300,0,600,b-32); c.clip()
            chair(c,x,b,1,a*(.32*sin(i*7+2*t)+.22))
            c.restore()
            if a:
                oval(c,x,b-33,120,16,'5ea2aa',0,.85)
                line(c,[(x-92,b-38),(x,b-29),(x+105,b-38)],cream,6,.8)
        put(1410+i if w>.42 else y-10,draw)

@stage('cafe',dict(center=(1190,1090),bell=(977,1040),guest=(1360,1080),front=(1210,1270)),
       {f'chair{i+1}':(x,1110 if i in (1,4) else 1160,1 if i<3 else -1) for i,x in enumerate((252,516,785,1570,1840,2110))},
       dict(counter=(662,670,1260),six=(1200,864,2260)),
       ((906,951,1450,1350),(0,1210,2400,1350)))
def cafe(L,o):
    c=L.ctx['mid']
    room(c)
    glass(c,1300,173,940,594,o['tod']!='day')
    box(c,390,210,586,355,wood)
    box(c,410,230,546,315,'21454a')
    label(c,"BELL’S",684,333,78,cream)
    label(c,"•   C A F E   •",684,405,40,gold)
    label(c,"COCOA    /    PIE    /    TEA",684,488,29,cream)
    for x in (42,1010):
        for y in (310,490):
            box(c,x,y,217,24,wood)
            for j in range(3):
                box(c,x+12+j*65,y-82,51,82,(cream,red,gold)[j])
                box(c,x+8+j*65,y-92,59,17,teal)
    for x in (310,1120,1790):lamp(c,x,112)
    box(c,-20,740,940,212,teal)
    for x in range(0,900,151):box(c,x,774,131,153,'368b80')
    box(c,-20,704,966,54,wood)
    box(c,85,563,268,143,red,24)
    box(c,117,599,204,105,ink)
    for x in (155,235):box(c,x,649,60,55,cream)
    for j in range(3):
        oval(c,634,694-26*j,126,24,'d48a46')
        oval(c,634,685-26*j,124,17,cream)
    for j in range(5):oval(c,550+j*42,627,18,17,red)
    plant(c,2290,970,1.3)
actions['dr_cafe']=flood

def adapt(name,base,views=None):
    key='dr_'+name
    R.MODULE[key]=__file__
    if base in R.CAMS:
        R.ENGINE_SETS.add(key)
        for table in (R.CAMS,R.FLOORS,R.BLOCKS):table[key]=table[base]
    R.FRAMES[key]={**R.FRAMES.get(base,{}),'high':(1200,800,1780),**(views or {})}
    return S.stage(key,S.MARKS[base],S.WALK[base],base in S.NATIVE,
                   S.DEFAULT_TOD[base],S.PALS[base],info='Saltby '+name)

def cottages(c,x0,x1,y,w,seed,night):
    """A row of low fishing houses standing on the line y."""
    k=0;x=x0
    while x<x1:
        h=w*(.72+.2*((k*7+seed)%4)/3); b=w*(.86+.1*((k*5+seed)%3))
        rect(c,x,y-h,b,h+3,('f3dfc2','e9c9a6','f6ead6','d9e2dc')[(k+seed)%4])
        poly(c,[(x-w*.07,y-h),(x+b*.5,y-h-w*.46),(x+b+w*.07,y-h)],('b4553f','a24a3c','8d4a48')[(k+seed)%3])
        for j in (.2,.6):
            rect(c,x+b*j,y-h*.68,w*.17,w*.22,gold if night and (k+j*5+seed)%3>.6 else '6d8ea3')
        x+=b+w*.05;k+=1

def clear(c,x,y,w,h):
    c.save(); c.set_operator(0); c.rectangle(x,y,w,h); c.fill(); c.restore()

def bay(c,x0,x1,top,bottom,night,seed=0,tower=None):
    """Open sea at the end of the street: hills, houses across the bay, water."""
    poly(c,[(x0,top)]+[(x0+(x1-x0)*i/12,top-34-26*sin(i*.9+seed)) for i in range(13)]+[(x1,top)],'7ba08f')
    cottages(c,x0,x1,top+4,(x1-x0)/13 if x1-x0<900 else 74,seed,night)
    grad(c,x0,top,x1-x0,bottom-top,'5fb4c4','2f8fa6')
    for i in range(int((x1-x0)/26)):
        x=x0+(i*97)%int(x1-x0-60); y=top+12+(i*41)%max(1,int(bottom-top-20))
        line(c,[(x,y),(x+44,y)],cream,4,.55)
    if tower:
        x,h=tower
        poly(c,[(x-.13*h,top+14),(x-.085*h,top-h),(x+.085*h,top-h),(x+.13*h,top+14)],cream)
        for a,b in ((.08,.3),(.52,.74)):
            q=lambda v:.13-.045*v
            poly(c,[(x-q(a)*h,top-a*h),(x-q(b)*h,top-b*h),(x+q(b)*h,top-b*h),(x+q(a)*h,top-a*h)],'d2473f')
        rect(c,x-.075*h,top-1.16*h,.15*h,.16*h,'ffe08a')
        poly(c,[(x-.11*h,top-1.15*h),(x,top-1.32*h),(x+.11*h,top-1.15*h)],'d2473f')
        box(c,x-.3*h,top+6,.6*h,20,'8b8f96')

@adapt('street','city_street',dict(bell=(1850,668,1120)))
def street(L,o):
    S.DRAW['city_street'](L,o)
    # Saltby is a small harbour town: the street ends at the sea, not at towers
    f=L.ctx['far']; night=o['tod'] not in ('day','sunrise')
    clear(f,1050,0,517,790)
    f.save(); f.rectangle(1050,0,517,860); f.clip()
    bay(f,1000,1620,520,650,night,2,(1330,250))
    box(f,1000,642,620,40,'c9bca8')
    grad(f,1000,680,620,190,'cfc5b5','d8d0c3')
    poly(f,[(1238,682),(1380,682),(1530,870),(1085,870)],'858793')
    for y,h in ((700,16),(734,22),(778,28)):poly(f,[(1304-h*.16,y),(1312+h*.16,y),(1313+h*.2,y+h),(1303-h*.2,y+h)],cream)
    for a,b,y,w,sd in ((1040,1200,700,92,0),(1420,1580,700,92,1)):cottages(f,a,b,y,w,sd,night)
    for a,b,y,w,sd in ((1012,1100,790,132,3),(1490,1600,790,132,2)):cottages(f,a,b,y,w,sd,night)
    f.restore()
    c=L.ctx['mid']
    for i in range(7):
        for x in range(-200,2500,162):
            box(c,x+81*(i%2),1052+i*49,160,47,('ad9992','beada1','ac9893')[(x+i)%3],13,2)
    box(c,507,255,365,88,teal)
    label(c,'FISH STREET',689,317,45,cream)
    rect(c,1668,383,506,72,'246962')
    label(c,"BELL’S CAFE",1914,436,46,cream)
actions['dr_street']=lambda put,t,tod,**kw:flood(put,t,tod,street=True,**kw)

def table(c,x,y,w):
    for a in (x+32,x+w-68):box(c,a,y-185,36,185,wood)
    box(c,x,y-230,w,66,'b56743')
    box(c,x,y-230,w,38,'f5bd77')

@stage('art',dict(center=(1200,1090),teacher=(1530,1090),door=(2110,970),front=(1100,1290)),
       dict(ben=(643,1120,1),omar=(964,1120,-1)),
       dict(clay=(1520,815,965),door=(2100,685,820),page=(812,821,880)),
       ((512,968,2400,1030),(1100,1030,1290,1350),(1270,1020,1830,1120),(0,1215,2400,1350),(1860,940,2340,1350)))
def art(L,o):
    c=L.ctx['mid']
    room(c,'ffdea8','578c87')
    glass(c,57,156,670,560)
    for x in (320,1120,1730):lamp(c,x,89)
    for i,x in enumerate((293,895,1370)):
        for d in (-1,1):line(c,[(x+d*176,981),(x,290)],wood,25)
        box(c,x-167,355,334,414,cream)
        rect(c,x-143,381,286,362,('9dd1d2','fec37a','bca3cb')[i])
        oval(c,x+62,475,51,51,cream)
        poly(c,[(x-142,742),(x-142,621),(x-58,523),(x+32,661),(x+100,587),(x+142,636),(x+142,742)],teal)
        box(c,x-195,761,390,23,wood)
        box(c,x-42,328,84,50,wood)
    box(c,1910,278,367,642,wood)
    rect(c,1930,296,327,620,ink)
    for x in (643,964):chair(c,x,1120)

def art_live(put,t,tod,clay=0,opening=0,rain=1):
    def door(c):
        c.save(); c.translate(1930,296); c.scale(1-.92*opening,1)
        box(c,0,0,327,620,'c88753')
        box(c,53,49,220,244,'b9d8d6')
        box(c,55,326,213,66,cream)
        label(c,'ART',162,375,45,ink)
        oval(c,280,414,22,22,gold)
        c.restore()
        for i in range(50):
            x=500+i*117%202; y=169+(i*113+t*460)%505
            line(c,[(x,y+34),(x+10,y)],cream,4,.63*rain)
    def desks(c):
        table(c,492,1160,625)
        table(c,1312,1160,495)
        for j,color in enumerate((red,teal,gold)):
            box(c,518+58*j,877,51,66,color)
            box(c,512+58*j,868,63,17,cream)
        oval(c,1559,934,165,22,cream)
        oval(c,1559,921-36*(1-clay),108+48*clay,58-35*clay,'ad644c')
        oval(c,1528,875+35*clay,56,12,'cd8265',0)
    put(914,door); put(1190,desks)
actions['dr_art']=art_live

@stage('studio',dict(center=(1250,1270),host=(1750,1110),window=(2020,1000),left=(360,1080)),
       dict(left_guest=(694,1110,1),middle=(991,1110,1),right_guest=(1288,1110,-1)),
       dict(sofa=(1000,852,1440),window=(1960,510,860)),
       ((0,1160,2400,1350),(1560,930,2400,1350),(0,950,415,1350)))
def studio(L,o):
    c=L.ctx['mid']
    grad(c,0,0,2400,950,'ed8959','ffdf83')
    for x in range(0,2400,90):rect(c,x,0,8,950,cream,.24)
    box(c,335,217,1210,581,cream,48)
    grad(c,360,240,1160,540,'28899b','82dad0')
    oval(c,941,535,233,233,gold)
    label(c,'GOOD MORNING',940,456,96,cream)
    label(c,'SALTBY',940,599,158,ink)
    glass(c,1680,214,535,526)
    rect(c,0,900,2400,44,cream)
    grad(c,0,944,2400,410,'c17155','fbc68d')
    oval(c,1160,1118,975,165,teal)
    oval(c,1160,1118,911,143,'55ada6')
    for x in range(210,2400,480):
        box(c,x-60,-20,120,124,ink)
        oval(c,x,104,58,18,cream)
        halo(c,x,120,179,152,cream,.55)
    for x in (534,1360):box(c,x,1055,68,61,wood)
    box(c,452,789,1078,296,'da862b',64)
    for x in (540,840,1140):
        box(c,x,756,300,272,'ffcf41',40)
        box(c,x,1008,300,58,'ffe572',24)
        oval(c,x+150,877,12,12,'f1a32a')
    for x in (435,1433):box(c,x,903,110,178,gold,38)
    plant(c,2283,983,1.32)
    for x in (35,334,200):line(c,[(188,814),(x,1288)],ink,27)
    box(c,39,615,288,222,ink,20)
    poly(c,[(320,684),(413,634),(413,818),(320,771)],ink)
    box(c,73,657,177,116,'486079')
    label(c,'1',160,748,80,cream)

def broadcast(put,t,tod,opening=1,on_air=True):
    def pane(c):
        h=518*opening
        grad(c,1681,216,532,max(1,h),'7ab5cd','eceddd')
        if h>0:box(c,1672,210+h,552,19,cream)
    put(850,pane)
    if on_air:
        put(1300,lambda c:oval(c,175,605,37,16,red))
        put(1300,lambda c:halo(c,175,605,92,80,red,.6+.12*sin(t*5)))
actions['dr_studio']=broadcast

adapt('kitchen','kitchen',dict(pair=(1660,878,1030)))(lambda L,o:S.DRAW['kitchen'](L,dict(o,empty=True)))

def kitchen_live(put,t,tod,steam=1):
    def cook(c):
        for j in range(3):
            for i in range(6):
                a=(i/6+t*.46+j*.2)%1
                oval(c,1214+j*27+14*sin(9*a+j),731-155*a,12+18*a,17+22*a,cream,0,.16*(1-a)*steam)
    put(860,cook)
actions['dr_kitchen']=kitchen_live

adapt('mayor','office',dict(frame=(1210,445,841)))(S.DRAW['office'])

def mayor(put,t,tod,page=True,glint=1,artwork=None):
    def frame(c):
        box(c,434,392,315,73,ink)
        label(c,"MAYOR",591,445,44,gold)
        c.save()
        c.translate(1210,445)
        for k,color in enumerate(('824626',gold,'d08c32','ffde75','633c35')):
            box(c,-181+k*10,-202+k*10,362-k*20,404-k*20,color,5,2)
        if page:
            box(c,-121,-147,242,294,'fffcf1',3)
            if artwork:artwork(c)
            else:
                import dr_ink
                dr_ink.draw(c,"moon",0,99,22,t=t,glow_=0)
        halo(c,145*sin(t),-182,61,24,cream,.87*glint)
        c.restore()
    put(700,frame)
actions["dr_mayor"]=mayor

def high_view(im,key):
    """Pitch the complete uncropped scene downward. Return a PIL image at input size."""
    from PIL import Image
    x,y,z=camera(key,'high')
    m=marks(key)
    # Inverse pinhole rotation about camera X, with the optical centre at the horizon.
    f=m['foc']
    pitch=(y-m['yv'])/f
    cosine=1/(1+pitch*pitch)**.5
    w,h=im.size
    scale=.88*1920/z/w
    k=pitch*scale*cosine/f
    den=1+k*h/2
    a=scale*cosine*cosine
    b=scale*cosine**3
    coeff=(a,-x*k,x*den-a*w/2,0,b-y*k,y*den-b*h/2,0,-k)
    return im.transform(im.size,Image.Transform.PERSPECTIVE,tuple(v/den*(w/2400 if j<6 else 1) for j,v in enumerate(coeff)),
                        Image.Resampling.BICUBIC)

def velvet(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s)
    box(c,-148,-376,296,363,'641e40',55)
    box(c,-127,-354,254,270,'aa334a',46)
    for i in (-1,0,1):box(c,i*65-23,-295,46,155,'be4054',21,0)
    box(c,-142,-109,284,79,'852441',28)
    box(c,-141,-106,282,42,'de5052',19)
    for a in (-150,150):
        box(c,a-24,-169,48,170,ink,16)
        oval(c,a,-150,23,11,'10132e')
    c.restore()

@stage('cinema',dict(center=(1200,1260),aisle=(1697,1110),left=(693,1110)),
       dict(ben=(1044,1120,1),omar=(1356,1120,-1),side=(422,1120,1)),
       dict(pair=(1200,871,966)),((0,1160,2400,1350),(601,963,854,1350),(1545,963,1804,1350)),True)
def cinema(L,o):
    c=L.ctx['mid']
    grad(c,0,0,2400,1350,'141532','48223e')
    for x in range(0,2401,65):rect(c,x,0,23,666,'7d304b',.34)
    for x in (286,2114):
        box(c,x-48,286,96,145,gold,22)
        halo(c,x,358,271,283,'ff8253',.62)
    box(c,985,164,430,173,ink)
    oval(c,1200,253,61,61,'80bbcd')
    for j in range(3):
        for x in range(40,2550,244):velvet(c,x,657+108*j,.76)
    for x in (110,422,1044,1356,1978,2290):velvet(c,x,1120,1)
    for x in (690,1710):
        for y in (977,1075,1190):box(c,x-49,y,98,13,gold)

def projector(put,t,tod,light=.7):
    def beam(c):
        v=light*(.17+.035*sin(17*t))
        poly(c,[(1151,244),(1249,244),(2120,1030),(280,1030)],'b1d9ff',0,v,out=False)
        halo(c,1200,259,272,179,cream,light)
    put(810,beam)
    put(1320,lambda c:[velvet(c,x,1590,1.24) for x in range(50,2650,380)])
actions['dr_cinema']=projector

adapt('room','bedroom',dict(writing=(1340,800,888)))(S.DRAW['bedroom'])

def desk(put,t,tod,lamp=.7):
    put(890,lambda c:halo(c,1245,768,246,195,gold,lamp*(.44+.028*sin(6*t))))
actions['dr_room']=desk

adapt('garden','front_yard',dict(van=(1670,772,1440)))(S.DRAW['front_yard'])

def garden(put,t,tod,arrival=1,signal=1):
    def van(c):
        c.save(); c.translate(1030+1450*(1-arrival),1054); c.scale(.95,.95)
        oval(c,660,-12,715,59,ink,0,.26)
        box(c,391,-588,896,495,cream,49)
        poly(c,[(12,-100),(12,-283),(124,-317),(222,-537),(413,-537),(413,-100)],cream)
        poly(c,[(168,-316),(239,-501),(366,-501),(366,-316)],'35506a')
        box(c,205,-288,178,141,cream)
        box(c,300,-269,59,15,ink)
        box(c,9,-264,75,63,gold)
        box(c,0,-131,1299,53,ink)
        rect(c,413,-289,873,95,red)
        label(c,'SALTBY',819,-357,148,ink)
        label(c,'T E L E V I S I O N',835,-216,65,cream)
        for x in (221,1052):
            for r,col in ((107,'24243c'),(65,'9a9faa'),(32,ink)):oval(c,x,-104,r,r,col)
        box(c,724,-686,87,98,ink)
        c.translate(760,-741); c.rotate(-.54)
        oval(c,0,0,171,93,'adb5bc')
        oval(c,0,-36,171,68,cream)
        line(c,[(-115,-32),(0,-171),(115,-32)],ink,10)
        oval(c,0,-171,29,23,red)
        halo(c,0,-171,80,80,red,signal*(.5+.4*sin(7*t)))
        c.restore()
    put(1054,van)
actions['dr_garden']=garden

@stage('school',dict(center=(1270,1130),approach=(1375,1180),exit=(2200,1220)),
       dict(ben=(685,1180,1),omar=(1010,1180,-1)),
       dict(pair=(860,886,1110),ticket=(1120,976,500)),
       ((1270,1050,1470,1350),(0,1206,2400,1350)))
def school(L,o):
    S.DRAW['cafeteria'](L,dict(o,pal=S.PALS['cafeteria'][0],empty=True))

def lunch(put,t,tod,ticket=0):
    for x in (685,1010):put(1159,lambda c,x=x:chair(c,x,1180))
    def desk(c):
        table(c,442,1230,801)
        box(c,442,962,801,73,"f5bd77")
        if ticket:
            x=1200-124*ticket
            box(c,x-65,981,130,49,cream,4)
            rect(c,x-60,989,14,34,red)
            label(c,'CINEMA',x+6,1015,22,ink)
    put(1245,desk)
actions['dr_school']=lunch

adapt('beach','beach',dict(paper=(1230,1098,1150)))(S.DRAW['beach'])

def beach(put,t,tod,roll=1,wind=1):
    def paper(c):
        x=126+roll*2108
        oval(c,x,1260,150,40,wood,0,.27)
        poly(c,[(0,1100),(x,1100),(x,1288),(0,1288)],'fffdfa')
        line(c,[(i,1100-8*wind*sin(i*.02+t*4)) for i in range(0,int(x),12)],cream,7)
        box(c,x-77,974,154,251,'f0dbc0',55)
        grad(c,x-73,1016,146,214,'fffdfa','ebd6bc',True)
        oval(c,x,1226,76,63,'fff9ed')
        for r in (58,44,30,17):oval(c,x,1226,r,r*.8,'edceac' if r==17 else 'fffbef',3)
    put(1290,paper)
actions['dr_beach']=beach

@adapt('roof','rooftop',dict(moons=(1320,337,1370)))
def rooftop(L,o):
    S.DRAW['rooftop'](L,o)
    f=L.ctx['far']; night=o['tod'] not in ('day','sunrise')
    clear(f,-200,0,2800,900)
    bay(f,-100,2500,560,690,night,1,(1010,190))
    cottages(f,-60,2500,730,150,0,night)
    cottages(f,-140,2500,820,190,2,night)

def roof(put,t,tod,moon=0,fold=0):
    if moon:
        import dr_ink
        put(200,lambda c:dr_ink.draw(c,'moon',1100,226+171*moon,38*moon,t=t,fold=fold,glow_=1))
actions['dr_roof']=roof

def breaker(c,t,w,height):
    """A crest racing up the street with a curling lip and suspended spray."""
    c.save()
    c.translate(2390-1870*w,1350-392*w+14)
    c.scale(1,height)
    c.move_to(-416,0)
    c.curve_to(-155,-72,-88,-634,337,-542)
    c.curve_to(516,-490,546,-373,504,-328)
    c.curve_to(328,-474,239,-199,632,-87)
    c.line_to(2400,-37); c.line_to(2400,0); c.close_path()
    c.save(); c.clip()
    grad(c,-480,-600,3060,610,'9ef5e6','478895')
    for j in range(7):
        c.move_to(-275+j*68,0)
        c.curve_to(84,-122-j*37,35+j*20,-470,357,-505)
        c.set_source_rgba(.81,1,1,.29); c.set_line_width(13); c.stroke()
    c.restore()
    for i in range(34):
        a=i*.073
        x=253+242*cos(a); y=-362-176*sin(a)
        oval(c,x,y,37+9*sin(i+t*6),27+9*cos(i+t*5),'e1fff7',0)
        p=(i*.37+t*1.4)%1
        oval(c,x+154*p,y-600*p*(1-p),6+i%10,9+i%13,'d6fcff',0,1-p)
    c.restore()
