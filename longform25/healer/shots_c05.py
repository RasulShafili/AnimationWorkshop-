"""Friday night. Keep Ivy screen right and the audience on Rosie's side."""
import he_kit as q
from he_kit import Frame,T,P,K,box,line,oval,poly,label,rect,ramp,sin,cos,pi
from filmkit.lib import X
from filmkit import core
from la_core import halo
CUTS=[]
def seq(lid,cues,*shots):
    beats=[]
    for stage,cam in shots:
        i=1+len(beats)+sum(len(b) for _,b,_ in CUTS)
        name=f'c05_{i}'
        globals()[name]=lambda s,n=i:scene(s,n)
        beats.append(q.cut(stage,name,q.VIEWS.get(cam,cam),dlg=lid[0]!='n',push=True))
    CUTS.append(('c05_'+lid,beats,[(w,(i+1)/len(shots)) for i,w in enumerate(cues.split('|')) if w]))
W='he_ward:night+rain'
R='he_out_roof:night'
H='rosie_room:night'
seq('n1','she has',(W,(1300,663,1.51)),(W,(1360,638,2.22)))
seq('n2',"she's live",(W,(1200,675,.84)),(W,(1200,672,1.1)))
seq('n3',"she can't|the doctor",(W,(1330,635,2.04)),(W,(1200,675,1.57)),('he_corridor_stairs:night',(1430,750,1.22)))
seq('n4','and you pull',(W,(1200,660,1.32)),(W,(1170,685,2.47)))
seq('n5','ivy',(W,'TOUCH'),(W,'BREATH'))
# End the contact insert at the end of Ivy's name. Filmkit uses lowercase tokens.
CUTS[-1][2][0]=('ivy',.5,next(end-start for start,end,w in q.timing()['c05_n5'] if w=='Ivy'))
seq('i1','',(W,(1370,600,2.02)))
seq('n6','',(W,(1110,1020,2.02)))
seq('r1','',(W,(1110,655,2.18)))
seq('n7','',(W,(1310,622,2.52)))
seq('r2','',(R,(1210,708,1.91)))
seq('b1','',(R,(1400,696,3.19)))
seq('n8','she could|but she',(H,(1250,748,1.37)),(H,(1410,741,2.25)),(H,(1250,750,1.79)))
seq('n9','by breakfast',(H,(1410,825,2.63)),('rosie_room:day',(1170,794,1.55)))

def ivy(f,n):
    t=f.s.t
    stop=ramp(t,q.word('c05_n3','stops'),q.word('c05_n3','laughing'))
    drop=ramp(f.t,.98,1.85) if n==5 else 0
    def draw(c):
        box(c,1050,492,763,548,'8ba5bb',68)
        box(c,1080,526,707,401,'fffcf4',88)
        r=P.draw(c,'IVY',1460,1190,t,-1,2.59,line_id=f.id,
            emo='surprise' if n==12 else 'scared' if stop>.2 else 'happy',
            reach={'l':(-.245,-.51+.07*stop+.022*sin(6*t)),'r':(.04,-.49)},arms_front=True,
            mouth=core.speaking(f.s.shot,t) if n==12 else 0,look=(-.8,.38 if n==12 else -.2),blink=.82*stop if n==5 else 0)
        f.s.rigs['IVY']=r
        x,y,h=r['head'];y+=.4*h;x-=.12*h
        line(c,[(x-.73*h,y-23),(x,y),(x+.94*h,y-29)],'b1e0e4',6)
        line(c,[(x,y+19),(x+18,805),(1745,868),(1810,1130)],'649da7',14)
        oval(c,x,y,.48*h,.37*h,'b2eaf1',4,.63)
        oval(c,x,y,.34*h,.25*h,'ffffff',0,.16+.14*cos(t*5))
        box(c,x-14,y+.28*h,28,21,'458a9c',4)
        box(c,1010,870,860,360,'60abae',54)
        box(c,1000,847,880,67,'d5f0e9',32)
        if n!=12:
            a,b=r['hands']['l']
            c.save();c.translate(a-100*drop,b+503*drop**2);c.rotate(-1.6*drop+.09*sin(6*t))
            T.puppet(c,0,0,2.14,1,talk=.5+.43*sin(t*8))
            if n in (2,5):
                u=ramp(t,q.word('c05_n1','lungs'),q.word('c05_n1','favourite'))
                oval(c,54,-73,36,27,'adf5f7',4,.72*u)
            c.restore()
        if n==1:
            u=1-ramp(t,q.word(f.id,'behind'),q.word(f.id,'Ivy'))
            for j in range(15):
                a=778+j*(12+58*u)
                box(c,a,120,27+62*u,1110,'995678' if j%2 else 'b9708a',14,0)
    f.put(1600,draw)

