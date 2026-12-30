import sys,os
sys.dont_write_bytecode=True
R='/home/rasul/Desktop/Animations/longform25/';sys.path.insert(0,R+'pipeline')
from filmkit import film,core
from PIL import Image
film.load(R+'giants');reg=core.registry();S={s.id if isinstance(s.id,str) else str(s.id):s for s in reg.shots}
def rep(t,a,b):
    assert a in t,a[:50];return t.replace(a,b,1)
src=open(R+'giants/shots_c02.py').read()
src=rep(src,"""        elif j==17:
            f.on(B,'jump' if .3<t<1.0 else 'idle',(1180,1096-0*t),1,emo='happy')""","""        elif j==17:
            a=R(t,3.7,4.2)
            if t<2.9:f.walk(B,(560,1235),(900,1235),0,emo='happy')
            else:f.on(B,'jump' if 3.7<t<4.2 else 'idle',(900+280*a,1235-139*a-90*math.sin(math.pi*a)),1,emo='happy')""")
src=rep(src,"""finger(c,900,1160,1.05,RO,4*math.sin(23*t)));f.put(1000,lambda c:q.splinter(c,1350,935,.86,-2.6+.02*math.sin(23*t)))
            f.fig(B,'pull',900+6*math.sin(5*t),948,430,1,999""","""finger(c,1130,1160,1.05,RO,4*math.sin(23*t)));f.put(1000,lambda c:q.splinter(c,1200,1032,.86,-3.13+.02*math.sin(23*t)))
            f.fig(B,'pull',745+6*math.sin(5*t),1235,430,1,999""")
src=rep(src,"finger(c,680,1240,1.7,RO,30*bell(t,.35,.8),1)","finger(c,1000,1240,1.7,RO,30*bell(t,.35,.8),1)")
src=rep(src,"f.fig(B,'pull',680-40*y,914,620","f.fig(B,'pull',700-60*y,1240,620")
src=rep(src,"            f.on(B,'idle',(760,1230),1,feeling='understanding')","            q.face(f,MO,480,440,300,1,y=600,emo='happy',look=(.8,.6));f.on(B,'idle',(900,1230),1,feeling='understanding')")
import importlib
m=[v for k,v in sys.modules.items() if k.endswith('shots_c02')];print(len(m))
if m:
    ns=dict(m[0].__dict__);exec(compile(src.split("seq=chapter")[0],'mock','exec'),ns);m[0].draw.__code__=ns['draw'].__code__
s3=open(R+'giants/shots_c03.py').read()
s3=rep(s3,"""f.on(B,'idle',(1180,1220),1,emo='surprise',over=lambda p:dict(p,look=(.2,1)))""","""
            def ladder(c):
                for d in (-1,1):line(c,[(760+d*95,1300),(760+d*70,770)],'8d5a30',22)
                for i in range(6):line(c,[(760-92+i*4,1240-i*92),(760+92-i*4,1240-i*92)],'b98f52',18)
            f.put(1000,ladder);f.on(B,'idle',(760,780),1,emo='happy');q.face(f,'ROSIE',1500,560,400,-1,y=900,emo='surprise',look=(-1,0))""")
m3=[v for k,v in sys.modules.items() if k.endswith('shots_c03')][0]
ns=dict(m3.__dict__);exec(compile(s3.split("seq=chapter")[0],'mock3','exec'),ns);m3.draw.__code__=ns['draw'].__code__
s=S['c03_n2_03'];object.__setattr__(s,'stage','gi_table:day+empty');object.__setattr__(s,'camera',(1190,640,1.05))
def cam(i,c):
    s=S[i];object.__setattr__(s,'camera',c)
cam('c02_n3_01',(1180,740,.86));cam('c02_n1_02',(1180,900,1.2))
if 'cam' in sys.argv:cam('c01_n1_01',(1180,745,1.15));cam('c01_n1_02',(1760,800,1.3))
ims=[]
for a in sys.argv[2:]:
    if a=='cam':continue
    i,t=a.split('@');s=S[i];ims.append(core.render_frame(int(s.start+float(t)*30)).convert('RGB').resize((790,444)))
w=Image.new('RGB',(1580,444*((len(ims)+1)//2)))
for k,i in enumerate(ims):w.paste(i,(790*(k%2),444*(k//2)))
w.save(sys.argv[1],quality=88)
