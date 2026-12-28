"""Healer exterior plates and live layers. Import before SL.bake."""
from math import sin, cos, pi
import random
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import box,rect,oval,poly,line,grad,halo,label,house_row,tree_round

R,S=SL.R,SL.S
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
ink,white,red,mint='323049','fff9ec','e44c50','318e86'
GOLD='ffcc28'
clamp=lambda x:max(0,min(1,x))

def register(key,fn,lens,points,floor,views):
    R.register(key,lens,{k:lens.world(*v) for k,v in points.items()},
               [[lens.world(*p) for p in floor]],framings=views)
    R.ENGINE_SETS.add(key)
    R.MODULE[key]=__file__
    S.stage(key,tod='day',native=True,info=key)(fn)

def soft_sky(c,tod,h,sun):
    R.hsky(c,tod,h,sun=None)
    if sun and tod!='night':
        x,y,r=sun
        c.save()
        c.rectangle(0,0,2400,h);c.clip()
        halo(c,x,y,r*6,r*4,'ffca85',.62)
        oval(c,x,y,r,r,'fff1be' if tod=='dusk' else 'fffdf1',0)
        c.restore()

def coast(c,tod,h):
    dusk=tod=='dusk'
    soft_sky(c,tod,h,sun=(1930,h*.47,h*.18))
    for j,col in enumerate(('b19bac','927f9b') if dusk else ('9bc6cc','6896a1')):
        poly(c,[(x,h*(.6+.17*j+.12*sin(x/245+j)+.05*cos(x/88))) for x in range(-100,2601,50)]+[(2600,h),(0,h)],col,0)
    c.save()
    c.scale(.43,.43)
    house_row(c,h/.43,random.Random(16),x1=5700,hmin=76,hmax=135)
    c.restore()
    for i in range(45):
        tree_round(c,i*56,h+14,.09+.07*sin(i)**2,i)

def texture(c,y0):
    rng=random.Random(15)
    for i in range(390):
        x,y=rng.randrange(2400),rng.randrange(y0,1350)
        line(c,[(x,y),(x+rng.randrange(5,42),y)],white if i%2 else ink,3,.15)

def bank(L,o):
    c=L.ctx['mid']
    dusk=o['tod']=='dusk'
    coast(c,o['tod'],306)
    grad(c,0,306,2400,62,'998486','625870')
    rect(c,0,368,2400,20,'798451')
    grad(c,0,388,2400,266,*(['f6ae98','697495'] if dusk else ['96dbdb','338597']))
    grad(c,0,654,2400,696,'799857','b3cc78')
    texture(c,662)
    edge=[(0,654),(605,654)]+[(x,389+265*((2400-x)/1795)**4) for x in range(605,2401,5)]
    poly(c,edge+[(2400,655),(0,655)],'799857',0)
    line(c,edge,'e6ce97',10)
    for i in range(52):
        x=i*12
        oval(c,x,651+6*sin(i),18,9,'807568',1)
    for x in (5,2390):
        tree_round(c,x,840,.82,int(x))

def ripples(c,t,y,h):
    for i in range(112):
        x=(i*191+t*(19+i%15))%2520-100
        yy=y+(i*53)%h
        line(c,[(x,yy),(x+22+i%69,yy)],white,2+i%3,.26+.16*sin(i+t*3))

def ambulance(c,x,y,t):
    c.save()
    c.translate(x,y)
    poly(c,[(-86,-17),(-82,-40),(-63,-46),(-45,-75),(81,-75),(81,-14)],white)
    box(c,-29,-94,115,79,white,6)
    poly(c,[(-59,-46),(-43,-70),(-34,-70),(-34,-46)],'446279',2)
    rect(c,-82,-34,165,9,red)
    rect(c,18,-84,12,39,red)
    rect(c,5,-71,38,12,red)
    for i in (-51,52):
        oval(c,i,-14,14,14,ink,1)
        oval(c,i,-14,6,6,'abadbc',0)
    box(c,-23,-102,31,9,red,2,1)
    halo(c,-8,-100,52,24,'ff3441',.55+.45*sin(t*7+x))
    c.restore()

