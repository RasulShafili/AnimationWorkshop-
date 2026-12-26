"""Lunchchef insert art. One drawing unit = one plate pixel at actor scale 1."""
import math
import cairo
from lc_people import K, M, A, I, L, P, oval, net, headset, pose, face

INK='382934'
WHITE='fffdf6'
STEEL='b3c0c5'
GOLD='ffba30'
WOOD='bc6934'
def rect(c,x,y,w,h,r,col,edge=INK,lw=1.6):
    I.rrect(c,x,y,w,h,r)
    K._rgb(c,col)
    c.fill_preserve()
    if edge:
        K._rgb(c,edge)
        c.set_line_width(lw)
        c.stroke()
    c.new_path()

def text(c,x,y,s,width,h=12,col=INK):
    if not s:return
    c.save()
    c.select_font_face('DejaVu Sans',0,1)
    c.set_font_size(h)
    c.set_font_size(h*min(1,width/max(1,c.text_extents(s)[4])))
    a,b,w,r,*_=c.text_extents(s)
    c.move_to(x-a-w/2,y-b-r/2)
    K._rgb(c,col)
    c.show_text(s)
    c.restore()

def tape(c,x,y,label,w):
    rect(c,x-w/2,y-7,w,14,1,WHITE,'948e82',.6)
    text(c,x,y,label.upper(),w-3)

def steel(c,label='',opened=False,contents=None):
    if opened:
        rect(c,-43,-60,86,54,7,STEEL)
        rect(c,-38,-55,76,42,5,'83939c')
    rect(c,-45,-13,90,33,6,STEEL)
    rect(c,-43,10,86,7,3,'75828c',None)
    rect(c,-46,-20,92,15,5,'e2eaeb')
    rect(c,-42,-17,84,9,4,'49535b' if opened else 'c3ced1',None)
    if contents:
        food(c,contents,0,-17,.68,plate=False)
    if len(label)>14:
        rect(c,-39,-6,78,23,2,WHITE,None)
        words=label.upper().split()
        n=min(range(1,len(words)),key=lambda i:abs(len(' '.join(words[:i]))-len(label)/2)) if len(words)>1 else 0
        for j,s in enumerate((' '.join(words[:n]),' '.join(words[n:]))):
            text(c,0,j*10,s,74,9)
    elif label:tape(c,0,4,label,66)

def gadget(c,label='',printing=0):
    if printing>0:
        w=max(44,len(label)*8+10)
        c.save()
        c.rectangle(22,-20,w*min(1,printing)+12,40)
        c.clip()
        tape(c,32+w/2,-7,label,w)
        c.restore()
    rect(c,-32,-18,64,39,9,'ac5c1e')
    rect(c,-33,-22,66,38,9,'ffca27')
    rect(c,-25,-16,49,13,3,'363336')
    text(c,0,-9,label or 'ABC',44,9,'d5edaa')
    for j in range(2):
        for i in range(7):
            rect(c,-24+i*7,1+j*6,5,4,1,'f9f0d1' if i<6 else 'ce4323',INK,.6)

def shaft(c,k):
    lo,hi={'spoon':(-72,21),'mop':(-164,204),'oar':(-144,196),'rake':(-160,196)}[k]
    L(c,[(0,lo),(0,hi)],INK,10)
    L(c,[(0,lo),(0,hi)],WOOD,7)
    L(c,[(-1,lo),(-1,hi)],'ecac68',2)
    if k=='spoon':
        oval(c,0,lo,15,22,'db9250',INK,2)
        oval(c,0,lo-1,11,17,'a6532d')
        oval(c,2,lo+3,8,12,'bf6a38')
    if k=='mop':
        for i in range(-6,7):
            x=i*6
            L(c,[(0,hi),(x*.64,hi+18),(x,hi+30-abs(i)%2*3)],'98928c',8)
            L(c,[(0,hi),(x*.64,hi+18),(x,hi+29-abs(i)%2*3)],'f3e7d6',5)
        rect(c,-12,hi-9,24,13,4,'a33927')
    if k=='rake':
        L(c,[(-44,hi),(44,hi)],INK,6)
        for i in range(-5,6):L(c,[(i*8,hi),(i*8,hi+16)],INK,3)
    if k=='oar':
        P(c,[(-4,hi-60),(4,hi-60),(20,hi-37),(19,hi+63),(-19,hi+63),(-20,hi-37)],'c87a39',INK,2)
        L(c,[(0,hi-55),(0,hi+56)],'f6bd73',4)

