"""Seven to eight. The truth on live television."""
from filmkit import core
from math import sin,cos
import lc_kit as q
from lc_kit import Frame,T,C,K,M,A,ramp,box,oval,line,rect,grad
S='lc_stadium'
B,V,R='BEN','VANCE','ROSIE'
CUTS=[]
AIR={'c10_19'}
def sequence(lid,start,cameras,*words):
    beats=[]
    for i,cam in enumerate(cameras):
        n=start+i
        name=f'c10_{n}'
        globals()[name]=lambda s,n=n:stage(s,n)
        key={8:'lc_station',10:'lc_home:night',21:'lc_kitchen+snow',22:'lc_gate+snow'}.get(n,S)
        beats.append(q.cut(key,name,cam,'close' if n in (14,27,33,45,48) else 'medium',
                           n in (27,45,48),push=True))
    CUTS.append(('c10_'+lid,beats,[(w,(i+1)/len(beats),-.54 if lid=='n8' and i==0 else 0) for i,w in enumerate(words)]))
face=(1170,624,2.85)
sequence('n1',1,[(1200,280,2.05),(1200,705,1.01),(600,85,2.78),q.LENSES['BOWL'],(806,898,2.36)],'forty','there are','the pot\'s',"it's got")
sequence('n2',6,['screen',(1200,465,1.12),(1180,615,.85)],"it's seven",'at eight')
sequence('n3',9,[face,q.INSERT,q.LENSES['MOP'],(480,645,2.98)],'million','and you','old')
sequence('b1',13,[(1390,741,1.68),face],'mrs')
sequence('n4',15,['wide',(1295,854,1.57),(1225,620,2.92),(1360,1040,3.4)],'the headmaster','in the last','drops')
sequence('n5',19,[(748,691,1.05),(1080,820,1.42),(510,487,1.7),(946,830,.99),face,(1350,710,1.96)],'you stir','you think','you think','come on','then')
sequence('n6',25,[(1510,710,3.28),(1510,761,2.33)],'face')
sequence('r1',27,[(1510,680,3.21)])
sequence('n7',28,[q.INSERT,face,(1400,678,2.13)],'onions','vicky')
sequence('v1',31,['wide',(740,977,2.48),(1647,601,2.91)],'two thousand','nobody')
sequence('n8',34,[(1200,834,1.56),(1200,819,1.55),'wide',(1200,606,2.97),face],"they'd clap","they'd go",'you look','and then')
sequence('n9',39,[(1090,924,1.24),(1260,924,1.24),(1350,851,1.57),(1200,834,1.4)],'miss','dex','mr')
sequence('n10',43,[(1310,919,5.68),(1220,666,2.38)],'your')
sequence('b2',45,[(1310,599,2.54)])
sequence('n11',46,[(1150,610,2.72),'wide'],"it's the heaviest")
sequence('b3',48,[(1310,600,2.52)])

def cue(s,word):
    return next(a for a,b,w in s.shot.line['words'] if w.lower().strip(".,!?")==word)-s.shot.line['t0']

def cartons(c):
    for x,y in [(420,915),(780,915),(602,738)]:
        box(c,x,y,356,177,'cb935e',6,6)
        rect(c,x+154,y,48,177,'ebc99a')
        box(c,x+29,y+49,298,76,'fff4ce',4)
        T.text(c,x+178,y+87,'2,000 CANS' if y<900 else 'TOMATO SOUP',258,38)

def presenter(c,t,x,y,scale):
    M.draw(c,'idle',V,x,y,t,-1,scale,over=dict(emo='smile',mouth=.35+.31*sin(22*t)))

def transmission(c,t):
    grad(c,-600,-340,1200,680,'704134','251833')
    for x,y,k in [(0,-28,1),(-346,173,.34),(346,173,.37)]:
        c.save();c.translate(x,y);c.scale(k,k)
        box(c,-358,-209,716,418,'141325',22,8)
        c.rectangle(-340,-190,680,380);c.clip()
        grad(c,-340,-190,680,380,'492756','d77842')
        presenter(c,t,66,459,1.33)
        box(c,-316,-160,115,50,'cb2934',5)
        T.text(c,-258,-135,'LIVE',92,34,'ffffff')
        box(c,-323,31,273,66,'2c2038',12)
        T.text(c,-187,64,'3,000,000',235,47,'ffffff')
        c.restore()

