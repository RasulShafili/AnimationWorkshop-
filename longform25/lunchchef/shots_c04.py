"""Word-cued lunchchef unit c04."""
from math import sin,pi
import lc_kit as q
from lc_kit import Frame,cut,ramp,box,oval,line,grad,T,C,M,K,INK,INSERT as I
CUTS=[]
B,O,G,U,L,V='BEN','OMAR','GRUBB','GUS','BELL','VANCE'
X=C.CROWD
k,h,g,b,r,a,z,j='lc_kitchen','lc_cafeteria','lc_gate','lc_bus','lc_hill','lc_home','lc_town:night','lc_church'
index=0
def seq(lid,keys,views,*words):
    global index
    beats=[]
    for key,v in zip(keys,views):
        index+=1
        name='c04_'+str(index)
        globals()[name]=lambda s,n=index:draw(s,n,s.u,s.u/s.length)
        beats.append(cut(key,name,v,'close' if isinstance(v,tuple) and v[2]>2 else 'medium',lid=='g1',lock=False))
    assert len(beats)==len(words)+1
    CUTS.append(('c04_'+lid,beats,[(w,(i+1)/len(beats)) if isinstance(w,str) else w for i,w in enumerate(words)]))

def invitation(c,t):
    grad(c,-600,-350,1200,700,'995a3e','593638')
    box(c,-354,-224,708,448,'fff6dd',8,6)
    box(c,-332,-201,664,402,'fff6dd',6,4)
    for y,msg,hue in [(-125,'OUR WEDDING','953647'),(-34,'BELL  &  GUS','362038'),(60,'TUE   NOV 24','553234'),(145,'3 PM','953647')]:
        T.text(c,0,y,msg,565,61,hue)
    q.finger(c,115+480*(1-ramp(t,.1,1.25)),148,.12,sleeve='aa5445')

seq('n1',[g,h,h,h,g],[q.LENSES['SWANS'],I,'sign','wide',(740,805,1.68)],('somebody',.15,1.1),'by friday','the school','one of')
seq('n3',[h]+[g+'+line']*3,['sign','wide',(1550,780,1.12),(1993,964,2.13)],'the line','and into',"they've")
seq('n4',[r,r,a,a,r,r],['wide',(1200,797,1.15),(1160,804,1.57),I,(1200,804,1.29),'wide'],'twenty',"you've",'bake',('they eat',.65,-.44),'by four')
seq('n5',[b,g,b,'city_street',k],[(630,751,1.63),(761,798,1.59),q.LENSES['WINDOW'],(1200,807,1.94),(1075,729,2.05)],'miss bell',"they've","you're",'when you')
seq('n6',[h]*4,[(1660,830,2.73),(2120,830,2.86),I,(1890,874,1.73)],'miss bell','the wedding\'s','they')
seq('n7',[h,h,k],[(1090,740,1.26),(1200,675,1.76),(1220,737,1.62)],'the newspapers','a reporter')
seq('g1',[k],[(1410,721,1.72)])
seq('n8',[h]*5,[(990,815,1.27),I,(1650,849,2.04),(1630,805,2.89),(1630,831,2.33)],'she makes','she eats','and she laughs','then she')
seq('v1',[h,h],[(1760,817,1.54),(1840,801,1.84)],'forty')
seq('n9',[z]*3,['poster','wide','clock'],'the posters',"there's")
seq('n10',[k]*3,[(1470,703,2.99),(920,641,3.05),(1200,749,1.63)],'you look',"you're")
seq('n11',[k,z],[(1030,723,1.97),(1200,460,1.13)],'what could')

def press(f):
    for i,x in enumerate((510,860,1610)):
        f.carry(X[24+i],'mic' if i==1 else 'camera',(x,1180+i*28),1 if i<2 else -1)

def paper(c,t):
    grad(c,-600,-380,1200,760,'895239','432734')
    c.translate(0,42*(1-ramp(t,0,.6)))
    box(c,-403,-240,806,600,'fff5dc')
    T.text(c,0,-179,'THE HILL ROAD TIMES',700,64,'862d34')
    T.text(c,0,-78,'COOK WITH THE GOLDEN SPOON',742,49)
    for d in (-1,1):
        box(c,d*276-93,-21,186,53,'853f35',4,1)
        T.text(c,d*276,5,'RANK ZERO' if d==-1 else 'LAST PLACE',164,27,'fff5dc')
        for i in range(2,9):line(c,[(d*187,-8+i*33),(d*365,-8+i*33)],'876957',10)
    box(c,-161,-24,322,378,'c78459')
    T.carry(c,G,'spoon',-32,470,0,1,1.09)

