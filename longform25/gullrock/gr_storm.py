"""Gull Rock coast. See PLACES_C.md. All motion uses seconds."""
from math import sin, cos, atan2, pi
import random
import gr_people as people
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import box,rect,oval,line,poly,grad,halo,hexmix,tree_round,plant,floor_lines
R,S=SL.R,SL.S
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
ink,foam,gold,wood='152636','ecfffa','ffd27c','92583c'
cam=R.Cam(510,1.85,1080)
places={}
def zone(x,y,w,h):
    return [(x,y),(x+w,y),(x+w,y+h),(x,y+h)]
def place(name,default,points,zones,views,seats=None):
    def register(fn):
        cam=R.Cam(80,2.6,1080) if name=='flood' else R.Cam(510,1.85,1080)
        key='gr_'+name
        places[key]=(default,fn)
        R.register(key,cam,{k:cam.world(*v) for k,v in points.items()},
                   [[cam.world(*p) for p in z] for z in zones],
                   seats={k:(*cam.world(*v),'front',.44) for k,v in (seats or {}).items()},
                   framings=views)
        R.ENGINE_SETS.add(key)
        R.MODULE[key]=__file__
        @S.stage(key,native=True,info='Gull Rock '+name)
        def plate(L,o):
            fn(L.ctx['mid'],o['variant'] or default,None,0,o)
        return fn
    return register

def live(s,**opts):
    key,_,state,flags=SL.parse(s.stage)[:4]
    opts.update(flags)
    if key not in places: return
    default,fn=places[key]
    state=state or default
    t=opts.pop('t',s.u)
    # Rain overrides on a dry cached plate also need a clouded sky.
    if opts.get('rain') and (key=='gr_hill' or state in ('moon','gold','dawn','sun','fog','window','tea','both','evening','after')):
        s.put(-100,lambda c:fn(c,state,None,t,opts))
    fn(None,state,s.put,t,opts)
    if opts.get('beam'): s.put(1450,beam(t,**opts.get('light',{})))
    if opts.get('rain',state in ('storm','long','crest','end','square','street','flood')):
        for z,layer in zip((650,970,1500),('far','middle','near')):
            s.put(z,lambda c,l=layer:rain(c,t,l,opts.get('wind',1)))
    if opts.get('flash'): s.put(1510,lambda c:rect(c,0,0,2400,1350,'edffff',opts['flash']))
    if state=='fog' or opts.get('fog'):
        s.put(1520,lambda c:mist(c,t,opts.get('fog',.42)))

def beam(t,origin=(-520,40),period=5,phase=0):
    def draw(c):
        x,y=origin
        a=.3+1.15*sin(t*2*pi/period+phase)
        for w in (.13,.09,.056):
            poly(c,[(x,y)]+[(x+4200*cos(a+k),y+4200*sin(a+k)) for k in (-w,w)],'fff4be',0,.13)
    return draw

def rain(c,t,layer='near',wind=1):
    j=['far','middle','near'].index(layer)
    r=random.Random(413+j)
    for i in range((530,300,112)[j]):
        v=(740+520*j)*r.uniform(.75,1.25)
        x=(r.random()*2700-t*v*.38*wind)%2700-150
        y=(r.random()*1500+t*v)%1500-100
        h=v*(.021+.012*j)
        line(c,[(x,y),(x-.38*h*wind,y+h)],foam,1.5+j,.23+.09*j)

def mist(c,t,a):
    rect(c,0,0,2400,1350,foam,a*.55)
    for i in range(20):
        halo(c,(i*471+t*42)%4200-900,300+i*197%1050,950,180,foam,a)

pal={
'moon':('091932','427e91','255570','0b263c','fff2bc'),
'gold':('e88e66','fff5b1','cb8866','265164','fffada'),
'storm':('071426','345964','214c59','081f31','a8dbdf'),
'fog':('dfafbb','fff0db','91acaf','406779','fffbdf'),
'dawn':('937eaa','ffc3ae','66869a','284759','fff4ce'),
'sun':('52bde3','ffefd0','40b6bd','196482','fff5b4')}
def coast(c,state,h=525,wet=False):
    a,b,d,e,l=pal.get(state,pal['storm'])
    grad(c,0,0,2400,h,a,b)
    r=random.Random(43)
    if state=='moon':
        for i in range(120): oval(c,r.randrange(2400),r.randrange(h),r.uniform(1,3),2,foam,0,.65)
    if state in pal and state!='storm':
        y=203 if state=='moon' and h>325 else h-52
        halo(c,1700,y,550,510,l,.53)
        if not wet: oval(c,1700,y,102,102,l,0)
    for i in range(31):
        x=r.randrange(2600)-100
        y=r.randrange(20,h-40)
        for j in range(4):
            oval(c,x+j*54,y,165-j*20,12+j*4,a if state not in ('sun','gold') else foam,0,.15)
    for j in range(2):
        pts=[(x,h-8-(.5+.5*cos(x*.003+j))*(80-32*j)-r.randrange(14)) for x in range(0,2440,40)]
        poly(c,pts+[(2400,h),(0,h)],hexmix(b,e,.42+j*.24),0)
    for x in range(0,2400,28):
        y=h-r.randrange(9,37)
        rect(c,x,y,26,h-y,e)
        poly(c,[(x-2,y),(x+13,y-11),(x+28,y)],e,0)
        if state=='moon' and r.random()<.42: rect(c,x+6,y+4,6,5,gold)
    grad(c,0,h,2400,1350-h,d,e)

