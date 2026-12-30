"""Sunday mist. One small triangle, and the band finds itself."""
from we_kit import *
G=globals()
SQ='we_square:day+mist'
ROW=[(210,'DRUM'),(390,'TRUMPET1'),(560,'TRUMPET2'),(910,'TUBA')]
BY=852
def keep(f,n,r):f.s.rigs[n]=r;return r
def clock(f):
    """one pulse for everybody: 0 = hit"""
    hit=BEATS.get('c06_n3',(0,))[0]
    return (f.T-hit)/.98
def band(f,sync=1,sad=True,only=None,boss=True,**ben):
    k=f.k(BY);q=clock(f)
    late={'DRUM':lambda:q*2.7,'TRUMPET1':lambda:q*.8+.42,'TRUMPET2':lambda:q*.8+.58,'TUBA':lambda:q*.55+.3}
    s=sync if isinstance(sync,dict) else {w:sync for _,w in ROW}
    for x,w in ROW:
        on=s.get(w,0)
        def m(c,x=x,w=w,on=on):
            extra={}
            if on:extra=dict(root_y=T.M.pose('sit',f.t,1,w)['root_y']-.012*abs(sin(pi*q)))
            keep(f,w,T.band(c,w,x,BY,f.t,1,k,beat=q if on else late[w](),seated=True,**({'emo':'happy'} if on and w=='DRUM' else {})))
        f.put(BY-2,m)
    z=T.M.pose('sit',f.t,1,'BEN')['root_y'];w=abs(sin(pi*q))
    p=dict(emo='sad' if sad else 'smile',look=(.3,.7) if sad else (.4,.3),lean=.012*sin(pi*q),reach=T.arms(1,(.182,-.651+z),(-.079-.02*w,-.492+z-.035*w)));p.update(ben)
    f.put(BY,lambda c:keep(f,'BEN',T.ting(c,735,BY,f.t,1,k,beat=q,seated=True,scarf=True,**p)))
    if boss:f.put(BY+148,lambda c:keep(f,'TEACHER',T.band(c,'TEACHER',1235,BY+148,f.t,-1,f.k(BY+148),beat=q)))
def party(f):
    f.town([(620,1140),(820,1175),(1230,1130),(1430,1170),(1640,1135),(1850,1175),(2050,1130)],seed=3,move=['cheer','talk','clap'],emo='happy',d=lambda i:1 if i%2 else -1)
    f.town([(1010,1185),(1545,1045),(1960,1050)],seed=1,who=P.FIFTY[:20],move=['talk','clap'],emo='happy',d=-1)
    band(f,0,boss=False)
line(G,'c06_n1',S(SQ,V(1500,640,1500),party,pan=(-420,110,.90),transition='in'),
     S(SQ,V(560,700,1150),lambda f:band(f,0),pan=(70,0,1.05)),
     S(SQ,V(760,705,560),lambda f:band(f,0),push=1.12),cues=['the whole','you sit'])
def boss(f):
    band(f,0)
line(G,'c06_n2',S(SQ,V(860,760,1000),boss,pan=(130,0,1.10)),S(SQ,V(260,705,560),lambda f:band(f,0),whip=V(250,700,480)),
     S(SQ,V(385,700,580),lambda f:band(f,0),push=1.08),S(SQ,V(905,700,560),lambda f:band(f,0),push=1.14,tilt=-15),
     cues=['the drum','the trumpets','the tuba'])
line(G,'c06_n3',S(SQ,V(745,690,480),lambda f:band(f,0,blink=.25),push=1.14),TING(),cues=['ting'])

# ---- one after another
def join(*names):return lambda f:band(f,{n:1 for n in names})
def drum(f):
    band(f,{'DRUM':1 if f.p>.45 else 0})
line(G,'c06_n4',S(SQ,V(735,690,900),lambda f:band(f,0),pan=(-210,0,1.06)),
     S(SQ,V(250,700,520),drum,push=1.10),
     S(SQ,V(378,700,580),lambda f:band(f,{'DRUM':1,'TRUMPET1':1 if f.p>.2 else 0,'TRUMPET2':1 if f.p>.4 else 0}),pan=(8,0,1.06)),
     S(SQ,V(900,700,560),lambda f:band(f,{'DRUM':1,'TRUMPET1':1,'TRUMPET2':1,'TUBA':1 if f.p>.35 else 0}),push=1.10),
     S(SQ,V(640,740,1000),lambda f:band(f,1),pan=(40,20,.80)),cues=['the drum','then the trumpets','then even','and suddenly'])

