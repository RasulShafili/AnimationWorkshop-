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
seq('n1',F,['wide',(1850,424,1.64),(1200,1080,2.15)],'it ended','nobody')
seq('n2',['lc_field+snow','lc_field+aerial'],[(1200,810,1.6),'wide'],'in the morning')
seq('n3',H,[I,(1120,717,2.49)],'he looks')
seq('n4',H,[(1750,895,1.62),(1620,752,2.5)],'she stands')
seq('n6',S,[(1310,722,1.25),(1510,890,1.45)],'you look')
seq('r1',S,[(1350,813,3.5),(1260,863,2.45)],'then')
seq('n7','lc_home:night',[(1740,791,1.39),(1880,790,1.94),(1980,736,2.53)],'she pushes',"she'd")
seq('n8',['lc_town:night',A,A],['clock','wide',(1306,242,1.57)],'tonight',"there's a sign")
seq('n9',A,[(1200,742,1.61),(1630,661,3.2),(1256,711,1.58),(1350,807,3.28)],'omar','he knows how','so he')
seq('n10',A,[(1630,671,3.15)])
seq('n11',A,[(1530,690,2.5)])
seq('o1',A,[(1630,645,3.49)])
seq('b1',A,[(882,650,3.56)])
seq('o2',A,[(1260,710,1.61)])
seq('n12',A,[(1510,865,3.3),(1260,771,1.54),(917,1090,2.31),(1250,1030,1.94)],'and he','you look',"there's only")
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
        ink.bubble(c,s.shot.line['text'],visible,-(radius*z+321),-119,(-.92*radius*z,.57*radius*z),
                   (s.t-s.shot.line['t0'])*30,40,475)
        c.restore()
    return show

def draw(s,n,t,u):
    dinner=n==16
    if n>=16:n-=1
    with Frame(s) as f:
        if 6<=n<=9:f.opts.update(crowd=False)
        if n<=3:
            for i,(x,y) in enumerate([(350,990),(765,952),(1020,1130),(1380,1130),(1690,988),(2010,1050)]):
                f.on(C.CROWD[i],at=(x,y),d=1 if i<3 else -1,emo='numb')
            def ball(c):
                oval(c,1200,1127,61,10,'576362',0)
                oval(c,1200,1082,45,45,'fffdf1',4)
                for x,y in [(0,0),(31,-18),(-33,-13),(8,34)]:oval(c,1200+x,1082+y,10,9,'312c39',0)
            f.put(1134,ball)
            if n==2:
                def watch(c):
                    line(c,[(1410,0),(1510,880)],'393140',127)
                    oval(c,1460,448,146,146,'c3c8cf',8)
                    oval(c,1460,448,125,125,'302c38',4)
                    T.text(c,1460,445,'90:00',202,71,'ffdd92')
                f.put(1500,watch)
        elif n==4:
            f.on(B,emo='numb',over=dict(look=(0,1)))
            f.opts.update(drifts=['center'],depth=ramp(t,0,3),flakes=195)
        elif n==5:pass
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
            f.on(R,'fall_back' if n==10 else 'sit_floor',(837+174*a,827+78*a-29*sin(pi*(a%1))),t=a*.37 if n==10 else t,travel=False,emo='surprise' if n==10 else 'hurt' if n==12 else 'holding',over=rosie(s,n,u),after=speech(s,n) if n>=12 else None)
            if n==10:f.on(B,at='watch',d=-1,emo='numb')
            if n==11:f.walk(B,'watch',(480,1180),t0=cue(s,'step')-.45,emo='numb')
        elif n<=15:
            f.opts['table']=True
            f.seat(B,'left',emo='numb',over=dict(look=(.6,.7)))
            f.seat(R,'right',emo='furious' if n==15 else 'hurt',d=-1,over=dict(look=(-.72,.42)))
            x=1720+260*ramp(u,.2,.86) if n==14 else 1980-201*(1 if dinner else ramp(t,.15,1))
            def serve(c):
                T.food(c,'cold_soup',x,963,1.62)
                if not dinner and (n==15 or u<.58):
                    start=(1935,829) if n==15 else (1551,830)
                    end=(x+78 if n==15 else x-78,946)
                    for col,w in [('36313c',40),('de689b' if n==15 else '2661ba',33)]:line(c,[start,((start[0]+end[0])/2,923),end],col,w)
                    oval(c,*end,20,18,'f4c29c',3)
            f.put(1210,serve)
        elif n==16:f.opts.update(flip=ramp(u,0,.37))
        else:party(f,n,t,u)
