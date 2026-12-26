import lc_kit as q
from lc_kit import Frame,cut,ramp,box,oval,line,rect,T,C,M
from math import sin,pi
CUTS=[]
B,O,R,G,X='BEN','OMAR','ROSIE','GRUBB','CRUMB'
def seq(lid,keys,views,*words):
    beats=[]
    for i,v in enumerate(views):
        n=sum(len(row[1]) for row in CUTS)+i+1
        name=CH+'_'+str(n)
        globals()[name]=lambda s,n=n:draw(s,n,s.u,s.u/s.length)
        k=keys[i] if isinstance(keys,list) else keys
        beats.append(cut(k,name,v,'close' if isinstance(v,tuple) and v[2]>2 else 'medium',lid[0]!='n' and len(views)==1,push=isinstance(v,tuple)))
    CUTS.append((CH+'_'+lid,beats,[(w,(i+1)/len(views)) for i,w in enumerate(words)]))
def cue(s,word):
    return next(a for a,b,w in s.shot.line['words'] if w.lower().strip(".,!?")==word)-s.shot.start/30
I=q.INSERT

CH='c07'
F,H,S,A='lc_field+fog','lc_cafeteria','lc_stairs:night','lc_omar:night'
seq('n1',F,['wide',(1550,648,2.08),(1200,1080,2.15)],'it ended','nobody')
seq('n2',['lc_field+snow','lc_field+aerial'],[(1200,810,1.6),'wide'],'in the morning')
seq('n3',H,[I,(1130,722,2.52)],'he looks')
seq('n4',H,[(1750,895,1.62),(1620,752,2.5)],'she stands')
seq('n6',S,[(1310,722,1.25),(1510,890,1.45)],'you look')
seq('r1',S,[(1260,813,3.13),(1260,863,2.45)],'then')
seq('n7','lc_home:night',[(1740,791,1.39),(1880,790,1.94),(1980,736,2.53)],'she pushes',"she'd")
seq('n8',['lc_town:night',A,A],['clock','wide',(1306,212,1.78)],'tonight',"there's a sign")
seq('n9',A,[(1200,742,1.61),(1615,638,3.85),(1256,711,1.58),(1350,807,3.28)],'omar','he knows how','so he')
seq('n10',A,[(1520,735,2.42)])
seq('n11',A,[(1490,741,2.27)])
seq('o1',A,[(1630,645,3.49)])
seq('b1',A,[(944,650,3.56)])
seq('o2',A,[(1260,710,1.61)])
seq('n12',A,[(1510,865,3.3),(1260,771,1.54),(1150,706,1.02),(1210,697,.94)],'and he','you look',"there's only")
def rosie(s,n,u):
    if n<12:return {}
    from filmkit import core
    return dict(mouth=core.speaking(s.shot,s.t),face_yaw=-.39,look=(-.8,-.45),
                reach={'r':(.14,-.05),'l':(-.28,-.18+.13*ramp(u,.45,.95))})
def speech(s,n):
    # One utterance across two angles. The registry's dialogue lock only
    # supports one angle per utterance, so use the same word and mouth clocks.
    import ifnlib as ink
    from filmkit import core
    def show(c,r):
        visible,_=core._aligned_visible(s.shot.line,s.t)
        if not visible:return
        x,y,radius=r['head']
        z=s.shot.camera[2]*(1+.025*s.u)
        c.save()
        c.translate(x,y);c.scale(1/z,1/z)
        ink.bubble(c,s.shot.line['text'],visible,-(radius*z+361),-119,(-.92*radius*z,.57*radius*z),
                   (s.t-s.shot.line['t0'])*30,54,580)
        c.restore()
    return show

