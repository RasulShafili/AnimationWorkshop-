"""The light, the apology, the two strokes."""
import dr_kit as q
from dr_kit import Frame, I, T, P, OB, H, ramp, line, oval, rect, sin, pi

HBR='dr_harbour:storm'
PIER='dr_pier:storm'
OFF='dr_mayor:night'
B,R,O='BEN','ROSIE','OMAR'
CUTS=[]
def seq(lid,views,*words):
    beats=[]
    for key,v,*pan in views:
        name='c07_'+str(1+sum(len(row[1]) for row in CUTS)+len(beats))
        globals()[name]=play
        beats.append(q.reprise(key,name) if v is None else
                     q.cut(key,name,v,dlg=lid[0]!='n',pan=pan[0] if pan else (0,0)))
    CUTS.append(('c07_'+lid,beats,[(w,(j+1)/len(views)) for j,w in enumerate(words)]))

class StormFrame(Frame):
    """Give the shared ladder cast their eyelines without changing the grips."""
    def on(self,who,*args,**kw):
        i=int(self.s.shot.action.split('_')[-1])
        if 22<=i<=30:
            face=kw.setdefault('over',{})
            if who==O and i==29:
                face.update(emo='smile',look=(-.7,-.94),lean=-.09*sin(pi*ramp(self.p,.57,.97)))
            if who==R:
                face.update(emo='shock' if i in (24,25) else 'sad' if i>=28 else 'scared',
                            look=(-.95,-.33 if i in (24,25) else -.91))
            if who==B and i>=28:
                face.update(look=(.81,.71),face_yaw=.53,emo='sad' if i!=30 or self.p>.35 else 'focused')
        super().on(who,*args,**kw)

def play(s):
    with StormFrame(s) as f:
        scene(f,int(s.shot.action.split('_')[-1]))

def stormfolk(f):
    def wave(c):
        for j,who in enumerate(q.K.crowd(8,13,ages=('adult','teen','elder'))):
            x=89+308*j
            y=1138+32*(j%2)
            v=ramp(f.p,j*.077,.43+j*.077)
            look=1 if x<930 else -1
            r=P.draw(c,who,x,y,179+15*(j%2),f.t+.27*j,
                     over=dict(reach={'r':(.25,-.56)},face_yaw=look*.65*v,look=(look*v,v-1)))
            OB.umbrella(c,*r['hands']['r'],242,col=P.COLORS[j%len(P.COLORS)])
    f.put(1140,wave)

def page(c,x,y,t,gap=0):
    for d in (-1,1):
        c.save()
        c.translate(x+d*gap,y+gap*.3)
        c.rotate(d*gap*.002)
        c.rectangle(min(0,d*122),-148,122,296)
        c.clip()
        rect(c,-122,-148,244,296,'fffcef')
        I.draw(c,'moon',0,99,22,t,glow_=0)
        c.restore()

def tear(c,t,p):
    rect(c,0,0,1920,1080,'23213e')
    for i in range(50):
        oval(c,i*193%1920,i*71%720,3,3,'ffecbe',0)
    oval(c,425,282,120,120,'fff1ca')
    u=ramp(p,.29,.87)
    if u<1:I.draw(c,'moon',1350,542+580*u,58,t,fold=u,glow_=1)
    for x in (0,1835):rect(c,x,0,85,1080,'753f39')
    rect(c,0,928,1920,152,'935742')
    c.save()
    c.translate(918,681)
    c.scale(1.94,1.94)
    gap=154*ramp(p,.19,.66)
    page(c,0,0,t,gap)
    for d in (-1,1):
        x=d*(125+gap)
        line(c,[(d*550,290),(x,40)],'734388',102)
        oval(c,x,40,45,45,'edb58a',6)
        oval(c,x-d*31,26,28,16,'ffcca0',4)
    c.restore()

def bank(c,x,y):
    T.nib(c,OB.Pen(c,230,1,0),x,y,col='ffca20')
    c.save()
    c.translate(x,y)
    c.rotate(1.23-pi/2)
    c.select_font_face('Sans',0,1)
    c.set_font_size(12)
    c.set_source_rgb(.18,.11,.13)
    c.move_to(182,4)
    c.show_text('SALTBY BANK')
    c.restore()

