"""The second video. A rehearsed smile buys a real one."""
import math
import mn_kit as q
from mn_kit import Frame, ramp, oval, line, box, text, local

CUTS, WAIVE, AIR, NEW_TIME = [], {}, set(), set()
B,O='BEN','OMAR'
K,D='mn_kitchen:day','mn_kitchen:dusk'
V,L,R='mn_phone:day+whisper','mn_phone:day+list','mn_phone:day+roof'
P='mn_porch:day+out31'
wide=(1200,675,.8)

def seq(lid,start,draw,views,*words):
    beats=[]
    for i,(key,cam) in enumerate(views):
        j=start+i
        name='mb'+str(j)
        globals()[name]=lambda s,j=j:draw(s,j,s.u,s.u/s.length)
        beats.append(q.cut(key,name,cam,dlg=j==106,roll=j==85))
    CUTS.append(('c04_'+lid,beats,[(word,(i+1)/len(views),-.58 if word=='and he' else 0) for i,word in enumerate(words)]))

def video(s,j,t,u):
    turn=math.sin(math.pi*ramp(u,.02,.93)) if j==86 else 0
    grin=ramp(u,.24,.77) if j==93 else 0
    with Frame(s,progress=.12+.6*(j-86+u)/8,
               over=dict(emo='happy' if grin>.58 else 'neutral',blink=grin*.69,
                         motion_yaw=-.56*turn,look=(-turn,0),
                         mouth=.08+.19*abs(math.sin(13*t))+.5*grin,
                         **(dict(reach={'l':(-.03,-.40),'r':(.137,-.30)},elbows={'l':(-.055,-.50)},arms_front=False,arms_back=True) if j==88 else {}))) as f:
        def art(c):
            if j==87:q.point(c,1200,951-95*ramp(u,.08,.43),4.1,angle=-.18)
            if j==88:
                y=112*ramp(u,.1,.55)                         # his own arm holds the picture up to the camera
                with local(c,610,797-y,2.7,-.09):
                    q.photo(c,0,0,1.15)
                wx,wy=893,968-y                               # upper arm down from the shoulder, elbow, forearm up to the hand
                for w,col in ((104,q.INK),(94,'3985e4')):line(c,[(1002,1000),(1012,1165),(wx+30,wy+38)],col,w)
                with local(c,wx+12,wy+16,1,-.69):box(c,-56,-20,112,44,'2e65b6',12,5)
                q.photo_thumb(c,704,858-y,1.36,angle=-.3,show_sleeve=False)
        f.put(2100,art)

def notes(s,j,t,u):
    with Frame(s) as f:
        def paint(c):
            if j in (89,95):
                q.lists(c,selected=j==89)
                if j==95:q.swipe(c,1820-1160*ramp(u,.1,.82),956-506*math.sin(math.pi*u),3.45,angle=-.23)
            elif j==90:
                q.entry(c,1200,693,3.98)
                q.point(c,600+810*ramp(u,.12,.78),594,3.6,angle=-.46)
            elif j==91:
                z=ramp(t,f.said('drops'),f.said('drops')+.54)
                q.card(c,526+91*z,225+639*z*z,3.2,rot=z*1.1)
                if t>=f.said('say')-.15:
                    box(c,795,852,1256,223,'fff4dc',22,5)
                    text(c,1423,961,'Like on the roof.',108,q.PEN)
            else:
                box(c,180,79,2040,1192,'885043',0)
                for y in range(115,1260,166):line(c,[(180,y),(2220,y)],'6b3e35',9)
                oval(c,477,978,204,85,'473549',q.INK,6)
                line(c,[(477,977),(411,483),(650,290)],q.INK,44)
                q.poly(c,[(525,381),(649,206),(824,218),(905,381)],'fac159',6)
                n=0 if j==96 else 1+int(19*ramp(u,.03,.84))
                for i in range(n+1):
                    with local(c,1390-i*17,745-i*8,3.15,.035*math.sin(13*i)):
                        if i==n:q.entry(c,0,0,1,min(30,10+i))
                        else:box(c,-218,-143,436,286,'fff3d8',5,2)
                if j==96:
                    x=897+615*ramp(u,.02,.9)
                    # Uncover the first instruction at the moving pen tip.
                    box(c,x,555,1550-x,95,'fff3d8',0,0)
                    q.writing_hand(c,x,610+9*math.sin(t*25),3.6,angle=.44)
        f.put(2100,paint)

