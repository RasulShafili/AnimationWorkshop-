"""Thursday evening, three memories and a short-lived secret."""
import math
import sm_kit as q
import sm_memes as G
from sm_kit import Frame,cut,ramp as R,bell,local,oval,box,line,K,M,P
from filmkit.lib import A,SL
CUTS,AIR,WAIVE,NEW_TIME=[],set(),{},set()
H='sm_kitchen:dusk'
L='sm_harbour:day+room'
D='bedroom:day'
S='sm_street:day'
O='sm_street:day+old'
B,T,C='BEN','MOM','MOM10'
def seq(lid,first,views,*words):
    beats=[]
    for i,(key,x,y,z) in enumerate(views,first):
        name='clue_'+str(i)
        globals()[name]=lambda s,i=i:draw(s,i,s.u,s.u/s.length)
        beats.append(cut(key,name,(x,y,z),'close' if z>1.65 else 'wide',i in (28,29)))
    CUTS.append(('c02_'+lid,beats,[(w,i/len(views)) for i,w in enumerate(words,1)]))

seq('n1',18,[(H,1210,720,1.14),(H,936,675,2.75),('sm_kitchen:day',1010,790,1.92)],'you always',"you've")
seq('n2',21,[(H,948,644,3.3),(L,1390,912,1.8),(L,1350,653,1.19),(L,1758,434,3.23)],'when','you were on','so was')
seq('n3',25,[(D,962,812,1.4),(S+'+turned',1200,675,.8),(D,739,833,1.98)],'the next','you had')
seq('b1',28,[(H,926,566,2.2)])
seq('m1',29,[(H,1318,613,2.46)])
seq('n4',30,[(H,1130,690,1.98),(O,1190,812,1.21),(O,1180,793,1.34)],'when','the dog')
seq('n5',33,[(O,705,773,1.89),(O,1200,675,.8)],'there was')
seq('m2',35,[(O,553,748,3.65),(O,950,862,1.51)],'they only')
seq('n6',37,[(O,900,872,1.38),(H,1318,638,3.02),(H,1120,692,1.96)],"and she's",'you promise')
seq('n7',40,[(H,1770,340,1.94),('sm_street:sunrise',1120,815,1.78)],'almost')
PAN={'clue_37':(620,0,1.,''),'clue_21':(0,-36,1.19,'ease'),'clue_23':(83,-113,1.09,'ease'),'clue_31':(0,-29,1.02,'ease')}

def medal(c,r):
    # his first-prize medal hangs on a ribbon round his neck, so nothing floats
    x,y=r['collar'];h=r['h'];y+=.045*h;m=y+.155*h
    for d in (-1,1):line(c,[(x+d*.062*h,y),(x,m-.02*h)],'c8413b',.022*h)
    oval(c,x,m+.012*h,.044*h,.042*h,'ed9d1b','813917',3)
    oval(c,x,m+.008*h,.034*h,.033*h,'ffda60','ce7d15',2)
    q.text(c,x,m+.008*h,'1',.043*h,'bd6a1b')