def wave(x,t,height=23,phase=0,wind=1):
    u=x*.0105+phase-t*wind*1.86
    return height*(sin(u)+.33*sin(2*u+.75)+.21*sin(x*.021+phase+t*1.7))

def water(c,t,state,y,sw,front=False,horizon=526):
    a,b,d,e,l=pal.get(state,pal['storm'])
    h=sw['height']
    start=y if front else horizon
    for j in range(9):
        base=start+(1350-start)*(j/9)**1.6
        if not front and base>y+120: break
        f=1 if front else min(1,(base-horizon+6)/(y-horizon+1))
        pts=[(x,base+f*wave(x,t,**sw)) for x in range(-20,2440,20)]
        col=hexmix(d,e,min(1,(base-500)/950))
        poly(c,pts+[(2420,1520),(-20,1520)],col,0)
        for k in range((j*7)%11,114,11):
            x,v=pts[k]
            line(c,pts[k:k+2+(k+j)%6],l if abs(x-1700)<160*f+54 else '85d9d7',2+4*f,.36+.27*sin(k+j))
            if v<base-h*.8 and h>35:
                line(c,pts[k:k+6],foam,8,.74)
                spray(c,x,v,t,k,.6)
        for k in range(19):
            x=(k*333+j*95+t*57*sw['wind'])%2600-100
            v=base+f*wave(x,t,**sw)+12+13*(k%3)
            oval(c,x,v,12+k%6*10,1+f*2,l if abs(x-1700)<180 else d,0,.44)

def spray(c,x,y,t,seed=0,s=1):
    for i in range(19):
        u=(t*1.7+i*.371+seed*.18)%1
        oval(c,x+s*(i-12)*12*u,y-s*(70+i*8)*4*u*(1-u),s*(3+i%6),s*(4+i%9),foam,0,.8*(1-u))

def afloat(x,y,t,sw,span=150):
    a,b=[wave(x+k,t,**sw) for k in (-span,span)]
    return x,y+wave(x,t,**sw),atan2(b-a,span*2)*.62

def extra(c,i,x,y,s,t,move='idle',d=1):
    who=people.CROWD[i]
    M.draw(c,move,who,x,y,t+i*.16,d,s,over=people.wardrobe(who,state="wet"),travel=False)

def rider(c,who,x,y,t,s=1):
    if callable(who): who(c,x,y,t,s)
    elif who: M.draw(c,'sit',who,x,y+110*s,t,1,s,seat=(x,y),over=people.wardrobe(who,'coat','wet') if who=='ELSIE' else None)

def swan(c,t,crew=(),pedals=True,rate=8,**kw):
    poly(c,[(-346,-140),(-428,-290),(-280,-232),(220,-197),(300,-60),(-301,-48)],'b2ced3',7)
    for i,x in enumerate((-146,81)):
        box(c,x-76,-219,42,147,'49747a',18,6)
        box(c,x-70,-114,150,35,'487579',15,5)
        if i<len(crew): rider(c,crew[i],x,-114,t,.94)
    poly(c,[(-408,-202),(-245,-162),(223,-161),(325,-218),(315,-97),(249,-8),(126,44),(-210,42),(-324,-58)],'fffdf0',8)
    line(c,[(-309,-60),(-213,-12),(126,-8),(245,-41)],'76b5b8',19)
    for w,col in [(102,ink),(89,'fffdf0')]:
        c.move_to(229,-112); c.curve_to(451,-250,181,-462,348,-502)
        c.set_line_width(w); c.set_source_rgb(*(int(col[i:i+2],16)/255 for i in (0,2,4))); c.stroke()
    oval(c,367,-508,95,74,'fffdf0',7)
    poly(c,[(429,-529),(539,-490),(516,-486),(522,-471),(430,-477)],'f6a039',6)
    oval(c,391,-517,12,19,ink,0); oval(c,395,-524,4,6,foam,0)
    line(c,[(365,-548),(401,-541)],ink,7)
    for i in range(3):
        line(c,[(-260+i*18,-137+i*23),(-129,-89+i*20),(-44,-114+i*20)],'aacacc',10)
    if pedals:
        oval(c,127,-95,55,55,'426275',6)
        for k in (-1,1):
            x,y=127+k*51*cos(rate*t),-95+k*51*sin(rate*t)
            line(c,[(127,-95),(x,y)],foam,9); box(c,x-24,y-8,48,16,'e8aa4d',5)