def draw(s,n,t,u):
    dinner=n==16
    if n>=16:n-=1
    with Frame(s) as f:
        if 6<=n<=9:f.opts.update(crowd=False)
        if n<=3:
            for i,(x,y) in enumerate([(350,990),(765,952),(1020,1130),(1380,1130),(1800,990),(2010,1050)]):
                f.on(C.CROWD[i],at=(x,y),d=1 if i<3 else -1,emo='numb',
                     over=dict(C.football(i+2,'db662a' if i<3 else 'fff4cb'),look=(.6 if i<3 else -.6,.85)))
            def ball(c):
                oval(c,1200,1127,61,10,'576362',0)
                oval(c,1200,1082,45,45,'fffdf1',4)
                for x,y in [(0,0),(31,-18),(-33,-13),(8,34)]:oval(c,1200+x,1082+y,10,9,'312c39',0)
            f.put(1134,ball)
            def watch(c,r):
                x,y=r['hands']['r']
                box(c,x-33,y-21,33,42,'211f26',7,2)
                oval(c,x-17,y,22,22,'f5ebcc',3)
                line(c,[(x-16,y-14),(x-17,y),(x-6,y+4)],'312c39',4)
            f.on('WALTER',at=(1544,942),d=1,emo='numb',after=watch,
                 over=dict(_outfit=dict(costume='shirt',top='e6b23c'),look=(.64,1),nod=.16,
                           reach={'r':(.18,-.61),'l':(-.14,-.33)}))
        elif n==4:
            f.on(B,emo='numb',over=dict(look=(0,1)))
            f.opts.update(drifts=['center'],depth=ramp(t,0,3),flakes=195)
        elif n==5:f.put(1410,field_view)
        elif n==6:q.CALL(f)
        elif n==7:
            f.carry('DEX','phone',(1090,1170),1,'numb',label='GRANDMA')
            f.put(1500,lambda c:rect(c,0,0,2400,1350,'212337',.21*ramp(u,.73,.9)))
        elif n==8:
            import lc_school as school
            f.opts['chair']=False
            a=ramp(t,cue(s,'takes')-.2,cue(s,'takes')+.85)
            def steal(c):
                x,z,d=school.chairs['left']
                c.save();c.translate(-530*a,0)
                with school.hall.on():school.P.chair(c,x,z,school.red,d,wd=.51)
                q.finger(c,1517+370*(1-ramp(t,cue(s,'takes')-.89,cue(s,'takes')-.2))*-1,914,pi+.12,sleeve='725047',s=.49)
                c.restore()
            f.put(1090,steal)
            s.rise('NIA','left','wall',t0=cue(s,'takes')-1,over=C.face('numb',t))
        elif n==9:
            f.opts['chair']=False
            f.carry('NIA','tray','wall',1,'numb',contents='cold_soup')
        elif n<=13:
            a=min(3,max(0,(t-cue(s,'falls'))/.49)) if n==10 else 3
            f.on(R,'fall_back' if n==10 else 'sit_floor',(837+174*a,827+78*a-29*sin(pi*(a%1))),t=a*.37 if n==10 else t,travel=False,emo='sad' if n==10 else 'hurt' if n==12 else 'holding',over=rosie(s,n,u),after=speech(s,n) if n>=12 else None)
            if n==10:f.on(B,at='watch',d=-1,emo='numb')
            if n==11:f.walk(B,'watch',(480,1180),t0=cue(s,'step')-.45,emo='numb')
        elif n<=15:
            f.opts['table']=True
            f.seat(B,'left',emo='numb',over=dict(look=(.6,.7),reach={'r':(.22+.14*ramp(u,.2,.65),-.22),'l':(-.15,-.4)}))
            f.seat(R,'right',emo='furious' if n==15 else 'hurt',d=-1,over=dict(look=(-.72,.42),reach={'l':(-.13-.22*ramp(t,.15,1),-.22) if n==15 and not dinner else (-.11,-.34),'r':(.14,-.36)}))
            x=1660+243*ramp(u,.2,.86) if n==14 else 1903-140*(1 if dinner else ramp(t,.15,1))
            def serve(c):
                T.food(c,'cold_soup',x,963,1.62)
            f.put(1210,serve)
        elif n==16:f.opts.update(flip=ramp(u,0,.37))
        elif n>=30:f.put(1500,tracks)
        else:party(f,n,t,u)