def draw(s,i,t,u):
    lift=410+12*math.sin(3*t)
    opts=dict(lift=lift) if 22<=i<=24 else dict(neighbor=False) if 31<=i<=37 else {}
    with Frame(s,**opts) as f:
        if i==18:
            def opened(c):
                box(c,-50,1000,2500,400,'eab578',12)
                q.jar_grip(c,1100,1066,3.35,.38*R(u,.07,.5)+.62*R(u,.5,.82),B)
            f.put(2200,opened)
        elif i in (19,21):
            v=R(u,.15,.56)
            f.on(B,at=(919,975),feeling='proud_smug' if i==19 else 'jaw_drop',amount=v,
                 over=dict(motion_yaw=.04,**(dict(reach={'r':(.085,-.40-.07*v)},arms_front=True) if i==19 else {})),after=medal)
        elif i==20:
            f.seat('LBEN','left','table',1,feeling='delighted')
            f.seat(T,'middle','table',-1,feeling='delighted',over=dict(lean=.022*math.sin(4*t),face_roll=.05*math.sin(4*t+.6)))
            f.put(1222,lambda c:openjar(c,917,951))
        elif 22<=i<=24:
            def ride(c):
                for who,seat,d in [('LBEN','guest_l',1),('GRANDMA','guest_r',-1)]:
                    place=A.on_seat(SL,s.stage,seat,who,d)
                    x,y=place['seat']
                    place['seat']=A._seat(x,y-lift,1090-lift)
                    kid=who=='LBEN'
                    pose=dict(mouth=.26,look=(.2,.6)) if kid else dict(mouth=.11,reach={'r':(.105,-.56),'l':(-.14,-.4)},arms_front=True)
                    if kid:pose.update(ankles={a:(d*.1,-.12+.079*d*math.sin(8*t)) for a,d in [('l',-1),('r',1)]})
                    r=s.rigs[who]=M.draw(c,'sofa',who,t=t,over=pose,**place)
                    if not kid:
                        a,b=r['hands']['r']
                        oval(c,a,b,15,12,'fdf1d6','613537')
                        box(c,a-44,b-15,43,32,'fff1da',8)
                        oval(c,a-23,b-15,20,5,'894430')
                        x,y,h=r['head']
                        if i==24:
                            a,b=r['hands']['l']
                            q.held(c,r,'l',lambda c:G.E2(c,-8,64,.5,.30),'GRANDMA',1)
                            G.M3(c,x-6,y-.20*h,(t-f.said('grandma'))/1.1,h/328)
            f.put(1100,ride)
            f.put(1040,lambda c:oval(c,1530,1096,400,30,'7a3a22',a=.34))
            def vacuum(c,r):
                a,b=r['hands']['l']
                x=1360+157*math.sin(4*t)
                line(c,[(a,b),(x,1100)],'393149',22)
                line(c,[(a,b),(x,1100)],'bed7db',12)
                box(c,x-82,1081,164,40,'313049',13)
                box(c,x-71,1076,142,27,'35a895',9)
                a,b=r['hands']['r']
                q.palm(c,a,1090-lift-20,1.3,1)
            f.on(T,at=(1070,1120),over=dict(reach={'r':(.26,(1090-lift-1120)/550),'l':(-.13+.09*math.sin(4*t),-.47)},arms_front=True),after=vacuum)

        elif i in (25,27):
            v=R(u,.05,.51) if i==27 else 0
            f.seat(B,'bed',d=1,feeling='jaw_drop' if i==27 else 'ashamed',amount=v if i==27 else .73,
                   over=dict(look=(.49,-.67),mouth=.1+.55*v))
            def light(c):
                if i==27:
                    c.save()
                    c.move_to(1140,150);c.line_to(1760,150);c.line_to(1080,1320);c.line_to(20,1320);c.close_path()
                    K._rgb(c,'fff493',.36*v);c.fill();c.restore()
                else:
                    c.rectangle(0,0,2400,1350);K._rgb(c,'18254a',.27);c.fill()
            f.put(2300,light)
        elif i==26:
            f.put(980,lambda c:turn(c,R(u,.09,.87)))
        elif i in (28,29,30,38,39):
            v=R(u,.17,.67)
            def seal(c,r):
                a,b=r["hands"]["l" if i==38 else "r"]
                q.point(c,a+(7 if i==38 else -5),b-39,.23,skin="efc29d" if i==38 else B,angle=.22 if i==38 else -.14,show_sleeve=False)
            def gesture(c,r):
                a,b=r['hands']['l']
                with local(c,a,b,1):
                    for j in (-1,1):
                        line(c,[(0,0),(-12,j*(22-17*v)),(-40,j*(22-17*v))],'965540',12)
                        line(c,[(0,0),(-12,j*(22-17*v)),(-40,j*(22-17*v))],'ffcca6',9)
            if i not in (29,38):
                f.on(B,'talk' if i==28 else 'idle',(919,975),feeling='understanding',amount=v,
                     over=dict(reach={'r':(.04+.15*v,-.58)} if i==39 else {'r':(.09,-.49+.15*v)},arms_front=True,mouth=.03),
                     after=seal if i==39 else None)
            if i!=28:
                f.on(T,'talk' if i==29 else 'idle',(1330,990),-1,feeling='sweet_helpless' if i==29 else 'ashamed',
                     amount=v,over=dict(reach={'l':(-.26,-.56)} if i==29 else {'l':(-.20-.05*v,-.42-.20*v)} if i==38 else {},arms_front=True,lean=-.09*v if i==30 else 0),
                     after=gesture if i==29 else seal if i==38 else None)
            if i==28:f.put(2100,lambda c:G.M4(c,914,760,(t-f.said('did'))/1.7,.43))
            f.put(1222,lambda c:openjar(c,1140,948))
        elif i in (31,32):
            v=R(t,f.said('lifted')-.26,f.said('off')+.25) if i==31 else 1-R(u,.44,.94)
            def rescue(c):
                w=R(u,.02,.50) if i==32 else 0              # out from under it, to the front, before it comes down
                hop=26*abs(math.sin(3*math.pi*min(1,u*2)))*(i==32)
                oval(c,1070,1140,575,60,'90644c',a=.58)
                pup=lambda:P.dog(c,1050+70*w,1143+66*w-hop,1.24+.16*w)
                if w<.25:pup()
                with local(c,801,1130,1,-.56*v):
                    P.tractor(c,207,0,1.12)
                a=801+602*math.cos(.56*v)-98*math.sin(.56*v)
                b=1130-602*math.sin(.56*v)-98*math.cos(.56*v)
                p=M.walk(.43*v,-1,C) if 0<v<1 else M.pose('idle',t,-1,C)
                p.update(q.acting(C,'delighted' if i==32 else 'quiet_anger',1)(p))
                h=462
                p.update(reach={'l':(-.294,(b+23-1140)/h)},arms_front=True,look=(-.7,.52))
                s.rigs[C]=K.draw(c,C,a+136,1140,p,t,scale=h/K.height(C,1))
                q.palm(c,a,b,1.2,-1)
                if w>=.25:
                    oval(c,1130,1143+66*w,92,13,'90644c',a=.5)
                    pup()
            f.put(1150,rescue)

        elif 33<=i<=36:
            v=R(u,.03,.66) if i==33 else 1
            def door(c):
                box(c,373,537,228,336,'452538',3)
                with local(c,377,544):
                    c.scale(1-.94*v,1)
                    box(c,0,0,219,329,'a0603a',3)
                    P.pane(c,40,32,138,117)
                    oval(c,184,199,14,14,'ffc065')
            f.put(958,door)
            f.on(C,at=(523,958),feeling='ashamed' if i>=35 else 'sweet_helpless',
                 amount=R(u,.15,.7) if i==35 else .8,over=dict(look=(.69,-.8),mouth=.04+.13*bell(u,.13,.72)))
            for k,(x,y) in enumerate([(736,1010),(1060,1115),(1367,1170),(1737,1080),(2010,1000),(2255,966)]):
                a=.17*math.sin(t+k)
                f.on(q.cast.QUEUE[k],at=(x,y),d=-1,over=dict(look=(-.7,.35),face_yaw=-.47,
                     reach={'l':(-.29,-.40-.15*(R(u,.14,.56) if i==36 else 0))} if k==0 else {'l':(-.13,-.42+a)},arms_front=True))
            f.put(1260,lambda c:cart(c,1190,1230))
        elif i==37:
            f.put(1240,lambda c:van(c,45+2100*u,t))
        elif i==40:
            def evening(c):
                with local(c,1847,263):
                    oval(c,0,0,154,154,'ab3932','57212a',7)
                    oval(c,0,0,137,137,'ffefd2')
                    for j in range(12):
                        a=j*math.pi/6
                        q.text(c,111*math.sin(a),-111*math.cos(a),str(j or 12),27)
                    line(c,[(-64,37),(0,0),(0,-88)],'43263b',11)
                    line(c,[(0,0),(81*math.cos(t*.3),81*math.sin(t*.3))],'c63e2e',4)
                    oval(c,0,0,10,10,'cb4638')
            f.put(1900,evening)
        elif i==41:
            v=R(t,f.said('eleven')-.08,f.said('eleven')+.34)
            f.on(B,at=(974,1136),over=dict(lean=.08+.24*v,face_yaw=.86,mouth=.18+.27*math.sin(t*16)**2,
                    arms_front=True,reach={'r':(.22,-.65)}))
            def phone(c,r):
                def face(c):
                    box(c,-78,-128,96,140,'35283b',12)
                    box(c,-71,-118,82,112,'ffefd2',8)
                    q.text(c,-30,-66,'6:58',32)
                q.held(c,r,'l',face,'OMAR',-1)
            f.on('OMAR',at=(1279,1138),d=-1,feeling='jaw_drop',amount=v,
                 over=dict(reach={'l':(-.16,-.41)},arms_front=True),after=phone)
        if i in (40,41):
            x,y=(1558,477) if i==40 else (716,600)
            f.put(2290,lambda c:G.M5(c,x,y,(t-f.said('for'))/1.8,.337))