def rowing(c,t,crew=(),stroke=1,**kw):
    rower=None
    box(c,-336,-154,672,144,'603c32',48,7)
    for i,x in enumerate((-140,105)):
        box(c,x-74,-110,155,27,'db9962',4)
        if i<len(crew):
            if stroke and i==0 and isinstance(crew[i],str):
                rower=M.draw(c,'row',crew[i],t=t*stroke,scale=.93,seat=(x,-110))
            else: rider(c,crew[i],x,-110,t,.93)
    poly(c,[(-406,-163),(-201,-118),(209,-118),(404,-172),(300,-10),(205,47),(-277,45)],wood,8)
    line(c,[(-391,-151),(-196,-109),(209,-109),(392,-161)],'f0be80',15)
    line(c,[(-325,-68),(0,-45),(330,-77)],'543533',7)
    if rower: M.oar_prop(c,rower,crew[0],1)
    else:
        box(c,-302,-84,570,16,'daa169',5,4)
        box(c,-340,-98,123,44,'c88249',17,4)

def ferry(c,t,crew=(),deck=18,**kw):
    box(c,-484,-350,947,245,'e6dec0',22,9)
    box(c,78,-505,306,175,'f4eaca',12,8)
    for i in range(3): box(c,96+95*i,-481,80,99,'285463',9,6)
    box(c,-249,-530,117,206,'41434a',9,8)
    rect(c,-248,-487,114,40,'daa54a')
    line(c,[(247,-502),(247,-623)],ink,10)
    halo(c,247,-615,95,95,gold,.7); oval(c,247,-615,16,19,gold,4)
    for i in range(8): box(c,-454+i*111,-317,93,108,'244653',12,4)
    for i in range(deck): extra(c,i,-454+890*i/max(deck-1,1),-166,.29,t)
    for i,who in enumerate(crew):
        if callable(who): who(c,327-i*94,-168,t,.36)
        elif who: M.draw(c,'idle',who,327-i*94,-168,t,1,.36)
    poly(c,[(-562,-183),(394,-183),(618,-254),(520,-67),(390,64),(-431,64)],'24505a',10)
    line(c,[(-546,-166),(397,-166),(600,-228)],gold,19)
    for i in range(6): oval(c,-385+i*147,-93,28,28,ink,6); oval(c,-385+i*147,-93,16,16,'90bac0',0)
    oval(c,522,-163,47,47,'ef8b43',5); oval(c,522,-163,25,25,'214451',4)

def boat(c,t,kind,x,y,sw,scale=1,lift=0,d=1,tail=0,wake=1,**kw):
    q,v,a=afloat(x,y,t,sw,180*scale)
    if tail:
        prev=(x-d*498*scale,v-110*scale)
        for i in range(tail):
            xx=x-d*(700+i*295)*scale
            _,yy,r=afloat(xx,y,t,sw,105*scale)
            line(c,[prev,(xx,yy-9*scale)],'dbb47b',max(2,9*scale))
            prev=xx,yy-9*scale
            c.save(); c.translate(xx,yy); c.rotate(r); c.scale(scale,scale)
            box(c,-118,-35,236,54,'718792',5,6)
            box(c,-103,-31,60,22,ink,3)
            for k in range(3): extra(c,i*3+k+41,-53+k*57,-32,.29,t,d=d)
            c.restore()
    c.save(); c.translate(q,v-lift); c.rotate(a-d*min(.22,lift/900)); c.scale(d*scale,scale)
    {'swan':swan,'row':rowing,'ferry':ferry}[kind](c,t,**kw)
    c.restore()
    if wake:
        for i in range(10):
            xx=x-d*(235+i*38)*scale
            yy=y+wave(xx,t,**sw)
            oval(c,xx,yy,69*scale,10*scale,foam,0,.65-i*.055)
            spray(c,xx,yy,t,i,scale*wake*.56)

def swimmer(c,t,x,y,sw,who='BEN',scale=.85,d=1):
    _,v,a=afloat(x,y,t,sw,75)
    c.save(); c.translate(x,v); c.rotate(a)
    if callable(who): who(c,0,0,t,scale)
    else: M.draw(c,'idle',who,0,223*scale,t,d,scale)
    c.restore(); spray(c,x,v,t,0,.46)

@place('sea','moon',dict(center=(1200,990),stern=(790,990),bow=(1580,990)),
       [zone(60,800,2280,485)],dict(high=(1200,666,2400),medium=(1200,730,1440),close=(1275,650,710)))
