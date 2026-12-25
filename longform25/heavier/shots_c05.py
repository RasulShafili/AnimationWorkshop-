"""Midnight in the bus yard."""
import math
import hv_kit as q
from hv_kit import Frame, cut, ramp, M, A
B='hv_buses:night'
CUTS=[]
def row(id,views,*words):
    CUTS.append(('c05_'+id,[cut(B,a,v,'close' if v[2]>3 else 'medium',id[0]!='n') for a,v in views],
                 [(w,(i+1)/len(views)) for i,w in enumerate(words)]))

def sleeper(s):
    with Frame(s) as f:
        def sleep(c):
            with q.local(c,1310,990,1,-math.pi/2):
                r=M.draw(c,'idle','BEN',0,0,s.u,1,1.3,over=f.face('BEN',over=dict(blink=1)),**q.cast.clothes('BEN',f.id,s.stage))
                for x,y in r["ankles"].values():
                    with q.local(c,x,y,1,1.67): q.plank(c,0,8,1.26)
                f.mark(c,r)
        f.put(1155,sleep)
concrete=sleeper
row('n1',[('sleeper',(1200,685,.84)),('concrete',(1190,970,1.61))],"it's")

def gate(f,amount):
    def paint(c):
        q.box(c,960,493,432,342,'323952',0,0)
        for x in range(974,1390,65):
            q.line(c,[(x,702),(x+22,607),(x+47,702)],'202b41',27)
        q.box(c,960,765,432,70,'8891a8',0,0)
    f.put(810,paint)
    f.put(840,lambda c:q.P.Gate(960,1392,835,493).leaf(c,amount,q.P.teal,planks=9))

def latch(s):
    with Frame(s) as f:
        a=ramp(s.u,f.said('gate'),f.said('opens')+.7)
        gate(f,a)
        def book(c,r):
            x,y=r['hands']['r']
            q.page(c,x+18,y-6,.16,rot=-.17)
            q.grasp(c,'OMAR',r,'r')
        f.on('OMAR',at=(1292,831),emo='sad',after=book,over=dict(face_yaw=-.25))

def visit(s):
    with Frame(s) as f:
        gate(f,1)
        arriving=s.shot.action=='plaster_in'
        e=ramp(s.u,f.said("he's"),f.said('notebook')) if f.id=='c05_n2' else 1
        def book(c,r):
            x,y=r['hands']['r']
            q.page(c,x+24,y-8,.228,rot=-.17)
            q.grasp(c,'OMAR',r,'r')
        if arriving:
            f.walk('OMAR',(1390,1125),(1570,1125),0,after=book,emo='sad')
        else:
            f.on('OMAR',at=(1570,1125),d=-1,after=book,emo='smile' if f.id=='c05_n2' else 'sad',
                 over=lambda p:A.touch(p,'OMAR',1570,1125,s.scale(1125),r=(1510-e*130,908)))
        f.seat('BEN','mat',d=1,emo='surprise' if arriving else 'shame',over=dict(face_yaw=.42))
plaster_in=offer_book=recorded=truth=visit
row('n2',[('latch',(1170,676,2.8)),('plaster_in',(1340,807,1.98)),('offer_book',(1350,797,2.36))],"it's","he isn't")
row('o1',[('recorded',(1578,758,3.65))])

def evidence(s):
    with Frame(s) as f:
        thu=s.shot.action=='thursday'
        y=788 if thu else 672
        x=1060+154*ramp(s.u,f.said("i'm",int(thu)),f.said('fine',int(thu))+.3)+78*ramp(s.u,f.said('times',int(thu)),f.said('fifty' if thu else 'five')+.35)
        def insert(c):
            q.page(c,1200,730,grip=False)
            # Omar points with his free right hand below the row being read.
            with q.local(c,x,y+12,.64,1.53):
                q._writing(c,0)
        f.put(1510,insert)
