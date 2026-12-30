"""Port Penny in high summer. Plate 2400 x 1350, horizon 470. Call live once per scene frame.
ld_lane  Ben's street: white house, garage library, Mrs. Bloom's yellow house     (variants: +shut)
ld_lib   inside the garage: rack of 100 cards, desk, big book, clock              (tod gold / dusk / night)
ld_prom  the promenade: bakery, sea wall, boats                                   (+dance = bunting and posters)
ld_beach the beach with the long pier                                             (+gone, +new)
ld_under under the pier, water to the chest
ld_deck  on the pier, dance night                                                 (+hole)"""
from math import sin,cos,pi,exp
from random import Random
from filmkit.lib import SL,K,M,A,OB,FX
import la_nature as N
from la_core import box,rect,line,poly,halo,oval,grad,label,tree_round,floor_lines,string_lights,hedge
R,S=SL.R,SL.S
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
ink,cream,gold,coral,teal,white='26384a','fff6dd','ffc94a','ff7657','1b9aa0','fffdf6'
sets,views,actions={},{},{}
cam=R.Cam(470,2.5,1200)
DARK=('night','storm')
def ppm(y):return (y-470)/2.5
def state(tod,v):
    prefix,_,part=(v or '').partition('_')
    return (prefix,part) if prefix in('gold','dusk') else (tod,v or '')
def layout(key,extra,frames,zones,seats=None,base=1095):
    points=dict(center=(1200,base),left=(910,base),right=(1490,base),hero=(910,base));points.update(extra)
    f=dict(wide=(1200,675,2400),medium=(1200,825,1460),close=(910,765,800),low=(1200,900,1590));f.update(frames)
    views[key]=f
    floors=[[cam.world(x,y) for x,y in [(a,b),(d,b),(d,e),(a,e)]] for a,b,d,e in zones]
    chairs={k:(*cam.world(x,y),face,h) for k,(x,y,face,h) in (seats or {}).items()}
    R.register(key,cam,{k:cam.world(*p) for k,p in points.items()},floors,[],chairs,framings=f,z_main=cam.yz(base))
def stage(key):
    def reg(fn):
        sets[key]=fn;R.ENGINE_SETS.add(key);R.MODULE[key]=__file__
        @S.stage(key,native=True,info='Port Penny '+key)
        def draw(L,o):
            c=L.ctx['mid'];tod,v=state(o['tod'],o['variant']);fn(c,tod,v);light(c,tod)
        return fn
    return reg
def live(s,t=None,**o):
    key,tod,v=SL.parse(s.stage)[:3]
    tod,v=state(tod,v)
    if key in actions:actions[key](s.put,s.u if t is None else t,tod,v,**o)
def patch(c,p,col,a=1):poly(c,p,col,0,a,False)
def dot(c,x,y,r,col,a=1):oval(c,x,y,r,r,col,0,a,False)
def light(c,tod):
    tint=dict(gold=('ffa43a',.13),dusk=('d2488a',.17),night=('0b1450',.40))
    if tod in tint:rect(c,0,0,2400,1350,*tint[tod])
SKY=dict(day=('3fb4ee','c9f3f5'),gold=('66a8e0','ffd89a'),dusk=('5a4a9c','ff9f86'),night=('0e1748','3d4f9e'))
SEA=dict(day=('22b8c4','0d8ba6'),gold=('49b3b4','1d7f98'),dusk=('8a6fb0','3a4a86'),night=('223a86','0f1f55'))
def sky(c,tod,hz=470,sun=(1850,170)):
    grad(c,0,0,2400,hz+4,*SKY[tod])
    if tod=='night':
        r=Random(4)
        for i in range(120):dot(c,r.randrange(2400),r.randrange(0,hz-60),r.uniform(1.2,3.4),'fff6d8',.8)
        halo(c,430,150,230,230,'fff3c4',.5);dot(c,430,150,62,'fff7d6')
        for x,y,q in((-20,-14,12),(22,10,16),(4,30,8)):dot(c,430+x,150+y,q,'eadfb4')
    else:
        halo(c,*sun,420,420,'fff2ac',.7 if tod=='day' else .95);dot(c,*sun,66,'fffbe0')
        r=Random(9)
        for i in range(6):
            x,y=r.randrange(-60,2300),r.randrange(60,300);k=.6+.5*r.random()
            for a,b,w in((0,0,120),(80,-24,100),(165,0,120),(80,18,190)):oval(c,x+a*k,y+b*k,w*k,40*k,white if tod=='day' else 'ffe6cf',0,.88,False)
def sea(c,tod,hz=470,y1=900):
    grad(c,0,hz,2400,y1-hz,*SEA[tod])
    r=Random(6)
    for i in range(230):
        y=hz+4+(y1-hz)*r.random()**1.5;w=8+(y-hz)*.16;x=r.randrange(2400)
        line(c,[(x-w,y),(x+w,y)],white if i%3 else gold if tod!='day' else white,1.5+(y-hz)*.012,.34)