def scene(f,i):
    p,t=f.p,f.t
    u=ramp(p)
    if i==1:f.opts.update(rise=u,tight=u)
    elif i in (2,3,8,18):
        if i!=8:stormfolk(f)
        x=900 if i!=2 else 1050
        turn=2*ramp(p,.2,.72)-1
        f.on(B,at=(x,1210),emo='scared' if i!=18 else 'focused',
             over=dict(look=(turn,-.55),face_yaw=.75*turn))
        if i==8:
            f.put(1199,lambda c:I.hide(c,x,1210,353*ramp(p,0,.23),t,ramp(p,.36,.95)))
    elif i in (4,13):
        def rope(c,r):
            x,y=r['hands']['l']
            line(c,[(20,y+76),(x,y),(2420,y+45)],'482d27',23)
            line(c,[(20,y+76),(x,y),(2420,y+45)],'edbf70',13)
            oval(c,x,y,27,22,'ffcbac')
        f.on(R,at='rosie',d=-1,emo='shock',after=rope if i==4 else None,
             over=dict(look=(-.6,-1),reach={'l':(-.29,-.54-.19*u if i==13 else -.54)}))
    elif i==5:
        def glint(c,t):
            g=T.EYEBROWS(c,t)
            x,y=g['eye']
            c.save()
            c.translate(x,y)
            c.scale(.34,.34)
            P.draw(c,R,0,155,226,t,ch=7,outside=True,over=dict(no_shadow=True,emo='shock'))
            c.restore()
        q.insert(f,glint)
    elif i==6:
        def missing(c,t):
            T.FAMILY(c,t,'black')
            x,y=1376+125*(1-u),873-87*u
            line(c,[(x+90,1330),(x+22,y+92)],'552e31',152);line(c,[(x+90,1330),(x+22,y+92)],'f4c531',138)
            from la_hands import ball;ball(c,x,y,88,'fac397',6)