def bend():
    # Cubic shoreline, sampled by arc length for the perspective spacing.
    from math import dist
    path=[(155,1220)]
    lengths=[0]
    for b,d,e in [((830,1230),(1920,1110),(2060,935)),
                  ((2240,710),(735,865),(790,630)),
                  ((830,459),(1880,556),(2385,414))]:
        a=path[-1]
        for j in range(1,501):
            u=j/500
            v=1-u
            q=tuple(v**3*w+3*u*v*v*x+3*v*u*u*y+u**3*z for w,x,y,z in zip(a,b,d,e))
            lengths.append(lengths[-1]+dist(path[-1],q))
            path.append(q)
    return path,lengths

def chain():
    from bisect import bisect_right
    path,lengths=bend()
    weights=[225/(1+(i/9)**2)+7 for i in range(299)]
    step=lengths[-1]/sum(weights)
    pts=[]
    s=0
    for w in weights+[0]:
        j=min(len(path)-1,bisect_right(lengths,s))
        f=(s-lengths[j-1])/(lengths[j]-lengths[j-1])
        pts.append(tuple(a+f*(b-a) for a,b in zip(path[j-1],path[j])))
        s+=w*step
    return pts

CHAIN=chain()
skins='fce0bd f1ba91 cb805b a96246 e99f74'.split()
tops='cf3951 ff8042 b75774 725399 388567 fff0c9 c84e81 e46744 8c4542 506549'.split()
hair='422832 6b3831 312534 91492e ead4b8 d58e59'.split()

def clasp(a,b,t,i):
    x,y,h=a
    u,v,k=b
    return ((x+u)*.5,(y+v)*.5-(h+k)*(.218+.018*sin(i*4))+.009*((h+k)*.5)*sin(t*2+i))



def aerial(i):
    x=65+2270*i/299
    return x,805+259*sin(x/312+.1)+72*sin(x/165)

def skybank(L,o):
    c=L.ctx['mid']
    grad(c,0,0,2400,1350,'668669','adc876')
    texture(c,1)
    for i in range(200):
        x=(i*197)%2400
        y=1100+230*sin(i*53)**2
        if y>aerial((x-65)*299/2270)[1]+120:
            oval(c,x,y,21,17,'386853',0)
            oval(c,x-4,y-6,16,13,'659352',0)
    for w,col in [(447,'d7c69b'),(410,'92cdbe'),(361,'479999'),(274,'387d8c')]:
        line(c,[(x,y-316) for x,y in map(aerial,range(-12,314))],col,w)
    for i in range(190):
        x,y=aerial(i*97%300)
        line(c,[(x,y-316+115*sin(i)),aerial_point(i*97%300+2,115*sin(i)-316)],white,2,.36)

def aerial_point(i,dy):
    x,y=aerial(i)
    return x,y+dy