def cup(c):
    oval(c,14,0,9,10,WHITE,INK,2)
    oval(c,15,0,5,6,'c6bbb3')
    rect(c,-15,-14,30,32,6,'faf3de')
    oval(c,0,-13,15,5,'c9b7a6',INK,1.4)
    oval(c,0,-13,12,4,'ffffff')

PROPS='maker box spoon hairnet mop tray ring folder cups suitcase phone camera mic oar headset shears rake music bag cup'.split()
def prop(c,kind,x,y,s=1,label='',printing=0,angle=0,opened=False,contents=None):
    """Centre except shafts (grip) and bags (handle). Angle in radians."""
    c.save()
    c.translate(x,y)
    c.rotate(angle)
    c.scale(s,s)
    if kind=='maker':gadget(c,label,printing)
    elif kind=='box':steel(c,label,opened,contents)
    elif kind in ('spoon','mop','rake','oar'):shaft(c,kind)
    elif kind=='hairnet':
        c.scale(33,33)
        c.translate(0,.75)
        net(c)
    elif kind=='headset':
        c.scale(33,33)
        headset(c)
    elif kind=='tray':
        rect(c,-57,-9,114,20,7,'919d9e')
        rect(c,-53,-7,106,11,5,'dbe3df')
        if contents:food(c,contents,0,-10,.77)
    elif kind=='ring':
        c.arc(0,0,6,0,math.tau)
        K._rgb(c,'965320')
        c.set_line_width(3)
        c.stroke_preserve()
        K._rgb(c,'ffd45a')
        c.set_line_width(1.8)
        c.stroke()
        P(c,[(-4,-8),(0,-12),(4,-8),(0,-5)],WHITE,'97571e',.8)
    elif kind in ('folder','music'):
        rect(c,-31,-39,62,78,3,'292631')
        rect(c,-27,-38,55,74,1,WHITE)
        rect(c,-31,-35,61,74,3,'38313a' if kind=='folder' else '8e3746')
        L(c,[(-25,-33),(-25,37)],'71646d',1)
        if kind=='music':text(c,0,0,'♫',38,36,WHITE)
        elif label:tape(c,2,-12,label,46)
    elif kind in ('cup','cups'):
        for u in ([0] if kind=='cup' else [-29,29]):
            c.save()
            c.translate(u,0)
            cup(c)
            c.restore()
    elif kind in ('bag','suitcase'):
        w=52 if kind=='bag' else 102
        L(c,[(-13,16),(-13,0),(13,0),(13,16)],INK,6)
        rect(c,-w/2,11,w,67,8,'a86641' if kind=='suitcase' else 'c89558')
        for d in (-1,1):
            rect(c,d*w*.31-3,12,6,65,2,'623c36')
            rect(c,d*w*.31-5,32,10,8,2,GOLD)
        if label:tape(c,0,52,label,w*.62)
    elif kind=='phone':
        rect(c,-16,-32,32,64,5,'252233')
        rect(c,-14,-28,28,55,3,'51495c',None)
        oval(c,0,-17,4,4,WHITE)
        oval(c,0,-11,7,3,WHITE)
        for i,word in enumerate(label.upper().split()):text(c,0,-2+i*6,word,26,5,WHITE)
        for d in (-1,1):oval(c,d*7,18,4,4,'54bb75' if d>0 else 'ee5049')
    elif kind=='camera':
        rect(c,-22,-39,44,24,4,'43404a')
        rect(c,-17,-34,34,15,2,'857d82')
        rect(c,-44,-22,79,46,7,'37313f')
        rect(c,26,-18,26,35,3,'554e58')
        rect(c,46,-23,13,45,3,'252332')
        oval(c,-33,-12,4,4,'f64538')
        text(c,-5,-3,'TV',31,18,WHITE)
    elif kind=='mic':
        rect(c,-6,-32,12,55,5,'423f4a')
        oval(c,0,-32,14,17,'373343',INK,2)
        rect(c,-14,-22,28,17,2,'b83533')
        text(c,0,-14,'TV',22,12,WHITE)
    elif kind=='shears':
        for d in (-1,1):
            L(c,[(d*15,18),(0,-25)],'944232',9)
            P(c,[(d*4,-24),(-d*13,-91),(-d*5,-22)],STEEL,INK,2)
        oval(c,0,-23,5,5,GOLD,INK,1)
    else:raise KeyError(kind)
    c.restore()