def coast(c,tod,x0=0,x1=2400,hz=470):
    """far headland with small white houses"""
    n=tod in DARK
    patch(c,[(x0,hz+2)]+[(x0+(x1-x0)*i/16,hz-26-52*abs(sin(i*.8+x0))) for i in range(17)]+[(x1,hz+2)],'2b3f7c' if n else '6fae86')
    r=Random(int(x0)+3)
    for i in range(int((x1-x0)/46)):
        x=x0+20+i*46+r.randrange(-8,8);h=r.randrange(24,46);y=hz-8-r.randrange(0,22)
        rect(c,x,y-h,34,h,'46579a' if n else r.choice(('fffaf0','fff0d8','ffe6de')))
        patch(c,[(x-5,y-h),(x+17,y-h-17),(x+39,y-h)],'2a3570' if n else r.choice(('ff8166','ef6a55','f29d6a')))
        rect(c,x+12,y-h*.6,9,11,gold if n else '7fb9c8')
def ripple(c,t,y0,y1,n=46,seed=2,col=white,a=.5,x0=0,x1=2400):
    r=Random(seed)
    for i in range(n):
        y=y0+(y1-y0)*r.random();x=x0+(r.random()*(x1-x0)+t*(8+6*(i%3)))%(x1-x0);w=18+(y-y0)*.18+18*r.random()
        q=.5+.5*sin(t*1.6+i)
        line(c,[(x-w,y),(x-w*.3,y-4*q),(x+w*.35,y+3*q),(x+w,y)],col,3,a*q)
def gull(c,x,y,k=1,d=1,t=0,fly=False,biscuit=False):
    c.save();c.translate(x,y);c.scale(d*k,k)
    if fly:
        q=sin(t*7)
        for s,col in((-1,'dfe7ea'),(1,white)):
            poly(c,[(-22,-30),(18,-32),(s*30-10,-62-58*q),(s*50-60,-52-70*q)],col,4)
    else:
        for x0 in(-8,9):line(c,[(x0,-26),(x0,0),(x0+13,0)],'f29d38',5)
    oval(c,-4,-44,46,26,white,5);poly(c,[(-46,-52),(-78,-46),(-44,-34)],'59687a',4)
    if not fly:oval(c,-14,-48,33,17,'aebac4',4)
    oval(c,36,-78,22,21,white,5);oval(c,43,-82,4,5,ink,0)
    line(c,[(35,-91),(49,-88)],ink,3)
    poly(c,[(54,-80),(82,-73),(55,-67)],'ffab2e',4)
    if biscuit:oval(c,86,-68,17,17,'d9a058',4);[dot(c,86+a,-68+b,2.4,'8e5a2c') for a,b in((-6,-4),(5,-6),(0,6),(8,4))]
    c.restore()

# ------------------------------------------------------------------ Ben's street
layout('ld_lane',dict(garage=(1070,1010),door=(330,1000),bloom=(2000,1010),kerb=(1200,1120)),
       dict(garage=(1070,760,1080),bloomh=(1960,740,1000),bus=(1330,800,1500),house=(520,680,1080)),[(20,965,2380,1335)])
def roof(c,x,y,w,h,col=coral,over=34):
    poly(c,[(x-over,y),(x+w*.12,y-h),(x+w*.88,y-h),(x+w+over,y)],col,6)
    for j in range(1,5):
        yy=y-h*j/5
        line(c,[(x-over+(w*.12+over)*j/5,yy),(x+w+over-(w*.12+over)*j/5,yy)],'c9493a' if col==coral else 'c98f2c',4,.6)
def window(c,x,y,w,h,shut=teal,lit=False,box_=True):
    for d in(-1,1):
        bx=x-w*.44 if d<0 else x+w
        box(c,bx,y-4,w*.44,h+8,shut,5,4)
        for j in range(5):line(c,[(bx+9,y+12+j*(h-10)/5),(bx+w*.44-9,y+12+j*(h-10)/5)],ink,3,.35)
    box(c,x,y,w,h,white,6,5);grad(c,x+10,y+10,w-20,h-20,'ffe08a' if lit else '6fc4dd','ffd15c' if lit else 'c8f0f0')
    line(c,[(x+w/2,y+6),(x+w/2,y+h-6)],white,8);line(c,[(x+6,y+h*.5),(x+w-6,y+h*.5)],white,8)
    if box_:
        box(c,x-14,y+h,w+28,28,'b5654a',5,4)
        for i in range(int(w/20)+1):dot(c,x-6+i*20,y+h-6-6*(i%2),13,('ff5f7e','ffd24a','ff8fb0')[i%3]);dot(c,x+4+i*20,y+h+4,9,'3f9f5c')