def cart(c,x,y):
    with local(c,x,y):
        for a in (-121,121):
            oval(c,a,-48,48,48,'542930')
            oval(c,a,-48,28,28,'dca265')
        for a,b in [(-149,-242),(5,-234),(-86,-355)]:
            box(c,a,b,144,129,'eeb061',4)
            line(c,[(a+6,b+6),(a+138,b+122)],'904c34',10)
        box(c,-176,-141,352,65,'99563d',6)
        line(c,[(-175,-121),(-304,-196)],'733529',16)

def van(c,x,t):
    with local(c,x,1165):
        oval(c,0,0,625,38,'925a42',a=.42)
        box(c,-562,-460,993,392,'e3af52',49)
        box(c,324,-265,246,195,'e3af52',39)
        for a in (-518,-171,132):
            box(c,a,-422,265,186,'9eced0',20)
        for a in (-92,150,268):                              # seat backs
            box(c,a-38,-352,62,116,'6b4a5b',16)
        for a,w in [(-34,C),(206,K.extra(716,'adult')),(322,K.extra(713,'adult'))]:
            c.save();c.rectangle(-171 if w==C else 132,-422,265,184);c.clip()
            K.draw(c,w,a,-141,M.pose('idle',t,1,w),t,scale=281/K.height(w,1))
            c.restore()
        with local(c,381,-262,1,.30):                        # steering wheel, his hand on it
            oval(c,0,0,11,38,'342337');oval(c,0,0,5,29,'9eced0')
        oval(c,372,-272,13,12,K.spec(K.extra(713,'adult'))['skin'],'4b2f28',2)
        P.dog(c,-387,-236,1.15)
        for a in (-262,0,262):
            box(c,a-120,-596,240,134,'c37349',12)
            box(c,a-18,-596,36,134,'ffe099',2)
        for a in (-341,353):
            with local(c,a,-88,1,x/88):
                oval(c,0,0,88,88,'302337')
                oval(c,0,0,49,49,'cccdcd')
                line(c,[(-35,0),(35,0)],'645369',13)
