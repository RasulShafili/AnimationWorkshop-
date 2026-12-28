"""July. The spare finger and the first night."""
import he_kit as q
from he_kit import Frame,T,P,box,oval,line,label,ramp
from filmkit.lib import A,K,X,M
from filmkit import core
from math import sin,pi,cos
B,O,R,G='BEN','OMAR','ROSIE','PIKE'
C,H,F,N,W='he_corridor:day','he_out_roof:dusk','flash:day','flash:night','he_ward:day+show'
CUTS=[]
def beats(lid,cues,*rows):
    cuts=[]
    for key,view,fn in rows:
        name='c02_'+str(sum(len(r[1]) for r in CUTS)+len(cuts)+1)
        def play(s,fn=fn):
            with Frame(s) as f:fn(f)
        globals()[name]=play
        cuts.append(q.cut(key,name,view,'wide' if view[2]<1 else 'close',lid in ('pk1','o1','a1','b1'),
                          push=True,memory=key in (N,F) or fn==five))
    CUTS.append(('c02_'+lid,cuts,[(w,(i+1)/len(rows)) for i,w in enumerate(cues)]))

def bowl(c,x,y,k=1):
    with T.at(c,x,y,k):
        oval(c,0,-22,58,31,'fdf5ea',4)
        oval(c,0,-35,61,18,'fffaf7',4)
        oval(c,0,-34,52,12,'db6938',1)
        for i in range(3):oval(c,23*i-24,-34+3*sin(i*4),6,4,'a3b34e',1)

def linen(f):
    def paint(c):
        r,g=X.push_rolling(c,'laundry_cart',B,1050,1190,f.t)
        T.worn(c,r)
        x,y=g['handle']
        box(c,x+205,y+11,151,14,'769798',5,3)
        bowl(c,x+289,y+3+2*sin(f.t*24))
    f.put(1300,paint)

def chair(f):
    def paint(c):
        speak=f.id=='c02_pk1'
        t=f.t+f.s.shot.start/30-q.word('c02_n1','and mister')
        speed=.71
        mouth=core.speaking(f.s.shot,f.s.t) if speak else .42
        r=X.push_wheelchair(c,620,1170,max(0,t)*speed,1,1,(B,G),emo=('shock','shout'),
                   over2=dict(mouth=mouth,reach={'r':(.34,-.39)},lean=.07,arms_front=True))
        f.s.rigs.update({w:r[w] for w in (B,G)})
        T.worn(c,r[B])
        x,y=r[G]['hands']['r']
        for col,w in [('432c33',13),('a76e45',7)]:
            line(c,[(x-23,y+18),(x,y),(x+195,y-73+22*sin(7*t))],col,w)
        oval(c,x,y,13,13,'f7c8a4',2)
    f.put(1300,paint)

def complaint(f):
    def paint(c):
        t=f.s.t-q.word(f.id,'hip')
        shout=ramp(f.s.t-q.word(f.id,'very'),-.15,.18)
        g=T.wheelchair(c,1138,1170,who=None)
        p,x,y=X._in_chair(G,g,f.t,1,1,'shout' if shout else 'sad')
        p.update(lean=.1+.09*shout,look=(.9,-.34),mouth=.16+shout*(.55+.24*sin(17*t)),
                 stick=False,arms_front=True,reach={'r':(.12+.04*sin(10*t),-.27)})
        P.draw(c,G,x,y,f.t,pose_data=p)
        P.draw(c,B,1395,1170,f.t,-1,gloves='lr',emo='shock' if shout else 'sad',
               look=(-.8,.34),face_roll=.13*shout,lean=.07*shout)
    f.put(1300,paint)

def grab(f):
    def paint(c):
        t=f.s.t-q.word('c02_n2','grabs')
        g=f.s.t-q.word('c02_n3','gold')
        r=X.chair_grab(c,1050,1170,max(0,t+.16),1,1,(B,G),emo=('shock' if t>0 else 'sad','angry' if g<1 else 'shock'))
        T.worn(c,r[B])
        if g>0:
            T.heal(c,g,*r['hit'],.21)
            T.heal(c,g-.28,*r[G]['hip'],.23)
            T.reflected(c,g,r[B],r[G])
    f.put(1300,paint)

