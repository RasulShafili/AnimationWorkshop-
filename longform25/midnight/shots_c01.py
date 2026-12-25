"""Breakfast, Dec 31. Numbers follow storyboard.md."""
import mn_kit as q
from mn_kit import Frame, ramp, bell, box, oval, line, local
CUTS,AIR,WAIVE,NEW_TIME=[],set(),{},set()
K='mn_kitchen:day'
H='mn_hall:night+stage'
B,O='BEN','OMAR'
def sequence(lid,start,cues,views,draw):
    beats=[]
    for i,v in enumerate(views):
        key,cam=v if len(v)==2 else (K,v)
        name='mn%03d'%(i+start)
        globals()[name]=lambda s,n=start+i:draw(s,n,s.u/s.length)
        beats.append(q.cut(key,name,cam,'medium',lid=='o1'))
    CUTS.append(('c01_'+lid,beats,[(w,(i+1)/len(views),-.32 if start==15 and i==0 else 0) for i,w in enumerate(cues)]))

def reach(s,who,at,pose,**hands):
    x,y=s.xy(at)
    return lambda p: q.A.touch(dict(p,**pose),who,x,y,s.scale(y),**hands)

def cereal(c):
    oval(c,960,798,78,38,'c55649',q.INK,3)
    oval(c,960,783,78,21,'fff3df',q.INK,3)
    for i in range(17):
        oval(c,904+14*(i%9)+6*(i//9),777+12*(i//9),6,4,'cb8537','a45b33')
def spoon(c,r):
    x,y=r['collar'][:2]
    line(c,[(x-29,y+15),(x+29,y+15)],'418ac9',4)
    oval(c,x+20,y+12,10,7,'fff6e1','cbaa83')
    x,y=r['hands']['r']
    line(c,[(x+16,y+24),(x-38,y-47)],'53606c',10)
    oval(c,x-42,y-50,19,11,'edeff0','53606c',3)
    for j in range(3):oval(c,x-53+10*j,y-56,5,4,'d69845')
    q.grasp(c,B,r,'r')

def breakfast(s,n,u):
    with Frame(s) as f:
        lift=ramp(u,.13,.65) if n==1 else 1
        def fan(c,r):
            x,y=r['hands']['l']
            q.cards(c,x,y,.72+.15*ramp(u,0,.36) if n==3 else .72,state='missing',u=u)
            q.grasp(c,O,r,'l')
        if n!=3:
            f.on(B,at='ben',emo='shock' if n==2 else 'neutral',over=reach(s,B,'ben',dict(look=(.9,0),face_roll=-.13*bell(u,0,.8) if n==2 else 0),r=(1077,783-lift*43)),after=spoon)
        if n!=2:
            f.on(O,at='omar',d=-1,emo='smile',over=reach(s,O,'omar',dict(look=(-.8,0)),l=(1286,739)),after=fan)
        f.put(1140,cereal)
sequence('n1',1,["you've","pick"],[(1172,708,2.34),(963,682,4.9),(1328,688,4.57)],breakfast)

def answer(s,n,u):
    with Frame(s) as f:
        if n==6:
            def cards(c,r):
                q.cards(c,*r['hands']['l'],.72,'missing')
                q.grasp(c,O,r,'l')
            f.on(O,at='omar',d=-1,emo='shock',over=reach(s,O,'omar',dict(mouth=.34+.62*f.voice(O),look=(-1,0)),l=(1286,739)),after=cards)
        else:
            def socks(c):
                box(c,600,420,1200,900,'bc815d',0,0)
                for j in range(6):line(c,[(600,510+110*j),(1800,510+110*j)],'9d664b',4)
                for x in (951,1210):
                    oval(c,x-35,927,136,24,'814c42',a=.52)
                    q.sock(c,x,861,2.1,0 if x==951 else 1-.54*ramp(u,.15,.85) if n==10 else 1)
                    box(c,x-75,440,150,174,'403747',12)
                line(c,[(1152,747),(1259,747),(1261,850)],'dbbe94',6)
            if n==4:
                f.on(B,at='ben',emo='stranger',over=reach(s,B,'ben',dict(look=(.6,.75),mouth=f.voice(B)),r=(1077,758+38*ramp(u,0,.62))),after=spoon)
                def inset(c):
                    c.save()
                    c.arc(1137,650,67,0,q.TAU)
                    c.set_source_rgb(.22,.13,.18);c.fill_preserve();c.clip()
                    with local(c,1137,650,.37):
                        c.translate(-1210,-719);socks(c)
                    c.restore()
                f.put(1300,inset)
            else:f.put(1300,socks)
sequence('b1',4,["it's"],[(1030,672,4.6),(1180,754,2.76)],answer)
sequence('o1',6,[],[(1389,677,4.9)],answer)

def deduce(s,n,u):
    if n==10:return answer(s,n,u)
    with Frame(s) as f:
        if n==7:
            q.LOCK(f)
            f.on(B,at='ben',emo='focused',over=dict(face_yaw=0,blink=0,look=(0,0)))
        else:
            def deal(c):
                box(c,450,300,1500,900,'e6ac70',0,0)
                for j in range(9):line(c,[(450,340+100*j),(1950,340+100*j)],'c58654',3)
                a=ramp(u,.03,.76) if n==8 else 1
                for i in range(-4,5):
                    if not i:continue
                    q.card(c,1200+126*i*a,700+abs(i)*28*(1-a),1.83,7+i,i*.18*(1-a),abs(i)>1)
                if n==9:
                    for d in (-1,1):
                        for v in (-1,1):
                            a=ramp(u,0,.45)
                            x,y=1200+d*46,700+v*65
                            line(c,[(x-d*37*a,y),(x,y),(x,y-v*54*a)],'fff6c3',6,a)
            f.put(1300,deal)
sequence('n2',7,['you can','the pack','and his'],[(972,663,5.5),(1200,700,1.46),(1200,697,4.8),(1210,741,4.47)],deduce)

def calendar(c,u,mark=0):
    box(c,360,170,1530,1050,'95cbb9',40)
    box(c,693,540,32,275,'e9f3dc',13)
    q.photo(c,1060,680,2.2,True)
    with local(c,1310-105*u,495,1,.18*(1-u)):
        box(c,-170,0,340,355,'fff7de',7)
        box(c,-170,0,340,64,'b83445',6)
        q.text(c,0,31,'DECEMBER',39,'fff4d9')
        for i in range(31):
            x,y=-141+i%7*47,94+i//7*51
            if not i:oval(c,x,y,23,23,'e64445')
            q.text(c,x,y,str(i+1),26,'ffffff' if not i else q.INK)
        if mark:
            c.arc(-141,94,29,-1.4,-1.4+mark*q.TAU)
            c.set_source_rgb(.72,.12,.2)
            c.set_line_width(4)
            c.stroke()
        oval(c,0,0,20,20,'ffcc44',q.INK)
        with local(c,46,211,.41,-.08):
            box(c,-10,-11,500,303,'fffaf0',5)
            q.day_card(c,1)
            oval(c,240,0,21,21,'cc4942',q.INK)
        line(c,[(52,200),(-86,137),(-123,111)],'bd3048',5)

def reset(s,n,u):
    if n==11:
        with Frame(s,memory=True,time='08:12' if u<.4 else '23:59:59'):pass
    elif n==12:
        with Frame(s) as f:
            q.UNPAIR(f,preview=True)
            f.seat(B,'left',over=dict(face_yaw=0,blink=0,mouth=0,look=(0,0)))
    else:
        with Frame(s) as f:f.put(1400,lambda c:calendar(c,ramp(u,.02,.85) if n==13 else 1,ramp(u,.08,.62) if n==14 else 0))
sequence('n3',11,['midnight','not','everything'],[('mn_watch:night',(1200,675,.84)),(H,q.seat_frame(H,(B,'left'),size='close')),(1120,652,2.4),(1140,614,3.34)],reset)

def tally(c,u):
    box(c,490,340,1500,900,'f9c78a',0,0)
    q.magic_box(c,1200,810,2.6,dots=30+int(u>=.43))
    x=1335.2+58*(1-ramp(u,0,.43))+74*ramp(u,.51,.88)
    y=784-122*(1-ramp(u,.04,.42)+ramp(u,.51,.83))
    q.pen(c,x,y,1.85,.73)
    oval(c,x+86,y-91,42,36,'ac6540',q.INK,4)
    line(c,[(x+100,y-86),(x+264,y-152)],'ac6540',62)
    oval(c,x+68,y-77,37,17,'c68254',q.INK,3)
def clasp(c,rigs):
    r=rigs[B]
    _,el,wr,_=r['arms'][1]
    line(c,[el,wr],q.INK,33)
    line(c,[el,wr],'f4d6b6',29)
    q.M._hand(c,B,r,'r')
    q.watch(c,.29*el[0]+.71*wr[0],.29*el[1]+.71*wr[1],r['h']/470,'08:12',-1.56)

def meet(s,n,u):
    if n==15:return q.promise_right(s)
    with Frame(s) as f:
        if n==16:f.handshake((1200,1190),over={B:dict(arms_front=True,elbows={'r':(.165,-.475)}),O:dict(arms_front=True)},after=clasp)
        if n==17:f.on(O,at='omar',d=-1,emo='waiting',over=dict(emo='happy' if u>.31 else 'sad',look=(-.8,.15),mouth=.74*ramp(u,.06,.58),blink=.19))
        if n==18:f.put(1400,lambda c:tally(c,u))
        if n==19:
            f.panel='12:00';f.data['time']='00:00'
            f.seat(B,'left',emo='stranger')
            f.seat(O,'right',emo='heartbroken')
        if n==20:f.options['reaction']=((0,'watch'),(.95-.29*ramp(u,.2,.72),'gasp'))
sequence('n4',15,['nice','he','it\'s'],[(H,q.PROMISE_CAM),(1200,792,2.87),(1430,665,5.7),(1245,742,3.6)],meet)
sequence('n5',19,['in front'],[(H,(1200,515,1.12)),('mn_hall:night+audience',(1200,675,.815))],meet)
WAIVE.setdefault('HANDS_LOW',set()).add('mn016')  # 3 frames while his hand comes up for the handshake
