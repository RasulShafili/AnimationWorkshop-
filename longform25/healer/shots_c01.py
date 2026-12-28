"""Two in the morning. The word clock survives the cut to the second angle."""
import he_kit as q
from he_kit import Frame, T, P, box, line, oval, label, ramp
from filmkit.lib import X,K
from math import sin,cos,pi

W,C='he_ward:night','he_corridor:night'
B,O='BEN','OMAR'
CUTS=[]
def beats(lid,cues,*rows):
    cuts=[]
    for key,view,fn in rows:
        name='c01_'+str(sum(len(r[1]) for r in CUTS)+len(cuts)+1)
        def play(s,fn=fn):
            with Frame(s) as f:fn(f)
        globals()[name]=play
        cuts.append(q.cut(key,name,view,'wide' if view[2]<1 else 'close',lid.startswith('o'),push=True))
    CUTS.append(('c01_'+lid,cuts,[(w,(i+1)/len(rows)) for i,w in enumerate(cues)]))

def clock(c,x,y,minute):
    box(c,x-190,y+83,380,30,'92acba',8,4)
    for dx in (-153,153):box(c,x+dx,y+113,19,336,'7296ab',5,3)
    box(c,x-178,y-94,356,188,'41566c',32,8)
    box(c,x-154,y-72,308,144,'172337',18,5)
    label(c,'2:0'+str(minute),x,y,113,'aeffdc')

def contact(f):
    def art(c):
        if f.s.shot.action=='c01_1':clock(c,1720,396,0)
        with T.at(c,1200,675,1,1,-.12):
            T.TOUCH(c,max(0,f.s.t-q.word('c01_n2','gold')),x=0,y=0,lift=2*sin(f.s.t*4))
    f.put(3000,art)

def peek(f):
    f.put(1450,lambda c:P.draw(c,'TEO',1530,1110,f.t,-1,1.94,spoons=False,
          blink=1-ramp(f.p,.1,.62),emo='sad',reach={'r':(.29,-.61)}))
    q.TOUCH(f,t=0,y=795)

def flex(f,spoons=False):
    u=ramp(f.p,.08,.54)
    f.opts.update(patients=0)
    def art(c):
        if not spoons:
            P.draw(c,B,985,1160,f.t,gloves='l',emo='shock' if u<.6 else 'happy',
                   reach={'r':(.31,-.44-.11*u)},look=(.7,.6))
        P.draw(c,'TEO',1260,1160,f.t,-1,1.14,spoons=spoons,emo='happy',
               motion_yaw=-.1,face_yaw=-.12,elbows={'l':(-.23,-.48),'r':(.23,-.48)},reach={lab:(sign*(.26-.035*u),-.49-.21*u) for lab,sign in zip('lr',(-1,1))})
    f.put(1300,art)
    if spoons:
        f.put(1290,lambda c:clock(c,1650,842,5))

def lights(f):
    def paint(c):
        q.rect(c,0,0,2400,1350,'152144',.54)
        for i,x in enumerate((291,469,1359,1537)):
            for j,y in enumerate((655,434,212)):
                a=ramp(f.p,.11*j+.09*i,.11*j+.09*i+.1)
                box(c,x+6,y+6,119,151,'fff4dc',4,0,a)
                line(c,[(x+6,y+114),(x+125,y+114)],'817b85',8,a)
    f.put(3000,paint)

def cover(f):
    f.opts.update(patients=6)
    f.put(1180,lambda c:P.draw(c,'TEO',1190,1145,f.t,1,1.78,emo='happy',
          motion_yaw=.06,face_yaw=.1,elbows={'l':(-.24,-.5),'r':(.24,-.5)},reach={l:(d*.30,-.65-.06*sin(12*f.t*d)) for l,d in zip('lr',(-1,1))}))
    f.on(O,at=(1190,1190),emo='shock',over=dict(reach={'l':(-.34,-.51),'r':(.34,-.56)},face_roll=.09*sin(7*f.t)))

def secret(f):
    f.opts.update(patients=6,curtain=ramp(f.p))
    f.put(1150,lambda c:P.draw(c,B,1300,1150,f.t,gloves='l',emo='sad' if f.p<.4 else 'smile',look=(.9,.5),
         reach={'r':(.26,-.41-.04*ramp(f.p))},lean=.13))
    f.put(1160,lambda c:P.draw(c,'TEO',1510,1150,f.t,-1,spoons=False,emo='happy',reach={'l':(-.25,-.6)}))

def example(f,who):
    def art(c):
        hic=who=='HICCUP'
        fn=X.heal_hand if hic else X.chair_grab
        t=f.t+.16
        r=fn(c,1200,1160,t,1,1,who=(B,who),emo=('focused','shock' if t<.85 else 'happy'))
        T.worn(c,r[B],'l' if hic else 'r')
        T.heal(c,(t-.5)*2.4,*r['hit'],.23)
        if not hic:T.heal(c,(t-.58)*2.7,*r[who]['hip'],.22)
    f.put(1200,art)
    if who=='HICCUP':
        def years(c):
            for j in range(9):
                x=1400+j*19
                box(c,x,659,131,109,'fff8eb',8,3)
                box(c,x,650,131,30,'c4535c',6,2)
                label(c,str(2018+j),x+65,719,42)
        f.put(980,years)

def ticks(f):
    q.HANDS(f,1,'HICCUP',1.6+1.4*f.p)
    def watch(c):
        x,y=705,702
        box(c,x-70,y-224,140,448,'293043',17,4)
        oval(c,x,y,133,133,'faf6ec',13)
        for i in range(12):
            a=i*pi/6
            line(c,[(x+k*sin(a),y-k*cos(a)) for k in (96,116)],'282634',9)
        a=pi/6*int(f.p*3.2)
        line(c,[(x+49,y+14),(x,y),(x,y-80)],'293043',12)
        line(c,[(x,y),(x+100*sin(a),y-100*cos(a))],'e74a49',7)
    f.put(3100,watch)

