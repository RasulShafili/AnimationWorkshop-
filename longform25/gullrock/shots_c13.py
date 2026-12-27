"""Open doors, and the breakfast window."""
from math import sin,cos,pi
import gr_kit as q
from gr_kit import Frame,T,C,K,M,S,ramp,box,line,oval,poly
from la_core import label
import gr_town as town
CUTS=[]
N=0
def sequence(lid,cues,*views):
    global N
    beats=[]
    for stage,view in views:
        N+=1
        name='c13_'+str(N)
        globals()[name]=lambda s,i=N:play_row(s,i)
        if view in q.VIEWS:b=q.reprise(stage,name,view)
        else:b=q.cut(stage,name,view,dlg=lid[0]!='n')
        beats.append(b)
    assert len(cues)==len(views)-1
    CUTS.append(('c13_'+lid,beats,[(w,(j+1)/len(views)) for j,w in enumerate(cues)]))
F='gr_sea+gold'
R='gr_rock:day+landing'
D='gr_elsie+evening'
B='gr_tram+repaired'
L='gr_station+light'
H='gr_home:day+open'
G='gr_home:day+garden'
wide=(1200,675,.81)
sequence('n1',['the judge','but'],(F,wide),(F,(1320,747,1.55)),(R,(1300,800,1.05)))
sequence('e1',[],(R,(1360,697,2.36)))
sequence('a1',[],(R,(1360,701,2.32)))
sequence('n2',['he stops','and then','there are'],(D,'DOOR'),(D,(1380,682,2.65)),(D,(1740,651,3.12)),('gr_elsie+both','CUPS'))
sequence('n4',['he looked',"he's been",'they mostly'],(B,(1180,850,1.67)),('gr_tram+aisle',(950,645,1.33)),(B,(1210,755,1.19)),(B,wide))
sequence('n5',['tina','boris','finch'],('gr_station',wide),('gr_station+helm',(1200,739,1.32)),('gr_station+radio',(1190,731,1.7)),('gr_station+lost',wide))
sequence('n7',['she counts','she counts','and if','she goes'],(L,wide),(L,(1660,684,1.26)),('gr_station:dusk+light',wide),('gr_station:dusk+light',(922,733,2.89)),(F,wide))
sequence('n8',["it's","you don't",'so you'],('gr_hill+road',wide),(H,(1200,483,1.25)),(G,(697,713,1.25)),(H,(992,461,1.82)))
sequence('n9',["rosie's","she doesn't"],(H,(911,861,2.05)),(H,'TOAST'),(H,(1200,650,1.12)))
sequence('r1',[],(H,(1490,779,2.26)))
sequence('n10',['who'],(H,wide),(H,(1200,818,1.31)))
PAN={'c13_17':(0,-120),'c13_19':(180,0)}
def move(camera,shot,u):
    # Keep the centre clear for both speech tails throughout the reverse.
    if shot.action in ('c13_4','c13_5'):
        return dict(camera,cx=1360,z=shot.camera[2]*(1+.021*u))
    return camera
def crown(c,x,y,k):
    T.place(c,x,y,k)
    poly(c,[(-18,0),(-22,-23),(-8,-12),(0,-28),(9,-12),(22,-23),(18,0)],'ffca58',3)
    oval(c,0,-9,3,3,'bd6945',1)
    c.restore()

def relief(c,x,y,t,k):
    M.draw(c,'sit','MOM',x,y+110*k,t,1,k,seat=(x,y))
    T.place(c,x+77*k,y-32*k,k)
    for j,col in enumerate(('94719a','e7c47a','7bad86')):
        box(c,-150,-22-32*j,196,39,col,14,4)
        line(c,[(-135,-10-32*j),(29,-10-32*j)],'ffefcd',5)
    box(c,49,-79,103,85,'8c9893',12,5)
    oval(c,100,-76,52,12,'f5a642',5)
    for j in range(2):
        line(c,[(85+j*32+7*sin(t*4+n*.49),-91-n*6) for n in range(10)],'fff8e1',6,.77)
    c.restore()

def brace_glass(c,u):
    c.save()
    c.rectangle(770,365,855,323);c.clip()
    for d in (-1,1):
        x=1190+d*172
        y=831-309*ramp(u,.12,.51)+8*sin(u*53)*(1-ramp(u,.5,.83))
        line(c,[(x+d*93,y+286),(x,y+53)],'252538',99)
        line(c,[(x+d*93,y+286),(x,y+53)],'2879dc',86)
        oval(c,x,y,49,59,T.BEN,5)
        for j in range(4):
            dx=(j-1.5)*21*d
            T.finger(c,[(x+dx,y-28),(x+1.24*dx,y-87+(j-1)**2*5)],20)
        T.finger(c,[(x-d*29,y+13),(x-d*67,y-17)],26)
        line(c,[(x-43,y+60),(x+47,y+60)],'164894',13)
        line(c,[(x-62,y+14),(x+54,y-70)],'fffbe6',12,.24)
    c.restore()