def sea(c,state,put,t,o):
    if not put: return coast(c,state,240 if o.get('high') else 525,o.get('rain'))
    sw=dict(height=o.get('height',63 if state=='storm' else 16),wind=o.get('wind',1),phase=o.get('phase',0))
    y=o.get('y',982)
    put(100,lambda c:water(c,t,state,y,sw,horizon=241 if o.get('high') else 526))
    if o.get('swimmer'): put(790,lambda c:swimmer(c,t,y=y,sw=sw,**o['swimmer']))
    if o.get('boat'):
        put(810,lambda c:boat(c,t,o['boat'],o.get('x',1200),y,sw,**o.get('ride',{})))
    put(1300,lambda c:water(c,t,state,y,sw,True))

def lantern(c,x,y,s=1):
    halo(c,x,y,185*s,210*s,gold,.62)
    box(c,x-22*s,y-43*s,44*s,86*s,'ffdc83',7,5*s)
    for j in (-1,1): box(c,x-31*s,y+j*40*s-6*s,62*s,13*s,ink,3,0)
    oval(c,x,y,9*s,26*s,'fffbd5',0)

def pavement(c,y=910):
    grad(c,0,y,2400,1350-y,'28404c','59707b')
    floor_lines(c,y,1350,'263d49',rows=(y+68,y+182,y+340))
    for i in range(48):
        oval(c,i*427%2400,y+20+i*73%(1330-y),22+i%7*19,3+i%6,'a4d6d8',0,.21)

def crack(c,amount,x=1200,top=420,base=967,t=0,wet=True):
    if amount<=0: return
    offsets=(0,-18,-16,-49,-36,-41,7,-5,9,6,33,23,57,22,26,-19,-39,-36,-75,-57,-19,-29,-21,-41)
    sides=[]
    for d in (-1,1):
        edge=[]
        for i,a in enumerate(offsets):
            w=amount*(17+(i*37+d*17)%49)
            edge.append((x+a+d*w,top+(base-top)*i/23))
        for i,((u,v),(r,b)) in enumerate(zip(edge,edge[1:])):
            poly(c,[(u,v),(r,b),(r+d*amount*(17+i*13%32),b-8)],('97a3a1','303b47','697b83')[i%3],0)
        sides.append(edge)
    poly(c,sides[0]+sides[1][::-1],'080e15',0)
    if not wet: return
    y=top+.52*(base-top)
    for j,col in enumerate(('4aa7b5','96e4e2','f5fffa')):
        left=[];right=[]
        for i in range(61):
            u=i/60
            a=x+46-143*amount*u+7*u*sin(24*u-t*12)
            b=y+(base-y+68*amount)*u*u-70*amount*u*(1-u)
            w=amount*(29+u*(94+19*sin(34*u-t*13)+12*cos(61*u-t*9)))*(1-.28*j)
            left.append((a-w,b));right.append((a+w,b))
        poly(c,left+right[::-1],col,0)
    oval(c,x+46-143*amount,base+68*amount,166*amount,25*amount,foam,0,.82)
    for i in range(99):
        u=(t*1.6+i*.379)%1
        a=x+46+amount*u*(i*73%419-324)
        b=y+amount*((base-y+72)*u*u-(i*53%430)*u*(1-u))
        line(c,[(a,b),(a-5*amount,b+17*u*amount)],foam,amount*(3+i%6),1-u*.6)

def breakers(c,t,o,top):
    surge=o.get('last',0)
    pts=[(x,top-34-305*surge+wave(x,t,o.get('height',34),o.get('phase',0),o.get('wind',1))) for x in range(-40,2460,20)]
    poly(c,pts+[(2440,962),(-40,962)],'16717a',0)
    for j in range(3):
        line(c,[(x,y+18*j+9*sin(x*.035+t)) for x,y in pts],('edfff5','8ddbdd','459fa6')[j],21)
    for i,(x,y) in enumerate(pts[::4]):
        spray(c,x,y,t,i,.38+surge*.46)
        line(c,[(x,y+37),(x-36,y+93),(x-50,y+175)],'60c8bf',12,.38)

def holds():
    for i in range(50):
        u=i/49
        x=72+2290*(1-(1-u)**1.69)
        yield x,1150-.221*x,(1-.00038*x)*.49

def longwall(c,t,o):
    pavement(c,599)
    poly(c,[(0,397),(2400,548),(2400,615),(0,1155)],'586775',7)
    for i in range(7):
        line(c,[(0,397+108*i),(2400,548+9.55*i)],ink,5)
        for j in range(13):
            x=2400*(1-(1-(j+.5*(i%2))/13)**2)
            y=397+x*.063
            h=108-x*.041
            line(c,[(x,y+h*i),(x,y+h*(i+1))],ink,4)
    line(c,[(0,395),(2400,547)],'adced2',18)
    for i,(x,y,s) in reversed(list(enumerate(holds()))):
        c.save(); c.translate(x,y)
        c.transform(__import__('cairo').Matrix(1,0,.075+.04*sin(t*4+i),1,0,0))
        if o.get('pusher'): o['pusher'](c,i,s,t)
        else: extra(c,i,0,0,s,t,'pull',d=1)
        c.restore()