def shrug(f):
    u=sin(pi*f.p)
    f.on(B,at=(640,1110),emo='sad',over=dict(face_roll=-.15*u,look=(.5,.8),
        reach={'r':(.31,-.48-.17*u),'l':(-.16,-.36-.04*u)}))

def knee(f):
    def art(c):
        t=f.s.t-q.word(f.id,'scraped')
        r=X.heal_shin(c,1190,1180,max(0,t+.42),1,1.32,who=(B,'NIA'),up=.94,emo=('focused','happy'))
        T.worn(c,r[B],'l')
        x,y=r["hit"]
        for i in (-1,0,1):line(c,[(x+14+i*6,y+4),(x+21+i*6,y-7)],"c56150",4,1-ramp(t,0,.55))
        T.heal(c,t*1.9,*r['hit'],.26)
    f.put(1300,art)

def yawn(f):
    u=sin(pi*f.p)
    f.on(B,at=(570,1010),d=-1,emo='shock',over=dict(mouth=u,blink=u,face_roll=-.19*u))

def sleep(f):
    wake=f.id=='c01_o2'
    u=(1-sin(pi*f.p)**4) if wake else ramp(f.p,.25,.68)
    f.on(B,at=(570,1010),d=-1,emo='shock',over=dict(blink=u,face_roll=-.32*u,
          lean=-.15*u,mouth=.17+.11*sin(f.t*3),root_y=.042*u))
    if f.id=='c01_o2':
        f.on(O,at=(803,1020),d=-1,emo='shout',over=dict(lean=-.09,motion_yaw=-.14,face_yaw=-.15,elbows={'l':(-.27,-.49)},reach={'l':(-.22,-.64),'r':(.14,-.39)}))
    else:
        f.on('HUSBAND',at=(880,1030),emo='happy',over=dict(reach={'r':(.27,-.48-.22*ramp(f.p))}),
             after=lambda c,r:P.cast(c,r,'r'))

def weeks(f):
    def flip(c):
        for j in reversed(range(6)):
            v=ramp(f.p,j/7,(j+1.5)/7)
            with T.at(c,458,928-1870*v,1,1,v*.42):
                box(c,-211,0,422,460,'fff9ec',20,8)
                box(c,-211,0,422,105,'c74d56',20,6)
                label(c,'WEEK',0,54,72,'fffefa')
                label(c,str(j+1),0,275,265)
    f.put(3000,flip)

def bank(f):
    f.opts.update(layout=1)
    def hands(c):
        for d in (-1,1):
            x=1200+410*d+10*sin(f.t*28)
            T.tube(c,[(x+175*d,1510),(x,1120)],T.blue,163)
            T.glove(c,x,1110,5.4,d,d<0,.28*d)
    f.put(3000,hands)
def heavy(f):
    f.opts.update(runners=False)
    u=ramp(f.p,.15,.88)
    def close(c):
        P.draw(c,B,1128,1280,f.t,scale=1.41,gloves='l',emo='sad',blink=u,face_roll=.21*u)
        P.draw(c,O,1405,1280,f.t,-1,1.41,emo='shock',reach={'l':(-.30-.035*u,-.57)},lean=-.1*u)
    f.put(1400,close)

V=q.VIEWS
D='he_bank:day'
beats('n1',['you',"boy's"],(W,(1320,654,1.16),contact),(W,(1280,647,1.34),peek),(W,(1210,689,1.55),contact))
beats('n2',["isn't"],(W,V['TOUCH'],q.TOUCH),(W,(1120,874,2.31),flex))
beats('n3',['the whole','wakes'],(W,(1410,889,2.12),lambda f:flex(f,True)),('he_out:night',(1000,538,.99),lights),(W,V['DRUM'],q.DRUM))
beats('o1',[],(W,(1190,705,1.57),cover))
beats('n4',['touch','a bad','nine','three'],(W,(1410,896,2.3),secret),(W,V['TOUCH'],lambda f:q.TOUCH(f,t=f.p*3)),(C,(1260,913,2.07),lambda f:example(f,'PIKE')),(C,(1250,872,2.02),lambda f:example(f,'HICCUP')),(C,(1190,661,1.37),ticks))
beats('n5',['worked'],(C,V['NOTHING'],q.NOTHING),(C,(640,548,2.03),shrug))
beats('n6',['costs','a broken'],(C,(1190,1003,1.91),knee),(C,(552,503,2.65),yawn),(C,(670,572,1.84),sleep))
beats('o2',[],(C,(670,515,1.98),sleep))
beats('n7',['three',"that's"],('he_valley:day',(1200,675,.8),weeks),(D,(1200,675,.8),bank),(D,(1260,811,1.94),heavy))

# Separate incidents in Ben's montage, beginning with the earlier curtain touch.
NEW_TIME={'c01_n4_01','c01_n4_04'}
WAIVE={
    # Two different patients and days, cut from Pike's chair to the hiccup example.
    'CUT_JUMP':{'c01_n4_04'},
    # Tucked-in patients are clipped to the pillows above the walkable aisle.
    'FEET_OFF_FLOOR':{'c01_n3_03','c01_o1_01','c01_n4_01'},
    # Smash cuts to Omar's intervention, first in front of Teo, then at the glass.
    'CUT_GONE':{'c01_o1_01','c01_o2_01'},
}
# The built-in aid tableau seats or lays casualties across the bank outside
# the principals' walk strip. Folded arms are obscured by the foil blankets.
WAIVE['FEET_OFF_FLOOR'].add('c01_n7_02')
WAIVE['ELBOW']={'c01_n7_02'}