def openjar(c,x,y):
    c.save();c.rectangle(x-50,y-105,100,114);c.clip()
    P.jar(c,x,y,.71,1);c.restore()
    oval(c,x+77,y,34,8,'ffc14a','aa6619',3)

def turn(c,v):
    P.town(c,'day',812)
    oval(c,1180,1000,908,221,'b37b55')
    oval(c,1180,1000,878,194,'ffcb8a')
    with local(c,1180,1000,.91):
        # Project adjacent walls about the same vertical axis.
        a=.14+1.18*v
        for j,(x,d,z) in enumerate([(-670*math.cos(a)-490*math.sin(a),1340*math.cos(a),1340*math.sin(a)),
            (670*math.cos(a)-490*math.sin(a),980*math.sin(a),-980*math.cos(a))]):
            c.save()
            c.translate(x,(670*math.sin(a)+490*math.cos(a)-(z if not j else 0))/7.5)
            c.transform(q.cairo.Matrix(d/1100,z/8250,0,1,0,0))
            box(c,0,-801,1100,801,'da935e' if j else 'ffcd89',4)
            box(c,0,-418,1100,32,'fff0ce',3)
            if not j:box(c,822,-998,115,215,'bd5337',5)
            P.poly(c,[(-36,-780),(0 if j else 190,-939),(935 if j else 1100,-939),(1136,-780)],'c44034')
            for x0 in (101,440,779):
                for y in (-697,-315):
                    if not j and x0==440 and y==-315:
                        box(c,x0,y,219,315,'298579',4)
                        P.canopy(c,x0-46,y-30,312,P.red)
                        oval(c,x0+164,y+154,13,13,'ffcb55')
                    else:
                        P.pane(c,x0,y,211,166)
                        for m in (-42,211):box(c,x0+m,y,42,166,'238579',4)
            c.restore()

# The low nozzle insert excludes Mom's head, then cuts up to the riders.
WAIVE['HEAD_EDGE']={'clue_22'}
# E2 draws in a scaled newspaper coordinate system. Both headlines fit
# the cream front page in the rendered insert, not the window behind it.
WAIVE['TEXT_OUT']={'clue_24'}
# The three clipped heads move in the van's windows. Their invisible
# local rig origins travel with the vehicle and cannot take street steps.
for code in ('FEET_OFF_FLOOR','SLIDE_NO_STEPS'):
    WAIVE[code]={'clue_37'}
# The line arrives the following morning, after the dog rescue.
NEW_TIME.add("c02_n5_01")