line(c,[(x-52,y-34),(x-14,y-46),(x+30,y-28)],'252130',26)      # a smear of ink
        q.insert(f,missing)
    elif i==7:q.PAGE(f,'knight',draw=.12+.88*u)
    elif i==9:q.PAGE(f,'small',draw=min(1,p*2),peel=ramp(p,.54,1) if p>.54 else None)
    elif i==10:
        stormfolk(f)
        def shy(c):
            x=1190-216*u
            OB.umbrella(c,x+197,967,577,col='dd5242')
            I.draw(c,'small',x,1250,246,t,brow=1)
        f.put(1250,shy)
    elif i in (11,15,16):
        def shake(c,r):
            OB.pen(c,*r['hands']['r'],582,rot=.3+.49*sin(8*pi*p))
        f.on(B,at=(900,1210),emo='shock' if i==11 or (i==16 and p>.42) else 'angry',
             after=shake if i==11 else None,over=dict(look=(.87,.54 if i==11 else -.6),
             reach={'r':(.29,-.63+.046*sin(8*pi*p))} if i==11 else {}))
    elif i==12:f.opts.update(down=.49*u)
    elif i==14:q.EYEBROWS(f,0)
    elif i==17:q.FIX(f,1)
    elif i in (19,20,21):
        x=1380
        if i==19:
            def part(c):
                for j,who in enumerate(q.K.crowd(4,22,ages=('adult','teen','elder'))):
                    d=1 if j%2 else -1
                    m=292+16*j
                    x=1350+d*(165+399*(j//2))
                    pace=abs(q.M.walk(1,d,who)['travel'])*q.K.height(who,m/q.K.PPM)
                    hand='l' if d<0 else 'r'
                    r=P.draw(c,who,x,1280+11*j,m,492*u/pace,'walk',d=d,
                             over=dict(reach={hand:(d*.24,-.55)}))
                    OB.umbrella(c,*r['hands'][hand],385,col=P.COLORS[j])
            f.put(1280,part)
            q.cat_life(f,'direct',894,1180,318,z=1180)
        height=108*(1-u if i==20 else 1 if i==19 else 0)
        def carry(c,r):
            a,b=r['hands']['l']
            H.steps(c,a-236,1210-height)
            oval(c,a,b,20,21,q.K.CAST[O]['skin'])
        def offer(c,r):
            a,b=r['hands']['l']
            OB.pen(c,a,b,625,rot=-1.4,col='ffca20')
        if i==21:f.put(1190,lambda c:H.steps(c,1050,1210))
        if i==20:f.opts.update(water=.46)
        f.on(O,at=(x,1210),m=346,d=-1,prop='kit',emo='focused',after=offer if i==21 else carry,
             over=dict(reach={'l':(-.315,-.47-height/488),'r':(.23,-.44)}))
        if i==21:f.on(B,at=(855,1210),emo='shock',over=dict(look=(1,.25)))
    elif i in (22,23,24,25,26,28,29,30):
        q.ladder(f,climb=u if i==22 else 1,stroke=.12+.24*u+.045*sin(12*pi*p) if i==26 else 0)
        # Enlarge the head about the left brow, keeping the nib's target fixed.
        f.opts.update(hx=1337,hy=1089,hm=320)
        f.opts.update(look=(.79-1.67*(u if i==26 else int(i>26)),.54 if i<26 else -.56))
        if i in (22,23):f.opts['down']=.49+.51*(.21*u if i==22 else .21+.79*u)
    elif i==27:
        def bead(c,t):
            g=T.EYEBROWS(c,t)
            x,y=g['brow_l']
            c.scale(2,2)
            a=x/2-81+49*ramp(p,0,.68)+3*sin(14*pi*p)*(1-u)
            b=y/2-48+23*u
            bank(c,a,b)
            oval(c,a,b+5,9,13,'171423')
            oval(c,a-3,b,2,4,'ffffff',0)
        q.insert(f,bead)
    elif i==31:
        def correct(c,t):
            grips=T.EYEBROWS(c,t)
            c.scale(2,2)
            tips=[]
            for side,d,v in [('l',1,ramp(p,.06,.34)),('r',-1,ramp(p,.65,.91))]:
                x,y=grips['brow_'+side]
                start=(x/2-22*d,y/2-14)
                tip=(start[0]+65*d*v,start[1]+40*v)
                if v:line(c,[start,tip],'171423',14)
                tips.append(tip)
            a,b=tips
            w=ramp(p,.34,.65)
            x=a[0]+w*(b[0]-a[0])
            y=a[1]+w*(b[1]-a[1])-79*sin(pi*w)-48*ramp(p,.91,1)
            bank(c,x,y)
        q.insert(f,correct)
    elif i==32:q.EYEBROWS(f)
    elif i==33:f.opts.update(down=.62,wet=1)
    elif i in (34,35):
        q.rescue(f,u if i==34 else 1)
        v=ramp(p,.35,1) if i==34 else 1
        f.opts.update(hx=1080+168*v,hy=720+171*v,look=(.6,.88))
    elif i==36:
        f.opts.update(moon=1)
        def broken(c,r):
            x,y=r['hands']['r']
            c.save()
            c.translate(x,y)
            c.rotate(.37+.09*sin(2*pi*p))
            OB.umbrella(c,0,0,319,col='ecab2c')
            line(c,[(0,-157),(78,-214),(210,-119)],'3c2b2d',6)
            c.restore()
        f.on('MAYOR',at='center',after=broken,emo='sad',over=dict(look=(.25,.94),reach={'r':(.27,-.55)}))
    elif i==37:
        f.opts.update(page=False)
        def take(c,r):
            x,y=r['hands']['r']
            v=ramp(p,.26,.95)
            page(c,1210+(x+105-1210)*v,445+(y-66-445)*v,t)
            oval(c,x,y,22,19,'fdc497')
        f.on('MAYOR',at=(935,989),m=310,after=take,emo='focused',
             over=dict(reach={'r':(.31,-.79+.21*u)},look=(1,-.5)))
    elif i==38:q.insert(f,lambda c,t:tear(c,t,p))

h,a,o=HBR,PIER,OFF
seq('n1',[(h,'high'),(h,'wide',(60,0)),(a,(925,821,1.71))],'one dragon','and everybody')
seq('n2',[(a,(1780,802,1.22)),(h,None)],'and it')
seq('n3',[(a,None),(a,None),(a,(1050,820,1.21))],'so you','but')
seq('n4',[(a,None),(h,(1110,819,1.21))],'and joins')
seq('n5',[(a,(1000,773,2.22)),(h,(1590,492,1.04),(0,120))],'and the')
seq('r1',[(a,(1680,778,1.74))])
seq('n6',[(h,None),(a,(898,807,3.64))],'yours')
seq('n7',[(a,(929,738,2.41)),(a,None)],"and you've")
seq('b1',[(a,(1010,778,1.28))])
seq('n8',[(h,(1280,775,1.14)),(a,(1300,1117,2.48))],'and wet')
seq('o1',[(a,(1120,770,1.83))])
seq('n9',[(a,'wide'),(a,(1520,580,1.08),(0,66)),(a,(1695,775,1.87))],'so the','she can')
seq('r2',[(a,(1706,764,2.03))])
seq('n10',[(a,(1050,404,2.11)),(a,None)],'it would')
seq('b2',[(a,(1400,614,1.03))])
seq('n11',[(a,(1505,613,1.12),(-102,0)),(a,(934,369,2.25)),(a,None)],'and you','then')
seq('n12',[(h,None),(h,'high')],'and the')
seq('n13',[(a,(1340,716,1.01)),(a,(1444,766,2.43))],'and it')
seq('n14',[(h,(1040,845,1.32)),(o,(1100,594,1.57)),(o,None)],'then','and tears')

# Ben stands on rungs above the marked floor. Rosie's seat is a lifting palm.
AIR={f'c07_{j}' for j in (22,23,24,25,26,28,29,30,34,35)}
# The yellow silhouette is a reflection in the pupil.
AIR.add('c07_5')