def microphone(f,n):
    s,t=f.s,f.t
    lift=ramp(t,cue(s,'sad')-.25,cue(s,'sad')+.26) if n==45 else float(n>45)
    shake=(1-ramp(t,cue(s,'best')-.3,cue(s,'best'))) if n==45 else float(n<45)
    x=1310+7*sin(t*33)*shake
    y=921+4*cos(t*33)*shake-100*ramp(t,0,1)*int(n==44)-100*int(n>=45)+17*int(n>=46)
    def paint(c):
        mood='sad' if n<=44 else ('focused' if n==45 and t<cue(s,'best') else 'holding')
        p=C.pose(B,t,1,mood,'kitchen')
        p.update(look=(0,1-1.25*lift),face_yaw=.02,tilt=.087*(1-lift),blink=max(0,1-abs(t-.42)*7) if n==44 else 0)
        p.update(s._face(B,{})(p))
        k=s.scale(1170)
        p=A.touch(p,B,1200,1170,k,r=(x,y))
        r=K.draw(c,B,1200,1170,p,t,k)
        a,b=r['hands']['r']
        if n<=44:
            line(c,[(1350,1170),(1350,951),(1310,951)],'23233a',13)
            oval(c,1350,1169,64,9,'252230')
        T.prop(c,'mic',a,b,k*1.32,angle=-.48)
        M._hands(c,dict(who=B,r=r))
        if n==43:q.finger(c,a+8+295*ramp(t,.38,1.1),b-17,.05,sleeve='216554',s=.55)
        return r
    f.actor(B,1170,paint)