BOTH=dict(cups=(72,32),maker=(62,36),box=(86,32),tray=(110,16),folder=(58,70),music=(58,70),camera=(80,41),hairnet=(62,28),headset=(64,50),shears=(32,26))
def grip(c,who,r,gx,gy,d,angle=0):
    skin=K.ch_for(who).head
    ink=I.dark(skin,.58)
    radius=.036*K.hand_size(who)*r['h']
    c.save()
    c.translate(gx,gy)
    c.rotate(angle)
    c.scale(radius*d,radius)
    oval(c,0,0,1,.88,skin,ink,.065)
    for j in range(3):
        y=.52-j*.43
        oval(c,-.29,y,.56+.07*j,.265,skin,ink,.059)
    c.translate(.18,-.51)
    c.rotate(.42)
    oval(c,0,0,.69,.34,skin,ink,.067)
    oval(c,-.31,-.06,.19,.134,'fff1d9',a=.32)
    c.restore()

def carry(c,who,kind,x,floor,t=0,d=1,scale=1,p=None,version=None,**opts):
    p=dict(p if p is not None else pose(who,t,d,version=version))
    a=M.lead(d)[0]
    if kind in BOTH:
        w,h=BOTH[kind]
        hold=A.Hold.of(who,w/A.ppm(1),h/A.ppm(1))
        hold.out*=.9 if kind=='shears' else .73
        if kind=='shears':opts.setdefault('angle',d*.42)
        p,_=hold.pose(p,who,x,floor,scale,d)
    else:
        H=K.height(who,scale)
        p=A.touch(p,who,x,floor,scale,**{a:(x+d*.255*H,floor-(dict(mop=238,oar=263,rake=215)[kind]*scale if kind in ('mop','oar','rake') else (.34 if kind in ('suitcase','bag') else .54)*H))})
    r=K.draw(c,who,x,floor,p,t,scale)
    grips=list(r['hands'].values()) if kind in BOTH else [r['hands'][a]]
    cx,cy=[sum(v)/len(v) for v in zip(*grips)]
    if kind in BOTH:cy-=.32*h*scale
    if kind=='phone':cx+=d*14*scale;cy-=18*scale
    if kind=='ring':cy-=K.hand_size(who)*r['h']*.032
    prop(c,kind,cx,cy,scale,**opts)
    if kind!='ring':
        for gx,gy in grips:
            if kind in ('spoon','box'):
                grip(c,who,r,gx,gy,(1 if gx>cx else -1) if kind=='box' else d,opts.get('angle',0))
            else:
                I._mitten(c,K.ch_for(who),gx,gy,K.hand_size(who)*r['h'],0,True)
    r['prop']=(cx,cy)
    return r

FOODS='beans pancakes wasp toast porridge pasta rice_pudding pie custard mash soup cold_soup cake slice cheese bad'.split()
BOWLS={'beans':'ad4322','porridge':'e6bf87','rice_pudding':'fff0cb','custard':'ffcd41',
       'soup':'df5524','cold_soup':'a47854'}
def berry(c,x,y):
    oval(c,x,y,5,5,'d22c38','902429',1)
    oval(c,x-1,y-2,2,1,'ffadb1')
    oval(c,x+3,y-5,4,1.6,'649535')

def butter(c):
    P(c,[(-11,-7),(2,-12),(12,-9),(12,-4),(0,1),(-11,-2)],'ffc33b','cb7a22',1)
    P(c,[(-11,-7),(2,-12),(12,-9),(0,-4)],'fff3a4')

