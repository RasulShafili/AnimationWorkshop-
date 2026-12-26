"""One spoon, one screen, then the whole bowl."""
import lc_kit as q
from lc_kit import Frame, ramp, T, K, M, box, rect, line, oval, label, poly, sin
from lc_final import star,halo
S='lc_stadium'
CUTS=[]
def seq(lid,j,views,*words):
    beats=[]
    for i,v in enumerate(views):
        n=j+i
        name='c11_'+str(n)+('_g' if n==33 else '')
        globals()[name]=lambda s,n=n:draw(s,n)
        if n in (29,33):b=q.reprise(S,name,'HOT',True)
        else:b=q.cut(S,name,v,'close' if isinstance(v,tuple) and v[2]>=2 else 'medium',push=True,lock=n==19)
        beats.append(b)
    CUTS.append(('c11_'+lid,beats,[(w,(i+1)/len(views)) for i,w in enumerate(words)]))
I=q.INSERT
seq('n1',1,['wide',(919,909,1.69),(860,704,2.25),'row9'],'then','gus','all')
seq('n2',5,[(1200,639,1.1),q.LENSES['BOWL'],(900,815,2.5),(1020,840,1.55)],'forty','but','they miss')
seq('n3',9,[(1060,800,1.6),I,(1220,733,1.41),(1200,628,1.07)],'dex','then','whole')
seq('n4',13,['wide',(1150,633,1.1),(860,720,2.33)],'and everybody\'s','hi')
seq('n5',16,[I])
seq('n6',17,[(1500,656,1.12),'steps',I,(1095,789,2.43)],'over','he\'s still','twenty')
seq('n7',21,[(900,803,1.66),I,(886,763,2.53),(900,795,1.88)],'he calls','he doesn\'t','so')
seq('n8',25,['steps',(1200,705,1.49),(1400,685,1.88),'wide'],'she takes','she tastes','forty')
seq('b1',29,[None])
seq('n9',30,[(1200,758,1.6),(1200,646,2.54),I],'but','and it')
seq('g1',33,[None])
seq('n10',34,[(1200,704,1.65),(1200,631,2.32),'screen',(1160,747,1.25)],'she smells','then','she gives')

def hand(kind,side='r',size=1.5,angle=0,**kw):
    def paint(c,r):
        x,y=r['hands'][side]
        if kind=='phone':
            halo(c,x,y,136,140,'ffe593',.82)
            y-=17
        T.prop(c,kind,x,y,size,angle=angle,**kw)
        if kind=='phone':star(c,x,y-36,14)
    return paint