def party(f,n,t,u):
    f.opts.update(party=True,prints=1)
    for i in range(3 if n in (17,19,21,26,27,29,30) else 0):f.on(C.CROWD[i+8],at=(150+219*i,1020+71*(i%2)),emo='numb')
    if n==18:
        # Tight banner insert. Keep the top of the party below the lens.
        return
    f.on(B,emo='numb',over=dict(look=(0,1) if n>=26 else (.8,.15)))
    if n in (23,24):
        elapsed=f.s.t-f.s.shot.line['t0']
        if elapsed<1.48:
            f.taste(O,'nothing','omar',-1,start=t-elapsed+.24,kind='slice',before='neutral')
        else:
            f.on(O,at='omar',d=-1,emo='happy' if n==23 else 'holding',over=dict(look=(-.9,.8*(1-ramp(elapsed,2,4))),blink=1 if n==23 else 0))
    elif n==29:
        w=q.A.Walk(O,1630,1314,f.s.scale(1100),.3,'sad_walk')
        x,p,moving=w.at(t)
        a=(1630-x)/316
        f.opts.update(opening=ramp(t,0,.6)*(1-ramp(u,.76,.98)),prints=1+6*a)
        y=1100-168*a
        p.update(C.wardrobe(O,f.version(O)),emo='holding')
        f.actor(O,y,lambda c:M.draw(c,'sad_walk' if moving else 'idle',O,x,y,t,-1,f.s.scale(y),p=p,travel=False))
    elif n<29:
        f.on(O,at='omar',d=-1,emo='holding' if n>=25 else 'happy' if n==20 and t>.42 else 'neutral',over=dict(reach={'l':(-.24,-.612+.155*ramp(t,.35,1.32) if n==22 else -.433),'r':(.14,-.35)} if n in (21,22,25,26,27,28) else M._hands_side(-1),look=(-.7,.5 if n in (19,22,28) else 0)))
    else:f.opts['prints']=7
    def table(c):
        for x in (1060,1500):box(c,x,904,27,202,'724943',3,3)
        box(c,1010,871,575,60,'b78661',9,4)
        T.food(c,'cake',1160,888,2.5,n>=23)
        if n>=22:
            a=ramp(t,.35,1.32)
            x=1480-24*(a if n==27 else int(n>27))
            y=889-(21*(1-a) if n==28 else 21 if 23<=n<=27 else 0)
            if n>22 or a>.48:T.food(c,'slice',x,y,1.35,n>=24)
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
    if n<30:f.put(1200,table)

WAIVE={
    'TAIL_BEHIND':{'c07_r1_01','c07_r1_02'}, # Seated legs point right, face_yaw looks left after Ben. Tail ends on the left cheek.
    # Grandma is clipped inside the phone. Rosie is airborne over the last riser for three frames.
    'FEET_OFF_FLOOR':{'c07_n3_01','c07_n6_01'},
    'SLIDE_NO_STEPS':{'c07_n6_01'}, # Rosie falls down three treads on her bottom.
    'FROZEN':{'c07_n7_03'}, # Seated Rosie holds her ground after pushing the food away.
    'HEAD_EDGE':{'c07_n12_01','c07_n9_04'}, # Deliberate inserts at plate height.
    'EDGE_CUT':{'c07_n12_01','c07_n9_04'}, # The green sleeve enters these inserts from the right.
}