def kitchen_roof(c):
    # Right pane of mn_places.kitchen, clear of the centre mullion.
    c.save()
    c.rectangle(1138,164,321,450)
    c.clip()
    q.poly(c,[(1130,558),(1350,343),(1490,455),(1490,632),(1130,632)],'984c4a',4)
    line(c,[(1130,558),(1350,343),(1490,455)],'fffefd',43)
    c.restore()

def home(s,j,t,u):
    with Frame(s) as f:
        if j==99:q.LOCK(f,f.said('why')-.83)
        def held(c,r):
            x,y=r['hands']['r']
            q.phone(c,x,y-42,.82,rot=-.19)
            q.grasp(c,B,r,'r')
        def pose(p):
            x,y=s.xy('ben')
            a=q.A.touch(p,B,x,y,s.scale(y),r=(1090,681 if j not in (99,92) else 775))
            if j==99:a=q.A.touch(a,B,x,y,s.scale(y),l=(946,750))
            return dict(reach=a['reach'],look=(.83,-.94) if j==92 else (.52,.86))
        f.on(B,at='ben',over=pose,after=held,emo={85:'shock',92:'sad',94:'forced',98:'sad',99:'ashamed'}[j],
             feeling_start=f.said('know')-.48 if j==94 else 0)
        def art(c):
            if j in (85,92,94,99):
                kitchen_roof(c)
            elif j==98:
                box(c,970,600,786,430,'ffce8d',0,0)
                q.entry(c,1387,801,.87)
                with local(c,1165,905+160*ramp(u,.28,.95),1,-.045):
                    box(c,-560,-33,610,66,'3382de',22,3)
                    box(c,-24,-30,860,60,'ffd7b0',9,3)
                    q.watch(c,0,0,3.6,f.data['time'])
        f.put(1300 if j==98 else 800,art)

def first(s,j,t,u):
    (home if j in (85,92,94) else notes if j in (89,90,91) else video)(s,j,t,u)
seq('n1',85,first,[(K,(1002,661,2.53)),(V,wide),(V,(1122,625,.95))],"it's","this")
seq('b1',88,first,[(V,wide),('mn_list',wide)],'so')
seq('n2',90,first,[(L,wide),(R,wide),(K,(1140,559,1.89))],'when he drops',"don't")
seq('n3',93,first,[(V,wide),(K,(972,601,3.09))],'and')
seq('n4',95,notes,[('mn_list',wide),(L,wide),(L,wide)],'every',"you've")
seq('n5',98,home,[(K,(1340,809,3.68)),(K,(975,621,2.36))],'but')

