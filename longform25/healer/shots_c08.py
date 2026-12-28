"""An evening at St Wren's. The plaster and the last clasp share the insert axis."""
from math import sin,cos,pi
import he_kit as q
from he_kit import Frame,cut,ramp,word,T,P,K,M,A,box,oval,line,label,poly,rect
from filmkit import core
C='he_corridor:dusk'
O='he_out:dusk'
W='he_ward:dusk'
I=(1200,675,1.09)
CUTS=[]

def sequence(lid,cues,*views):
    beats=[]
    for key,cam,*pan in views:
        i=1+sum(len(row[1]) for row in CUTS)+len(beats)
        name='c08_'+str(i)
        globals()[name]=lambda s,n=i:stage(s,n)
        beats.append(cut(key,name,cam,'wide' if cam[2]<1 else 'close' if cam[2]>2 else 'medium',
                         lid[0]!='n',push=True,pan=pan[0] if pan else None))
    CUTS.append(('c08_'+lid,beats,[(w,(j+1)/len(views)) for j,w in enumerate(cues)]))

sequence('n1',['the whole'],(C,(1200,899,1.14)),(O,(1530,767,1.02)))
sequence('n2',['saint'],(W,q.VIEWS['BEDS']),(W,(1440,776,1.92)))
sequence('n3',['the cook'],(C,(1200,594,1.65)),('he_canteen:dusk',(1120,623,1.03),(-470,32)))
sequence('n4',['front'],('he_corridor_desk:dusk',(985,660,1.13)),('he_corridor_desk:dusk',(990,597,1.67)))
sequence('n5',['you hold','it has'],(O,(898,834,1.72)),(O,I),(O,(910,807,2.54)))
sequence('r1',[],(O,(960,831,2.49)))
sequence('n6',['it takes','but'],(O,I),(O,(949,890,1.86)),(O,I))
sequence('n7',['new'],(O,(962,863,2.37)),(O,(1200,675,1.25)))
sequence('r2',[],(O,(953,847,2.25)))
sequence('n8',['if'],(O,(1370,681,.95),(-220,0)),(O,I))

def climb(f,names,x0,y0,dist,scale):
    """Both gaits travel the same distance. Project the shared grip onto the slope."""
    walks=[A.Walk(w,x0+i*227*scale,x0+i*227*scale-dist,scale) for i,w in enumerate(names)]
    def pair(c):
        poses=[a.at(f.t*a.t1/walks[0].t1) for a in walks]
        mid=sum(x for x,_,_ in poses)/2
        def floor(x):return y0+.193*max(0,x-1400)
        for i,(a,(x,pose,_)) in enumerate(zip(walks,poses)):
            y=floor(x);h=a.H
            p=P.pose(a.who,f.t,-1,line_id=f.id)
            p.update(pose)
            p.update(emo='happy',dino=False,arms_front=True,
                     reach={('r','l')[i]:((mid-x)/h,(floor(mid)-.45*min(b.H for b in walks)-y)/h)})
            P.draw(c,a.who,x,y,f.t,-1,scale,pose_data=p)
    f.put(y0,pair)
    if x0>1750:
        def flowers(c):
            for i in range(14):
                x=1880+18*i
                oval(c,x,995+17*sin(i),32,36,'629455',2)
                oval(c,x,971+17*sin(i),14,15,['ed6570','fffefe','cb709b'][i%3],2)
            box(c,1860,1018,287,99,'ce785c')
            box(c,1847,1005,313,26,'e29c7b')
        f.put(1350,flowers)

def hole(c,x,y):
    """Torn knee: skin inside, frayed edge."""
    pts=[(x+cos(i*pi/6)*(16+3*(i%2)),y+sin(i*pi/6)*(11+3*(i%2))) for i in range(12)]
    poly(c,pts,'f2c9a4',2)