@stage('ld_lane')
def lane(c,tod,v):
    sky(c,tod);coast(c,tod,1380,1700);sea(c,tod,470,760)
    rect(c,0,700,2400,240,'8fd07c');hedge(c,1390,1640,905,120,'5fb562')
    # Ben's house
    box(c,40,420,660,520,white,4,6);roof(c,40,424,660,190);window(c,110,540,150,190);window(c,500,540,130,190)
    box(c,318,610,142,330,'2f6fc2',10,6);box(c,336,632,106,120,'bfe7ef',6,4);dot(c,440,790,9,gold)
    box(c,296,928,186,24,'d9cbb4',4,4)
    # the garage
    box(c,700,470,690,470,'fff3dd',4,6);roof(c,700,474,690,140,over=20)
    box(c,770,610,550,330,'33475a',4,7)
    # Mrs. Bloom's house
    box(c,1680,400,640,540,'ffe59a',4,6);roof(c,1680,404,640,200,'8d6fc0');window(c,1760,540,150,190,'8d6fc0');window(c,2120,540,130,190,'8d6fc0')
    box(c,1950,610,130,330,'d8497c',60,6);dot(c,2060,790,9,gold);box(c,1930,928,170,24,'d9cbb4',4,4)
    tree_round(c,1500,930,1.5,3,('5fb562','8fd07c','3f9f5c'))
    # paving and road
    grad(c,0,940,2400,170,'fbe9c4','f1d5a0')
    for x in range(-900,3400,170):line(c,[(1200+(x-1200)*.78,940),(x,1110)],'d9b27e',4,.7)
    line(c,[(0,1015),(2400,1015)],'d9b27e',4,.7)
    rect(c,0,1106,2400,26,'fffaf0');rect(c,0,1128,2400,8,'b9a988')
    grad(c,0,1134,2400,216,'8b95a8','78829a')
    for x in range(40,2400,330):poly(c,[(x,1236),(x+170,1236),(x+176,1256),(x-6,1256)],white,0)
def rolldoor(c,x,y,w,h,q):
    """garage door, q 1 = shut"""
    hh=h*q
    if hh<4:return
    box(c,x,y,w,hh,teal,3,5)
    for j in range(1,int(hh/52)+1):line(c,[(x+6,y+hh-j*52),(x+w-6,y+hh-j*52)],'0d6f78',5)
    box(c,x+w/2-34,y+hh-30,68,14,cream,6,3)
def lane_live(put,t,tod,v,door=0,sign=True,inside=True,**kw):
    def draw(c):
        c.save();c.rectangle(774,614,542,322);c.clip()
        grad(c,770,610,550,330,'6d5a49','b98d62')
        rack(c,820,650,20,17,kw.get('out',0));box(c,1080,800,190,140,'a4623c',6,5);box(c,1064,786,222,24,'d08a50',5,4)
        box(c,1120,752,90,36,'d8435a',5,4);rolldoor(c,770,610,550,330,door)
        c.restore()
        if sign:
            box(c,806,500,478,92,cream,20,7);label(c,"THE STRENGTH LIBRARY",1045,540,34,ink);label(c,"ONE TON EACH · BACK BY SIX",1045,574,23,'d8435a')
        ripple(c,t,480,690,14,3,white,.45,1392,1660)
    put(50,draw)
actions['ld_lane']=lane_live

# ------------------------------------------------------------------ the library in the garage
layout('ld_lib',dict(desk=(1130,1040),guest=(1560,1095),ben=(820,1080),rosie=(1130,1010),door=(1990,1060)),
       dict(desk=(1180,760,1000),rack=(520,560,760),clock=(1130,330,620),door=(1900,740,960),two=(1330,760,1000)),
       [(60,955,2340,1335)],base=1080)