def tripod(c,x,y,k):
    for j in (-1,0,1):line(c,[(x,y),(x+90*k*j,y+293*k)],'302637',10*k)
    T.phone(c,x,y,k*3)

def laptop(f,n):
    t=f.s.t
    away=ramp(t,q.word('c05_n8','video'),q.word('c05_n8','but'))
    asleep=n==22
    f.on('ROSIE',at=(880,1210),emo='sad',over=dict(blink=int(asleep),face_roll=.51 if asleep else .1,
          root_y=.185 if asleep else 0,look=(.9,.5)))
    def draw(c):
        box(c,398,959,1590,390,'ae6954',22)
        box(c,400,945,1587,50,'e9af79',16)
        box(c,1110,542,610,397,'352c40',24)
        box(c,1080,924,670,35,'95899e',14)
        rect(c,1131,564,568,336,'674761')
        c.save();c.rectangle(1131,564,568,264);c.clip()
        if n==20:
            for j in range(4):
                x=1206+142*j
                box(c,x-63,650,126,190,'fcebdc',16)
                P.draw(c,('TEO','IVY',K.extra(136,'kid'),K.extra(91,'kid'))[j],x,882,t,1,.85,line_id=f.id)
                box(c,x-65,747,130,88,'92c4ce',18)
        else:T.TOUCH(c,1.37,'IVY',1415,690,1.08)
        c.restore()
        rect(c,1131,828,568,72,'fffbf4')
        if n<=19:
            box(c,1337,837,155,51,'c83456',10)
            label(c,'DELETE',1415,862,32,'ffffff')
            x=1472+128*away+4*sin(34*t);y=867-38*away
            poly(c,[(x,y),(x+12,y+42),(x+19,y+27),(x+44,y+27)],'ffffff',3)
        elif n==20:
            line(c,[(1160,865),(1670,865)],'846780',7)
            oval(c,1640-390*ramp(f.p,0,.66),865,14,14,'dc4260')
        else:
            u=ramp(t,q.word('c05_n9','breakfast'),q.word('c05_n9','million'))
            label(c,f'{round(11+8999989*u):,} VIEWS',1415,865,49,'392640')
        box(c,1720,746,168,204,'fff4cf',7)
        for j,w in enumerate(('Ivy','Teo','Max','Ella')):label(c,w,1804,780+42*j,30,'745468')
    f.put(1800,draw)