def steps(f,n):
    def seated(c):
        for i,w in enumerate(('BEN','ROSIE')):
            d=1-i*2
            x=821+272*i
            t=f.t
            p=P.pose(w,t,d,line_id=f.id,move='sit_floor',dino=n==14 and not i,emo='happy')
            if n==9:
                if i:continue
                x+=69*ramp(f.s.t-word(f.id,'trip'),0,.56)
                p.update(M.fall_back(max(0,f.s.t-word(f.id,'trip')),1,w))
            if n==11:
                if i:
                    p.update(M.get_up(1.2*(1-ramp(f.p,.12,.75)),-1,w))
                    p['emo']='sad'
                else:p.update(emo='sad',lean=.1*sin(2*pi*f.p),arms_front=True,reach={'r':(.19,-.31-.055*sin(pi*f.p))})
            if w=='ROSIE' and n in (12,16,18):
                k=ramp(f.p,.1,.63)
                p.update(emo='focused' if n==12 else 'happy',arms_front=True,reach={'l':(-.21-.12*k,-.21-.17*k if n==12 else -.26)})
                if n in (12,18):p['mouth']=core.speaking(f.s.shot,f.s.t)
            if n==18 and i:
                k=ramp(f.p,.05,.67)
                p["lean"]=-.31*k
                p['reach']['l']=(-.32-.21*k,-.26+.061*k)
            if n==16 and not i:p.update(emo='surprise',look=(.65,.21))
            r=P.draw(c,w,x,1050,t,d,pose_data=p)
            f.s.rigs[w]=r
            if not i and n in (14,16,18):
                hole(c,*r['knees']['l']);P.plaster(c,*r['knees']['l'],r['h']*.066,-.33,True)
            if i:
                a,b=r['hands']['l']
                if n==12:P.plaster(c,a,b-13,74,-.27,True)
                if n in (16,18):
                    for j in (-1,1):
                        T.glove(c,a+j*7,b,1.24,j,True,pi-j*.32)
                    oval(c,a,b,11,10,K.CAST[w]['skin'],1)
            elif n in (9,11,12) and (n!=9 or f.p>.45):
                a,b=r['knees']['l']
                hole(c,a,b)
                for j in (-1,0,1):line(c,[(a+j*5-1,b+4),(a+j*5+3,b-5)],'b96854',2.6)
    f.put(1300,seated)