def piano(c,x,y,k):
    T.place(c,x,y,k)
    for a in (-170,170):oval(c,a,-14,13,13,'483233',4)
    box(c,-202,-321,404,292,'85462e',9,6)
    box(c,-184,-298,368,118,'ac6344',6,5)
    box(c,-208,-168,416,56,'f9e6c9',4,5)
    for a in range(30):
        b=-196+a*13
        line(c,[(b,-163),(b,-113)],'31292a',2)
        if a%7 not in (2,6):box(c,b-4,-163,8,31,'372c2a')
    c.restore()

def sash(f,u):
    def draw(c):
        c.save();c.rectangle(645,189,665,445);c.clip()
        pose=f.pose('BEN',1,'soft smile')
        h=K.height('BEN',1.06)
        floor=897-181*u
        grip=609-132*u
        pose.update(face_yaw=.05,motion_yaw=0,reach={a:(d*.226,(grip-floor)/h) for a,d in zip('lr',(-1,1))},
                    ankles={'l':(-.11,-.04),'r':(.19,-.04-.21*ramp(u,.53,1))},arms_front=True,no_shadow=True)
        r=K.draw(c,'BEN',975,floor,pose,f.t,1.06)
        f.s.rigs['BEN']=r
        if f.id=='c13_n8':
            box(c,640,grip-23-315*ramp(u,.67,1),680,24,'fff0cf',4,4)
            for side in ('l','r'):
                x,y=r['hands'][side]
                T.finger(c,[(x-9,y),(x,y-7),(x+7,y-16)],14)
        box(c,640,625,680,31,'fff0cf',5,4)
        c.restore()
    f.put(935,draw)
def breakfast(f,i):
    f.opts.update(jam=False,toast=None,sun=.46)
    def doorway(c):
        box(c,68,306,383,651,town.oak,6,6)
        c.save();c.rectangle(88,326,343,626);c.clip()
        town.sky(c,88,326,343,540,'day',False)
        town.house_row(c,753,town.Random(24),x0=10,x1=490)
        box(c,88,748,345,215,'87aa6b')
        poly(c,[(180,748),(231,748),(448,953),(121,953)],'e0b38b',2)
        poly(c,[(88,326),(145,374),(145,897),(88,952)],town.pine,5)
        oval(c,132,661,9,9,'efbe65',2)
        c.restore()
    f.put(920,doorway)
    f.seat('MOM','ben','table',d=1,emo='soft smile')
    def coffee(c):
        x,y=f.s.rigs['MOM']['hands']['r']
        c.save();c.translate(x,y);c.scale(-1,1);T.cup(c,-22,0,1.4);c.restore()
    f.put(1165,coffee)
    if i>=29:
        def bread(c):
            x=1460 if i<31 else 1220+245*ramp(f.p,.1,.72) if i==32 else 1220
            T.place(c,x,949)
            c.scale(1,.32)
            T.toast(c,0,0,1.31)
            c.restore()
        f.put(1163,bread)
    if i<31:
        f.seat('ROSIE','rosie','table',d=1,emo='soft smile')
        sash(f,1)
    else:
        f.seat('BEN','rosie','table',d=-1,emo='soft smile')
        slide=ramp(f.p,.08,.48)-ramp(f.p,.58,.95) if i==32 else 0
        f.on('ROSIE',at=(1200,1008),d=1,emo='laugh',over=dict(look=(.7,.35),
              reach={'r':(.13+.18*slide,-.33+.07*slide)},lean=.22*slide))