def soup(c,k,bite):
    col=BOWLS[k]
    c.move_to(-46,-19)
    c.curve_to(-41,9,41,9,46,-19)
    c.close_path()
    K._rgb(c,'f5ece1')
    c.fill_preserve()
    K._rgb(c,'785050')
    c.set_line_width(1.6)
    c.stroke()
    L(c,[(-39,-12),(-25,-6),(0,-3),(25,-6),(39,-12)],'b44031',2)
    oval(c,0,-20,46,14,WHITE,'855443',1.5)
    oval(c,0,-20,42,11,'ac8c76')
    c.save()
    I.ell(c,0,-20,42,11)
    c.clip()
    c.translate(0,-20+6*bite)
    oval(c,0,0,43,11,col)
    if k=='beans':
        for j in range(3):
            for i in range(7-j%2):
                x=(i-3+.5*(j%2))*12
                y=(j-1)*6+math.sin(i*7+j)*1.5
                oval(c,x,y,6.5,4.2,['e77328','d85720','ef8938'][(j+i)%3],'9e3418',.9)
                oval(c,x-1,y-2,2.8,.8,'ffcf76')
    elif k=='soup':
        L(c,[(a*.94*math.cos(a),a*.24*math.sin(a)) for a in [i*.25 for i in range(133)]],'ffe3a1',2)
        for x in (-7,0,6):oval(c,x,x*.35,4,2.6,'608b26')
    elif k!='cold_soup':
        for i in range(32):
            oval(c,math.sin(i*7)*35,math.cos(i*4)*7,2.2,1,'fff8de' if i%3 else 'da9b4a')
        if k=='custard':
            oval(c,0,0,27,6,'ffe688')
            berry(c,0,-2)
        elif k=='rice_pudding':
            for x in (-10,-4,3,10):L(c,[(x,-6),(x+6,6)],'af5d22',1)
        else:butter(c)
    c.restore()

def baked(c,k):
    if k=='pancakes':
        for i in range(4):
            y=-6-7*i
            oval(c,0,y,40,11,'cc6523','8e3b1f',1.2)
            oval(c,0,y-3,40,10,'ffca65','ae541b',1)
            oval(c,0,y-4,36,8,'e78b30')
        oval(c,0,-30,26,7,'ad4918')
        for x,h in [(-17,17),(-10,10),(19,21)]:
            L(c,[(x,-28),(x+2,-28+h)],'a84114',5)
            L(c,[(x,-26),(x+1,-30+h)],'ffad3b',1)
        c.translate(0,-30)
        butter(c)
        berry(c,19,-3)
    elif k=='pie':
        P(c,[(-40,-20),(40,-20),(32,-1),(-32,-1)],'c57630','843818',1.8)
        oval(c,0,-20,42,13,'ad2332','df8731',4)
        c.save()
        I.ell(c,0,-20,42,13)
        c.clip()
        for i in range(-3,4):
            for d in (-1,1):L(c,[(i*17-17*d,-34),(i*17+17*d,-6)],'ffc467',4)
        c.restore()
        for i in range(14):oval(c,40*math.cos(i*.24),-20+12*math.sin(i*.24),5,3,'ef9c42','ba5619',.65)
    elif k in ('cake','slice'):
        for j,w in enumerate([52,39,25] if k=='cake' else [30]):
            y=-34*j
            rect(c,-w,y-35,2*w,35,5,'ffcb81','974a35',1.5)
            rect(c,-w,y-20,2*w,6,1,'b22f42',None)
            rect(c,-w,y-34,2*w,8,2,WHITE,None)
            for x in range(-w+5,w,10):
                oval(c,x,y-26,5,6,WHITE)
            oval(c,0,y-35,w,8,'fff6df','e39c79',1)
            for x in [-w+6,w-6]:berry(c,x,y-36)
        berry(c,0,y-41)
    else:
        bad=k=='bad'
        for i in range(1 if k=='toast' else 2):
            if i:
                L(c,[(x,-16+2*math.sin(x)) for x in range(-36,37,4)],'808153' if bad else '7d9b2c' if k=='wasp' else 'f59a19',8)
                P(c,[(-39,-23),(40,-22),(29,-11),(15,-16),(-17,-9)],'cebd74' if bad else 'ffdb45')
                if k=='wasp':L(c,[(-33,-22),(29,-22)],'cb3420',5)
            c.save()
            if bad:c.rotate(.13 if i else -.05)
            rect(c,-36,-16-i*18,72,16,6,'ba672c' if not bad else '878162','804523',1.5)
            rect(c,-36,-23-i*18,72,18,7,'f5bd63' if not bad else 'c4b599','aa672a',1.4)
            rect(c,-31,-20-i*18,62,12,5,'e38c34' if k=='toast' else 'a09b78' if bad else 'ffe2a0',None)
            for j in range(10):oval(c,-26+j*5.6,-14-i*18+3*math.sin(9*j),1.35,.85,'b97434')
            c.restore()
        if k=='toast':
            c.translate(0,-13)
            butter(c)