def stage(s,n):
    with Frame(s) as f:
        p,t=f.p,f.t
        def since(w):return s.t-word(f.id,w)
        if n==1:
            def circle(c):
                names=['COOK','AMARA','BEN','TEO','NIA','HUSBAND']
                xs=[576,866,1120,1329,1529,1785]
                hs=[K.height(w) for w in names]
                for i,(w,x,h) in enumerate(zip(names,xs,hs)):
                    reach={}
                    for j,lab in ((i-1,'l'),(i+1,'r')):
                        if j in range(len(xs)):reach[lab]=((xs[j]-x)/2/h,-.47*min(h,hs[j])/h)
                    r=P.draw(c,w,x,1155,t,1 if i<3 else -1,line_id=f.id,reach=reach,arms_front=True,emo='happy',motion_yaw=0)
                    if w=='TEO' and since('hurt')<0:P.cast(c,r,'l')
                    T.reflected(c,(t-.24*abs(i-2))*1.45,r)
                for i,x in enumerate(xs[:-1]):
                    T.halo(c,(x+xs[i+1])/2,1155-.47*min(hs[i:i+2]),98,77,'ffcd37',T.pulse((t-.25*abs(i-2))*1.6))
            f.put(1200,circle)
        elif n==2:
            climb(f,('COOK','AMARA'),1590,923,477,.83)
            climb(f,('WIFE','HUSBAND'),2110,926,477,.83)
        elif n==3:
            q.BEDS(f)
            f.on('VOSS',at='center',emo='happy',after=lambda c,r:T.grip(c,r,T.clipboard))
        elif n==4:
            def form(c,r):
                x,y=r['hands']['r']
                with T.at(c,x,y,1,1,-.09+.12*sin(t*2)):
                    box(c,-7,-48,148,128,'815341',8,3)
                    box(c,-1,-43,136,115,'fff9e8',3,1)
                    label(c,'EMPTY BEDS',68,-16,18)
                    if since('money')>0:label(c,'PAID',69,29,36,'278964')
            def seat(c):
                r=M.draw(c,'sofa','VOSS',seat=(1390,865),scale=1.04,t=t,over=dict(emo='happy',arms_front=True,reach={'r':(.19,-.5)},lean=.09*sin(t*8)*(1-p)))
                form(c,r)
            f.put(1100,seat)
        elif n==5:
            def badge(c,r):
                x,y=r['collar']
                box(c,x-47,y+22,94,62,'fff8ed',8,3)
                rect(c,x-44,y+25,88,12,'e2574f')
                label(c,'BOSS',x,y+61,31,'227667')
            for w,x in [('WIFE',849),('HUSBAND',1551)]:f.on(w,at=(x,1112),d=1 if x<1200 else -1,emo='happy')
            f.on('AMARA',at=(1200,1190),emo='happy',after=badge)
        elif n==6:
            f.opts.update(prize=True,peek=True)
            def spoon(c,r):
                a,b=r['hands']['r']
                u=sin(pi*ramp(p,.11,.72))
                x=462-34*u;y=755-93*u
                line(c,[(a,b),(x,y)],'544757',9)
                line(c,[(a,b),(x,y)],'e1ebeb',5)
                oval(c,x,y,22,9,'d0dadc',2)
                oval(c,x,y-4,16,4,'81964a',0)
            f.on('COOK',at='cook',d=-1,emo='happy',over=dict(la=(-1.05,-.6+.45*sin(6*t))))
            f.seat('PIKE','diner',stick=False,after=spoon,emo='happy' if p<.49 else 'shock',mouth=.57,over=dict(lean=.14*sin(pi*p),blink=ramp(p,.59,.69),reach={"r":(.19,-.51-.09*sin(pi*ramp(p,.11,.72)))},arms_front=True))
        elif n==7:
            for i,(w,x) in enumerate((('HUSBAND',631),('NIA',414),('TEO',232))):
                f.on(w,at=(x,1110),emo='surprise' if i==0 else 'happy',over=dict(lean=.05*sin(3*t+i)))
            def bird(c):
                T.parrot(c,1090,716,1.93,-1,t,.5+.5*sin(t*21))
            f.put(1300,bird)
        elif n==8:
            f.on('HUSBAND',at=(631,1110),emo='surprise')
            def bird(c):
                T.parrot(c,1090,716,1.93,-1,t,.5+.5*sin(t*21))
                if since('it')>-.33:
                    poly(c,[(1055,536),(1110,421),(1160,428)],'fffdf2',3)
                    box(c,840,334,576,124,'fffdf2',35,3)
                    label(c,'DO YOU DO CARS?',1128,397,49)
            f.put(1300,bird)
        elif n in (9,11,12,14,16,18):
            steps(f,n)
            if n==14:
                def weeks(c):
                    rect(c,0,0,2400,1350,'473969',.17*sin(pi*p*7)**2)
                f.put(1700,weeks)
        elif n==10:q.NOTHING(f)
        elif n in (13,15):
            def knee(c):
                with T.at(c,1200,675,3):
                    T.tube(c,[(-395,259),(-29,98),(397,260)],T.light,228,5)
                    T.torn(c)
                    k=ramp(since('sticks'),-.46,.1) if n==13 else 1-ramp(since('works'),-.24,.16)
                    if n==13:
                        for i in range(4):line(c,[(-50+i*13,78+i%2*9),(-29+i*13,55+i%2*9)],'b97863',7)
                    y=75-362*(1-k)
                    P.plaster(c,-10,y,156,-.31-(1-k)*.5,True)
                    if n==13 or since('works')>-.7:
                        a=75-362*(1-k)-(260*ramp(p,.23,.52) if n==13 else 260*(1-ramp(since('works'),-.7,-.25)))
                        T.finger(c,0,a,d=-1,skin=K.CAST['ROSIE']['skin'],sleeve=K.CAST['ROSIE']['top'],band=False)
            f.put(3000,knee)
        elif n==17:
            def gloves(c):
                for j in (-1,1):
                    k=ramp(since('six' if j<0 else 'on'),-.64,.17)
                    x=1200+j*(153+143*k)
                    y=891+41*sin(4*t+j)
                    T.tube(c,[(x+j*180,1440),(x,y+40)],K.CAST['ROSIE']['top'],212,6)
                    T.tube(c,[(x,y+90),(x,y)],K.CAST['ROSIE']['skin'],144,5)
                    T.glove(c,x,y,9.4,j,True,j*(.34-.22*k))
            f.put(2000,gloves)
        elif n==19:climb(f,('BEN','ROSIE'),1810,929,811,.88)
        elif n==20:
            def clasp(c):
                q.grad(c,0,0,2400,695,'ea8f83','ffe0ab')
                oval(c,1745,468,150,150,'fff2ce',0)
                q.grad(c,0,610,2400,740,'93bcc1','456d85')
                import he_outside as B
                B.ripples(c,t,611,738)
                T.HANDS(c,.91+.09*ramp(p,.05,.53))
            f.put(3000,clasp)

# Both pairs walk on the drawn sloping ramp, above the pavement polygon at y=1042.
WAIVE={'FEET_OFF_FLOOR':{'c08_n1_02','c08_n8_01'}}