def lie(s,j,t,u):
    with Frame(s) as f:
        if j in (101,107,108):f.put(800,kitchen_roof)
        ben=(1070,1200)
        omar=(1610,1200)
        def uneasy(p):
            # The forced mouth runs on its own clock. Eyes break contact first.
            away=ramp(u,.23,.7) if j==103 else ramp(u,.14,.68) if j==110 else 0
            if j==103:
                roof_end=s.shot.line["words"][-1][1]-s.shot.line["t0"]
                gulp=q.bell(t,roof_end,roof_end+.43)
                return dict(emo='scared',blink=0,lie_time=t,
                            look=(.92-1.84*away,.1+.84*away),
                            face_yaw=.36-.51*away,face_roll=.065*away-.1*gulp,
                            root_y=-.018*gulp)
            # Settle into the original downcast pose carried into the c05 coin cut.
            settle=ramp(u,.73,.94) if j==110 else 0
            if settle>=1:return {}
            yaw=p.get('face_yaw',p.get('motion_yaw',math.asin(q.K._theta(p)/1.1904)))
            return dict(emo='sad',look=((.92-1.84*away)*(1-settle),.1+.84*away+.06*settle),
                        face_yaw=(.36-.51*away)*(1-settle)+yaw*settle,
                        face_roll=.065*away*(1-settle),
                        blink=.08+.07*settle,root_y=0)
        def hands(who,mark,**target):
            def pose(p):
                change=dict(reach=q.A.touch(p,who,*mark,s.scale(mark[1]),**target)['reach'])
                if j==103 and who==B:change.update(uneasy(p))
                if j==102 and who==O:
                    wait=ramp(u,.08,.64)
                    change.update(look=(-.82,.57-1.32*wait),face_roll=.023-.12*wait,
                                  blink=.24*(1-wait),mouth=.14+.18*wait)
                return change
            return pose
        if j<=106:
            hide=ramp(t,f.said('second')-.45,f.said('second')+.12) if j==101 else float(j>101)
            def secret(c,r):
                x,y=r['hands']['l']
                q.phone(c,x,y-36,.79,rot=.32)
                q.grasp(c,B,r,'l')
            f.on(B,at=ben,emo='forced' if j>=103 else 'shock',
                 feeling_start=t-.52 if j==103 else s.length,after=secret,
                 over=hands(B,ben,l=(1010+17*hide,915+148*hide)))
            def deck(c,r):
                x,y=r['hands']['l']
                drop=ramp(t,f.said('drops'),f.said('drops')+.59) if j==100 else 1
                fall=ramp(t,f.said('falls'),f.said('hands')+.68) if j in (104,105) else float(j>105)
                if fall<.21:q.cards(c,x,y,.91*(1-fall*2),'missing')
                if fall:q.cards(c,1450,950,1.4,'falling',fall,172)
                with local(c,1450-143*drop,907+282*drop*drop,1,0):
                    c.scale(1,1-.7*drop**4)
                    q.card(c,0,0,.94,rot=drop*4)
                q.grasp(c,O,r,'l')
            f.on(O,at=omar,d=-1,emo='relief' if j==106 else 'waiting' if j in (101,102,103) else 'shock',
                 over=hands(O,omar,l=(1450,950)),after=deck)
        elif j in (107,108):
            who='ROSIE' if j==107 else 'MOM'
            dx=0 if j==107 else -640
            f.on(who,at=(1230+dx,1200),emo='shock' if u<.42 else 'happy')
            f.on(O,'idle' if j==107 else 'point',(1460+dx,1200),-1,emo='relief',
                 over=hands(O,(1460,1200),l=(1290,870),r=(1306,887)) if j==107 else hands(O,(820,1200),l=(736,842)))
        else:
            f.on(B,at='host',emo='forced',over=uneasy,
                 feeling_start=min(t-.52,s.length-1.32) if j==110 else t-.52)
            if j==109:
                f.on(O,'point',(1490,1160),1,emo='relief')
                def listen(c):
                    v=ramp(u,.36,.6)
                    x=1780-46*v
                    oval(c,x,1171,83,10,'5b3740',a=.26)
                    q.dog(c,x,1170-144*v*(1-v),1.62,-1)
                f.put(1200,listen)
seq('n6',100,lie,[(D,(1500,1040,2.83)),(D,(1340,826,1.67)),(D,(1610,757,4.11))],'and for','and he')
seq('b2',103,lie,[(D,(1070,762,4.03))])
seq('n7',104,lie,[(D,(1450,1007,4.33)),(D,(1490,1110,3.19))],'out')
seq('o1',106,lie,[(D,(1610,757,4.1))])
seq('n8',107,lie,[(D,(1370,805,2.46)),(D,(730,760,2.1)),(P,(1460,842,1.47)),(P,(1080,619,4.32))],'he tells mom','he tells mister','and you stand')

# Three separate retellings in a montage. Time elapses as Omar crosses
# from Rosie by the table to Mom by the cupboards and then goes outdoors.
WAIVE['CUT_JUMP']={'c04_n8_02'}