@place('seawall','storm',dict(center=(1200,1000),left=(858,1000),right=(1542,1000),arthur=(1690,1010),street=(600,1190)),
       [zone(30,969,2340,355)],dict(high=(1200,634,2070),gap=(1170,691,1080),far=(1700,780,1130)))
def seawall(c,state,put,t,o):
    if not put:
        coast(c,'dawn' if state=='after' else 'storm',214 if o.get('high') else 360,o.get('rain'))
        if state=='long': return
        pavement(c,962)
        return
    top=420 if state!='crest' else 832
    if state!='after': put(120,lambda c:breakers(c,t,o,top))
    if state=='long':
        put(750,lambda c:longwall(c,t,o))
        return
    def masonry(c):
        c.save(); c.translate(0,o.get('slide',0))
        end=1880 if state=='end' else 2450
        rect(c,0,top,end,972-top,ink)
        for i in range(5):
            for x in range(-310+155*(i%2),end,310):
                h=(964-top)/5
                y=top+i*h
                box(c,x,y,min(310,end-x),h,('546772','495d68','65727b','526876')[(x//155+i)%4],9,5)
                line(c,[(x+9,y+7),(min(x+292,end-5),y+7)],'8ba3ab',6)
                for j in range(5):
                    oval(c,x+18+j*47,y+h*.64+sin(j+x)*h*.14,6+j*2,h*.043,ink,0,.24)
        if o.get('high'): box(c,-15,top-113,end+15,96,'849ca7',5,6)
        box(c,-15,top-33,end+15,49,'91acb0',6,6)
        c.rectangle(0,top-113,end,1180-top); c.clip()
        crack(c,o.get('crack',.04 if state=='after' else 0 if state in ('crest','end') else .6),o.get('gap',1200),top-(111 if o.get('high') else 31),961,t,state!="after")
        c.restore()
        if state!='after':
            for j in range(6): spray(c,170+j*436,top-28,t,j,.6)
        for x in (61,2120):
            for j in range(3):
                for k in range(3-j):
                    box(c,x-64+58*j+122*k,922-j*52,129,62,'b49b76',26,5)
            lantern(c,x+117,778)
        for x in o.get('braces',(532,1800)):
            line(c,[(x,579),(x-175,1050)],ink,82)
            line(c,[(x,579),(x-175,1050)],wood,70)
            line(c,[(x-19,579),(x-194,1050)],'c89162',12)
            for y in (610,984): oval(c,x-(y-579)*.37,y,10,10,'989a91',4)
    put(730,masonry)

def town(c,x,y,s,lit=False):
    c.save(); c.translate(x,y); c.scale(s,s)
    for i in range(8):
        x=i*352
        h=310+93*(i*7%3)
        box(c,x+222,-h-102,43,120,'37404c',3,5)
        box(c,x,-h,352,h,('37475b','51626a','42505a')[i%3],3,6)
        poly(c,[(x-15,-h),(x+174,-h-110),(x+367,-h)],'283041',6)
        line(c,[(x-15,-h),(x+174,-h-110),(x+367,-h)],'8299a3',7)
        for j in range(3):
            for k in range(h//148):
                u,v=x+29+j*109,-h+29+k*141
                box(c,u,v,72,98,gold if lit and (i+j+k)%4==0 else '1a3243',4,6)
                line(c,[(u+36,v),(u+36,v+98)],'53616c',6)
                line(c,[(u-7,v+98),(u+79,v+98)],'8c969b',9)
    c.restore()

def steps(c):
    for i in reversed(range(11)):
        x,y=1430+i*88,1050-i*60
        rect(c,x,y,103,320+i*60,'3f535e')
        box(c,x,y,119,23,'9cacaf',4,5)
        if i%3==1: line(c,[(x+40,y),(x+40,y-190)],ink,16)
    line(c,[(1460,868),(2390,234)],ink,21)
    line(c,[(1460,861),(2390,227)],'83a1a7',6)
    lantern(c,2340,216)

def piano(c,t,sw,x,y):
    u,v,r=afloat(x,y,t,sw)
    c.save(); c.translate(u,v); c.rotate(r-.07)
    box(c,-229,-290,458,314,'3c3038',12,8)
    box(c,-248,-312,496,31,'65453b',5,6)
    box(c,-212,-249,424,107,'765344',10,5)
    line(c,[(-166,-201),(166,-201)],gold,4)
    box(c,-249,-133,498,77,ink,7)
    for j in range(28):
        box(c,-224+j*16,-123,16,54,'f0e5ca',1,2)
        if j%7 not in (2,6): rect(c,-216+j*16,-123,12,33,ink)
    c.restore()

def car(c):
    poly(c,[(80,1035),(146,922),(315,878),(448,704),(840,704),(1012,881),(1201,936),(1252,1100),(85,1110)],'bc793e',10)
    for pts in [[(337,878),(465,727),(604,727),(604,878)],[(643,727),(828,727),(979,878),(643,878)]]:
        poly(c,pts,'173748',7)
        line(c,[(pts[1][0]+22,750),(pts[1][0]-54,853)],'87babe',15,.35)
    box(c,431,690,425,22,'f3b566',8,5)
    for x in (423,716): box(c,x,904,69,15,'cdcbc3',6)
    oval(c,1153,985,45,29,'ffdf97',6)

@place('flood','square',dict(center=(648,690),rosie=(563,690),rung=(302,834),step=(1824,810),hill=(2260,510),chimney=(487,536)),
       [zone(313,535,359,6),zone(432,686,422,11),zone(220,615,180,344)]+[zone(1430+i*88,1046-i*60,96,12) for i in range(11)],
       dict(high=(1240,574,1970),stairs=(1910,601,980),keys=(1200,893,942)))
def flood(c,state,put,t,o):
    if not put:
        coast(c,'storm',245 if o.get('high') else 402)
        town(c,-50,550 if o.get('high') else 670,1.05)
        town(c,-130,859 if o.get('high') else 1020,1.53)
        steps(c)
        if state=='square':
            car(c)
            if o.get('high'): poly(c,[(430,690),(510,602),(883,602),(855,690)],'d69856',6)
            box(c,-35,145,275,42,"65737d",6,6)
            for x in (20,174): line(c,[(x,180),(x-68,257)],ink,15)
            for x in (0,145): line(c,[(x+23,160),(x+274,1100)],'c19c69',19)
            for j in range(11):
                x=23+j*21
                line(c,[(x,160+79*j),(x+145,160+79*j)],'dbba82',13)
        else:
            for x in range(30,795,91):
                poly(c,[(x,1150),(x,855),(x+31,804),(x+62,855),(x+62,1150)],wood,6)
            box(c,0,915,849,35,'af8561',4)
            box(c,344,566,297,533,'845346',4,7)
            for j in range(9):
                y=580+j*55
                line(c,[(348,y),(635,y)],'c4997a',4)
                for x in range(390+j%2*58,625,117): line(c,[(x,y),(x,y+54)],'be9477',4)
            box(c,312,536,361,66,'a37b68',6,8)
        return
    sw=dict(height=o.get('height',14),phase=o.get('phase',0),wind=o.get('wind',1))
    y=o.get('y',1030)
    if o.get('piano',state=='street'): put(928,lambda c:piano(c,t,sw,o.get('x',1170),y))
    put(1250,lambda c:water(c,t,'storm',y,sw,True))

def roses(c,x,y):
    for i in range(35):
        u=x+47*sin(i*2.5)
        v=y-i*15
        oval(c,u,v,29,17,('315740','567543')[i%2],3)
        if i%4==0:
            oval(c,u,v,24,22,'dc7591',4)
            oval(c,u+5,v-3,13,12,'ffb6b1',3)
            oval(c,u+3,v,6,6,'984b60',0)

def cups(c,t,both=False,visible=(True,True),inside=False):
    for x in (915,1470): box(c,x,894,61,185 if inside else 268,'764534',6,6)
    box(c,780,849,840,77,'9a5d3d',12,7)
    box(c,756,822,888,48,'e6a65f',13,6)
    for i,x in enumerate((1043,1338) if inside else (1015,1385)):
        if not visible[i]: continue
        oval(c,x,823,75,11,'fff0c9',4)
        d=-1 if inside and i else 1
        oval(c,x+44*d,791,24,20,'fff6d8',5)
        oval(c,x+46*d,791,13,10,'af7247',3)
        box(c,x-44,762,88,60,'fffee7',19,5)
        oval(c,x,766,43,9,'995239',4)
        line(c,[(x-39,799),(x+39,799)],'588c7a',7)
        if both or i==0:
            for j in range(2):
                line(c,[(x-12+j*26+8*sin(t*3+k*.44+j),748-6*k) for k in range(14)],'fffbe8',6,.59)

def dining(c,state,high,wet=False):
    grad(c,0,0,2400,943,'a55f40','ffcf86')
    for x in range(15,2400,74): rect(c,x,0,6,923,'ffe9ad',.22)
    grad(c,0,935,2400,415,'794d40','b37551')
    floor_lines(c,935,1350,'5b3c38')
    box(c,636,119,1128,544,'653d32',17,8)
    c.save(); c.rectangle(672,154,1056,473); c.clip(); coast(c,'moon' if state=='tea' else 'gold',302 if high else 527,wet); c.restore()
    rect(c,1186,151,28,483,wood)
    for x in (964,1436):
        box(c,x-114,657,228,353,'774335',35,7)
        for k in (-1,1): box(c,x+k*82-19,979,38,134,wood,7,5)
        box(c,x-126,966,252,48,'a26941',12,6)
    plant(c,479,1065,2)
    line(c,[(1200,0),(1200,272)],ink,9)
    poly(c,[(1149,259),(1251,259),(1338,388),(1062,388)],'568576',7)
    halo(c,1200,400,550,567,'ffefaf',.63)

def cottage(c,state,wet=False):
    dark=state!='evening'
    coast(c,'moon' if state=='window' else 'storm' if dark else 'gold',568,wet)
    if state=='flood':
        poly(c,[(1470,1030),(2025,735),(2400,641),(2400,1160)],'39544a',6)
        tree_round(c,2100,737,1.91,3,('244942','486450','1f403e'))
        c.save(); c.translate(-18,201); c.scale(.71,.71)
    else:
        grad(c,0,951,2400,399,'40504f' if dark else '937552','627875' if dark else 'd9af6b')
    box(c,153,218,1880,784,'45606a' if dark else 'e0ad73',5,8)
    for y in range(290,985,60): line(c,[(157,y),(2027,y)],ink,4,.32)
    poly(c,[(51,267),(298,18),(1850,18),(2143,267)],'4a3941',10)
    for y in range(56,260,48): line(c,[(335-y,y),(1810+y,y)],'93645a',9)
    box(c,415,347,805,494,wood,9,8)
    box(c,448,381,739,421,'1a2e40' if state=='flood' else 'ffcc7d',5,6)
    if state!='flood':
        halo(c,805,589,610,498,'ffca69',.46)
        for x in (649,969):
            box(c,x-78,587,156,206,'855039',22,6)
    box(c,1437,344,432,648,'674337',14,7)
    box(c,1426,958,480,49,'beafa0',8,5)
    roses(c,337,946); roses(c,1297,953)
    if state=='flood': c.restore()

@place('elsie','window',dict(center=(1652,1005),visitor=(1450,1054),roses=(481,1090),window=(814,1100)),
       [zone(65,996,2260,320)],dict(high=(1210,650,1690),cups=(1200,860,1020),door=(1650,709,1210),pane=(819,583,1030)),
       dict(elsie=(964,1108),arthur=(1436,1108)))
def elsie(c,state,put,t,o):
    inside=state in ('tea','both')
    if not put: return dining(c,state,o.get('high'),o.get('rain')) if inside else cottage(c,state,o.get('rain'))
    if inside:
        def table(c):
            c.save()
            c.translate(0,86)
            if o.get('high'):
                c.translate(0,16)
                poly(c,[(756,822),(841,732),(1559,732),(1644,822)],'d39154',6)
            cups(c,t,state=='both',o.get('visible',(True,True)),inside=True)
            c.restore()
        put(1140,table)
        return
    flooded=state=='flood'
    def trim(c):
        c.save()
        if flooded: c.translate(-18,201); c.scale(.71,.71)
        rect(c,1464,371,378,579,ink)
        c.save(); c.translate(1464,371); c.scale(max(.01,1-o.get('open',0)),1)
        box(c,0,0,378,579,'31675c',5,6)
        for y in (38,304): box(c,43,y,292,226,'28574e',8,5)
        oval(c,333,281,23,23,gold,5); c.restore()
        if not flooded:
            c.save(); c.rectangle(448,381,739,421); c.clip()
            c.translate(-8,209); c.scale(.68,.68)
            cups(c,t,state=='evening')
            c.restore()
        box(c,393,800,850,43,'ead0a4',5,6)
        if o.get('lamp',not flooded): lantern(c,810,719,1.1)
        c.restore()
    put(950,trim)
    if flooded:
        from gr_things import scarf_line
        sw=dict(height=o.get('height',18),phase=o.get('phase',0),wind=o.get('wind',1))
        y=o.get('y',853)
        x=o.get('x',1430)
        ride=dict(dict(scale=.73,stroke=0),**o.get('ride',{}))
        crew=list(ride.get('crew',()))
        grip=[]
        def finch(c,sx,sy,time,size):
            pull=.044*sin(time*3)
            reach={'l':(.085+pull,-.48),'r':(.24+pull,-.49)}
            rig=M.draw(c,'sit','FINCH',seat=(sx,sy),scale=size,t=time,
                       over=dict(people.wardrobe('FINCH',state='wet'),reach=reach))
            grip[:]=[c.user_to_device(*pt) for pt in rig['hands'].values()]
        hauling=o.get('boat',True) and o.get('scarf',True) and 'FINCH' in crew[:2]
        if hauling:
            crew[crew.index('FINCH')]=finch
            ride.update(crew=crew,stroke=0)
        if o.get('boat',True):
            put(1000,lambda c:boat(c,t,'row',x,y,sw,**ride))
        def yarn(c):
            start=o.get('start',(0,795))
            end=(2100,643)
            if not grip:
                scarf_line(c,*start,*end,o.get('sag',64),o.get('tension',.35),.69)
                return
            hands=sorted(c.device_to_user(*pt) for pt in grip)
            for a,b in zip([start]+hands,hands+[end]):
                scarf_line(c,*a,*b,0,1,.69)
            for a,b in hands:
                oval(c,a,b,12,17,'ffcea5',3)
                line(c,[(a-7,b-3),(a+2,b-1)],'bd7753',2)
        if o.get('scarf',True):
            z=o.get('scarf_z',985)
            put(max(1001,z) if hauling else z,yarn)
        put(1250,lambda c:water(c,t,'storm',y,sw,True))

def road(c,wet=False):
    coast(c,'dawn',510,wet)
    town(c,-34,720,.98)
    poly(c,[(0,668),(1050,710),(2400,539),(2400,1090),(0,1090)],'415b51',0)
    for i in range(6): tree_round(c,i*221,733+i%3*27,.53+i%4*.17,i,('385d58','63826b','345456'))
    poly(c,[(0,742),(1110,868),(2400,548),(2400,1350),(0,1350)],'688057',0)
    poly(c,[(0,904),(1068,819),(2164,594),(2398,578),(1600,859),(2400,1274),(2400,1350),(0,1350)],'c5ac92',5)
    poly(c,[(0,932),(1091,838),(2164,594),(2304,586),(1466,855),(2360,1350),(0,1350)],'737580',0)
    for i in range(13):
        x=2200-i*95
        y=593+i*20
        line(c,[(x,y+12),(x,y-58-i*3)],'69493e',14+i)
        if i: line(c,[(x,y-48-i*3),(x+95,y-65-i*3)],'ac8760',11)
    for i in range(56):
        oval(c,393*i%2020,948+71*i%386,19+i%7*11,3+i%4,'f7d4c0',0,.24)
    tree_round(c,172,903,2.25,16,('435849','718357','465b45'))
    tree_round(c,2125,1003,2.49,22,('425d53','788c5c','536754'))
    line(c,[(1812,949),(1812,449)],'553e32',36)
    for j,d in enumerate((1,-1)):
        x,y=1812,512+j*104
        poly(c,[(x-152*d,y),(x+124*d,y),(x+192*d,y+41),(x+124*d,y+82),(x-152*d,y+82)],'bd8553',6)
        line(c,[(x-94*d,y+41),(x+107*d,y+41)],'f7d7a4',9)
        line(c,[(x+81*d,y+19),(x+108*d,y+41),(x+81*d,y+63)],'f7d7a4',9)

def landing(c):
    poly(c,[(0,915),(1375,915),(1720,1350),(0,1350)],'906750',6)
    for i in range(8):
        y=916+i*61
        line(c,[(0,y),(1374+i*48,y)],'513b38',6)
        line(c,[(0,y+6),(1374+i*48,y+6)],'d7a575',6)
        for j in range(3): oval(c,1320-j*488+i*46,y+31,7,5,ink,0)
    for x in (78,1327):
        box(c,x-49,768,98,209,'644538',13,6)
        oval(c,x,768,49,19,'be8c63',5)
        for j in range(4): box(c,x-57,822+j*14,114,15,'debe87',6,3)
    lantern(c,78,720)

@place('hill','road',dict(center=(1024,1040),shore=(1210,965),road=(492,1090),turn=(1210,863)),
       [zone(104,934,1174,392),zone(1100,850,260,98)],dict(high=(1270,662,2180),landing=(1420,800,1770),fork=(1600,730,1220)))
def hill(c,state,put,t,o):
    if not put:
        if state=='road': road(c,o.get('rain'))
        else:
            coast(c,'fog' if state=='fog' else 'dawn',220 if o.get('high') else 512,o.get('rain'))
            town(c,-35,263 if o.get('high') else 559,.37)
        return
    if state=='road':
        def breeze(c):
            for i in range(24):
                x=(i*257-t*86*o.get('wind',1))%2500-50
                y=898+i*39%350+15*sin(t*3+i)
                oval(c,x,y,8,3+2*sin(i+t*4),'ffdab0',0,.82)
        put(1230,breeze)
    else:
        sw=dict(height=o.get('height',12),phase=o.get('phase',0),wind=o.get('wind',1))
        y=o.get('y',902)
        put(120,lambda c:water(c,t,state,y,sw,horizon=263 if o.get('high') else 526))
        if o.get('boat',True): put(730,lambda c:boat(c,t,'ferry',o.get('x',1805),y,sw,**o.get('ride',dict(scale=.89,wake=0))))
        put(790,lambda c:water(c,t,state,y,sw,True))
        put(910,landing)