def party(f,n,t,u):
    f.opts.update(party=True,prints=1)
    for i in range(3 if n in (17,19,21,26,27,29,30) else 0):f.on(C.CROWD[i+8],at=(115+216*i,1020+71*(i%2)),over=C.wardrobe(C.CROWD[i+8],'winter'),emo='numb')
    if n==18:
        # Tight banner insert. Keep the top of the party below the lens.
        return
    f.on(B,emo='numb',over=dict(look=(0,1) if n>=26 else (.8,.15)))
    if n in (23,24):
        elapsed=f.s.t-f.s.shot.line['t0']
        lift=ramp(elapsed,.14,.65)*(1-ramp(elapsed,.84,1.31))
        def fork(c,r):
            x,y=r['hands']['l']
            hx,hy,hr=r['head']
            tx=1480*(1-lift)+(hx-.34*hr)*lift
            ty=822*(1-lift)+(hy+.47*hr)*lift
            for col,w in [('393849',10),('ebe9df',6)]:
                line(c,[(x,y),(tx,ty)],col,w)
            for dx in (-6,0,6):line(c,[(tx+dx,ty+5),(tx+dx,ty-10)],'dddfe6',4)
            if elapsed<.74:
                box(c,tx-15,ty-10,30,21,'8b4a34',4,2)
                box(c,tx-16,ty-14,32,9,'fff2db',4,1)
            oval(c,x,y,17,15,'885e48',2)
        f.on(O,at='omar',d=-1,emo='smile' if n==23 else 'holding',after=fork,
             over=dict(reach={'l':(-.26+.04*lift,-.49-.14*lift),'r':(.14,-.35)},
                       look=(-.82,.87),blink=ramp(elapsed,1,1.41) if n==23 else 0,
                       _bite=lift,_chew=sin(13*elapsed)**2 if .85<elapsed<1.4 else 0))
    elif n==29:
        w=q.A.Walk(O,1630,1314,f.s.scale(1100),.3,'sad_walk')
        x,p,moving=w.at(t)
        a=(1630-x)/316
        f.opts.update(opening=ramp(t,0,.6)*(1-ramp(u,.76,.98)),prints=1+6*a)
        y=1100-168*a
        p.update(C.wardrobe(O,f.version(O)),emo='holding')
        f.actor(O,y,lambda c:M.draw(c,'sad_walk' if moving else 'idle',O,x,y,t,-1,f.s.scale(y),p=p,travel=False))
    elif n<29:
        def hope(c,r):
            a=ramp(t,.35,.95)
            if not a:return
            x,y,h=r['head']
            c.save();c.translate(x-.52*h,y+.47*h);c.scale(h,h)
            c.move_to(-.18*a,-.022)
            c.curve_to(-.11*a,.14*a,.11*a,.14*a,.18*a,-.022)
            c.close_path();c.set_source_rgb(.32,.095,.1);c.fill_preserve();c.set_source_rgb(.18,.09,.1);c.set_line_width(.022);c.stroke()
            c.restore()
        f.on(O,at='omar',d=-1,after=hope if n==20 else None,emo='holding' if n>=25 else 'smile' if n==21 or n==20 and t>.42 else 'neutral',over=dict(reach={'l':(-.24,-.612+.155*ramp(t,.35,1.32) if n==22 else -.433),'r':(.14,-.35)} if n in (21,22,25,26,27,28) else M._hands_side(-1),**(dict(face_yaw=-.48) if n==20 else {}),look=(-.84,.84 if n in (19,20,21,22,28) else 0)))
    else:f.opts['prints']=7
    def table(c):
        for x in (1060,1500):box(c,x,904,27,202,'724943',3,3)
        box(c,1010,871,575,60,'b78661',9,4)
        T.food(c,'cake',1160,888,2.5,n>=23)
        if n>=22:
            a=ramp(t,.35,1.32)
            x=1480-24*(a if n==27 else int(n>27))
            y=889-(21*(1-a) if n==28 else 21 if 23<=n<=27 else 0)
            if n>22 or a>.48:T.food(c,'slice',x,y,1.35,n>=24 or n==23 and elapsed>.38)
            if n in (25,26,27,28):
                gx,gy=f.s.rigs[O]['hands']['l']
                oval(c,gx,gy,18,16,'885e48',2)
            if n==22:
                gx,gy=f.s.rigs[O]['hands']['l']
                line(c,[(gx-282,gy+53),(gx-28,gy+6)],'dae1e4',22)
                line(c,[(gx-70,gy+13),(gx+28,gy-5)],'34293b',30)
                oval(c,gx,gy,20,19,'885e48',3)
    if n==29:
        import lc_town
        f.put(1120,lambda c:lc_town.panel(c,1080,326,476*(1-.94*f.opts['opening']),598,'346263',f.opts['opening']<.85))
    if n<30:f.put(1080 if n in (23,24) else 1200,table)