def release(f):
    def paint(c):
        t=f.s.t-q.word(f.id,'gets')
        u=ramp(t,-.1,.65)
        if f.id=='c02_n3':P.draw(c,B,1420,1050,f.t,-1,1,gloves='lr',emo='shock',look=(sin(t-1),.2))
        g=T.wheelchair(c,1138,1170,who=None)
        pose,x,y=X._in_chair(G,g,0,1,1,'shock')
        w=A.Walk(G,x+75,1790,1,.65)
        if u<1:
            for l in pose['ankles']:
                a,b=pose['ankles'][l]
                pose['ankles'][l]=(a*(1-u)+(.05 if l=='r' else -.05)*u,b*(1-u)-u*.03)
            pose.update(lean=.36*sin(pi*u),mouth=.5,reach={'r':(.24,-.37)})
            P.draw(c,G,x+75*u,y+(1170-y)*u,t,pose_data=pose)
        else:
            xx,p,_=w.at(t)
            p.update(emo='shock' if t<1.9 else 'happy',mouth=.68*(1-ramp(t,1.7,2.4)))
            P.draw(c,G,xx,1170,t,pose_data=p)
    f.put(1300,paint)

def soup(f):
    f.on(O,at=(685,1120),emo='shout',over=dict(reach={'r':(.28,-.61-.08*sin(5*f.t))}),
         after=lambda c,r:bowl(c,*r['hands']['r']))
def pals(f):
    f.on(B,at=(944,1120),emo='smile',look=(.8,0))
    f.on(O,at=(1300,1120),d=-1,emo='happy',over=dict(reach={'l':(-.27,-.47-.2*ramp(f.p))}))
def five(f):
    def paint(c):
        t=f.t*.75
        r=A.high_five(c,1140,1120,t,1,1,(B,O))
        T.worn(c,r[B],'l')
        x,y=r[O]['hands']['l']
        u=ramp(t,.47,.92)
        P.plaster(c,x+105*u,y-370*u,36,5*u)
        T.heal(c,(t-.42)*8,*r['hit'],.24)
    f.put(1300,paint)
def mom(f):
    family=f.id=='c02_n6'
    f.on('AMARA',at=(1290,1140),d=-1,emo='happy' if family else 'shock',
         over=dict(reach={'l':(-.24,-.51)},lean=-.09*sin(pi*f.p)))
    if family:
        f.on(O,at=(1040,1140),emo='happy',over=dict(lean=.112*sin(pi*f.p),blink=sin(pi*f.p)))
    else:f.on(B,at=(910,1140),emo='sad',over=dict(reach={'r':(.25,-.52)}))

def wool(f,single=False):
    def paint(c):
        for d in ([-1] if single else [-1,1]):
            x=1200 if single else 1200+298*d
            T.tube(c,[(x,1480),(x,985)],T.blue,348)
            T.glove(c,x,977,12,-d,d<0,.105*sin(f.t*5)*d)
    f.put(3000,paint)
def knit(f):
    def footstool(c):
        for x in (1344,1482):box(c,x,1032,16,56,'835041',4,2)
        box(c,1324,1029,192,20,'c18060',7,3)
    f.put(997,footstool)
    f.seat('ROSIE7','bed_edge','knit',d=1,emo='focused' if f.p<.68 else 'happy',
           after=lambda c,r:X.knitting(c,r,1,f.t,.42+.57*f.p,fingers=5))

def stage(f,insert=False):
    f.opts.update(patients=6,cast={3:None,4:None,6:None},puppets=True,light=.8+.18*sin(f.t*4))
    f.on(R,at=(1670,1110),d=-1,emo='happy',over=dict(mouth=.4+.28*sin(f.t*10)))
    def tripod(c):
        for x in (1310,1410,1510):line(c,[(1410,850),(x,1220)],'30293a',12)
        T.phone(c,1410,814,1.85)
    if not insert:f.put(1300,tripod)