tuesday=thursday=evidence
pattern=visit
row('n4',[('tuesday',(1185,653,4.6)),('thursday',(1185,746,4.65)),('pattern',(1222,818,4.4))],'thursday',"you don't")
row('o2',[('truth',(1365,792,2.2))])
def pocket(s):
    with Frame(s) as f:
        gate(f,f.id!='c05_n7')
        a=ramp(s.u,f.said('goes'),f.said('pocket')+.25) if f.id=='c05_n5' else 1
        b=ramp(s.u,f.said('take'),f.said('envelope')+.45) if f.id=='c05_n7' else 0
        def touch(p):
            loc=q.SL.seat(s.stage,'mat')
            k=loc['ppm']/q.K.PPM
            x,y=M.seated_at('sofa','BEN',loc['x'],loc['y'],1,k)
            return A.touch(dict(p,face_yaw=.57-.24*ramp(s.u,0,1) if f.id=='c05_b1' else .3),'BEN',x,y,k,l=(1110+88*a-115*b,1040-15*a-85*b))
        def paper(c,r):
            x,y=r['hands']['l']
            q.envelope(c,x+34 if b else 1230,y-11 if b else 1015,.76,'desk' if b>.25 else 'pocket')
            q.grasp(c,'BEN',r,'l')
        f.seat('BEN','mat',d=1,emo='sad',over=touch,after=paper)
        if f.id!='c05_n7':
            f.on('OMAR',at=(1570,1125),d=-1,emo='sad',after=lambda c,r:q.page(c,r['hands']['r'][0]+24,r['hands']['r'][1],.22))
def goose_time(s):
    with Frame(s) as f:
        def held(c):                                         # Omar holds his photo up
            q.snapshot(c,1200,755,1,s.u)
            with q.local(c,1186,755,1,-.05):q._grip(c,99,"a8714c","694238")
        f.put(1500,held)
waits=go_home=alone=pocket
row('n5',[('pocket',(1220,1010,5)),('waits',(1570,794,3.95)),('goose_time',(1200,755,2.55))],'he sees','he waited')
row('b1',[('go_home',(1250,812,4.13))])

def unfolding(s):
    def lift(p):
        loc=q.SL.seat(s.stage,'mat')
        k=loc['ppm']/q.K.PPM
        x,y=M.seated_at('sofa','BEN',loc['x'],loc['y'],1,k)
        return A.touch(dict(p,face_yaw=-.4),'BEN',x,y,k,l=(1100,1010-84*ramp(s.u,0,3.6)))
    with Frame(s) as f:
        def read(c,r):
            x,y=r['hands']['l']
            q.page(c,x-45,y-42,.33,'letter',-.17)
            q.grasp(c,'BEN',r,'l')
        f.seat('BEN','mat',d=1,emo='shame',after=read,over=lift)
row('n7',[('alone',(1200,824,1.06)),('unfolding',(1200,899,2.27))],'one sheet')

def move(camera,shot,u):
    if shot.action=='recorded':return dict(camera,cx=1605,cy=743)
    if shot.action=='last_line' and u>=shot.duration-1.12:
        return dict(camera,cx=1222,cy=812,z=5.32+.16*(u-shot.duration+1.12))
    return camera

def ink(s):
    with Frame(s) as f:
        if s.shot.action=='last_line' and s.u>=s.shot.duration-1.12:
            def hurt(p):
                pose=dict(face_yaw=-.18,look=(-.2,.46),emo='sad',mouth=0)
                return q.own_mouth(pose,-.9,.06,tears=.46,t=s.u)
            f.seat('BEN','mat',d=1,over=hurt)
            return
        def paint(c):
            with q.local(c,1200,700,1,.006*math.sin(s.u*5)):
                q.page(c,0,0,1,'letter')
        f.put(1500,paint)
dear=for_good=last_line=ink
PAN={'dear':(0,63),'for_good':(0,57),'last_line':(0,20)}
row('n8',[('dear',(1186,532,4.55)),('for_good',(1176,679,4.35)),('last_line',(1176,824,4.35))],"i'm staying","you're so")

# Omar is still outside, on the gate sill (base y=835). The yard's walk
# polygon starts inside at y=866. Moving him there puts him through the leaf.
# Deliberate reverse cut from the page to the reader at frame 10256.
WAIVE={'POP':{'last_line'},'FEET_OFF_FLOOR':{'latch'}}