def screens(c,t,tv=False):
    grad(c,-650,-380,1300,760,'58404b','baa282')
    for i in range(1 if tv else 4):
        c.save()
        if not tv:
            c.translate((i%2-.5)*437,(i//2-.5)*246+(430*(1-ramp(t,.3,1.1)) if i==3 else 0))
            c.scale(.49,.49)
        box(c,-425,-233,850,466,'281f31',30)
        box(c,-403,-210,806,420,'eda866' if tv else '92caaa')
        c.rectangle(-401,-208,802,416);c.clip()
        for l in range(3 if tv else 1):
            for m in range(6):
                M.draw(c,'wave' if tv else 'walk',X[m+6*l],-345+m*136+(0 if tv else 195*t-160),157+l*141,t+.15*m if tv else t*195/(K.height(X[m],.71)*M.pose("walk",1,1,X[m])["travel"])+.15*m,1,.71,travel=False)
        oval(c,344,-159,16,16,'e43126')
        T.text(c,254,-159,'LIVE' if tv else 'REC',105,36,'ffffff')
        c.restore()

def pot(c,t,kind):
    box(c,762,926,801,280,'aaa09b',9)
    box(c,1024,853,309,164,'768896',31,6)
    oval(c,1179,856,154,31,'ded3aa',5)
    T.steam(c,1190,842,kind,1,t,scale=1.45)

def passenger(c,x,d,t):
    w=K.extra(83,'adult','m') if d==1 else K.extra(22,'teen','f')
    hand='r'
    rig=M.draw(c,'sit',w,seat=(x,-83),scale=204/K.PPM,d=d,t=t,
               over={'reach':{hand:(.19 if d==1 else -.115,-.45 if d==1 else -.354)},'emo':'happy' if d==1 else 'neutral'})
    gx,gy=rig['hands'][hand]
    if d==1:T.prop(c,'tray',gx,gy-9,1.07,contents='pie')
    else:
        box(c,gx-22,gy-49,89,48,'fff6cd',5,3)
        T.text(c,gx+22,gy-26,'1999',80,30,'983835')
    T.grip(c,w,rig,gx,gy,d)

def draw(s,n,t,p):
    with Frame(s,set_live=n not in (2,13,23,26,30)) as f:
        if n in (3,6,20,21,22,24,27,28,31,32,33,34,35,39,40,41,42):f.opts.update(crowd=False)
        if n==1:
            for i,w in enumerate(X[:6]):
                speed=118/(K.height(w,s.scale(1110))*M.pose('walk',1,1,w)['travel'])
                f.on(w,'walk',(120+211*i,1110),speed=speed,travel=True,over={'look':(1,-.3),'tilt':-.09})
            def rec(c):
                for x in (280,1880):
                    for y in (400,1230):line(c,[(x,y+(-73 if y>500 else 73)),(x,y),(x+(90 if x<500 else -90),y)],'ffffff',11)
                oval(c,418,475,26,26,'ef3936')
            f.put(1600,rec)
        elif n==2:q.insert(f,screens)
        elif n in (3,6):
            q.HATCH(f)
            f.opts['server']=lambda c,t:M.draw(c,'idle',G,1200,716,t,1,295/K.PPM)
            def strip(c):
                c.save();c.rectangle(840,172,720,86);c.clip()
                y=214+95*ramp(p,.08,.41)
                for i,num in enumerate(('600' if n==3 else '900','900' if n==3 else '2,000')):
                    box(c,853,y-95*i-46,694,92,'fff2d9',3,1)
                    T.text(c,1200,y-95*i,num,501,72,'a53228')
                c.restore()
            f.put(919,strip)
        elif n in (4,5):
            f.on('POLICEMAN',at='center',over={'look':(sin(4*t),0),'motion_yaw':-1.1 if n==5 else -.25})
            if n==5:
                for i,x in enumerate((205,462,998,1290)):f.on(X[i],at=(x,955),d=-1)
        elif n<=9:f.opts.update(advance=0,passengers=passenger)
        elif n==10:q.HEDGE(f)
        elif n in (11,14,15):
            if n==15:f.opts.update(height=1-ramp(t,0,.72))
            for i,w in enumerate(('NEIGHBOR1','NEIGHBOR2')):
                at=['center','right'][i];d=1-2*i
                if n==11:f.carry(w,['shears','rake'][i],at,d)
                elif n==14:f.taste(w,'joy',at,d,start=-.44,kind='pie')
                else:f.on(w,'wave',at,d,emo='laugh')
        elif n==12:
            s.pair('handshake',(B,'ROSIE'),(1170,1180),over={B:{'emo':'hurt'},'ROSIE':{'emo':'laugh'}})
        elif n==13:
            def pie(c,t):
                grad(c,-600,-350,1200,700,'502835','f89745')
                box(c,-434,-164,868,371,'422737',25,10)
                for y in (38,85,132):line(c,[(-405,y),(405,y)],'bb7152',12)
                T.dish(c,'pie',0,186-79*ramp(t),'joy',t,4.8-1.43*ramp(t))
            q.insert(f,pie)
        elif n==16:
            f.opts.update(distance=460*t)
            f.seat(U,'driver',emo='proud',over={'reach':{'l':(-.195,-.42),'r':(.195,-.42)}})
        elif n==17:
            f.carry(L,'music')
            for i in range(3):f.on(X[12+i],at=(1010+i*226,1030),d=-1)
        elif n==18:
            f.opts.update(view='outside',riders=(U,),state='normal',distance=0)
            f.on(L,at=(1780,1080),d=-1,emo='hurt' if t<1 else 'laugh',over={'look':(-1,0)})
        elif n==19:
            f.on(B,at=(970,1110),emo='holding',over={'look':(1,.18),'tilt':-.06})
            f.carry(X[3],'tray',(1420,1110),-1,'proud',contents='pie')
        elif n in (20,39,40,41,42):
            if n in (39,40,41):f.on(G,at=(1470,1060),d=-1,emo='surprise' if n==39 else 'holding',over={'look':(-1,ramp(t)),'tilt':-.09*ramp(t)})
            f.on(B,at=(920,1060),emo='surprise' if n<42 and n!=20 else 'laugh',over={'look':(1,ramp(t)),'reach':{'r':(.215,-.53+.05*sin(t*6))}})
            def cook(c):
                pot(c,t,'love' if n==20 else 'joy')
                x,y=s.rigs[B]['hands']['r']
                if n in (20,41):
                    q.stroke(c,[(x-16,y-17),(x+96+22*sin(t*6),852)],'b35a2d',12)
                    oval(c,x,y,15,15,'ffd2ae',3)
                if n==42:
                    c.save();c.translate(1179,845)
                    c.rotate(.064*sin(14*t)*(1-ramp(p,.54,.84)))
                    oval(c,0,0,158,26,'bbcace',6)
                    box(c,-30,-39,60,20,INK,8)
                    c.restore()
            f.put(1400,cook)
        elif n in (21,22,24,31,32,33,34,35):
            for dx in ([1805,2010] if n<24 else [1805] if n>=31 else []):
                f.put(600,lambda c,x=dx:T.steam(c,x,941,'love' if n<24 else 'joy',1,t,scale=1.3))
            for i,w in enumerate((U,L) if n<=24 else (V,)):
                seat=['left','right'][i]
                if n==21 and i==1:f.seat(w,seat,'table',eat=False)
                elif n in (21,22,31):f.taste(w,'love' if n<=22 else 'joy',seat=seat,kind='custard' if n<=22 else 'soup',start=(i-(n-21))*1.61-.26 if n<=22 else -.2)
                else:
                    over={'look':(1-2*i,.8*sin(t*4) if n==33 else 0),'motion_yaw':.31*(1-2*i),'tilt':.12*sin(t*(8 if n==32 else 3)) if n>31 else 0}
                    if n>=32:over.update(reach={'r':(.23,-.463-.032*sin(5*t)),'l':(.085,-.34)})
                    if n>=34:
                        from filmkit import core
                        over['mouth']=core.speaking(s.shot,s.t)
                    f.seat(w,seat,'table',eat=False,emo='laugh' if n in (24,32) else 'proud',over=over)
            if n>=32:
                def spoon(c):
                    rig=s.rigs[V]
                    x,y=rig['hands']['r']
                    tip=(x+58,y-61)
                    line(c,[(x,y),tip],INK,8)
                    line(c,[(x,y),tip],'eef4fa',4)
                    oval(c,*tip,15,7,'dae3ea',2)
                    T.grip(c,V,rig,x,y,1)
                f.put(1460,spoon)
            def tabletop(c):
                if n==24:
                    box(c,1747,942,304,74,'fff2d8',6)
                    T.text(c,1899,980,'NOV 24   •   3 PM',281,30)
                elif n>=34:
                    box(c,1830,906,353,121,'fff7db')
                    oval(c,2007,965,149,53,'cfdbc6')
                    T.text(c,2007,941,'DEC 20',215,32)
                    T.text(c,2007,984,'40,000 SEATS',258,34)
                else:
                    T.food(c,'custard' if n<25 else 'soup',1805,968,1.3)
                    if n<25:T.food(c,'custard',2010,968,1.3)
            f.put(1450,tabletop)
        elif n==23:q.insert(f,invitation)
        elif n==25:
            f.on(G,at=(1190,1085),d=-1,over={'look':(-1,.3)});press(f)
        elif n==26:q.insert(f,paper)
        elif n in (27,28):
            f.carry(X[25],'mic',(1062,1060))
            f.on(G,at=(1380,1060),d=-1,over={'reach':{'l':(-.21,-.48+.07*sin(t*3))}})
            if n==28:
                def oven(c):
                    box(c,1570,614,535,508,'787680',16,9)
                    box(c,1593,693,475,308,'492737',20,6)
                    for i in range(4):oval(c,1629+i*123,656,20,20,'eeae55')
                    box(c,1277,893,751,37,'615862',9,5)
                    box(c,1292,926,50,187,'77727b',6,5)
                    x=1450+355*(ramp(p,.07,.35)-ramp(p,.64,.91))
                    box(c,x-157,871,314,26,'c0c8cd',9,4)
                    T.food(c,'pie',x,875,1.76)
                f.put(1340,oven)
        elif n==29:
            f.walk(V,(505,1140),(1230,1140),emo='proud',t0=0);f.carry(X[24],'camera',(1580,1180),-1)
        elif n==30:q.insert(f,lambda c,t:screens(c,t,True))
        else:f.opts.update(posters=1 if n==36 else 2,flip=1,curl=.5+.5*sin(3*t))


# Filmkit locks an entire dialogue line to one shot. Split this speech at
# "Forty" and use the same aligned reveal and speaking clock across both.
def overlay(c,shot,u,t,camera):
    if shot.action not in ('c04_34','c04_35'):return
    from filmkit import core
    import camera as CM, ifnlib as I
    visible,_=core._aligned_visible(shot.line,t)
    i=0 if shot.action=='c04_34' else 6
    words=shot.line['text'].split()
    text=' '.join(words[:6] if not i else words[6:])
    px,py=CM.world_to_screen(camera,1750,804)
    if visible>i:I.bubble(c,text,visible-i,min(1500,px+432),max(210,py-217),(px,py),u*30,54,660)

# Phone mosaic repeats one recording. The TV and phone actors occupy
# screen coordinates, not the cafeteria floor. Gate queue starts inside
# school beyond the pavement polygon. Distant diners have no police cap,
# badge, backpack or cook net despite matching a top and hair combination.
WAIVE={'EXTRA_TWICE':{'c04_2'},'FEET_OFF_FLOOR':{'c04_2','c04_7','c04_30'},
       'LOOKALIKE':{'c04_4','c04_25'},
       'FROZEN':{'c04_26'}} # Grubb is printed on the newspaper.

def move(camera,shot,u):
    if shot.action in ('c04_32','c04_35','c04_41'):
        # Keep the spoon bowl, plan and both cooks inside the push.
        x={'c04_32':1695,'c04_35':1840,'c04_41':1200}[shot.action]
        return dict(camera,cx=x,z=shot.camera[2]*(1+.021*u))
    if shot.action=='c04_26':
        return dict(camera,cx=1200,z=1.76*(1+.025*u))
    return camera
