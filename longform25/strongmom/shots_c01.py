"""Thursday reveal and Saturday flash."""
import math
import sm_kit as q
import sm_memes as G
from sm_kit import Frame,cut,ramp as R,bell,local,oval,box,line,K,M,P
CUTS,AIR,WAIVE,NEW_TIME=[],set(),{},set()
H='sm_kitchen:dusk'
S='sm_street:dusk'
W=S+'+window'
U='sm_square:day+under+empty'
B,T='BEN','MOM'
def seq(lid,first,views,*words):
    beats=[]
    for j,(key,cam,*dlg) in enumerate(views,first):
        name='reveal_'+str(j)
        globals()[name]=lambda s,j=j:draw(s,j,s.u,s.u/s.length)
        beats.append(cut(key,name,cam,'close' if cam[2]>1.6 else 'wide',bool(dlg)))
    CUTS.append(('c01_'+lid,beats,[(w,i/len(views),*off) for i,(w,*off) in enumerate(words,1)]))

seq('n1',1,[(W,(1200,675,.8)),(W,(1825,950,2.85)),(W,(1580,563,1.8))],('the bags',),("the car's",))
seq('n2',4,[(S,(1260,675,.81)),(S,(1720,895,1.31))],('she even',))

def draw(s,j,t,u):
    opts=dict(neighbor=False) if j<=5 or j==11 else dict(lean=R(t,.42,2.3) if j==14 else 1) if j>=14 else {}
    with Frame(s,set_live=j!=15,**opts) as f:
        if j<=3 or j==11:
            a=t if j==11 else t-f.said()+1
            x=1370+80*a
            f.lift('car',x=x,g=1210,h=609,t=80*a/(.77*609),walk=True)
            if j in (1,11):
                def witness(c):
                    z=G.M2(c,0,0,(t-f.said('mom'))/1.8) if j==11 else 1
                    with local(c,460,565,z):
                        p=M.pose('idle',t,1,B)
                        p.update(face_yaw=.68)                   # turn the head FIRST: acting() places the open mouth for this angle
                        p.update(q.acting(B,'jaw_drop',R(a,.12,.56))(p))
                        p.update(mouth=0,reach={'r':(.23,-.54)})
                        s.rigs[B]=K.draw(c,B,-76,1660,p,t,scale=4.45)
                f.put(2260,witness)
        elif j<=5:
            v=R(t,f.said('puts')-.22,f.said('gently')+.36) if j==4 else 1
            n=R(t,f.said('checks'),f.said('straight')+.22) if j==5 else 0
            x=1700+423*v
            y=616+534*v+8*bell(v,.89,1)
            cx=1564-477*v-30*n
            def park(c):
                oval(c,cx,1153,560,24,'784834',a=.10+.30*v)
                if v>.9:                                     # tyres press on the ground
                    for q_ in (-513,505):oval(c,cx+q_,1152,104,12,'4a2a26',a=.6*R(v,.9,1))
                with local(c,cx,y,1,.015*v*(1-n)):P.car(c,0,0,364)
                p=M.walk(v*.91,1,T) if 0<v<1 else M.pose('idle',t,-1,T)
                p.update(motion_yaw=-.24)
                p.update(q.acting(T,'bored_carrying' if j==4 else 'sweet_helpless',t)(p))
                p.update(root_y=.095*v,arms_front=True,reach={'l':((cx+838*v-x)/609,(y-36+67*bell(v,.375,.755)-94*R(v,.76,1)-1210)/609),'r':(.16,-.44+.1*v)})
                r=s.rigs[T]=K.draw(c,T,x,1210,p,t,scale=609/418)
                a,b=r['hands']['r']
                q.groceries(c,a+32,b,1.42)
                a,b=r['hands']['l']
                q.palm(c,a,b-24,1.46,-1,1.33*R(v,.75,1))
            f.put(1210,park)
        elif j==6:
            v=R(t,f.said('jump')-.1,f.said('away')+.16)
            f.on(B,move='jump',t=.04+1.11*v,at=(1100-424*v,982),feeling='jaw_drop',amount=1,over=dict(mouth=.91,face_yaw=.55))
            f.put(932,lambda c:G.E1(c,396,641+56*R(v,.88,1),t,.23))
            f.put(2100,lambda c:G.M1(c,1262,560,(t-f.said('away')-.12)/1.4,.47))
        elif j==7:
            def bags(c,r):
                a,b=r['hands']['r']
                q.groceries(c,a+20,b,.94)
                a,b=r['hands']['l']
                q.jar(c,a-16,b+33,.57)
            f.walk(T,(2040,990),(1330,990),t0=-.33,over=dict(reach={'l':(-.24,-.53),'r':(.16,-.4)},arms_front=True),after=bags,feeling='sweet_helpless')
        elif j in (9,10,13):
            glance=bell(t,.68,1.84)
            if j!=10:
                def jam(c,r):
                    a,b=r['hands']['r']
                    q.jar(c,a+16,b+37,.64)
                f.on(B,at=(919,975),feeling='jaw_drop',amount=.64,over=dict(face_yaw=.24+.56*glance,reach={'r':(.24,-.51)},arms_front=True,mouth=.27+.43*glance),after=jam)
            if j!=13:
                f.on(T,'talk',(1330,990),-1,feeling='sweet_helpless',after=(lambda c,r:q.real_hand(c,r,'l','MOM',2.75)) if j==10 else None,over=dict(mouth=f.voice(T),face_roll=.09*bell(u,.1,.9) if j==10 else 0,reach={'l':(-.25+.006*math.sin(19*t)*(j==10),-.51-.11*R(u,.1,.68)-.10*(j==10)*R(u,.05,.5))},arms_front=True))
        elif j==12:
            def birthday(c):
                box(c,194,397,345,259,'fff1d4',7)
                box(c,205,408,323,216,'f5af77',4)
                for who,x,d in [(B,296,1),(T,431,-1)]:
                    p=M.pose('idle',0,d,who)
                    p.update(q.acting(who,'delighted',1)(p))
                    c.save();c.rectangle(205,408,323,216);c.clip()
                    K.draw(c,who,x,730,p,0,scale=.72);c.restore()
                box(c,235,586,268,46,'f48a89',8)
                box(c,233,581,272,15,'fff4cd',6)
                for i in range(17):
                    x=247+14.9*i
                    box(c,x-3,559,6,24,'81d4ca',1,1)
                    oval(c,x,553,4,7+2*math.sin(8*t+i),'ffda4c','db6739',1)
                P.car(c,476,690,27)
            f.put(950,birthday)
        elif j==14:
            v=R(t,.42,2.3)
            f.put(805,lambda c:G.E7(c,1085,1080,t,lean=v))
            f.on(T,'lift_over','mom',t=2,over=P.palms(v,'wide',T))
        elif j==15:
            f.lift('tower',x=1100,g=1230,h=865,lean=1)
            def phone(c):
                with local(c,1510,420+1160*R(u,.03,.51),1,.15):
                    box(c,-205,-361,410,722,'29243b',41)
                    box(c,-186,-338,372,676,'524969',32)
                    for x in [-128,-41]:oval(c,x,-274,35,35,'14182d','928b99',5)
                    oval(c,-30,20,80,80,'776b84')
                    q._ink_shape(c,'d69a75','61372c',(196,60),(250,40,330,90,330,190),(330,330),(212,330),(190,250,186,120,196,60),lw=5)
                    for i in range(4):                       # somebody holds it: four fingers round the back
                        with local(c,212,78+66*i,1,-.06+.03*i):box(c,-(132,146,140,112)[i],-29,(150,164,158,130)[i],56,'d69a75',27,5)
                    q._cuff(c,268,330,170,'4f8d6d')
            f.put(2100,phone)
        elif j==16:
            f.on(B,at='ben',d=-1,over=dict(emo='focused',root_y=.14-.12*R(u,.12,.66),face_yaw=-.48))
        elif j==17:
            f.put(2200,lambda c:q.point(c,1210,935-621*R(t,.03,f.said('finger')+.23),4.1,angle=-.18))

seq('n3',6,[(H,(899,624,1.61)),(H,(1630,730,1.77)),(H,q.JAR_CAM)],('she comes',),('and gives',))
reveal_8=q.jar_shot('c01_n3')
seq('m1',9,[(H,(1123,591,1.94)),(H,(1318,622,4.0))],("i'm",))
seq('n4',11,[(W,(1200,675,.8)),(H,(365,528,4.63)),(H,(915,642,3.67))],("she's",),('and you',))
seq('n5',14,[('sm_square:day',(1200,675,.8)),(U,(1100,540,1.41)),(U,(1510,600,1.8)),('sm_square:day+face+empty',(1200,675,.8))],('in front',),('and',),('with',))

# Bag insert deliberately crops the head. M2 zooms into the eyes by design.
WAIVE['HEAD_EDGE']={'reveal_2','reveal_11'}
# P.onlookers paints a cached crowd surface at +895. QA sees only cache
# construction at local coordinates, while the crowd stays on screen throughout.
for code in ('POP','FEET_OFF_FLOOR'):
    WAIVE[code]={'reveal_14'}
