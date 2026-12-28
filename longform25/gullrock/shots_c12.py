"""The count. Beat numbers are the ordinal rows of the chapter."""
from math import sin,cos,pi
import gr_kit as q
from gr_kit import Frame,T,C,K,M,S,P,ramp,box,line,oval,grad
CUTS=[]
N=0
def sequence(lid,cues,*views):
    global N
    beats=[]
    for stage,view in views:
        N+=1
        name='c12_'+str(N)
        globals()[name]=lambda s,i=N:play_row(s,i)
        if view in q.VIEWS: b=q.reprise(stage,name,view)
        else:b=q.cut(stage,name,view,dlg=lid[0] in 'afw' and view!='CLICK')
        beats.append(b)
    assert len(cues)==len(views)-1
    CUTS.append(('c12_'+lid,beats,[(w,(i+1)/len(views)) for i,w in enumerate(cues)]))
W='gr_seawall+after'
H='gr_hill+road'
D='gr_hill+dawn'
F='gr_sea+fog'
Y='gr_yard:sunrise+fog'
U='gr_yard:day+hole'
L='gr_hall'
A=L+'+stairs'
R='gr_night+garage'
wide=(1200,675,.81)
def face(k,a,x=1200,y=1080):return q.frame(k,(a,(x,y)),size='face')
w=face(Y,'WARDEN')
sequence('n1',['tide\'s','nobody'],(W,q.INSERT),(W,wide),(W,(1200,717,1.48)))
sequence('n2',['nobody'],(H,wide),(H,(1200,941,1.29)))
sequence('n3',['halfway','to see'],(D,wide),(F,'SWAN'),(F,(1110,680,2.65)))
sequence('n4',['but'],(D,wide),(D,(1200,690,1.03)))
sequence('a1',[],(D,(1230,670,.87)))
sequence('n5',['she walks','she stands','clicker'],('gr_rock:sunrise+landing',wide),('gr_corridor+bare',wide),(Y,(1100,650,1.02)),(Y,'CLICK'))
sequence('n6',['she was'],(Y,w),(Y,(1190,630,1.26)))
sequence('n7',["there's",'out'],(Y,'tower'),(F,wide),(F,'SWAN'))
sequence('n8',["there isn't",'she looks'],(Y,(1450,795,1.05)),(Y,'LINE'),(Y,(1345,745,.99)))
sequence('w1',[],(Y,'CLICK'))
sequence('n10',['the ferry','with all',"tina's",'they go','click'],(F,(1200,825,1.61)),(F,wide),(F,(1110,835,1.15)),(Y,(1190,673,1.7)),(Y,'LINE'),(Y,(1880,942,1.68)))
sequence('w2',[],(Y,'CLICK'))
sequence('n11',[],(Y,w))
sequence('n12',["it's","he's got"],(Y,'GAP'),(Y,(1190,609,1.99)),(F,(1160,790,1.23)))
sequence('n13',['and warden','she starts'],(Y,face(Y,'ARTHUR',1500)),(Y,(1200,675,.81)),(Y,'CLICK'))
sequence('n14',['and now'],(A,wide),(A,face(A,'WARDEN')))
sequence('n15',["she's",'and somebody'],(Y,'CLICK'),(Y,w),(Y,(1290,844,1.23)))
sequence('f1',[],(Y,(1280,670,2.15)))
sequence('n16',['one tuba','he goes'],(R,q.INSERT),(R,(1200,715,1.37)),(Y,(1200,680,.81)))
sequence('w3',[],(Y,'CLICK'))
sequence('n17',['she turns',"she's been",'now'],(U,w),(U,q.INSERT),(U,w),(U,(1240,658,1.46)))
sequence('a2',[],(U,(1470,643,2.27)))
sequence('n18',['he looks'],(U,q.INSERT),(U,(1325,727,1.55)))
sequence('a3',[],(U,'CLICK'))
sequence('n19',[],(U,w))
sequence('n20',["she doesn't"],(L,'BOARD'),(L,(1470,510,2.55)))
sequence('w4',[],(L,face(L,'WARDEN')))
sequence('n21',['zero'],(L,wide),(L,q.INSERT))
PAN={'c12_4':(135,-85),'c12_13':(340,0),'c12_27':(-300,0)}