def play_row(s,i):
    with Frame(s) as f:
        t,p=f.t,f.p
        def on(a,x,d=1,e='soft smile',y=1080,**kw):
            f.on(a,at=(x,y),d=d,emo=e,over=kw)
        def craft(x,y,k,crew,d=1):
            f.put(y,lambda c:S.boat(c,s.t,'row',x,y,dict(height=16,phase=0,wind=1),scale=k,crew=crew,d=d,stroke=0))
        if i in (1,2):
            def judge(c,x,y,t,k):
                r=M.draw(c,'sit','JUDGE',x,y+110*k,t,1,k,seat=(x,y),over=C.wardrobe('JUDGE',None,'wet'))
                a,b=r['hands']['r']
                T.place(c,a,b,k)
                for n in range(5):box(c,-51,-63-n*5,136,98,'fff2cb',4,3)
                label(c,'PARDON',16,-46,26,'623b31')
                c.restore()
            if i==1:
                craft(338+231*p,741,.57,[relief,'ROSIE'])
            craft(1720+230*p if i==1 else 1950+240*p,750,.65,['BAKER','TRAM2'])
            craft(1190+85*p,998,1,[judge,'ELSIE'])
        elif i in (3,4,5):
            if i==3:
                on('JUDGE',836,y=1140)
                f.walk('ELSIE',(900,1100),(1120,1100))
            else:on('ELSIE',1120,1,'holding' if i==4 else 'soft smile',1100,look=(.8,-.23),reach={"r":(.24,-.53)},lean=.12*p*(i==5))
            on('ARTHUR',1600,-1,'soft smile',1100,reach={'l':(-.21,-.53)},lean=-.11*p*(i==5))
        elif i in (6,7):q.DOOR(f,None if i==6 else .95)
        elif i==8:
            u=ramp(p,.28,.91)
            f.opts.update(open=u)
            def latch(c):
                T.place(c,1797-333*u,652,4,-.31*ramp(p,0,.27))
                c.scale(-1,1);T.palm(c,T.BEN,C.COAL);oval(c,0,0,6,6,'edb844',1)
                T.grip(c,T.BEN,-8,1);c.restore()
            f.put(1040,latch)
        elif i==9:q.CUPS(f)
        elif i==10:
            on('ROSIE',1040,look=(.7,.51))
            on('BOY',1310,-1,look=(-.84,-.7),reach={'r':(.32,-.72)})
        elif i==11:
            f.seat('BOY','witness',d=1,emo='worried',over=dict(look=(.9,-.7)))
            f.put(800,lambda c:brace_glass(c,p))
        elif i==12:
            on('BOY',1110,reach={'r':(.31,-.76)},look=(.8,-.7))
            on('BEN',1350,-1,reach={'l':(-.28,-.45)},look=(-.8,.55))
            on('ROSIE',824)
            on('BAKER',1620,-1)
        elif i==13:
            for j in range(3):
                x=432+j*475
                on(('TRAM3','TRAM2','ROSIE')[j],x-143,y=1010)
                f.put(1100,lambda c,x=x:piano(c,x,1100,.93))
            on('BEN',1780,-1,'worried');on('BOY',1560);on('BAKER',2010,-1)
        elif i==14:f.opts.update(boats=3)
        elif i==15:
            f.opts.update(wheel=.22*sin(t*2))
            on('TINA',1200,y=1150,reach={'l':(-.24,-.46),'r':(.24,-.46)})
            f.put(1210,lambda c:crown(c,1579,779,1.13))
        elif i in (16,17):
            f.seat('BORIS' if i==16 else 'FINCH','desk','table',d=1,emo='soft smile',over=dict(mouth=.26*abs(sin(t*10)) if i==16 else 0))
            if i==16:
                def reading(c):
                    x,y=f.s.rigs['BORIS']['hands']['l']
                    T.page(c,x-31,y-24,1.28)
                    crown(c,x-12,y-42,.46)
                f.put(1142,reading)
        elif i in (18,19,20):
            f.opts.update(boats=3 if i!=20 else 2)
            if i!=19:f.carry('WARDEN','clicker','warden',n=2 if i==20 else 0)
            else:f.put(1390,lambda c:T.click_hand(c,1180,865,min(3,int(3.7*p)),abs(sin(3*pi*p)),4))
        elif i==21:
            f.opts.update(keyring=False)
            def key(c):
                T.place(c,856+155*p,733-95*p,3)
                T.palm(c,T.HOLT,'203b32')
                oval(c,0,0,11,11,'ffbd47',2)
                line(c,[(0,5),(0,41),(9,41)],'ffbd47',6)
                T.grip(c,T.HOLT,-9,0);c.restore()
            f.put(1110,key)
        elif i==22:
            x=1530-315*p
            craft(x+730,906,.66,['TRAM2'],-1)
            craft(x,906,.91,['WARDEN'],-1)
            f.put(900,lambda c:line(c,[(x+493,820),(x+320,800)],'f2c78a',7))
        elif i==23:
            f.put(510,lambda c:q.rect(c,0,0,2400,1350,'182548',.61))
            def hull(c,r):
                (x1,y1),(x2,y2)=r['hands'].values()
                T.place(c,(x1+x2)/2,(y1+y2)/2-68,1.46)
                S.rowing(c,t,stroke=0);c.restore()
            f.walk('BEN',(387,1120),(1240,1120),after=hull,over=dict(reach={'l':(-.32,-1.08),'r':(.32,-1.08)}))
        elif i in (24,26):sash(f,0 if i==24 else ramp(p))
        elif i==25:f.walk('BEN',(522,1080),(1020,1080),emo='holding')
        elif i==28:q.TOAST(f)
        else:breakfast(f,i)

# Ben is outside the house, projected and clipped to the kitchen sash.
AIR={'c13_24','c13_26','c13_29','c13_30'}
WAIVE={
    'HEAD_EDGE': {'c13_2'}, # Baker sails out to the right behind the judge during the push-in.
    'ARM_DIR': AIR, # left and right hands spread to opposite sides of the window
    'FOOT_SLIDE': {'c13_6'}, # shared DOOR rehearsal uses an eased short final step into a pause
}