def food(c,kind,x,y,s=1,bitten=False,plate=True):
    """(x,y) is the base on the table. Steam is opt-in via dish()."""
    c.save()
    c.translate(x,y)
    c.scale(s,s)
    if plate and kind not in BOWLS:
        oval(c,0,-8,60,13,'ddd2c7','74514a',1.6)
        oval(c,0,-11,60,13,WHITE,'977065',1)
        oval(c,0,-10,49,9,'e4d4c7')
    if kind in BOWLS:soup(c,kind,int(bitten))
    else:
        if bitten:
            # One scalloped cut through all the layers, preserving the plate.
            x0,y0={'cake':(45,-21),'slice':(27,-28),'pancakes':(34,-25),'pie':(37,-21),'toast':(33,-17),'mash':(30,-18),'pasta':(31,-17)}.get(kind,(32,-30))
            c.new_path()
            c.move_to(-90,-150)
            for pt in [(90,-150),(90,y0-16),(x0,y0-16)]:c.line_to(*pt)
            for j in range(3):
                y1=y0-16+j*10
                c.curve_to(x0-14,y1,x0-14,y1+10,x0,y1+10)
            c.line_to(90,y0+14)
            c.line_to(90,20)
            c.line_to(-90,20)
            c.close_path()
            c.clip()
        if kind=='pasta':
            for i in range(16):
                x=math.sin(i*7)*24
                y=-11-(i//4)*5
                pts=[(x+16*math.cos(j*.23),y+5*math.sin(j*.23)) for j in range(23)]
                L(c,pts,'be481d',6)
                L(c,pts,'ffbf48',3)
            for x in (-15,0,13):
                oval(c,x,-29,9,7,'c53f1a','8e3616',1)
                oval(c,x-2,-32,4,1.5,'ff9650')
                oval(c,x+3,-36,5,2,'558821')
        elif kind=='mash':
            for x,y,w in [(-16,-12,26),(18,-13,24),(0,-21,28),(-2,-28,17)]:
                oval(c,x,y,w,10,'e4b266')
                oval(c,x,y-3,w,9,'fff1b8')
            c.translate(0,-31)
            butter(c)
        elif kind in FOODS:baked(c,kind)
        else:raise KeyError(kind)
    c.restore()

COLORS=dict(joy='ffb114',sleepy='be9cff',wasp='ffe51b',annoyed='ff4923',
            calm='99f1cb',brave='ff8622',missing='ec7882',love='ff68af',
            sad='194cbe',ordinary='ffffff',nothing=None)
REACTIONS=dict(joy='laugh',sleepy='neutral',wasp='shock',annoyed='angry',
               calm='smile',brave='focused',missing='hurt',love='blush',sad='cry')
def feeling_key(f):
    key=(f or 'nothing').lower()
    return {'grandma':'missing','missing somebody':'missing','in love':'love',
            'none':'nothing','white':'ordinary'}.get(key,key)

def steam(c,x,y,feeling,amount,t,*,scale=1,side=0):
    """Source in plate coordinates. side +/-1 sweeps the jet around a cheek."""
    key=feeling_key(feeling)
    color=COLORS[key]
    if not color or amount<=0:return
    c.save()
    c.translate(x,y)
    c.scale(scale,scale)
    white=key=='ordinary'
    amount=min(1,amount)
    # A moving strand curls back around a widening loop. Feather both edges.
    for i in (-1,0,1):
        phase=1.85*t+i*2.1
        height=(139 if side else 112)-abs(i)*19+8*math.sin(phase)
        c.new_path()
        for j in range(49):
            u=j/48
            a=i*(15+11*u)+(5+14*u)*math.sin(7*u-phase)
            if side:a+=side*66*(1-(1-u)**4)
            b=-height*u+12*u*math.cos(7*u-phase)
            if key=='wasp':a+=7*abs(j%8-4)/2-7
            c.line_to(a,b)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        for width,alpha,pale in ((34,.07,.8),(26,.11,.62),(19,.17,.38),(13,.25,.12),(8,.32,0)):
            grad=cairo.LinearGradient(0,0,0,-height)
            for pos,opacity in ((0,.14),(.24,1),(.53,.82),(.82,.24),(1,0)):
                grad.add_color_stop_rgba(pos,*(v+(1-v)*pale for v in K.C(color)),alpha*opacity*amount)
            c.set_source(grad)
            c.set_line_width(width*(.33 if white else 1)*(.95+.15*math.sin(phase)))
            c.stroke_preserve()
        c.new_path()
    c.restore()

def dish(c,kind,x,y,feeling,t,s=1,bitten=False):
    food(c,kind,x,y,s,bitten)
    if kind not in ('cake','slice','cold_soup'):
        steam(c,x,y-(21 if kind in BOWLS else 31)*s,feeling,1,t,scale=s)

def taste(c,who,x,floor,feeling,t,d=1,scale=1,kind='soup',seat=None,
          version=None,before='neutral',after=None,over=None):
    """One actor, local seconds. Supply a real seat mark for a seated bite."""
    key=feeling_key(feeling)
    if kind in ('cake','slice','cold_soup') or who=='GRUBB':key='nothing'
    if kind not in FOODS:raise KeyError(kind)
    t=max(0,t)
    # Contact .55, release .68, two chews to 1.12, then .40 still.
    clock=t if t<.55 else .55+min(1,(t-.55)/.57)*1.02
    move='table' if seat is not None else 'eat'
    p=pose(who,clock,d,before,version,move)
    if over:p.update(over)
    p.update(mouth=0,face_yaw=d*.36,
             _bite=max(0,min(1,(t-.32)/.13,(.68-t)/.08)))
    if .68<t<1.12:
        p['_chew']=math.sin(math.tau*(t-.68)/.44)**2
    if t>=1.93:
        p.update(face(after or REACTIONS.get(key,before),t))
        if key=='sleepy':p['blink']=min(1,(t-1.93)*5)
    r=M.draw(c,move,who,x,floor,min(t,1.12) if t<1.52 else t-.4,d,scale,p=p,seat=seat)
    gx,gy=r['hands'][M.lead(d)[0]]
    hx,hy,hr=r['head']
    f=K._theta(p)/.93
    mx,my=hx+hr*.85*math.sin(f*1.11),hy+.47*hr
    lift=min(1,max(0,(t-.22)/.29),max(0,1-(t-.55)/.17))
    lift=lift*lift*(3-2*lift)
    tx,ty=(gx-d*63*scale)*(1-lift)+lift*mx,(gy-31*scale)*(1-lift)+lift*my
    if key in REACTIONS and 1.52<t<3.03:
        cx,cy=r['collar']
        steam(c,cx+d*hr*.49,cy+hr*.22,key,min(1,(t-1.52)*3,(3.03-t)*1.6),t,
              scale=hr/63*min(1,.4+(t-1.52)*1.1),side=d)
    if kind in BOWLS or kind in ('pasta','mash','pancakes'):
        L(c,[(gx,gy),(tx,ty)],'50424a',6*scale)
        L(c,[(gx,gy),(tx,ty)],STEEL,3*scale)
        if kind in ('pasta','pancakes'):
            for off in (-5,0,5):
                L(c,[(tx+d*12*scale,ty),(tx,ty+off*scale),(tx-d*10*scale,ty+off*scale)],'828188',2*scale)
        else:oval(c,tx,ty,12*scale,5*scale,STEEL,INK,1.2*scale)
        if t<.55:oval(c,tx,ty-3*scale,10*scale,5*scale,BOWLS.get(kind,'ffce75'))
    else:
        c.save()
        c.translate(tx,ty)
        # Orient the bite edge at the mouth and lock the opposite crust to the wrist.
        c.scale(d,1)
        c.rotate(math.atan2(gy-ty,d*(gx-tx)))
        c.scale(-max(.5*scale,math.hypot(gx-tx,gy-ty)/54),.84*scale)
        food(c,'slice' if kind=='cake' else kind,-29,14 if kind=='toast' else 24,1,t>=.55,False)
        c.restore()
    grip(c,who,r,gx,gy,d,math.atan2(d*(gy-ty),d*(gx-tx))-.5*d)
    return r