def stage(s,n):
    t=s.u
    with Frame(s,set_live=n not in (10,28)) as f:
        if f.key==S:f.opts.update(view='mic',mic=False,screen='19:00' if n<33 else '19:40')
        if n in (1,2,3,6):
            if n==3:f.opts.update(rope=.12+.25*t/s.length)
            def board(c):
                if n==2:return
                if n==6:
                    k=ramp(t,1.72,2)
                    T.text(c,1200,199,'1 DAY' if k<.5 else '0 DAYS',480,132,'ffd971')
                    rect(c,920,197,560,6,'1a182d')
                else:
                    T.text(c,1200,148,'SUNDAY',426,68,'ffda84')
                    T.text(c,1200,244,'20 DEC',440,98,'ffffff')
            f.feed(board)
            if n==2:
                def gate(c):
                    rect(c,-50,845,2500,530,'bdcce3')
                    box(c,167,226,1100,688,'364462',21,9)
                    grad(c,213,373,1009,544,'293455','8293a5')
                    for x in (210,675,1170):
                        box(c,x,351,62,581,'657087',6,6)
                    T.text(c,700,298,'GATE  4',590,101,'fff1bf')
                    box(c,143,213,1138,36,'edf9ff',17,3)
                    for j in range(7):
                        oval(c,1180+146*j,973+48*(j%3),135,12,'899cb8',0,.5,False)
                f.put(2,gate)
                for i in range(12):
                    row=i//4
                    x=240+463*(i%4)+row*87
                    y=1090+row*90+26*sin(i*8)
                    f.walk(C.CROWD[i],(x,y),(x+1900,y),t0=-i*.026,
                           over=dict(_outfit=dict(costume='puffer',scarf=('e7ac40','963c42','ece0ce','5f9d70')[i%4])))
        elif n==4:q.BOWL(f)
        elif n in (5,19):
            f.opts.update(view='pitch',screen='' if n==19 else '19:00')
            if n==19:
                f.on(B,'climb',(615,1031),rate=.62)
        elif n in (7,9):f.on(V,d=-1,emo='smile',over=dict(mouth=.35+.31*sin(22*t)))
        elif n==8:f.opts.update(clock='20:00')
        elif n==10:q.insert(f,transmission)
        elif n in (11,12):
            k=s.scale(1170)
            x,p,_=A.Walk(B,237,480,k,.03).at(t+4*(n==12))
            p.update(C.wardrobe(B,'kitchen'))
            p.update(look=(.55,ramp(t,0,.67) if n==12 else 0),emo='holding' if n==12 else 'neutral')
            f.actor(B,1170,lambda c:T.carry(c,B,'mop',x,1170,t,1,k,p=p))
        elif n in (13,14,30,33):
            f.on(B,emo='holding',over=dict(look=(.5,0),mouth=core.speaking(s.shot,s.t) if n<15 else 0))
            f.on(V,at='right',d=-1,emo='smile',over=dict(tilt=-.07*ramp(t),mouth=core.speaking(s.shot,s.t) if n==33 else 0))
            if n<15:
                f.opts.update(mic=True)
                f.put(1160,lambda c:T.prop(c,'mop',946,932))
        elif n in (15,16):
            f.opts.update(view='row9',free=range(7))
            for i in range(7):
                who='HEADMASTER' if i==3 else C.CROWD[i]
                if i==3 and n==16:f.seat(who,'s3','sit_down',t=max(0,t-.27),emo='sad')
                elif i!=3 and n==15:s.rise(who,'s'+str(i),(180+i*340,1150),t0=.65+.09*i)
                else:f.on(who,at=(180+i*340,1150),emo='sad')
        elif n in (17,18):
            f.opts.update(view='row30',free=(3,4))
            f.on('GRUBB',over=dict(shades=n==17))
            if n==18:
                def fall(c):
                    y=927+207*ramp(t,0,.59)
                    line(c,[(1310,y),(1400,y)],'322435',9)
                    for x in (1316,1394):oval(c,x,y,35,26,'222033',5)
                f.put(1190,fall)
        elif n==20:q.OAR(f)
        elif n==21:
            f.opts.update(steam=True,crowd=False)
            def first(c):
                x,y=301+46*sin(t*2),267+121*t
                for j in range(6):
                    a=j*1.047+t
                    line(c,[(x,y),(x+25*cos(a),y+25*sin(a))],'ffffff',6)
            f.put(1300,first)
        elif n==22:
            for i,who in enumerate(C.CROWD[:6]):
                f.walk(who,(90+178*i,1102),(1360,1102+28*(i%2)),t0=.23,over=dict(tilt=-.09,look=(1,-.3)))
        elif n==23:
            f.on(B,emo='smile' if t<.86 else 'holding',over=dict(look=(0,1)))
            f.put(1250,lambda c:T.steam(c,1020,835,'sad',1,t,scale=1.6))
        elif n==24:
            f.carry(B,'spoon',emo='holding',angle=.14)
            f.on(R,at=(1510,1170),d=-1,emo='smile')
        elif n in (25,26):
            f.taste(R,'sad',(1510,1170),-1,start=s.shot.line['t0']-s.shot.start/30,before='smile')
        elif n==27:f.on(R,at=(1510,1170),d=-1,emo='cry')
        elif n==28:
            def broth(c,t):
                grad(c,-627,-370,1254,740,'536177','adb8b7')
                box(c,-501,-260,1002,539,'7e4b34',49,8)
                box(c,-501,-278,1002,539,'d49455',49,6)
                for i in range(14):
                    line(c,[(-451,-232+i*34),(453,-232+i*34)],'ac7144',3,.56)
                oval(c,-193,18,144,111,'ac7041',0)
                oval(c,-193,-4,138,108,'cd94ad',6)
                for i in range(5):
                    oval(c,-135,0,84-i*14,104-i*18,'fae8dc',4)
                q.finger(c,-230,-40,3.26,s=1.53)
                for i in range(3):
                    x=49+105*i
                    oval(c,x,119,61,33,'b77848',0)
                    for k in range(3):
                        oval(c,x,111,58-16*k,33-9*k,'ffefd6',3)
                y=-135+175*abs(sin(5*t))
                q.poly(c,[(-145,y-38),(208,y-38),(208,y+49),(15,y+49),(-145,y+4)],'d7e2e5',6)
                line(c,[(8,y+38),(193,y+38)],'ffffeb',6)
                box(c,202,y-44,254,56,'362638',12,5)
                q.finger(c,222,y-12,-.15,s=1.04)
                fall=ramp(t,.73,1.38)
                if fall:
                    oval(c,-28,-353+527*fall,13+21*fall**9,23-8*fall**9,'99deef',3,.9)
                    oval(c,-33,-362+527*fall,7,4,'ffffff',0)
            q.insert(f,broth)
        elif n in (29,38):
            up=ramp(t,cue(s,'up')-s.shot.start/30+s.shot.line['t0']-.55,cue(s,'up')-s.shot.start/30+s.shot.line['t0']) if n==38 else 0
            f.on(B,emo='holding',over=dict(look=(0,1-1.3*up),tilt=.1*(1-up)))
        elif n in (31,32,36,37):
            f.opts.update(view='door')
            f.put(1095,cartons)
            if n==37:f.on(B,emo='numb',over=dict(look=(0,1),tilt=.1))
            if n==36:
                for i in range(5):
                    f.walk(C.CROWD[i],(300+i*314,1160),(2200,1160+67*(i%2)),t0=0,
                           over=dict(_outfit=dict(costume='puffer',scarf=('c74545','ecc875','ab7d93')[i%3])))
        elif n in (34,35):
            f.opts.update(view='row9',free=(2,3,4),spoons=.45)
            f.put(1200,lambda c:box(c,648,1022,1104,55,'84573d',6,5))
            for i in range(2,5):
                who=C.CROWD[i]
                if n==34:f.taste(who,'ordinary',seat=f's{i}',start=.16*(i-2))
                else:
                    dx=.023+.088*abs(sin(9*t+i))
                    f.seat(who,f's{i}',over=dict(reach={'l':(-dx,-.52),'r':(dx,-.52)}))
                def bowl(c,x=180+i*340):
                    oval(c,x,1032,85,24,'ded5be',5)
                    oval(c,x,1025,78,16,'c43822' if n==34 else 'fffbe9',3)
                    if n==34:T.steam(c,x,1018,'ordinary',.84,t,scale=.7)
                f.put(1210,bowl)
        elif 39<=n<=42:
            who=['GUS','BELL','DEX','CRUMB'][n-39]
            f.opts.update(view='row30' if n in (40,42) else 'row9',free={39:(1,2,3,4),40:(2,3,4,5),41:(3,4),42:(1,2,3,4,5)}[n])
            if n in (39,40):
                f.seat(C.CROWD[4 if n==39 else 5],'s2',emo='neutral',over=dict(mouth=0))
                f.seat(C.CROWD[2 if n==39 else 0],'s4',emo='neutral',over=dict(mouth=0))
            def lap(c,r):
                if n in (39,42):
                    a,b=r['hands']['r']
                    T.prop(c,'bag' if n==39 else 'folder',a,b if n==39 else b-41,1.75)
                    M._hands(c,dict(who=who,r=r))
            f.seat(who,'s3',after=lap,emo='neutral',over=dict(mouth=0,tilt=.07*ramp(t,.52,1.96),reach={'l':(-.129,-.38),'r':(.065,-.416+.032*ramp(t,.44,1.53))}))
        elif n>=43:
            if n in (44,45,46,48):
                def soft(c):
                    # Defocused seating tiers curve down toward the pitch.
                    grad(c,340,0,1760,1310,'171a37','406261')
                    for row in range(4):
                        y=233+row*151
                        points=[(x,y-.00016*(x-1200)**2) for x in range(350,2100,25)]
                        line(c,points,'0d1026',45,.48)
                        line(c,points,'bc93a7',9,.33)
                        for j in range(62):
                            x=435+25*j+12*sin(j*4+row)
                            h=y+59+31*sin(14*j+row)-.00016*(x-1200)**2
                            col=('ffebbb','ed9474','b0c7f1','ceaa76')[j%4]
                            for r,a in [(27,.08),(19,.13),(13,.23)]:
                                oval(c,x,h,r,r,col,0,a,False)
                f.put(1,soft)
            microphone(f,n)
            if n==47:
                def rim(c):
                    oval(c,1200,1585,1610,555,'beccda',8)
                    oval(c,1200,1610,1610,544,'b3663a',6)
                    T.steam(c,740,1140,'sad',1,t,scale=2)
                f.put(1300,rim)

# The live transmission is repeated on two foreground phone screens.
# Their bezel crops the feed, and all three pictures are of the same presenter.
WAIVE={k:{'c10_10'} for k in ('DOUBLE_DRAW','EXTRA_TWICE','HEAD_EDGE')}
# Rosie holds the pose after swallowing. Only the tear, mouth and blue breath change.
WAIVE['FROZEN']={'c10_26'}