def followers(f):
    stage(f,True)
    def paint(c):
        line(c,[(1200,988),(1200,1230)],'352d40',58)
        box(c,1092,987,216,55,'51485b',16,6)
        T.phone(c,1200,819,8)
        for i,k in enumerate(('bunny','fish','frog')):
            u=ramp(f.s.t-q.word(f.id,'three'),i*.15,i*.15+.22)
            if u:T.puppet(c,1107+i*93,961,1.07*u,kind=k,talk=u)
    f.put(3000,paint)

def rooftop(f):
    f.opts.update(wind=.86)
    last=f.id=='c02_n10'
    hide=f.id=='c02_b1'
    h=ramp(f.p,.36,.94) if hide else 0
    f.on(R,at=(961,1140),emo='happy' if last else 'sad',look=(.8,-.15),
         over=dict(reach={'r':(.28,-.5)},face_roll=-.09*ramp(f.p),mouth=core.speaking(f.s.shot,f.s.t) if f.id=='c02_r1' else .1))
    f.on(B,at=(1360,1140),d=-1,emo='sad',face_roll=.15*ramp(f.p) if last else 0,look=(-.8,.75 if last else .2),
         over=dict(reach={'l':(-.27,-.49-.18*h)},blink=h))
    def sheet(c):
        a,b=f.s.rigs[R]['hands']['r']
        x,y=f.s.rigs[B]['hands']['l']
        q.poly(c,[(a,b),(x,y),(x+54,y+246),(a-45,b+232)],'fffdf8',4)
        for i in range(3):
            line(c,[(a+8+i*17,b+11),(a-8+i*21+10*sin(f.t*4),b+195)],'c5d9e1',5)
    f.put(1300,sheet)

def bedroom(f):
    day=f.id=='c02_n9'
    def bed(c):
        box(c,799,586,840,526,'9c5348',53,6)
        box(c,778,817,883,247,'fff8ef',62,6)
        box(c,852,757,702,145,'fef9eb',49,5)
        if day:
            P.draw(c,'ROSIE3',1460,829,f.t%1.15,-1,1.16,move='jump')
        else:
            P.draw(c,'ROSIE3',1331,1000,f.t,-1,1.16,blink=1,emo='sad',face_roll=-.23,
                   reach={'l':(-.3,-.55)})
        P.draw(c,'BEN6',1130,1000,f.t,1,1.12,blink=1 if day else .15,emo='sad',
               face_roll=.31 if day else .18*ramp(f.p),look=(.72,.4),reach={'r':(.34,-.45)})
        box(c,778,829 if day else 883,883,249,'eb939c',32,5)
        box(c,778,833 if day else 887,883,45,'ffdbcd',18,4)
        if not day:
            q.rect(c,0,0,2400,1350,'19254e',.48)
            box(c,894,613,59,115,'573a46',9,3)
            box(c,863,729,128,15,'70454b',4,2)
            box(c,906,687,37,44,'614452',7,2)
            box(c,915,665,21,66,'7e5455',6,2)
            q.poly(c,[(889,612),(961,612),(991,677),(859,677)],'f99a86',4)
            T.halo(c,941,698,428,298,'ffbaa4',.47)
            T.halo(c,1332,778,63,40,'eb6165',.4+.1*sin(f.t*4))
            box(c,1395,887,128,27,'fcf5ea',8,3)
            line(c,[(1410,900),(1486,900)],'c74c52',6)
            oval(c,1410,900,8,8,'c74c52',1)
        if f.s.shot.action=='c02_27':
            q.rect(c,0,0,2400,1350,'1b2348',.31*(1-cos(8*pi*f.p)))
    f.put(1400,bed)

def night(f):
    f.put(2990,lambda c:q.rect(c,0,0,2400,1350,'19254e',.61*(1-ramp(f.p,.52,1))))
    q.HANDS(f,u=1,t=f.t*1.48)
    f.put(3200,lambda c:q.rect(c,0,0,2400,1350,'f9a591',.22*ramp(f.p,.65,1)))

def windows(f):
    def glow(c):
        q.rect(c,0,0,2400,1350,'552c50',.32)
        for i,x in enumerate((291,469,1359,1537)):
            for j,y in enumerate((655,434,212)):
                box(c,x+7,y+7,117,149,'fff4e3',4,0,ramp(f.p,.14*j+.11*i,.14*j+.11*i+.16))
    f.put(3000,glow)