def runner(c,i,x,y,h,t,yawn,healed,blankets):
    c.save()
    c.translate(x,y)
    c.scale(h,h)
    skin=skins[i*7%5]
    top=tops[(i*73+i//5)%10]
    cap=hair[(i*17+i//3)%6]
    w=.089+.037*sin(i*5)**2
    oval(c,.04,0,.21,.038,ink,0,.24)
    for d in (-1,1):
        line(c,[(d*.047,-.38),(d*w,-.035)],skin,.072)
        line(c,[(d*w,-.031),(d*(w+.048),-.03)],white,.06)
    box(c,-w,-.46,w*2,.16,ink,.02,0)
    box(c,-w,-.715,w*2,.32,top,.03,0)
    rect(c,-.064,-.61,.128,.087,white)
    c.translate(.014*sin(i*4+t*2),-.846+.015*sin(t*3+i)-.025*yawn)
    if i%3==0: oval(c,.125,-.07,.081,.092,cap,0)
    oval(c,0,0,.144,.156,skin,.012)
    poly(c,[(-.146,0),(-.147,-.104),(-.077,-.175),(.08,-.17),(.15,-.09),(.145,0),(.07,-.086),(-.09,-.06)],cap,.009)
    for d in (-1,1):
        line(c,[(d*.05-.015,0),(d*.05+.015,0)],ink,.015+.026*(1-yawn))
    c.save();c.translate(0,.07);c.scale(.1,.1)
    oval(c,0,0,.25+.24*yawn,.1+.46*yawn,'612738',0)
    c.restore()
    c.restore()

def adult(i):
    return 'X%d:%s:%s'%(100+i,'elder' if i in (2,7,13) else 'adult','fm'[i%2])

def race(c,i,x,y,h,t,p):
    who=adult(i)
    return K.draw(c,who,x,y,p,t,h/K.height(who,1),outfit='track',top=tops[i%10],pants='493947',shoes=white)

def aid(c,t,blankets):
    from he_things import foil
    rng=random.Random(427)
    for i in range(299,11,-1):
        x,y=CHAIN[i]
        h=height(i)
        if i<65:
            x=120+((i//4)*593)%2110+rng.uniform(-78,78)
            y=717+((i//4)*97)%131+rng.uniform(-26,26)
        else:
            y+=rng.uniform(0,75)
            x+=rng.uniform(-24,24)
        if i%4==0:
            line(c,[(x,y),(x+.47*h,y)],ink,h*.085)
            oval(c,x,y,h*.32,h*.12,'f98c42' if blankets else tops[i%10],.5)
            oval(c,x-h*.41,y,h*.12,h*.12,skins[i%5],.5)
            oval(c,x-h*.49,y,h*.064,h*.12,hair[i%6],0)
        else:
            d=(-1)**i
            oval(c,x,y,.33*h,.055*h,ink,0,.25)
            line(c,[(x,y-.07*h),(x+d*.32*h,y-.035*h)],ink,h*.093)
            line(c,[(x,y-.09*h),(x-d*.045*h,y-.31*h)],'ff913a' if blankets and i%3 else tops[i%10],h*.202)
            oval(c,x,y-.48*h,h*.13,h*.14,skins[i%5],.5)
            oval(c,x,y-.563*h,h*.133,h*.073,hair[i%6],0)
            line(c,[(x-d*.09*h,y-.29*h),(x+d*.07*h,y-.16*h)],white,h*.042)
    for i,x,y,h in [(9,650,833,193),(10,730,846,180),(11,1510,878,198),
                    (6,1850,950,214),(7,1970,971,225),(8,2100,1010,212),
                    (0,185,1140,354),(1,370,1159,365),(2,1060,1120,331),
                    (3,1210,1137,303),(4,634,1230,345),(5,1590,1225,340)]:
        lying=i in (4,5,8,11)
        oval(c,x,y,.54*h if lying else .29*h,.062*h,ink,0,.23)
        if lying:
            c.save()
            c.translate(x+h*.5,y-.13*h)
            c.rotate(-pi/2)
            race(c,i,0,0,h,t,dict(no_shadow=True,blink=1,la=(-.1,0),ra=(.1,0)))
            c.restore()
            if blankets:
                poly(c,[(x+h*a,y+h*b) for a,b in [(-.19,-.28),(.31,-.21),(.37,.02),(-.22,.012)]],'ed712d',2)
                for j in range(6):
                    u=x+h*(j*.08-.18)
                    poly(c,[(u,y),(u+.035*h,y-.21*h),(u+.08*h,y-.16*h)],'ffbb71',0)
            continue
        d=1 if i in (0,2,6,9) else -1
        p=M.pose('sit_floor',t,d,adult(i))
        p.update(emo='sad',motion_yaw=d*.42,lean=d*.19,no_shadow=True)
        p['ankles']={k:(d*.36,-.044) for k in 'lr'}
        p['ankles']['l']=(d*.29,-.064)
        p['reach']['r']=(.022,-.215)
        r=race(c,i,x,y,h,t,p)
        if i in (0,6,9) and blankets: foil(c,r)
        else:
            _,a,b,_=r['arms'][1]
            u,v=r['collar']
            poly(c,[(u-.08*h,v+.018*h),a,b], 'eee8dc',1)
            line(c,[(u-.08*h,v+.018*h),a,b],white,h*.016)
            line(c,[a,b],white,h*.084)
            line(c,[a,b],'ded9ce',h*.026)

def height(i):
    return (340/(1+(i/9)**2)+10)*(1+.09*sin(i*9.7))

def crowd(c,t,wave,yawn,join,blankets,layout,glow,sky=False):
    if layout and not sky:
        aid(c,t,blankets)
        return
    front=wave*30 if wave<1/3 else 10+(wave-1/3)*435
    pts=[(*(aerial(i) if sky else q),12 if sky else height(i)) for i,q in enumerate(CHAIN)]
    for i in sorted(range(300),key=lambda k:pts[k][1]):
        x,y,h=pts[i]
        reach={}
        for d,lab in [(-1,'l'),(1,'r')]:
            j=i+d
            if j not in range(300):continue
            k=clamp(join*310-min(i,j))
            u,v=clasp(pts[i],pts[j],t,min(i,j))
            reach[lab]=(.15*d*(1-k)+(u-x)/h*k,-.34*(1-k)+(v-y)/h*k)
        if sky:
            oval(c,x,y,7,4,tops[i%10],.6)
            oval(c,x,y-2,3,3,hair[i%6],0)
            continue
        if i<10:
            r=race(c,i,x,y,h,t,dict(reach=reach,arms_front=True,face=0,blink=yawn,
                emo='happy' if front>i+1 and i%3==0 else 'neutral' if front>i else 'sad',mouth=yawn,look=(.52,.1),bob=1.5*sin(i+t*2)))
            if yawn>.5:
                hx,hy,hr=r['head']
                oval(c,hx,hy+.47*hr,hr*.21*yawn,hr*.246*yawn,'6d2d38',hr*.026)
                oval(c,hx,hy+.58*hr,hr*.13*yawn,hr*.066*yawn,'ea8678',0)
            u,v=r['collar']
            box(c,u-.067*h,v+.072*h,.134*h,.087*h,white,2,1)
            label(c,str(107+i*19),u,v+.116*h,h*.052,ink)
        else:
            runner(c,i,x,y,h,t,yawn,clamp(wave*300-i),blankets)
            for lab,(u,v) in reach.items():
                line(c,[(x+h*(.1 if u>0 else -.1),y-.65*h),(x+u*h,y+v*h)],skins[i*7%5],h*.064)
    if not sky:
        for i in range(9):
            if join*310<i+1:break
            u,v=clasp(pts[i],pts[i+1],t,i)
            h=pts[i][2]
            a,b=[K.spec(adult(j),'track')['skin'] for j in (i,i+1)]
            oval(c,u,v,.043*h,.034*h,a,.004*h)
            for j in range(3):
                x=u+(.022-j*.016)*h
                line(c,[(x,v+.023*h),(x-.009*h,v+.003*h)],ink,.019*h)
                line(c,[(x,v+.023*h),(x-.009*h,v+.003*h)],b,.015*h)
            line(c,[(u-.024*h,v-.017*h),(u+.01*h,v-.006*h)],ink,.024*h)
            line(c,[(u-.024*h,v-.017*h),(u+.01*h,v-.006*h)],a,.019*h)
    if wave<=0 or not glow:return
    for i,(x,y,h) in enumerate(pts):
        age=front-i
        a=glow*clamp(age)*clamp(join*310-i)
        if not a:break
        power=clamp(1-age/(5 if i<10 else 21))
        u,v=clasp(pts[i],pts[min(299,i+1)],t,i)
        if sky:
            u,v=x,y
        rad=max(12,h*.15)
        halo(c,u,v,rad*(2+power),rad*(1+power),'ffad29',a*.51)
        halo(c,u,v,rad,rad,'fff496',a*(.42+.48*power))
        if not sky:
            halo(c,x,y-h*.79,h*.32,h*.34,'ffcd52',a*(.22+.55*power))
        if i and (sky or i>10):
            line(c,[prev,(u,v)],'ffcf43',max(4,h*.018),a*.65)
            line(c,[prev,(u,v)],'fffbd1',max(2,h*.007),a*.96)
        prev=u,v
        halo(c,u,v,rad*.55,rad*.55,white,a*power)
        oval(c,u,v,1+2*power,1+2*power,'fffde2',0,a)

def hand_camera(i):
    i=max(0,min(8,i))
    j=min(7,int(i))
    def grip(k):return clasp((*CHAIN[k],height(k)),(*CHAIN[k+1],height(k+1)),0,k)
    x,y=[a+(b-a)*(i-j) for a,b in zip(grip(j),grip(j+1))]
    return x,y,min(420,2*x,1.5*height(j))

def bank_live(put,t,tod,wave=0,yawn=0,join=1,blankets=True,layout=0,runners=True,flash=1,glow=1):
    def draw(c):
        c.save()
        c.move_to(0,654)
        for x in range(605,2401,5): c.line_to(x,389+265*((2400-x)/1795)**4)
        c.line_to(2400,388);c.line_to(0,388);c.clip()
        ripples(c,t,398,240)
        c.restore()
        for i in range(6): ambulance(c,720+222*i,357,t*flash)
        wreck(c)
    put(650,draw)
    if runners: put(950,lambda c:crowd(c,t,wave,yawn,join,blankets,layout,glow))

def wreck(c):
    for x,y,d in [(355,363,1),(480,670,-1)]:
        c.save()
        c.translate(x,y)
        c.scale(1,d)
        poly(c,[(-107,0),(103,0),(126,83),(76,72),(34,103),(-12,85),(-70,97)],'986856')
        for a in (-1,1):
            for b in (0,39,78):
                line(c,[(a*96+b*.31,b),(a*96+b*.31,b-47*d)],ink,7)
            line(c,[(a*96,-47*d),(a*96+24,78-47*d)],ink,8)
        c.restore()
    for x,y in ((410,492),(492,521),(350,546)):
        line(c,[(x-43,y+9),(x+47,y-8)],'815549',12)
        line(c,[(x-55,y+10),(x+15,y+10)],white,4)

register('he_bank',bank,R.Cam(335,18,1080),dict(center=(878,1320),right=(1010,1320),left=(730,1320),entry=(120,1310)),
         [(0,1260),(2400,1260),(2400,1350),(0,1350)],dict(high=(1270,921,1510),fleet=(1270,338,1510),hands=hand_camera(2)))
def sky_live(put,t,tod,wave=0,yawn=0,join=1,blankets=True,layout=0,runners=True,flash=1,glow=1):
    if runners: put(950,lambda c:crowd(c,t,wave,yawn,join,blankets,layout,glow,True))

register('he_bank_sky',skybank,R.Cam(335,18,1080),dict(center=(1200,1320)),
         [(0,1260),(2400,1260),(2400,1350),(0,1350)],dict(high=(1200,675,2400)))
moves={'he_bank':bank_live,'he_bank_sky':sky_live}
def live(s,**opts):
    key,tod,variant=SL.parse(s.stage)[:3]
    if key in moves: moves[key](s.put,s.u,tod,**opts)

def cross(c,x,y,r):
    rect(c,x-r,y-r/3,2*r,2*r/3,red)
    rect(c,x-r/3,y-r,2*r/3,2*r,red)

def valley(L,o):
    c=L.ctx['mid']
    coast(c,o['tod'],477)
    grad(c,0,477,2400,873,'94ba77','538568')
    for i in range(4):
        y=518+105*i
        c.save()
        c.scale(.55,.55)
        house_row(c,y/.55,random.Random(i),x1=4510,hmin=85,hmax=145)
        c.restore()
        for j in range(28): tree_round(c,j*90,y+29,.15+.08*sin(j+i)**2,j)
    for a,col in ((38,'e2ce99'),(0,'4fa9b5')):
        poly(c,[(x+d*a,y) for x,y,d in [(1100,477,-1),(1020,551,-1),(862,610,-1),(681,1350,-1),(2080,1350,1),(1730,619,1),(1230,540,1),(1190,477,1)]],col,2)
    poly(c,[(0,340),(492,385),(747,623),(770,782),(0,975)],'719960')
    line(c,[(302,400),(545,531),(195,621),(638,749),(765,749)],"dcc8ad",34)
    for i in range(19): tree_round(c,24+i*34,468+i*17+58*sin(i),.19+.14*cos(i)**2,i)
    box(c,92,225,440,178,white)
    box(c,172,157,263,238,white)
    box(c,152,147,304,22,mint)
    cross(c,301,207,30)
    for x in range(112,507,42):
        for y in range(259,371,43): box(c,x,y,27,31,'6896a4',3,2)
    for x in (765,1780):
        box(c,x-58,742,116,166,'897870')
        box(c,x-72,728,144,35,'caba97')
    poly(c,[(0,830),(490,940),(1140,1070),(1720,1000),(2400,875),(2400,1350),(0,1350)],'547b52')
    for i in range(31):
        x=i*83
        tree_round(c,x,1040+98*sin(x/750),.24+.19*cos(i)**2,i)
    grad(c,0,1110,2400,240,'afbb70','e7cf97')
    texture(c,1110)

def valley_live(put,t,tod,fall=0):
    def draw(c):
        ripples_valley(c,t)
        for x,d in ((765,1),(1780,-1)):
            p=clamp((fall-(.045 if d<0 else 0))/.72)
            angle=.43*p*p+.48*clamp((fall-.72)/.28)**1.4
            c.save()
            c.rectangle(600,540,1300,365)
            c.clip()
            c.translate(x,727)
            c.scale(d,1)
            c.rotate(angle)
            box(c,-30,-8,538,19,'985948',2)
            for i in range(11):
                a=i*50
                line(c,[(a,0),(a,-49)],ink,6)
                if i<10: line(c,[(a,-47),(a+50,-4)],'9c5447',5)
            line(c,[(0,-49),(506,-49)],ink,8)
            c.restore()
            if fall>.66:
                FX.splash(c,x+d*473,905,(fall-.66)*3.3,size=250,seed=x)
    put(920,draw)

def ripples_valley(c,t):
    c.save()
    c.rectangle(889,636,825,334)
    c.clip()
    ripples(c,t,641,315)
    c.restore()

register('he_valley',valley,R.Cam(385,5.2,1080),dict(center=(425,1280),right=(640,1280),lookout=(2150,1260)),
         [(0,1120),(2400,1120),(2400,1350),(0,1350)],dict(high=(1280,686,1580),hill=(380,300,770)))
moves['he_valley']=valley_live

def outside(L,o):
    c=L.ctx['mid']
    tod=o['tod']
    soft_sky(c,tod,620,sun=None if tod=='storm' else (2040,304,85))
    grad(c,0,602,2400,383,'76c1c5','326f89')
    for x in (100,2270): tree_round(c,x,966,1.27,x)
    grad(c,0,918,2400,432,'b4a6a4','efdace')
    texture(c,946)
    for x in range(-2400,4800,540):
        line(c,[(1200+(x-1200)*.35,918),(x,1350)],ink,3,.22)
    for y in (992,1116,1290): line(c,[(0,y),(2400,y)],ink,3,.22)
    box(c,235,130,1480,780,'ecf2ed')
    box(c,210,104,1530,49,mint)
    for x in range(291,1660,178):
        for y in (212,434,655):
            box(c,x,y,131,163,ink)
            grad(c,x+7,y+7,117,149,'6393a6','b1e0da')
            poly(c,[(x+8,y+84),(x+70,y+8),(x+102,y+8),(x+8,y+125)],white,0,.32)
            rect(c,x,y+111,131,8,white)
    box(c,616,35,711,884,white)
    box(c,594,17,756,37,mint)
    cross(c,970,148,72)
    label(c,"ST. WREN'S",970,303,92,ink)
    box(c,697,396,546,503,ink)
    grad(c,715,408,511,487,'3d7383','92cebf')
    for x in (737,976):
        box(c,x,443,227,442,'628f9d')
        rect(c,x+4,620,219,37,'e3f3ee')
        box(c,x+35,676,152,16,white)
    box(c,559,366,824,64,mint)
    for i in range(4):
        box(c,582-i*29,879+i*39,793+i*58,42,'c3bbb7',3)
        rect(c,588-i*29,882+i*39,782+i*58,12,white)
    poly(c,[(1360,878),(1520,878),(2320,1037),(1464,1037)],'ccc8bb')
    for x,y in ((1450,879),(1810,950),(2200,1026)):
        line(c,[(x,y),(x,y-159)],ink,12)
    line(c,[(1450,720),(2200,867)],mint,20)
    for x in (183,1880):
        c.save()
        if x>1800: c.translate(0,176)
        for i in range(14):
            a=x+18*i
            oval(c,a,819+17*sin(i),32,36,'629455',2)
            oval(c,a,795+17*sin(i),14,15,['ed6570',white,'cb709b'][i%3],2)
        box(c,x-20,842,287,99,'ce785c')
        box(c,x-33,829,313,26,'e29c7b')
        c.restore()
    if tod!='day': rect(c,0,0,2400,1350,'454866' if tod=='storm' else 'f88a66',.24 if tod=='storm' else .14)

def out_live(put,t,tod,rain=None):
    put(600,lambda c:ripples_sea(c,t))
    if rain is None: rain=int(tod=='storm')
    if rain: put(2000,lambda c:FX.rain(c,0,0,t,size=1350,width=2400,k=rain))

def ripples_sea(c,t):
    c.save()
    c.rectangle(1750,615,460,147)
    c.clip()
    ripples(c,t,616,146)
    c.restore()

register('he_out',outside,R.Cam(530,1.65,1080),dict(center=(904,1150),right=(1280,1150),ramp=(1650,1054),step=(708,1046)),
         [(0,1042),(2400,1042),(2400,1350),(0,1350)],dict(low=(980,646,1940),steps=(985,999,984)))
moves['he_out']=out_live

def adapt(key,base,fn,views):
    import copy
    for table in (S.MARKS,S.WALK,R.FLOORS,R.BLOCKS,R.FRAMES):
        table[key]=copy.deepcopy(table[base])
    R.CAMS[key]=R.CAMS[base]
    R.FRAMES[key].update(views)
    R.ENGINE_SETS.add(key)
    R.MODULE[key]=__file__
    S.stage(key,native=base in S.NATIVE,info=key,pals=S.PALS[base])(fn)

def roof(L,o):
    c=L.ctx['mid']
    soft_sky(c,o['tod'],356,(1660,244,74))
    grad(c,0,356,2400,448,'eeb7a3','498b9b')
    ripples(c,0,363,340)
    for i in range(32):
        x=1660+sin(i*8)*66
        line(c,[(x-i*2,365+i*6),(x+i*2+13,365+i*6)],'fff1cd',4,.57)
    for x,y,s in [(817,466,.75),(2110,424,.45)]:
        poly(c,[(x-63*s,y),(x+66*s,y),(x+44*s,y+14*s),(x-41*s,y+14*s)],ink,1)
        poly(c,[(x,y-105*s),(x,y-7),(x-53*s,y-7)],white,1)
        poly(c,[(x+6,y-80*s),(x+6,y-7),(x+46*s,y-7)],'f5c5a3',1)
    grad(c,0,619,2400,158,"72886a","617d56")
    for j in range(2):
        c.save()
        c.scale(.62,.62)
        house_row(c,1060+j*155,random.Random(46+j),x1=4060,hmin=82,hmax=142)
        c.restore()
    for i in range(25):tree_round(c,103*i,755,.21,i)
    grad(c,0,850,2400,500,'bea6a0','f4d7bf')
    for i in range(-9,10):line(c,[(1200+i*162,850),(1200+i*460,1350)],'a68c88',3,.64)
    for y in (893,961,1068,1233):line(c,[(0,y),(2400,y)],'a68c88',3,.64)
    box(c,-8,733,2420,124,'e0caba',2,3)
    box(c,-8,718,2420,25,'faf0dd',2,3)
    box(c,-48,409,506,548,'f9e5ce',4)
    box(c,-56,381,524,34,mint,4)
    box(c,143,537,186,417,white,3)
    box(c,153,548,166,397,mint,3)
    box(c,177,577,118,138,'d9e7e4',4)
    cross(c,236,645,40)
    oval(c,297,783,10,10,'dbbd86',2)
    oval(c,1260,968,332,41,ink,0,.22)
    box(c,992,794,539,168,'44867e',18)
    for i in range(3):
        box(c,1009+163*i,808,161,95,'78b2a0',13)
        box(c,1009+163*i,897,161,43,'99c6ad',10)
    box(c,1188,974,198,68,'a76147',6)
    box(c,1178,953,218,29,'e6ac7e',6)
    for x in (850,1642):
        box(c,x-66,877,132,87,'c97552',7)
        for j in range(12):
            line(c,[(x,887),(x+72*sin(j*4),806+45*cos(j))],('4c8254','7dab65')[j%2],19)
        box(c,x-74,877,148,22,'e79165',5)

def roof_live(put,t,tod,wind=1):
    def draw(c):
        for x in (590,1925): line(c,[(x,898),(x,489)],ink,12)
        line(c,[(590,505),(1925,505)],white,5)
        for i in range(4):
            x=626+321*i
            dx=wind*42*sin(t*2+i)
            poly(c,[(x,505),(x+270,505)]+[(x+dx+j*27,752+12*sin(j*.8+i+t*3)) for j in range(10,-1,-1)],white,3)
            for u in (20,235):
                line(c,[(x+u,497),(x+u,521)],'a3604e',10)
                line(c,[(x+u,528),(x+u+dx*.8,720)],'ddd9d6',7)
    put(897,draw)

adapt('he_out_roof','rooftop',roof,dict(high=(1230,778,1930)))
R.BLOCKS['he_out_roof']=[b for b in R.BLOCKS['he_out_roof'] if b[0] not in ('tower','air','pipes')]
moves['he_out_roof']=roof_live

def street(L,o):
    S.DRAW['house_street'](L,o)
    R.LAYER_Z.setdefault('he_street',{}).update(R.LAYER_Z['house_street'])

adapt('he_street','house_street',street,dict(low=(1230,615,1700),queue=(1790,868,1220)))
def add_mark(key,name,x,y):
    m=S.MARKS[key]
    lens=R.CAMS[key]
    m['stand'][name]=(x,y)
    m['world'][name]=lens.world(x,y)
    m['hs'][name]=round(SL.hs_at(key,y))
    m['ppm'][name]=SL.ppm(key,y)
add_mark('he_street','right',1440,993)

def street_live(put,t,tod,queue=18,shift=0):
    for i in range(min(queue,18)):
        x=1600+i*111 if i<9 else 2560-(i-9)*116
        y=987 if i<9 else 1100
        x+=shift*(-1 if i<9 else 1)
        who=K.extra(893+i,('adult','teen','elder','adult','kid')[i%5])
        def person(c,x=x,y=y,who=who,i=i):
            M.draw(c,'idle',who,x,y,t+i*.48,-1 if i<9 else 1,SL.ppm('he_street',y)/K.PPM)
        put(y,person)
moves['he_street']=street_live