CARD=('ff7d5c','ffc94a','2fa7a0','e7598b','8fc650','6a8fe0')
def rack(c,x,y,w,h,out=0,frame=True,missing=True):
    """ten by ten; a card that is out leaves a dark hole. Number one is always out."""
    if frame:box(c,x-.8*w,y-.8*h,11.6*w,11.6*h,'8a5636',10,max(3,.12*w))
    for i in range(100):
        xx,yy=x+i%10*w,y+i//10*h
        rect(c,xx+.06*w,yy+.08*h,.88*w,.84*h,'4a2f28')
        gone=(i==0 and missing) or (99-i)<out
        if not gone:
            rect(c,xx+.16*w,yy+.16*h,.68*w,.68*h,CARD[(i*7+i//10)%6]);rect(c,xx+.28*w,yy+.34*h,.44*w,.13*h,white,.9)
def clock(c,x,y,r,minute,rim=coral):
    oval(c,x,y,r,r,rim,6);oval(c,x,y,.84*r,.84*r,white,4)
    for i in range(12):
        a=i*pi/6;line(c,[(x+.66*r*sin(a),y-.66*r*cos(a)),(x+.76*r*sin(a),y-.76*r*cos(a))],ink,.05*r if i%3 else .09*r)
    for a,l,w in((minute/60*2*pi/12,.42,.10),(minute%60/60*2*pi,.64,.065)):line(c,[(x,y),(x+l*r*sin(a),y-l*r*cos(a))],ink,w*r)
    dot(c,x,y,.07*r,'d8435a')
@stage('ld_lib')
def lib(c,tod,v):
    grad(c,0,0,2400,930,'f7d9a8','ffecc6')
    for x in range(0,2400,120):line(c,[(x,0),(x,930)],'e0b987',4,.6)
    rect(c,0,60,2400,26,'c98f5c')
    # doorway to the street
    box(c,1700,210,600,730,'8a6a4c',6,7)
    c.save();c.rectangle(1716,226,568,704);c.clip();sky(c,tod,560,(2120,360));coast(c,tod,1700,2300,560);sea(c,tod,560,740)
    rect(c,1700,730,600,60,'8fd07c' if tod!='night' else '2f5a66');grad(c,1700,785,600,170,'fbe9c4','f1d5a0');light(c,tod);c.restore()
    # tools, bicycles of the old garage, posters
    for i,(x,h) in enumerate(((1395,190),(1440,150),(1490,210))):box(c,x,470-h*.4,15,h,'b5794a',5,3);box(c,x-20,470-h*.4-26,54,30,('8d98a6','d8435a','2f6fc2')[i],6,4)
    box(c,1360,330,190,18,'8a5636',4,3)
    box(c,880,170,500,96,cream,18,6);label(c,'BACK BY SIX',1130,238,58,'d8435a')
    box(c,890,470,180,230,white,4,5);label(c,'BE NICE',980,560,34,teal);label(c,'WITH IT',980,604,34,teal);dot(c,980,650,18,gold)
    box(c,60,900,1640,40,'a8744c',4,4)
    grad(c,0,936,2400,414,'d9b083','c0905f');floor_lines(c,936,1350,'8e6440',w=4,a=.5)
    oval(c,1130,1180,640,90,'e7598b',0,.9,False);oval(c,1130,1180,560,70,'ffb3c4',0,1,False)
def lib_live(put,t,tod,v,out=0,minute=600,door=0,desk=True,book=True,stamp=True,lamp=True,queue=False,**kw):
    def back(c):
        rack(c,300,300,44,44,out)
        box(c,330,770,420,64,cream,12,4);label(c,'100 CARDS · 100 TONS',540,812,34,ink)
        clock(c,1240,360,78,minute)
        rolldoor(c,1716,226,568,704,door)
    put(50,back)
    if desk:put(1085,lambda c:bench(c,t,book,stamp,lamp,tod))
def bench(c,t=0,book=True,stamp=True,lamp=True,tod='day'):
    box(c,860,905,560,40,'d08a50',8,6);box(c,890,945,500,165,'a4623c',6,6)
    for x in(910,1150):box(c,x,965,220,60,'b9764a',6,4);dot(c,x+110,995,9,gold)
    if book:big_book(c,1100,905,1,1 if book is True else max(.001,book)-.001*(book<1) if book<1 else 1)
    if stamp:stamper(c,1310,905,1)
    if lamp:
        line(c,[(905,905),(925,800),(985,760)],teal,13);poly(c,[(950,735),(1010,715),(1046,775),(968,800)],coral,5)
        if tod in('night','dusk'):halo(c,1005,850,210,150,'ffe28a',.55)
def big_book(c,x,y,k=1,open_=1):
    c.save();c.translate(x,y);c.scale(k,k)
    if open_<1:                                              # the left half (cover up) turns over to the right side
        box(c,0,-16,125,18,'d8435a',5,4);poly(c,[(0,-30),(118,-30),(118,-12),(0,-12)],white,4);line(c,[(6,-21),(112,-21)],'9fb4c2',2)
        a=pi*(1-open_);X,Y=125*cos(pi-a),-125*sin(pi-a)*.62-30*(1-open_)
        poly(c,[(0,-2 if open_>.5 else -30),(X,Y),(X+4*sin(a),Y-14),(0,-20 if open_>.5 else -44)],'d8435a',4)
        c.restore();return
    box(c,-125,-16,250,18,'d8435a',5,4)
    for d in(-1,1):
        poly(c,[(0,-20),(d*56,-38),(d*118,-22),(d*118,-12),(0,-8)],white,4)
        for j in range(3):line(c,[(d*18,-24-j*2+j*5),(d*104,-25+j*4)],'9fb4c2',2)
    c.restore()
def stamper(c,x,y,k=1,down=0):
    c.save();c.translate(x,y);c.scale(k,k)
    box(c,-34,-22,68,22,ink,5,3);box(c,-12,-62,24,42,'c98f5c',6,4);oval(c,0,-70,24,19,'d8435a',4)
    c.restore()
actions['ld_lib']=lib_live

# ------------------------------------------------------------------ promenade
layout('ld_prom',dict(oven=(640,1010),wall=(1800,1000),hall=(1200,1095)),
       dict(bakery=(560,720,1080),wallv=(1760,700,1180)),[(20,965,2380,1335)])
@stage('ld_prom')
def prom(c,tod,v):
    sky(c,tod);coast(c,tod,1100,1650);sea(c,tod,470,880)
    for x,y,m in((1330,560,16),(2160,600,22)):OB.fishing_boat(c,x,y,m)
    # sea wall
    for x in range(1080,2400,118):box(c,x,800,112,144,('fff3da','ffe9c4')[x//118%2],8,4)
    box(c,1070,780,1340,30,white,8,5)
    # bakery
    box(c,40,250,1030,690,'ffd9cf',4,6);box(c,20,212,1070,50,white,8,5)
    box(c,120,300,560,96,'d8497c',18,6);label(c,'BAKERY',400,370,72,white)
    for i in range(12):
        x=90+i*78;poly(c,[(x,430),(x+78,430),(x+86,520),(x+4,520)],(white,coral)[i%2],4);oval(c,x+45,520,41,22,(white,coral)[i%2],4)
    box(c,120,560,430,270,'fff6dd',8,6);grad(c,134,574,402,242,'8fd6e0','dff7f0')
    for j,y in enumerate((690,800)):
        box(c,134,y,402,14,'c98f5c',3,3)
        for i in range(6):oval(c,174+i*66,y-20,28,20,('e0a050','c9803a','f0c070')[(i+j)%3],4)
    box(c,640,560,300,380,'7a4a34',6,7);grad(c,654,574,272,366,'b9764a','e0a868')
    for x in(980,1040):box(c,x,860,60,80,'b5654a',8,5);[dot(c,x+30+22*cos(q),848+14*sin(q),16,('ff5f7e','ffd24a','3f9f5c')[q%3]) for q in range(6)]
    grad(c,0,940,2400,410,'fff0d0','f0d3a2')
    for x in range(-1200,3700,210):line(c,[(1200+(x-1200)*.62,940),(x,1350)],'dcb884',4,.65)
    for y in(985,1050,1140,1260):line(c,[(0,y),(2400,y)],'dcb884',4,.65)
def poster(c,x,y,k=1,wanted=False):
    c.save();c.translate(x,y);c.scale(k,k)
    if wanted:
        box(c,-120,-170,240,330,'f3dfb0',4,5);label(c,'THIEF?',0,-112,58,'b5303a');box(c,-80,-90,160,150,'dcc28c',4,4)
        oval(c,0,-10,42,46,'e3a882',4);patch(c,[(-46,0),(46,0),(26,52),(-26,52)],'ece6dc');box(c,-50,-62,100,30,'c8553d',10,4)
        for d in(-1,1):dot(c,17*d,-14,5,ink)
        label(c,'TOOK TEN TONS',0,104,25,ink);label(c,'AND A BANK',0,138,27,'b5303a')
    else:
        box(c,-120,-160,240,310,'2b4fa8',6,5);label(c,'SUMMER',0,-100,48,gold);label(c,'DANCE',0,-50,56,white);label(c,'SATURDAY',0,60,34,coral);label(c,'ON THE PIER',0,104,33,white)
        for i in range(7):dot(c,-90+30*i,0+9*sin(i),9,(gold,coral,'7fe0d8')[i%3])
    c.restore()
def prom_live(put,t,tod,v,oven=None,posters=None,**kw):
    def draw(c):
        ripple(c,t,500,770,20,5,white,.45,1100,2400)
        if v=='dance':
            string_lights(c,1000,250,2400,210,70,18,('ff7657','ffc94a','2fa7a0','e7598b'))
            poster(c,1010,690,.62)
        for x,y,k,w in posters or():poster(c,x,y,k,w)
        gull(c,2090+18*sin(.5*t),782,.75,-1,t)
    put(50,draw)
actions['ld_prom']=prom_live

# ------------------------------------------------------------------ the beach and the pier
layout('ld_beach',dict(queue=(1500,1150),water=(1180,900)),dict(pier=(1250,420,1700),post=(1310,520,760),end=(620,360,760),hut=(2050,560,800)),
       [(20,900,2380,1335)],base=1120)
DECK,FOOT=372,700
POSTS=[560+130*i for i in range(12)]
def sagged(x,sag):return 95*sag*exp(-((x-1210)/230)**2)
@stage('ld_beach')
def beach(c,tod,v):
    sky(c,tod,470,(420,200));coast(c,tod,0,520);sea(c,tod,470,900)
    # land at the right
    patch(c,[(1990,900),(2030,560),(2120,420),(2400,392),(2400,950)],'5a5f86' if tod=='night' else 'e9c98f')
    for x,w,h,col in((2110,120,150,white),(2240,170,190,'ffd9cf')):
        box(c,x,420-h,w,h,col,3,5);roof(c,x,424-h,w,52,over=14)
        for q in(.22,.62):rect(c,x+w*q,440-h+20,24,34,gold if tod in('night','dusk') else '7fb9c8')
    pts=[(i*100,855+26*sin(i*.7)) for i in range(25)]
    grad(c,0,880,2400,470,'ffe9b4','f0c883');poly(c,pts+[(2400,1000),(0,1000)],'ffe9b4',0)
    line(c,pts,'e3c088',26,.6)
    r=Random(8)
    for i in range(160):
        x,y=r.randrange(2400),r.randrange(930,1350);dot(c,x,y,1.5+(y-900)*.006,'d9a866',.6)
    for x,y,q in((260,1240,1),(1960,1290,0),(820,1310,1)):N.shell(c,x,y,15,'ff9f8a',bool(q))
def lamps(c,x0,x1,y,on,t=0,n=9):
    for i in range(n):
        x=x0+(x1-x0)*i/(n-1)
    string_lights(c,x0,y,x1,y,34,n*3,('ff7657','ffc94a','7fe0d8','ff8fc0'),glow=on)
def pier(c,t,tod,sag=0,dancers=0,gone=0,new=False,hop=True,holder=False,crackpost=False,broken=True):
    """side view, sea end at the left"""
    n=tod in DARK;w1,w2,w3=('6a5a72','4a3f5c','3a3150') if n else ('b98458','946343','7a4f38')
    if new:w1,w2,w3=('ffcf88','e0a45c','c88a48')
    if gone:
        for i,x in enumerate(POSTS):
            h=(120,60,150,40,90,30,70,110,50,130,80,170)[i]
            box(c,x-13,FOOT-h,26,h+14,w2,4,4)
        return
    for i,x in enumerate(POSTS):
        dy=sagged(x,sag)
        if broken and i==5 and not new:
            box(c,x-13,DECK+dy,26,150,w2,3,4);box(c,x-15,FOOT-96,28,110,w3,3,4)
        elif crackpost and i==6:
            line(c,[(x,DECK+dy),(x+34,DECK+165)],w2,25);line(c,[(x+20,DECK+190),(x,FOOT+10)],w3,25)
        else:box(c,x-13,DECK+dy,26,FOOT-DECK-dy+14,w2,3,4)
        if i<11 and (new or not broken or i not in(4,5)):line(c,[(x,DECK+50+dy),(x+130,FOOT-70)],w3,11);line(c,[(x+130,DECK+50+sagged(x+130,sag)),(x,FOOT-70)],w3,11)
        oval(c,x,FOOT+10,34,7,white,0,.6)
    top=[(x,DECK+sagged(x,sag)) for x in range(500,2121,30)]
    poly(c,top+[(x,y+30) for x,y in top[::-1]],w1,5)
    for x,y in top[::2]:line(c,[(x,y+3),(x,y+27)],w3,3)
    for x,y in top[::3]:line(c,[(x,y),(x,y-46)],white if not n else 'aab4e0',5)
    line(c,[(x,y-46) for x,y in top],white if not n else 'aab4e0',7)
def crowdlet(c,t,sag,hop=True,x0=700,x1=1960,n=46,stop=False,only=None):
    r=Random(12)
    for i in range(n):
        x=x0+(x1-x0)*i/(n-1)+r.randrange(-9,9)
        if only and not only(x):r.random();continue
        y=DECK+sagged(x,sag)-(16*abs(sin(t*pi*1.9+(0 if hop else i))) if not stop else 0)
        col=('ff7d5c','ffc94a','2fa7a0','f4f1e6','e7598b','8fc650')[i%6];skin=('f0c9ab','b97a55','8f5638','e3a882')[i%4];hh=r.uniform(.88,1.1)
        for d in(-6,6):line(c,[(x+d*.6,y-30*hh),(x+d,y)],'3a4560',8)
        box(c,x-14,y-74*hh,28,46*hh,col,9,3)
        a=0 if stop else .5+.5*sin(t*6+i)
        for d in(-1,1):line(c,[(x+d*13,y-68*hh),(x+d*25,y-(62+34*a)*hh)],col,8);dot(c,x+d*25,y-(62+34*a)*hh,5,skin)
        oval(c,x,y-92*hh,17,18,skin,3);hc=('2b1c1a','6a3e28','d8994c','ded2c3')[(i*3)%4]
        c.save();c.rectangle(x-30,y-140,60,48-0*hh+0);c.clip();oval(c,x,y-94*hh,19,19,hc,3);c.restore()
def beach_live(put,t,tod,v,sag=0,dance=0,stop=False,gone=None,fall=0,hold=False,crackpost=False,gulls=True,only=None,lights=None,broken=None,**kw):
    g=v=='gone' if gone is None else gone
    def draw(c):
        ripple(c,t,482,850,60,4,white,.5)
        if fall and not g:
            for i,x in enumerate(range(500,2120,90)):
                q=max(0,min(1,fall*1.7-.5*abs(x-1210)/900))
                yy=DECK+330*q*q+sagged(x,sag);rot=(.5 if i%2 else -.6)*q
                c.save();c.translate(x+45,yy);c.rotate(rot);box(c,-46,0,94,30,'5c4d68' if tod in DARK else 'b98458',4,4);line(c,[(-40,0),(-40,-46),(44,-46)],'aab4e0',6);c.restore()
                if q>.86:FX.splash(c,x+45,FOOT+4,(q-.86)*6,150,1.1,seed=i)
            for i,x in enumerate(POSTS):
                h=(120,60,150,40,90,30,70,110,50,130,80,170)[i];h=h+(FOOT-DECK-h)*(1-min(1,fall*1.6));box(c,x-13,FOOT-h,26,h+14,'4a3f5c' if tod in DARK else '946343',4,4)
        else:pier(c,t,tod,sag,gone=g,new=v=='new',crackpost=crackpost,broken=tod in DARK if broken is None else broken)
        if not g and not fall:
            on=lights if lights is not None else tod in('night','dusk') or v=='new'
            for x in range(560,2101,220):line(c,[(x,DECK+sagged(x,sag)),(x,DECK-150+sagged(x,sag))],'aab4e0' if tod in DARK else white,7)
            if dance or v=='new' or on:
                for x in range(560,2100,220):string_lights(c,x,DECK-150+sagged(x,sag),x+220,DECK-150+sagged(x+220,sag),34,9,('ff7657','ffc94a','7fe0d8','ff8fc0'),glow=on)
            if on and tod in DARK:
                for x in range(620,2100,200):halo(c,x,DECK-60,150,120,'ffd37a',.32);halo(c,x,FOOT+40,120,34,'ffd37a',.28)
        if dance:crowdlet(c,t,sag,n=int(46*dance),stop=stop,only=only)
        for i in range(3):
            y=846+9*sin(t*.9+i*.4)+18*i
            line(c,[(x,y+9*sin(x*.012+t+i)+20*sin(x*.0029)) for x in range(-20,2440,40)],white,11-3*i,.75-.2*i)
        if gulls and tod not in DARK:gull(c,(420+60*t)%2600-100,250+22*sin(t),.6,1,t,True)
    put(50,draw)
actions['ld_beach']=beach_live

# ------------------------------------------------------------------ under the pier
WL=985        # water line
SEAT=1290     # floor line of everybody in the water
layout('ld_under',dict(finn=(1120,SEAT),ben=(1390,SEAT),next=(1690,SEAT)),
       dict(finn=(1120,850,900),two=(1250,850,1150),ben=(1390,850,800),beam=(1250,500,1300),queue=(1700,860,1200)),[(60,1180,2380,1340)],base=SEAT)
@stage('ld_under')
def under(c,tod,v):
    n=tod in DARK
    a,b=('0c1440','27408c') if n else ('2a7f9c','9fe2dd')
    grad(c,0,0,2400,1350,a,b)
    # the bright way out to the beach at the right, the open sea at the left
    halo(c,2330,640,560,420,'ffc877' if n else 'fff2c0',.55);halo(c,60,600,420,300,'6f8ee6' if n else 'e8fff8',.55)
    grad(c,0,690,2400,660,'2b4aa2' if n else '35b5bd','0d1b52' if n else '0d6f8c')
    # far posts
    for k,(y,h,w) in enumerate(((742,470,34),(790,560,52))):
        for i in range(-1,9+3*(1-k)):
            x=150+i*(230 if k==0 else 330)+60*k
            box(c,x-w/2,y-h,w,h,'22306e' if n else '4f7f86',4,3)
            oval(c,x,y,w*1.1,8,'9fc0ff' if n else white,0,.5)
def dplank(c,t,tod,dy,crackd=0,glow=1):
    n=tod in DARK
    c.save();c.translate(0,dy)
    rect(c,0,-700,2400,960,'2a2350' if n else '6b4632')
    for i in range(-4,30):
        x=1200+(i-13)*118;x2=1200+(i-13)*150
        poly(c,[(x,170),(x+108,170),(x2+138,-40),(x2,-40)],'4a3d6c' if n else '9a6a48',3)
        if n and glow:patch(c,[(x+108,170),(x+118,170),(x2+150,-40),(x2+138,-40)],'ffd98a',.55+.35*sin(t*5+i))
    box(c,-20,160,2440,74,'5b4a7c' if n else 'a87450',6,7);line(c,[(0,180),(2400,180)],'8d7ab0' if n else 'd09a68',7,.6)
    for x in range(60,2400,300):
        dot(c,x,198,9,'2a2350')
    c.restore()
def post(c,x,y0,y1,w,tod,top=None):
    n=tod in DARK
    box(c,x-w/2,y0,w,y1-y0,'54446f' if n else '8a5a3e',6,6);line(c,[(x-w*.28,y0+12),(x-w*.28,y1-12)],'8d7ab0' if n else 'c08a5c',8,.55)
    for j in range(int((y1-y0)/110)):line(c,[(x+w*.1,y0+50+110*j),(x+w*.3,y0+90+110*j)],'2a2350',4,.5)
def beam(c,x,y,w,tod,drop=0,post_top=190):
    """the broken post: its upper half comes down to the cross beam that lies on the shoulders (y = top of the shoulders)"""
    post(c,x,post_top+drop,y-6,104,tod)
    n=tod in DARK
    for d in(-1,1):line(c,[(x+d*40,y-170),(x+d*(w/2-40),y-24)],'46386a' if n else '7a4f38',34)
    box(c,x-w/2,y-46,w,56,'6a5890' if n else 'a87450',8,7);line(c,[(x-w/2+20,y-34),(x+w/2-20,y-34)],'a08dc6' if n else 'd8a070',7,.6)
def under_live(put,t,tod,v,drop=0,second=0,ends=True,glow=1,beam_at=None,beam_w=430,water=0,dust=0,**kw):
    def back(c):
        ripple(c,t,720,900,40,3,'9fc0ff' if tod in DARK else white,.5)
        dplank(c,t,tod,drop,glow=glow)
        for x in(260,2110):post(c,x,200+drop,1010,86,tod);oval(c,x,1004,80,14,'9fc0ff',0,.5)
        # second post: whole, then cracked
        x=1880
        if second<=0:post(c,x,200+drop,1000,86,tod)
        else:
            post(c,x+40*second,200+drop,560+26*second,86,tod);post(c,x-20*second,640+30*second,1000,86,tod)
            for i in range(6):line(c,[(x-30+14*i,560+(26 if i%2 else 0)),(x-34+14*i,612+(30 if i%2 else 0))],'d8a070',8)
        oval(c,x,1000,80,14,'9fc0ff',0,.5)
        if dust:
            r=Random(3)
            for i in range(60):
                q=(t*.7+r.random())%1;dot(c,r.randrange(2400),220+drop+640*q*q,2+4*r.random(),'e8c89a',dust*(1-q))
    put(50,back)
    if beam_at:put(SEAT-60,lambda c:beam(c,beam_at[0],beam_at[1],beam_w,tod,drop))
    put(SEAT+30,lambda c:water_top(c,t,tod,WL+water))
def water_top(c,t,tod,y):
    n=tod in DARK
    pts=[(x,y+7*sin(x*.013+t*1.7)+4*sin(x*.031-t*2.3)) for x in range(-20,2441,24)]
    c.save();c.push_group()
    grad(c,0,y-12,2400,1370-y,'2f55b4' if n else '2fb2bb','0b1850' if n else '0b6a88')
    g=c.pop_group();c.new_path();c.move_to(-20,1360);[c.line_to(*p) for p in pts];c.line_to(2440,1360);c.close_path();c.clip();c.set_source(g);c.paint_with_alpha(.90);c.restore()
    line(c,pts,'c9dcff' if n else white,8,.9)
    ripple(c,t,y+25,1340,34,11,'9fc0ff' if n else white,.55)
    if n:
        for i in range(12):
            x=130+i*190;q=.5+.5*sin(t*3+i);line(c,[(x-50*q,y+40+13*(i%4)),(x+50*q,y+40+13*(i%4))],'ffd98a',6,.45*q)
def rings(c,x,t,tod='night',y=None):
    y=WL if y is None else y
    for i in range(2):
        q=(t*.55+i*.5)%1;oval(c,x,y+10,95+95*q,13+13*q,'d6e6ff',5,0) if 0 else line(c,[(x+(95+95*q)*cos(a*pi/12),y+12+(12+12*q)*sin(a*pi/12)) for a in range(0,13)],'d6e6ff',5*(1-q)+1,.8*(1-q))
actions['ld_under']=under_live

# ------------------------------------------------------------------ on the pier, dance night
layout('ld_deck',dict(band=(420,900),pia=(1900,1040),edge=(1560,1040),take=(1010,1040)),
       dict(dance=(1000,760,1700),pia=(1860,820,1000),gap=(1430,860,1500),bandv=(430,720,900)),[(20,880,2380,1335)],base=1060)
@stage('ld_deck')
def deck(c,tod,v):
    n=tod in DARK
    sky(c,tod);coast(c,tod,1500,2400);sea(c,tod,470,900)
    grad(c,0,800,2400,550,'7a6a9a' if n else 'd9a878','5c4c7e' if n else 'b98458')
    for x in range(-2400,4900,130):line(c,[(1200+(x-1200)*.45,800),(x,1350)],'3a3164' if n else '8e6440',5,.8)
    for y in(800,):rect(c,0,y-6,2400,16,'aab4e0' if n else white)
def rail(c,tod,x0=0,x1=2400,y=800,h=170):
    col='c3ccf2' if tod in DARK else white
    for x in range(int(x0),int(x1)+1,100):box(c,x-7,y-h,14,h,col,4,4)
    for yy in(y-h,y-h*.52):box(c,x0-10,yy,x1-x0+20,17,col,6,4)
def gap(c,t,x0=1130,x1=1660,tod='night'):
    top,bot=812,1352
    def e(x,s):return [(x+s*(18*(j%2)+(y-top)*.10),y) for j,y in enumerate(range(top,bot+1,45))]
    a,b=e(x0,-1),e(x1,1)
    poly(c,a+b[::-1],'0f1c50' if tod in DARK else '0d6f8c',0)
    c.save();c.new_path();[c.line_to(*p) for p in a+b[::-1]];c.close_path();c.clip()
    grad(c,x0-90,top,x1-x0+180,bot-top,'1a2c6e','16307c');ripple(c,t,top+80,bot,26,4,'9fc0ff',.8,x0-90,x1+90)
    for x,y in((x0+110,1130),(x1-150,1010)):box(c,x,y,34,260,'54446f',5,5)
    c.restore()
    for side,pts in((-1,a),(1,b)):
        for j in range(len(pts)-1):
            x,y=pts[j];l=30+34*((j*7)%4)
            poly(c,[(x+side*6,y),(x-side*l,y+9),(x-side*(l-12),y+31),(x+side*6,y+38)],'9a86bc',4)
def deck_live(put,t,tod,v,hole=None,lights=True,bandstand=True,**kw):
    def draw(c):
        ripple(c,t,482,790,20,8,'9fc0ff' if tod in DARK else white,.5)
        rail(c,tod)
        if lights:
            for x in range(0,2401,400):line(c,[(x,800),(x,170)],'c3ccf2' if tod in DARK else white,11)
            for x in range(0,2400,400):string_lights(c,x,180,x+400,180,70,11,('ff7657','ffc94a','7fe0d8','ff8fc0'),glow=True)
            for x in range(200,2400,400):halo(c,x,520,330,300,'ffd37a',.20)
        if bandstand:
            box(c,120,820,620,96,'d8497c',10,6);[line(c,[(120+i*62,826),(120+i*62,912)],'a83560',5) for i in range(1,10)]
        if v=='hole' or hole:gap(c,t,tod=tod)
    put(50,draw)
actions['ld_deck']=deck_live