def watch(c,x,y,k=1):
    T.place(c,x,y,k)
    box(c,-16,-70,32,140,'80452d',6,3)
    oval(c,0,0,32,32,'dfa85e',4)
    oval(c,0,0,27,27,'fff5d9',2)
    for i in range(12):
        a=i*pi/6
        line(c,[(20*sin(a),20*cos(a)),(24*sin(a),24*cos(a))],'443937',2)
    line(c,[(-2,15),(0,0),(18,0)],'303038',4)
    c.restore()

def goods(c,t):
    grad(c,-810,-480,1620,960,'915738','ce8e55')
    for j in range(19):watch(c,-505+j%10*111,-230+220*(j//10),1.41)
    for j in range(4):
        x=-456+j*247
        box(c,x,145,195,135,'62362e',19,6)
        box(c,x+130,186,70,42,'b37349',8,4)
        oval(c,x+156,207,10,10,'ffdb83',3)

def exchange(c,t,u,turn=False):
    if not turn:
        # Arthur's wrist enters from left, the fingertips curl up under the counter.
        T.place(c,-175*(1-ramp(u,0,.48)),0,7)
        skin='efbc94'
        for col,width in [(T.INK,28),(skin,26)]:
            line(c,[(-78,31),(-39,25),(-13,23),(4,22)],col,width)
        line(c,[(-105,37),(-59,29)],T.INK,39)
        line(c,[(-105,37),(-59,29)],C.COAL,36)
        line(c,[(-72,13),(-66,45)],'ded2b8',8)
        T.finger(c,[(-29,18),(-19,5),(-8,3)],9,skin)
        for j in range(4):
            T.finger(c,[(-9,14+j*5),(11-j,14+j*5),(27-3*j,8+j*6)],5.2,skin)
        for x in (-44,-39,-34):line(c,[(x,21),(x+1,26)],'ae714e',.8)
        c.restore()
        down=ramp(u,.08,.71)
        release=ramp(u,.71,1)
        T.place(c,172*(1-down),-207*(1-down),7)
        T.clicker(c,0,0,212)
        T.place(c,0,-41*release,1)
        for col,width in [(T.INK,25),(T.HOLT,23)]:
            line(c,[(77,-59),(37,-32),(12,-20)],col,width)
        line(c,[(96,-73),(52,-42)],T.INK,36)
        line(c,[(96,-73),(52,-42)],'203b32',33)
        for j in range(3):
            T.finger(c,[(10+j*5,-22),(14+j*5,-13),(16+j*4,-3)],5,T.HOLT)
        T.finger(c,[(7,-22),(-11,-19),(-15,-7)],8,T.HOLT)
        c.restore();c.restore()
        return
    T.place(c,0,0,8)
    T.palm(c,T.HOLT,'203b32')
    c.save();c.scale(max(.08,abs(cos(pi*u))) if turn else 1,1)
    T.clicker(c,0,0,212)
    if turn and u>.5:
        T.rect(c,-13,-10,26,19,6,'a7b4bc')
        for j in range(3):line(c,[(-7+j*4,3),(-4+j*4,-3)],'798892',.6)
    c.restore();T.grip(c,T.HOLT,-16,10);c.restore()

@q.lru_cache(maxsize=6)
def distant(hide):
    # Low resolution pass for the out-of-focus rows, kept behind the speaking rigs.
    surf=q.cairo.ImageSurface(q.cairo.FORMAT_ARGB32,480,250)
    c=q.cairo.Context(surf)
    c.scale(.2,.2)
    P.crowd(c,'line',hide,0,'muddy')
    return surf

def rows(f,i):
    hide={2} if i<47 else set()
    if i in (34,47,52):hide.add(1)
    if i in (36,53,54,55,56):hide.add(0)
    if i in (47,52):hide.update((211,2))
    if i==47:hide.add(2)
    def draw(c):
        c.save()
        c.translate(0,-160 if i==47 else -98)
        c.scale(5,5)
        c.set_source_surface(distant(tuple(sorted(hide))),0,0)
        c.paint()
        c.set_source_rgba(1,.92,.85,.14 if i in (43,47,52) else .40)
        c.mask_surface(distant(tuple(sorted(hide))),0,0)
        c.restore()
    f.put(480,draw)

def line_up(f,i):
    t=f.t
    def draw(c):
        if i==29:
            for j in range(19,211):
                x,y=P.spot(j)
                u=ramp(f.p,.02+.04*(j%5),.58+.035*(j%9))
                P.simple(c,x+(1-u)*(265 if x>1200 else -265),y-175*(1-u)+6*(1-u)*sin(17*t+j),j,'line',t)
            P.fogbank(c,t,1-ramp(f.p,.14,.83))
        else:P.crowd(c,'line',P.FRONT,t,'muddy')
        for j in P.FRONT:
            if j==2 or (i==39 and j==211):continue
            x,y=P.spot(j)
            who=C.LINE[j]
            if j==1 and i!=39:
                T.tina_kevin(c,x,y,t,-1,.64)
                continue
            if i==29 and j!=211:
                path=q.A.Walk(who,x-195,x,.64,.04+.065*(P.FRONT.index(j)//4))
                path.draw(c,y,t,over=C.wardrobe(who,state='muddy'))
            else:
                pose=C.pose(who,t+j*.37,1 if j%2 else -1,'worried',state='dry' if i==39 else 'muddy')
                pose.update(look=(-.7 if i==39 else .7*sin(j),-.12))
                K.draw(c,who,x,y,pose,t,.64)
        if i==29:P.fogbank(c,t,1-ramp(f.p,.01,.6))
    f.put(1130,draw)

def play_row(s,i):
    with Frame(s) as f:
        p,t=f.p,f.t
        if f.key=='gr_yard' and i>=41:
            amount={41:1-.12*p,42:.88-.1*p,43:.78-.1*p,44:.68-.08*p,47:.6-.09*p,48:.51-.06*p}.get(i,.13)
            if i==49:
                seven=next(a for a,b,w in s.shot.line['words'] if w.lower().startswith('seven'))
                light=ramp(s.t,seven,seven+1.1)
                amount=.45-.32*light
                f.put(100,lambda c:q.rect(c,0,0,2400,1350,'f6d4cd',.49*(1-light)))
                f.put(1470,lambda c:q.halo(c,990,320,860,820,'ffe8ac',.23*light))
            f.opts.update(fog=amount)
        if f.key=='gr_yard' and i>=31 and i not in (33,37):
            rows(f,i)
        if i in (29,30,33,37,39):line_up(f,i)
        def on(a,x=1200,d=1,e='worried',y=1080,**over):
            if a=='WARDEN':
                return s.on(a,at=(x,y),d=d,over={**C.face(e,t),**over})
            f.on(a,at=(x,y),d=d,emo=e,over=over)
        def sprint(d):
            def hands(pose):
                if not pose.get('reach'):return {}
                a=M.lead(d)[0]
                return dict(reach={**pose['reach'],a:(.19*d,-.58)})
            return hands
        def cat(x,d=-1):
            f.actor('TINA',1080,lambda c:T.tina_kevin(c,x,1080,t,d,s.scale(1080),emo='worried'))
        if i==1:
            def wrist(c,t):
                y=160*(1-ramp(p,0,.6))
                box(c,-940,y-191,1920,382,'d79971',98,9)
                box(c,-940,y-217,702,434,'625449',48,10)
                watch(c,0,y,5)
            q.insert(f,wrist)
        elif i==2:f.opts.update(height=7)
        elif i==3:
            on('TINA',1070,reach={'r':(.31-.17*ramp(p,.27,.81),-.66+.32*ramp(p,.27,.81))})
            on('BORIS',1350,-1,'worried')
        elif i==5:f.walk('BEN',(550,1080),(1230,1080))
        elif i==6:
            f.opts.update(boat=False)
            f.put(775,lambda c:S.boat(c,s.t,'swan',1740,910,dict(height=12,phase=0,wind=1),scale=.81,crew=[None,lambda c,x,y,u,k:M.draw(c,'sit','OMAR',t=u,d=1,scale=k,seat=(x,y),over=C.wardrobe('OMAR','rain','muddy'))]))
            f.walk('BEN',(525,1080),(1270,1080))
        elif i in (7,8,19,20):
            f.opts.update(fog=.93-.65*p if i==19 else .15,x=420+780*p if i==19 else 1200)
            q.SWAN(f)
        elif i in (9,10,11):
            jump=ramp(t,.1,.85) if i==10 else float(i==11)
            leave=0 if i==9 else 205+275*p if i==11 else 205*ramp(p,.2,1)
            bx=1910+leave
            f.opts.update(x=bx,y=1030,ride=dict(scale=.89,deck=6))
            _,by,tilt=S.afloat(bx,1030,s.t,dict(height=12,phase=0,wind=1),160.2)
            foot=by-157-481*tilt
            lift=0 if i==9 else 1 if i==11 else ramp(s.t,next(a for a,b,w in s.shot.line['words'] if w.lower()=='lifts')-.15,s.shot.line['t1']-.24)
            def hill(c):
                q.poly(c,[(0,305),(370,415),(750,536),(956,630),(824,720),(0,778)],'566551')
                line(c,[(0,306),(370,415),(750,536),(956,630)],'94a469',21)
                pose=C.pose('ELSIE',t,1,'soft smile','coat')
                pose.update(reach={'l':(-.24,-.37),'r':(.25,-.39-.48*lift)})
                rig=K.draw(c,'ELSIE',533,469,pose,t,.44)
                x,y=rig['hands']['l']
                T.lamp(c,x,y+23,.61,True,t)
            f.put(300,hill)
            x=1120+jump*(bx-481-1120)
            y=1025+(foot-1025)*jump-155*sin(pi*jump)
            def rail(c):
                X=bx-481
                box(c,X-74,foot-4,192,27,'694830',6,4)
                for dx in (88,182):box(c,X+dx,foot-172,12,172,'b8c4bd',4,3)
                line(c,[(X+77,foot-173),(X+204,foot-173)],'393634',19)
                line(c,[(X+77,foot-173),(X+204,foot-173)],'e9b45e',11)
            f.put(925,rail)
            def rider(c):
                pose=C.pose('ARTHUR',t,-1,'laugh' if i==11 else 'soft smile','scarf',state='muddy')
                pose.update(s._face('ARTHUR',{})(pose))
                pose.update(face_yaw=.7-1.5*jump,look=(.7-1.6*jump,-.47),
                            reach={'l':(-.29,-.38-.49*lift),'r':(.22,-.41)})
                if jump==1:pose=q.A.touch(pose,'ARTHUR',x,y,.94,r=(x+87,foot-173))
                return K.draw(c,'ARTHUR',x,y,pose,t,.94)
            f.actor('ARTHUR',1100,rider)
        elif i==12:s.walk('WARDEN',(2070,1140),(955,1140))
        elif i==13:s.walk('WARDEN',(445,1050),(1690,1050))
        elif i==17:
            from shots_c08 import memory
            memory(f,p)
            f.put(1600,lambda c:P.fogbank(c,t,.74*(1-ramp(p,0,.38))+.38*ramp(p,.8,1)))
        elif i in (14,16,32,40,42,49,51,57,60):
            if i in (60,62):f.opts.update(wipe=1)
            if i==57:
                p=(s.t-s.shot.line['t0'])/(s.shot.line['t1']-s.shot.line['t0'])
                cry=next(t0 for t0,_,word in s.shot.line['words'] if word.startswith('cries'))
                on('WARDEN',e='cry' if s.t>=cry else 'holding',mouth=.24*abs(sin(10*pi*ramp(p,.13,.71))) if s.t<cry else .37)
            else:
                d=-1 if i in (40,42) else 1
                on('WARDEN',d=d,e='soft smile' if i in (60,62) else 'worried',
                   look=(d*.82,.72*(1-p) if i==32 else p*.8 if i in (49,60) else -.12),face_yaw=.65*d,
                   reach={'r':(.16+.04*sin(6*t),-.38-.06*sin(6*t))} if i==17 else {})
        elif i in (15,24,31,38,41,48,56):q.CLICK(f)
        elif i==21:
            f.walk('BEN',(1120,1080),(1880,1080))
            on('WARDEN',810)
        elif i in (22,23):
            on('BEN',1880,-1)
            if i==23:f.actor('WARDEN',1080,lambda c:T.carry(c,'WARDEN','clicker',810,1080,t,1,s.scale(1080),p=C.pose('WARDEN',t,1,'worried'),n=0))
            else:on('WARDEN',810)
        elif i==25:
            f.opts.update(fog=.23)
            def raft(c):
                T.place(c,1200,962+11*sin(t*3),1,.05*sin(t*4))
                box(c,-368,-26,736,53,'6a7578',8,6)
                for d in (1,-1):
                    a='GR024' if d==1 else 'GR036'
                    x=-146*d
                    r=M.draw(c,'row',a,t=t,d=d,scale=.82,seat=(x,-27))
                    M.oar_prop(c,r,a,d)
                c.restore()
            f.put(815,raft)
        elif i in (26,27):
            f.opts.update(boat='ferry',x=980+550*p if i==26 else 1530+630*p,ride=dict(scale=.66,tail=9,deck=8),fog=.42-.24*p if i==26 else .17)
        elif i in (28,34):cat(1200)
        elif i==30:
            taps=[a for a,b,w in s.shot.line['words'] if w.lower().startswith('click')]
            press=max([0]+[1-abs(s.t-a)*6 for a in taps])
            f.put(1280,lambda c:T.click_hand(c,2170,1110,209-sum(s.t<a for a in taps),press,3.8))
        elif i==33:pass
        elif i==35:
            f.opts.update(x=930+410*p)
            q.boat(f)
        elif i in (36,53):on('ARTHUR',1500,-1,'holding' if i==36 else 'soft smile',blink=ramp(p,.18,.43) if i==36 else 0)
        elif i==37:
            s.walk('WARDEN',(1580,1220),(765,1220))
        elif i==39:
            on('WARDEN',1200,-1,y=1270,look=(-1,-.28))
        elif i==43:
            cues={w.lower().strip('.,'):a for a,b,w in s.shot.line['words']}
            fall=cues['falls']-.18
            get=cues['gets']-.18
            run=cues['runs']-.22
            h=K.height('FINCH',s.scale(1080))
            step=M.pose('trip',.18,1,'FINCH')['travel']
            x=775+(step+.75)*h
            def rubble(c):
                for a,k in [(0,1),(58,.59),(-46,.41)]:
                    box(c,775+step*h+a,1080-41*k,58*k,46*k,'78848a',9,4)
            f.put(1075,rubble)
            if s.t<run:
                u=max(0,s.t-fall)
                rise=ramp(s.t,get,run)
                clock=min(1,u) if s.t<get else 1-.82*rise
                pose=M.pose('trip',clock,1,'FINCH')
                if s.t>=get:pose['travel']=step+.75
                f.on('FINCH','trip',(775,1080),t=clock,p=pose,travel=True,emo='worried')
            else:
                f.walk('FINCH',(x,1080),(1730,1080),t0=t+run-s.t,gait='run',emo='worried',over=sprint(1))
        elif i==44:on('FINCH',1410,-1,'worried',reach={'l':(-.28,-.48),'r':(.28,-.48)},face_yaw=-.48)
        elif i==45:q.insert(f,goods)
        elif i==46:
            f.carry('FINCH','tuba',(970,1080))
            on('BAKER',1460,-1,'worried')
        elif i==47:
            shift=next(a for a,b,w in s.shot.line['words'] if w.lower()=='moves')
            def step(c):
                k=s.scale(1080)
                path=q.A.Walk('TINA',1770,1678,k)
                x,pose,_=path.at(s.t-shift+.09)
                pose.update(C.wardrobe('TINA',state='muddy'),motion_yaw=.19,arms_front=True,emo='worried',look=(.85,.1))
                h=K.height('TINA',k)
                pose=q.A.touch(pose,'TINA',x,1080,k,r=(x+.121*h,1080-.41*h))
                pose.update(_under_arm=lambda ctx,bot:T.kevin(ctx,.121,bot-.122,'arm',1.15*k/h,t,-1,False,True),
                            elbows={'r':(.218,-.462)})
                return K.draw(c,'TINA',x,1080,pose,t,k)
            f.actor('TINA',1080,step)
            on('BEN',2160,-1,'soft smile',y=1130)
            f.walk('FINCH',(100,1100),(1920,1100),t0=0,gait='run',over=sprint(1))
        elif i in (50,54):q.insert(f,lambda c,t:exchange(c,t,ramp(p,.23,.78) if i==50 else ramp(p,.02,.97),i==50))
        elif i==52:
            on('BEN',1510,-1,'soft smile');cat(982,1);on('FINCH',1255,1,'soft smile')
        elif i==55:
            on('WARDEN',1170)
            f.carry('ARTHUR','clicker',(1480,1080),-1,'soft smile',n=212)
        elif i in (58,59):
            u=ramp(p,.19,.96) if i==58 else 1
            q.BOARD(f,'blank',wipe=u)
            if i==59:f.put(1300,lambda c:T.wipe_hand(c,1130-360*p,535,2.8))
            if i==58:f.put(1300,lambda c:T.wipe_hand(c,1200+435*sin(5*pi*p),135+420*u,3))
        elif i==62:
            f.opts.update(wipe=1)
            q.insert(f,lambda c,t:T.click_hand(c,0,0,0,0,8))
        elif i==61:
            f.opts.update(wipe=1);f.crowd('listen',hide=P.FRONT)
            for j in range(4):
                d=1 if j%2==0 else -1
                turn=ramp(p,.08+.07*j,.35+.07*j)
                pose=dict(look=(d*(2*turn-1),-.16),face_yaw=d*(turn*1.6-.8))
                if j==1:
                    up=ramp(p,.36,.59)
                    off=ramp(p,.59,.92)
                    pose.update(_cap_shift=(1.42*off,-.42*up+.55*off),
                                reach={'r':(.18+.22*off,-.4-.55*up+.1*off)})
                on('GUARD'+str(j+1),450+495*j,d,'soft smile' if turn>.8 else 'worried',y=1260,**pose)

# The moving ferry deck and towed doors support all these passengers.
AIR={'c12_9','c12_10','c12_11','c12_26','c12_27'}
# When the small background surface is first baked, QA sees its local
# coordinates on that frame only. The same pixels stay behind the actors.
PLATES={'c12_'+str(i) for i in (31,32,34,36,38,41,42,43,44,47,48,49,50,51,52,53,54,55,56,57)}
WAIVE={
    'POP': PLATES,
    'BUBBLE_OVER_HEAD': {'c12_44','c12_53'}, # plate coordinates, below the speaking rig
    'FEET_OFF_FLOOR': PLATES|{'c12_9','c12_10','c12_11','c12_29'}, # hill, moving stern, arrivals entering at left
    'DEPTH_SCALE': {'c12_9','c12_10','c12_11'}, # miniature enclosed deck beyond foreground step
    'CUT_GONE': {'c12_29'}, # reverse from close Tina to wide arrivals
    'FACE_COVER': {'c12_37'}, # Holt crosses in front of the second plane on the way back to Arthur
    'ELBOW': {'c12_61','c12_43'}, # guard reaches up and out for his brim.  # trip rotates the entire rig face down. Bent elbow props Finch against the ground.
    'SLIDE_NO_STEPS': AIR, # riders share the hull transform
    'LOOKALIKE': AIR, # distant striped deck ensemble, different prisoner IDs
    'HEAD_EDGE': {'c12_11','c12_37','c12_39','c12_10','c12_27','c12_30'}, # passing deck extras and tight crop of count line
    'EDGE_CUT': {'c12_10','c12_30'}, # same ensemble framing
}
# Hold the emotional beat through both timeline subdivisions without a reset.
def move(camera,shot,u):
    if shot.action=='c12_57':
        return dict(camera,cx=w[0],cy=w[1],z=w[2]*(1+.022*(shot.start/30+u-shot.line['t0'])))
    return camera