# ---- only Rosie
def heads(f):
    band(f,1)
    f.town([(1010,1145),(1210,1175),(1420,1140),(1630,1175)],seed=3,d=-1,move=['clap','cheer'],emo='happy',look=(-.6,-.1))
def riders(f,smile=False,wave=0,mouth=0):
    a=.14*sin(8*f.t)*wave
    f.on('ROSIE','rosie',d=1,emo='smile' if smile or wave else 'neutral',look=(.7,.15),face_yaw=.45,mouth=.3*wave+mouth,arms_front=True,
         reach={'l':(-.14,-.40),'r':(.20+.13*wave+a*.5,-.44-.40*wave)})
    f.on('PIP','pip',d=1,emo='happy',look=(.6,.1),face_yaw=.4,mouth=.3*abs(sin(5*f.t)),reach={'l':(-.20,-.44),'r':(.20,-.50-.12*abs(sin(6*f.t)))})
IN='we_valley:day+inside'
sway=dict(swing=lambda f:.015*sin(1.9*f.t))
line(G,'c06_n5',S(SQ,V(870,760,1200),heads,pan=(170,20,1.08)),
     S('we_valley:day+travel',V(1600,400,860),lambda f:None,pan=(-450,-10,1.06),live=dict(x=lambda f:1780-520*f.p)),
     S(IN,V(1210,740,1480),riders,pan=(-20,0,1.05),live=sway),
     S(IN,V(985,585,790),lambda f:riders(f,f.p>.5),push=1.08,live=sway),
     S(IN,V(1115,660,1040),lambda f:riders(f,True,f.u(.05,.3)),push=1.06,live=sway),cues=['only rosie','with pip','she can','and she'])
def back(f):
    band(f,1,sad=False)
def waves(f):
    k=f.k(BY)
    for x,w in ROW:f.put(BY-2,lambda c,x=x,w=w:keep(f,w,T.band(c,w,x,BY,f.t,1,k,beat=clock(f),seated=True)))
    u=f.u(.05,.35)
    def tri(c,r):
        x,y=r['hands']['l'][:2];T.triangle(c,x,y,k,1);from_=__import__('la_hands').grasp;from_(c,'BEN',r,'l')
    f.on('BEN',(735,BY),emo='smile' if u>.4 else 'surprise',look=(.8,-.35),face_yaw=.45,arms_front=True,after=tri,scarf=True,reach={'l':(-.13,-.48),'r':(.20+.05*sin(9*f.t)*u,-.42-.42*u)})
line(G,'c06_n6',S(SQ,V(740,690,760),waves,push=1.10),S(IN,V(985,580,800),lambda f:riders(f,True,1-f.u(.1,.4),.12),push=1.08,live=sway),cues=["you'd"])
def crack(f):
    def cut(c):
        u=f.u(.42,.62)
        if u<=0:return
        pts=[(546,214),(557,232),(543,250),(560,268),(550,286)]
        n=1+int(3.99*u);stroke(c,pts[:n+1],'1b1830',7)
        for i in range(8):
            q=f.u(.45,.95);a=i*.8
            oval(c,552+110*q*cos(a),240+80*q*sin(a)+120*q*q,5,5,'ffd166',1,1-q)
    f.put(3000,cut)
line(G,'c06_n7',S(IN,V(985,620,740),lambda f:riders(f,True),tilt=-250,live=sway),
     S('we_valley:day+travel',V(552,300,720),crack,push=1.35,shake=.52,transition='out'),cues=['something'])

# Looked at every one: the drummer's elbows go up with the sticks; the cabin floor is the set's own spot (rosie, pip);
# Ben comes into the picture at its edge in the wide pan; the camera leaves her head on the way up to the wheel.
WAIVE={'ELBOW':{'c06_n1_02','c06_n2_02','c06_n2_03','c06_n4_01','c06_n4_02','c06_n4_03','c06_n4_05','c06_n1_03','c06_n3_01'},
       'FEET_OFF_FLOOR':{'c06_n5_03','c06_n5_04','c06_n5_05','c06_n6_02','c06_n7_01'},'HEAD_EDGE':{'c06_n1_01','c06_n7_01'}}