def curtain(f):
    f.opts.update(patients=6,curtain=1-.45*ramp(f.p))
    f.put(1300,lambda c:P.draw(c,B,1250,1140,f.t,gloves='l',emo='sad',
          reach={'r':(.25+.07*ramp(f.p),-.56)}))

V=q.VIEWS
E='he_out:day'
beats('n1',['you push','and mister'],(E,(1200,675,.8),lambda f:None),(E,(1180,945,1.68),linen),(C,(740,935,1.73),chair))
beats('pk1',[],(C,(1040,840,1.74),chair))
beats('n2',['he grabs','to shout'],(C,(1230,886,2.27),complaint),(C,(1250,895,2.02),grab),(C,V['TOUCH'],lambda f:q.TOUCH(f,t=0)))
beats('n3',['three','he gets'],(C,V['TOUCH'],q.TOUCH),(C,(1250,912,2.32),grab),(C,(1440,862,1.46),release))
beats('o1',[],(C,(802,574,1.65),soup))
beats('n4',["he's"],(C,(1140,542,1.84),pals),(C,(1140,830,2.5),five))
beats('a1',[],(C,(1140,549,1.66),mom))
beats('n6',['you wear','rosie','the left'],('he_corridor_desk:day',(1160,645,2.27),mom),(C,(1200,675,1.2),wool),(F,(1360,800,3.1),knit),(C,(1200,675,1.31),lambda f:wool(f,True)))
beats('n7',['she has'],(W,(1260,675,1.01),stage),(W,(1200,675,1.34),followers))
beats('r1',["and you"],(H,(1175,761,1.85),rooftop),(H,(1130,706,2.14),rooftop))
beats('b1',[],(H,(1354,744,3.12),rooftop))
beats('n8',['you held'],(N,(1220,800,2.43),bedroom),(N,V['HANDS'],night))
beats('n9',["you didn't"],(F,(1220,727,1.72),bedroom),(F,(1060,752,3.76),bedroom))
beats('n10',['if she','save','and'],(H,(1180,817,2.07),rooftop),('he_out:dusk',(1090,532,1.04),windows),(H,(1400,756,3.2),rooftop),('he_ward:night+curtain',(1350,849,2.18),curtain))

# Dialogue lock protects a complete line on one cut. Keep Rosie's text
# and lip sync continuous over both angles using the same word envelope.
def overlay(c,shot,u,t,camera):
    if shot.line['id']!='c02_r1':return
    import camera as cm, ifnlib as I
    words=core._aligned_visible(shot.line,t)[0]
    if words:
        tip=cm.world_to_screen(camera,1030,777)
        I.bubble(c,shot.line['text'],words,1320,165,tip,(t-shot.line['t0'])*30,50,940)

def move(camera,shot,u):
    if shot.action in ('c02_3','c02_4'):
        t=max(0,shot.start/30+u-q.word('c02_n1','and mister'))*.71
        dx=X._legs_on('walk',t,1,B,.95)[2]*K.height(B)
        camera=dict(camera,cx=744+dx)
    return camera

# The small children are on the mattress behind the foreground quilt.
AIR={'c02_24','c02_26','c02_27'}
# Cut to the explanation at the stopped wheelchair, the soup alibi,
# a memory of the first high five, and the July conversation.
NEW_TIME={'c02_n2_01','c02_o1_01','c02_n4_01','c02_n4_02','c02_a1_01'}
WAIVE={
    # X.push_rolling takes steps and drives the wheels from _legs_on, but
    # copies the ankles without the gait travel field. See strip c02_2.
    'SLIDE_NO_STEPS':{'c02_n1_02'},
    # Pike calls back over his shoulder while pointing down the corridor.
    'EYELINE':{'c02_pk1_01'},
    # Live ward patients are tucked in above the aisle on actual mattresses.
    'FEET_OFF_FLOOR':{'c02_n10_04','c02_n7_01','c02_n7_02'},
}
# Rosie's legs are shorter than the bed. Soles sit on the step at y=1030.
WAIVE['SHOES_ON_FRONT']={'c02_n6_03'}