def scene(s,n):
    with Frame(s) as f:
        t,p=s.t,f.p
        if n<=15 and n!=7:
            def dim(c):
                rect(c,0,0,2400,1350,'281832',.43)
                for j in range(12):
                    x=76+208*j;y=330+69*sin(j*.62)
                    line(c,[(x-208,330+69*sin((j-1)*.62)),(x,y)],'38253b',4)
                    halo(c,x,y,89,89,'ff987b',.63)
                    oval(c,x,y,13,20,'ffd4c2',1)
            f.put(981,dim)
        if n in (1,2,5,12):ivy(f,n)
        elif n==3:
            f.opts.update(show=True,puppets=True,patients=6)
            f.put(1300,lambda c:tripod(c,772,843,1.28))
            def pass_by(c):
                r,_=X.push_rolling(c,'laundry_cart','BEN',1730,1090,.55*f.t,1,s.scale(1090))
                T.worn(c,r)
            f.put(1090,pass_by)
        elif n==4:
            def screen(c):
                box(c,901,102,598,1195,'302839',61)
                box(c,928,138,544,1114,'fffbf0',32)
                c.save();c.rectangle(939,198,522,618);c.clip()
                rect(c,930,189,545,639,'8f455b')
                for j in range(6):oval(c,984+86*j,369,19,19,'ffbda7')
                T.puppet(c,1079,741,3.1,kind='bunny',talk=.5+.5*sin(16*t))
                rect(c,934,741,542,76,'ca6163')
                a=t-q.word(f.id,'followers')
                r,_=X.push_rolling(c,'laundry_cart','BEN',1540,698,max(0,a)*.58,-1,.52)
                T.worn(c,r)
                c.restore()
                box(c,970,225,206,84,'de2140',18,0)
                label(c,'LIVE',1089,268,54,'ffffff')
                oval(c,1002,266,14,14,'ffffff',0,.72+.27*sin(9*t))
                label(c,'11',1200,941,159)
                label(c,'FOLLOWERS',1200,1071,68)
                box(c,1090,1186,220,18,'433148',8,0)
            f.put(1600,screen)
        elif n==6:
            def alarm(c):
                box(c,716,359,968,611,'dae0e4',60)
                box(c,750,393,900,543,'172938',25)
                for j in range(10):line(c,[(795+j*84,440),(795+j*84,888)],'325160',2)
                pts=[]
                for j in range(800):
                    a=(j/234+f.t*2.8)%1
                    pts.append((796+j,671-159*max(0,1-abs(a-.39)*19)+81*max(0,1-abs(a-.47)*19)+10*sin(18*a)))
                line(c,pts,'ff5366',9)
                label(c,'SpO2   '+str(round(89-12*p)),1332,835,82,'ff5569')
                oval(c,1514,464,46,46,'ff344f',3,.6+.39*sin(18*t))
            f.put(1500,alarm)
        elif n==7:
            f.on('AMARA',at='step7',d=-1,emo='sad' if p<.3 else 'scared',look=(-.8,.6-1.5*ramp(p,.2,.48)),
                 over=dict(reach={'l':(-.22,-.48)}),after=lambda c,r:T.grip(c,r,T.clipboard,'l',d=-1))
        elif n==8:
            def pov(c):
                u=ramp(t,q.word(f.id,'door')+.44,q.word(f.id,'camera'))
                c.save();c.translate(-860*u,0)
                box(c,878,145,650,1170,'c4dfda',18)
                box(c,911,184,584,1130,'31465f',7)
                for y in (330,455,580):box(c,1090,y,216,19,'a6dbdb',4)
                tripod(c,2010,845,1.77)
                oval(c,2010,535,16,16,'ff2648',0,.69+.3*sin(10*t))
                c.restore()
            f.put(1800,pov)
        elif n==9:
            u=ramp(t,q.word(f.id,'pull'),q.word(f.id,'glove')+.36)
            f.on('BEN',at=(1160,1200),emo='sad',over=P.pose('BEN',f.t,1,line_id=f.id,pull=u,emo='sad') if t<q.word(f.id,'teeth')+.13 else dict(gloves='r'),
                 after=lambda c,r:loose(c,r,t,f))
        elif n==10:q.TOUCH(f)
        elif n==11:
            f.put(1250,lambda c:box(c,858,428,700,550,'fff9eb',63))
            q.BREATH(f)
        elif n==13:
            def release(c,r):
                u=ramp(t,q.word(f.id,'soft'),q.word(f.id,'hits')+.13)
                x,y=r['hands']['r']
                c.save();c.translate(x+48*u,y+(1161-y)*u);c.rotate(1.69*u)
                c.scale(1,1-.28*u);T.puppet(c,0,0,1.62,kind='bunny');c.restore()
            f.on('ROSIE',at=(966,1200),emo='scared',over=dict(reach={'r':(.22,-.42)}),after=release)
        elif n==14:f.on('ROSIE',at=(1020,1200),emo='surprise' if p<.51 else 'sad',look=(.85,-.16))
        elif n==15:
            a=t-q.word(f.id,"nod");u=ramp(a,0,.37)-ramp(a,.41,1.0)
            f.on('BEN',at=(1310,1200),d=-1,emo='sad',look=(-.6,.42*u),over=dict(root_y=.039*u,blink=u))
        elif n in (16,17):
            f.opts.update(wind=1.5)
            f.on('ROSIE',at=(1000,1200),emo='sad',look=(.86,-.2))
            f.on('BEN',at=(1400,1200),d=-1,emo='sad',look=(-.55+.8*p,.78),face_roll=.08)
        else:laptop(f,n)


def loose(c,r,t,f):
    a=t-q.word(f.id,'teeth')-.13
    if a<0:return
    x,y,h=r['head']
    T.glove(c,x+.32*h+68*a,y+.47*h+60+924*a*a,1.33,1,True,-.31*a)

# Bed occupants are behind the quilts. The two screens have their own coordinates.
# push_rolling computes travel from the leg cycle internally and returns no travel field.
WAIVE={
    'FEET_OFF_FLOOR':{'c05_3','c05_4','c05_20'},
    'SLIDE_NO_STEPS':{'c05_3','c05_4'},
    'CUT_JUMP':{'c05_4'}, # mirrored phone preview, not another position in the aisle
    'HEAD_EDGE':{'c05_13'}, # low insert on Rosie's hands, shoes and fallen puppet
}

def move(camera,shot,u):
    # Keep pushing through the silence even when filmkit splits a long hold.
    if shot.action in ('c05_13','c05_15'):
        x,y,z=shot.camera
        dt=shot.start/30+u-shot.line['t0']
        return dict(camera,cx=x,cy=y,z=z*(1+.022*dt))
    return camera