WAIVE={
    'TAIL_BEHIND':{'c07_r1_01','c07_r1_02'}, # Seated legs point right, face_yaw looks left after Ben. Tail ends on the left cheek.
    # Grandma is clipped inside the phone. Rosie is airborne over the last riser for three frames.
    'FEET_OFF_FLOOR':{'c07_n3_01','c07_n6_01'},
    'SLIDE_NO_STEPS':{'c07_n6_01'}, # Rosie falls down three treads on her bottom.
    'FROZEN':{'c07_n7_03'}, # Seated Rosie holds her ground after pushing the food away.
    'HEAD_EDGE':{'c07_n12_01','c07_n9_04'}, # Deliberate inserts at plate height.
    'EDGE_CUT':{'c07_n12_01','c07_n9_04'}, # The green sleeve enters these inserts from the right.
}

def field_view(c):
    rect(c,0,0,2400,1350,'e6edf4')
    for y in (195,1150):
        for x in range(140,2280,80):
            line(c,[(x,y),(x+38,y+54)],'c3d0db',9)
            oval(c,x,y,9,10,'38495c',1)
        line(c,[(132,y),(2260,y)],'617286',8)
    for x,d in [(390,-1),(2010,1)]:
        line(c,[(x,195),(x,1150)],'d5dfe9',6)
        box(c,min(x,x+d*118),511,118,328,'778eaa',3,6)
        for i in range(12):
            y=511+i*29
            line(c,[(x,y),(x+d*118,y)],'ffffff',4)
        for i in range(6):
            a=x+d*22*i
            line(c,[(a,511),(a,839)],'ffffff',4)
        line(c,[(x,511),(x,839)],'49586c',16)
        line(c,[(x,511),(x,839)],'fffdf9',9)
    for x in (132,2260):line(c,[(x,195),(x,1150)],'536679',10)
    rect(c,0,0,1710,286,'778caa',.26)
    box(c,-40,-55,1630,204,'8c5856',7,7)
    box(c,-40,-74,1610,200,'fffdfa',10,6)
    for x in (287,528,1220):
        box(c,x,5,121,93,'7e838c',6,3)
        for j in range(5):rect(c,x+12,17+14*j,96,6,'353944')

def tracks(c):
    rect(c,0,0,2400,1350,'dce6f3')
    c.save();c.translate(0,209);c.scale(1,.836)
    rect(c,0,0,2400,307,'53607c',.23)
    rect(c,0,0,2400,192,'704e47')
    for y in (31,93,155):rect(c,0,y,2400,5,'a47867')
    box(c,1375,0,376,205,'346263',6,6)
    box(c,1330,198,468,73,'9da9bc',8,4)
    for x in (440,1950):
        box(c,x,47,201,126,'f6da9e',7,6)
        rect(c,x+96,47,9,126,'714a43')
        for i in range(5):oval(c,x+46*i,186,62,24,'fafcff',0)
    def boot(x,y,a):
        c.save();c.translate(x,y);c.rotate(a)
        for dy,col in [(5,'fffdfd'),(0,'8294ae')]:
            oval(c,0,dy-10,17,24,col,0)
            box(c,-13,dy+15,26,17,col,5,0)
        for dy in (-18,-9,0):rect(c,-11,dy,22,3,'a4b4c8')
        c.restore()
    for x in (933,1180):
        for i in range(6):boot(x+(-1)**i*28,1370-i*89,.07*(-1)**i)
    for i in range(8):boot(1190+52*i+25*(-1)**i,833-77*i,.62)
    oval(c,994,906,146,78,'8496af',0,.41)
    for d in (-1,1):
        oval(c,933+d*50,823,32,49,'f9f7ec',5)
        oval(c,933+d*114,834,34,73,'2257ac',5)
    oval(c,933,853,101,68,'245abb',5)
    oval(c,933,807,88,79,'402c29',5)
    for i in range(6):oval(c,870+i*24,758+8*sin(i),22,24,'402c29',0)
    line(c,[(890,807),(916,780),(943,777)],'69433a',9)
    c.restore()