def coverage(c,t):
    box(c,-416,-235,832,470,'313449',26,8)
    box(c,-383,-206,766,410,'17233b',14)
    label(c,'NETWORK COVERAGE',0,-163,32,'fff6cb')
    for i in range(4):
        x,y=-175+350*(i%2),-55+150*(i//2)
        dead=t>.85+.44*i
        poly(c,[(x-170,y-70),(x-16,y-46),(x+170,y-70),(x+148,y+22),(x+170,y+80),(x-16,y+104),(x-170,y+80),(x-192,y+22)],'a94b50' if dead else '428474')
        for k in range(4):rect(c,x-47+24*k,y+40-18*k,17,18+18*k,'51293e' if dead else 'fff3ad')
        if dead:line(c,[(x-56,y+53),(x+58,y-39)],'fff3db',8)
def ripple(c,t):
    rect(c,-600,-400,1200,800,'455473')
    oval(c,0,230,680,392,'c2dbe5',12)
    oval(c,0,239,652,365,'994d39',6)
    oval(c,0,247,645,353,'e08a47',0)
    u=ramp(t,.52,1.65)
    if t<.52:oval(c,0,-311+360*(t/.52)**2,10,18,'b5ecff',2)
    else:
        for a in (1,.6):oval(c,0,49,1+a*u*282,1+a*u*67,'ffdf92',4,1-u,False)
    T.steam(c,-250,145,'sad',1,t,scale=2)

def draw(s,n):
    t=s.u; u=t/s.length
    with Frame(s,set_live=n not in (10,16,19,22,32),view='mic',mic=n==1,screen='',cry=int(n>=6),phones=int(n>=13)) as f:
        o=f.opts
        def row(free=(2,),v='row9'):o.update(view=v,free=free)
        if n in (5,12,13):
            f.put(1090,lambda c:stadium.pot(c,t))
            f.put(1100,lambda c:K.draw(c,'BEN',1850,1080,q.C.pose('BEN',t,1,'neutral','net'),t,.59,view='back'))
        if n==1:
            f.put(1190,lambda c:box(c,0,1060,2400,160,'374355'))
            for x in range(190,2300,336):f.put(1200,lambda c,x=x:T.dish(c,'soup',x,1120,'sad',t,1.55))
        elif n in (2,3,4):
            row()
            if n==3:f.taste('GUS','sad',(860,1150),seat='s2',start=-.22,after='cry')
            else:f.seat('GUS','s2',emo='cry' if n==4 else 'neutral',over={'reach':{'r':(.22,-.34-.18*u)}},after=hand('spoon'))
            o['spoons']=u if n==4 else 0
            f.put(1235,lambda c:box(c,0,1136,2400,87,'4f5467'))
            f.put(1240,lambda c:T.dish(c,'soup',1010,1180,'sad',t,1.34))
        elif n==5:
            o.update(spoons=u,cry=ramp(u,.2,1))
            for i in range(18):
                f.put(800,lambda c,i=i:T.steam(c,190+122*i,533+64*sin(i),'sad',ramp(u,.03*i,.03*i+.34),t,scale=.65))
        elif n==6:q.BOWL(f)
        elif n in (7,8):
            row((2,3))
            f.seat(q.C.CROWD[15],'s2',emo='cry',over={'tilt':.022*sin(24*t),'look':(u,-.4)})
            f.seat('X22:adult:m','s3',d=-1,emo='holding',over={'reach':{'l':(-.355,-.414)}})
        elif n in (9,11,14,15):
            row((2,4))
            if n==11:o.update(phones=.005 if u<.55 else .01)
            f.seat('DEX','s2',emo='holding' if n==9 else 'cry',over={'look':(1,.65 if n==9 else -.18),'mouth':.16*abs(sin(10*t)) if n==15 else 0,'reach':{'r':(.173,-.32-.12*u if n==9 else -.598)}},after=None if n==9 else hand('phone'))
            f.seat('X21:adult:f','s4',emo='cry',over={'reach':{'r':(.21,-.35-.31*(ramp(u) if n==11 else int(n>11)))}},after=hand('phone') if n!=9 else None)
        elif n==10:q.CALL(f)
        elif n==12:o.update(phones=.01+.99*ramp(u))
        elif n==16:q.insert(f,coverage)
        elif n in (17,18):
            o.update(view='steps')
            i=11-(u+(n==18))*5.5
            f.on('GUS','walk',(690+i*100,730+i*37-12*abs(sin(i*3.14159))),-1,t=(11-i)*.38,travel=False,after=hand('bag'))
            f.on('HEADMASTER',at=(1010,1250),emo='cry',over={'lean':.31*ramp(11-i,4,6)})
        elif n==19:q.RING(f)
        elif n==20:
            row((2,3),'row30')
            take=ramp(u,.07,.53)
            release=ramp(u,.61,.96)
            f.seat('GUS','s2',emo='holding',over={'reach':{'r':(.274-.078*release,-.49+.115*release)}})
            f.seat('BELL','s3',d=-1,emo='laughcry' if u>.54 else 'holding',over={'look':(-.8,.65-release),'reach':{'l':(-.158-.107*take+.22*release,-.36-.13*take-.022*release),'r':(.155-.14*take,-.36-.15*take)}})
            def gold(c):
                giver=s.rigs['GUS']['hands']['r']
                receiver=s.rigs['BELL']['hands']['l']
                x,y=[a+(b-a)*ramp(u,.47,.61) for a,b in zip(giver,receiver)]
                T.prop(c,'ring',x,y-14,2.24)
                star(c,x-6,y-36,6, sin(u*3.14159)**4)
            f.put(1330,gold)
        elif n in (21,23,24):
            row(v='row30')
            f.seat('CRUMB','s2',emo='neutral',over={'lean':.045*ramp(u,.15,.9) if n==24 else 0,'mouth':.09*abs(sin(8*t)) if n==24 else 0,'look':(0,.6 if n==21 else -.32),'reach':{'r':(.17,-.39 if n==21 else -.606)}},after=hand('folder' if n==21 else 'phone',angle=1.45*ramp(u) if n==21 else 0))
            f.put(1235,lambda c:box(c,0,1136,2400,87,'4f5467'))
            f.put(1240,lambda c:T.dish(c,'soup',1020,1170,'sad',t,1.38))
        elif n==22:
            def son(c,t):
                T.prop(c,'phone',0,0,7,label='SON')
                label(c,'6 YEARS AGO',0,56,22,'ffe3ad')
                q.finger(c,48+160*(1-ramp(t)),126,.3,sleeve='706975')
            q.insert(f,son)
        elif n==25:f.stairs('GRUBB',seconds=s.length/11,emo='holding')
        elif n==26:
            take=ramp(u,.06,.4)
            release=ramp(u,.51,.86)
            f.on('BEN',at=(1000,1170),emo='holding',over={'reach':{'r':(.30-.12*release,-.54+.19*release)}})
            f.on('GRUBB',at=(1400,1170),d=-1,over={'reach':{'l':(-.17-.14*take+.095*release,-.39-.20*take-.04*release)}})
            def transfer(c):
                ben,grubb=s.rigs['BEN'],s.rigs['GRUBB']
                a,b=ben['hands']['r'],grubb['hands']['l']
                mix=ramp(u,.38,.5)
                x=a[0]+mix*(b[0]-a[0])
                y=a[1]+mix*(b[1]+18-a[1])
                T.prop(c,'spoon',x,y,1.7)
                if u<.55:T.grip(c,'BEN',ben,*a,1)
                if u>.34:T.grip(c,'GRUBB',grubb,*b,-1)
            f.put(1210,transfer)
        elif n==27:f.taste('GRUBB','nothing',(1400,1170),-1)
        elif n==28:
            q.BOWL(f)
            f.put(1310,lambda c:K.draw(c,'GRUBB',1690,2400,q.C.pose('GRUBB',t,-1,'holding','reveal'),t,2.85,view='back'))
        elif n==29:q.HOT(f)
        elif n==33:
            q.HOT(f)
            f.put(1270,lambda c:s.rigs['GRUBB'].update(d=-1))
        elif n in (30,31):
            f.carry('GRUBB','spoon',d=-1,emo='neutral' if n==30 else 'holding')
            if n==31:
                def drop(c):
                    x,y,r=s.rigs['GRUBB']['head']
                    a=ramp(u,.06,.94)
                    oval(c,x-r*(.49+.09*a),y+r*(.14+.55*a),6,7+6*a,'c0efff',1)
                f.put(1250,drop)
        elif n==32:q.insert(f,ripple)
        elif n in (34,35):
            s.pair('hug',('BEN','GRUBB'),start=0 if n==34 else -3,emo='holding',
                   over={w:q.C.wardrobe(w,f.version(w)) for w in ('BEN','GRUBB')},
                   after=lambda c,r:hand('spoon','l',1.5,-1.43)(c,r['GRUBB']))
        elif n==37:
            a=ramp(u)
            f.on('BEN',at=(1095-a*265,1170),emo='holding',over={'reach':{'r':(.32,-.53)}},after=hand('mop','l') if n==37 else None)
            f.on('GRUBB',at=(1315+a*45,1170),d=-1,emo='cry',over={'reach':{'l':(-.35,-.59)},'look':(0,-u)},after=hand('spoon'))
        elif n==36:o.update(screen='19:51')
        if n>=13 and f.set_live:lit(f)

# Once the light wave has finished, only the foreground and snowfall move.
from functools import lru_cache
import lc_final as stadium
@lru_cache(2)
def bank(clock):
    surface=q.cairo.ImageSurface(q.cairo.FORMAT_ARGB32,2400,1350)
    c=q.cairo.Context(surface)
    stadium.arena(lambda y,fn:fn(c),0,view='mic',mic=False,cry=1,phones=1,screen=clock,snow=0)
    return surface

def lit(f):
    f.set_live=False
    def light(c):
        c.save();c.set_source_surface(bank(f.opts['screen']));c.paint();c.restore()
        v=f.opts['view']
        if v.startswith('row'):stadium.rows(c,f.s.t,int(v[3:]),1,1,0,f.opts['free'])
        if v=='steps':stadium.stairs(c,640,730,12,100,37)
    f.put(0,light)
    f.put(1400,lambda c:q.FX.snow(c,0,0,f.s.t,1350,2400,.34,night=1))

# The row9/30, steps, stage landing and loading dock share one key but are
# separate locations. Ben is already waiting at the pot below the staircase.
NEW_TIME={'c11_n8_02'}
WAIVE={
    # X244 is the stock second chair occupant. The kit places the rig on
    # chair s1 with A.on_seat. Its estimated hip is 0.08H off the slim cushion.
    'SEAT_MISSING':{'c11_'+str(i) for i in (2,4,7,8,9,11,14)},
    # These fixed stand extras have matching hair colours, distinct silhouettes,
    # clothes and faces. Gus has a cap and moustache, Bell a scarf, Crumb is bald.
    'LOOKALIKE':{'c11_'+str(i) for i in (2,3,4,20,21,23,24)},
    # The hug leans in on planted feet for six frames of the library contact.
    'SLIDE_NO_STEPS':{'c11_34'},


    'CUT_GONE':{'c11_26'}, # from steps to separate pot landing
}
