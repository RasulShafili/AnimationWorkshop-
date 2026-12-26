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
        beats.append(cut(k,name,v,'close' if isinstance(v,tuple) and v[2]>2 else 'medium',lid[0]!='n',push=isinstance(v,tuple)))
    CUTS.append((CH+'_'+lid,beats,[(w,(i+1)/len(views)) for i,w in enumerate(words)]))
def cue(s,word):
    return next(a for a,b,w in s.shot.line['words'] if w.lower().strip(".,!?")==word)-s.shot.start/30
I=q.INSERT

import lc_final
CH='c08'
K,D='lc_kitchen+cold','lc_gate+snow'
seq('n1',K,[(1150,746,1.64),I,(1225,586,3.7),I],'mr','he\'s never',"there's a photo")
seq('n2',['lc_town',K],['clock',(1365,751,1.61)],'so')
seq('n3',K,[I,(1270,743,2.28)],"which")
seq('n4',K,[(1280,772,2.24),I,(1280,695,3.18)],'she takes','and she puts')
seq('n5',K,[(1110,712,1.8),(987,828,4.16),(910,636,3.54)],'you could drop','you could say')
seq('g1',K,[(1280,695,3.4)])
seq('n6',K,[I,(1450,731,1.8)],'mr')
seq('n7',[K,D,D],[I,(1110,829,1.34),(1380,807,2.27)],'you carry','and she')
seq('g2',D,[(1390,786,3.38)])
seq('n8',[K,K,D],[(1280,719,2.87),(1050,719,1.78),(1490,802,3.6)],'and not','she said')
seq('g3',D,[(1390,801,3.21)])
seq('n9',D,[I,(1250,780,1.24)],'the bus')
seq('n10',[D,D,K],[(1120,802,2.33),I,(1200,814,1.64)],"it's vicky","the cook's")
def portrait(c,who,x,y,h,t):
    c.save();c.translate(x,y);c.scale(h/360,h/360)
    box(c,-201,-202,402,404,'814731',11,6)
    box(c,-180,-180,360,360,'f8d79f',4,4)
    c.rectangle(-176,-176,352,352);c.clip()
    if who==X:
        # Same bald head and severe brows, with baby proportions.
        c.save();c.translate(-8,18);c.scale(1.42,1.42)
        M.draw(c,'idle',who,0,373,0,1,1)
        c.restore()
    else:M.draw(c,'idle',who,0,373,0,1,1)
    if who==X:
        oval(c,0,112,118,94,'fff4df',3)
        oval(c,0,75,19,18,'cd7766',2)
    else:
        line(c,[(58,49),(194,118)],'946142',15)
        oval(c,58,49,34,14,'b77a49',3)
    c.restore()
def detail(c,n,t,u):
    grad=q.grad
    grad(c,-700,-400,1400,800,'87969f','e7ebee')
    if n==2:
        line(c,[(-400,-400),(0,60),(400,-400)],'373444',38)
        box(c,-342,-124,684,271,'f8f2df',15,5)
        T.text(c,0,-39,'MR CRUMB',520,90)
        T.text(c,0,78,'OFFICE OF SCHOOL KITCHENS',617,45)
        box(c,-65,-150,130,39,'4a4650',6)
    elif n==4:
        rect(c,-700,114,1400,300,'975646')
        portrait(c,X,0,-12,405,t)
    elif n in (7,8,10,16):
        for d in (-1,1):
            y=40-(164*(1-ramp(t,.14 if d<0 else .54,.67 if d<0 else 1.12)) if n==7 else 0)
            x=202*d
            oval(c,x,181,142,15,'79818e',0)

            if n==7:
                box(c,x-82,-244,164,134,'fbebbe',7)
                T.text(c,x,-209,'SALT' if d<0 else 'SUGAR',150,41)
            T.prop(c,'cup',x,y,7.6)
            if n==7 and t<1.7:
                q.finger(c,x+89*d+460*d*ramp(t,1.1,1.65),y,0 if d>0 else pi,sleeve='4f505b',s=.86)
            if n==16 and d<0:
                a=ramp(u,.07,.53)
                if a: T.text(c,x,51,'SALT',184*a,57)
        if n==10:
            y=-60-143*abs(2*ramp(u,.1,.92)-1)
            line(c,[(-208,y),(221,y-120)],'515260',22)
            oval(c,-205,y,61,21,'e2e7ec',4)
            if u>.44:oval(c,-205,y-11,52,14,'ffffff',0)
            q.finger(c,175,y-104,-.29,sleeve='956885',skin='cf956f')
    elif n==18:
        pack(c,u)
    elif n==26:
        a=ramp(u,.06,.53);b=ramp(u,.55,.98)
        T.prop(c,'spoon',125-204*a,135,2.46,angle=.28)
        q.finger(c,124-204*a+563*b,137,.06,skin='ce9774',sleeve='674250')
        q.finger(c,-358+303*a,159,pi-.2)
    elif n==29:
        T.prop(c,'phone',0,0,7,label='VICKY VANCE')
        q.finger(c,80,112,.42)
def draw(s,n,t,u):
    with Frame(s) as f:
        if f.key=='lc_kitchen':f.opts.update(crowd=False,shutter=1)
        if f.key=='lc_gate' and n not in (26,29):
            def snow(c):
                for i in range(265):oval(c,(i*617+32*t)%2400,(i*437+t*(84+i%112))%1350,3+i%3,3+i%3,'ffffff',0,.73)
            f.put(1320,snow)
        if n in (2,4,7,8,10,16,18,26,29):
            q.insert(f,lambda c,t:detail(c,n,t,u))
        elif n in (1,3):
            f.carry(X,'folder',(1200,1060),-1)
            if n==1:f.put(975,lambda c:(box(c,625,473,346,152,'fff3df',4),T.text(c,798,550,'THU DEC 17',304,51)))
        elif n==5:f.opts['hour']=12
        elif n==6:
            f.on(G,at=(1280,1060),emo='neutral',over=dict(look=(1,-.42)))
            f.on(X,at=(1660,1080),d=-1)
            f.put(1200,lambda c:(box(c,683,916,1170,125,'abbac5',6),T.prop(c,'folder',966,855,2.8,label='INSPECTION',angle=-.17)))
        elif n in (9,11,12,13,14,15,17):
            if n==11:
                # Taste, swallow, search left to right, then collect herself.
                a=ramp(t,.04,.49)*(1-ramp(t,.71,1.24))
                swallow=sin(pi*ramp(t,1.18,1.86))
                def spoon(c,r):
                    x,y=r['hands']['r']
                    hx,hy,h=r['head']
                    tx=(x-74)*(1-a)+(hx+.15*h)*a
                    ty=(y-29)*(1-a)+(hy+.47*h)*a
                    line(c,[(x,y),(tx,ty)],'45424e',8)
                    line(c,[(x,y),(tx,ty)],'cbd3df',4)
                    oval(c,tx,ty,13,5,'eee9e4',2)
                    T.grip(c,G,r,x,y,1)
                f.on(G,at=(1280,1060),emo='smile' if u>.82 else 'neutral',after=spoon,
                     over=dict(lean=0,tilt=-.067*swallow,blink=swallow,
                         face_yaw=.12,_bite=a,look=(-.95+1.9*ramp(u,.43,.61),.97-.76*ramp(u,.72,.91)),
                         reach={'r':(.23,-.43-.22*a),'l':(-.16,-.34)}))
            else:
                f.on(G,at=(1280,1060),emo='smile' if n==15 else 'sad' if n==17 else 'neutral',
                     over=dict(lean=0,face_yaw=.14,look=(.74,-.29) if n==15 else (-.71 if n==9 else .55,.93)))
            if n in (12,13,14):
                def plate(c,r):
                    x,y=r['hands'][M.lead(1)[0]]
                    c.save();c.translate(x+48,y-10);c.rotate(.35*sin(pi*u) if n==13 else 0)
                    oval(c,0,0,99,20,'fffff3',4);oval(c,0,-5,76,9,'d1d7d9',1);c.restore()
                pose=dict(reach={'l':(-.13,-.34),'r':(.19,-.5)},look=(.6,.08),mouth=.24*sin(pi*u))
                if n==14:
                    drop=ramp(t,cue(s,'floor')-.94,cue(s,'floor')-.15)
                    pose.update(C.floor_look(drop),mouth=0)
                f.on(B,at=(900,1060),emo='neutral' if n==14 else 'sad',after=plate,over=pose)
            if n==17:
                def shut(c,r):
                    x,y=r['hands']['l']
                    a=1-2*ramp(t,.15,1.36)
                    box(c,x-5,y-61,91,119,'37323a',4)
                    box(c,x,y-56,81,109,'f9efd8',2)
                    for j in range(5):rect(c,x+8,y-43+13*j,63,3,'83776e')
                    box(c,x-max(a,0)*90,y-60,90*abs(a),117,'302c38',3)
                    T.grip(c,X,r,x,y,-1)
                f.on(X,at=(1690,1070),d=-1,after=shut,over=dict(look=(-.6,.91),reach={'l':(-.24,-.49),'r':(.14,-.36)}))
            def desk(c):
                box(c,1020,942,751,81,'adb8c3',5)
                T.prop(c,'cups',1280,909,1.85)
            f.put(1201,desk)
        elif n==19:
            y=1100
            def carry(c):
                scale=s.scale(y)
                x,p,_=q.A.Walk(B,455,1120,scale,.15).at(t)
                p.update(C.wardrobe(B,f.version(B)))
                return T.carry(c,B,'bag',x,y,t,1,scale,p=p)
            f.actor(B,y,carry)
            f.walk(G,(835,y),(1500,y),emo='sad',t0=.15,over=COAT)
        elif n in (20,21,24,25):
            f.on(B,at=(1120 if n==20 else 927,1100),emo='sad' if n==20 else 'holding')
            def photo(c,r):
                x,y=r['hands'][M.lead(-1)[0]]
                portrait(c,'FRANK',x-47,y-29,91,t)
                oval(c,x-3,y,15,14,'c8906b',2)
            f.on(G,at=(1500,1100),d=-1,emo='hurt' if n==24 and u<.42 else 'holding',over=dict(COAT,reach={'l':(-.212,-.505 if n==21 else -.463),'r':(.14,-.35)},look=(-.75,1-ramp(u,.53,.8))),after=photo)
            f.put(1110,lambda c:T.prop(c,'bag',1310,987,1.47))
        elif n in (22,23):
            def milk(c,r):
                x,y=r['hands'][M.lead(-1)[0]]
                box(c,x-58,y-98,83,130,'fff7dc',6)
                T.text(c,x-16,y-43,'MILK',72,23)
                T.text(c,x-16,y-12,'DEC 19',72,15)
                if n==23:
                    x,y=r['hands']['r']
                    for j in range(4):oval(c,x+16,y-8*j,78,14,'fff8de',3)
                    T.grip(c,G,r,x,y,1)
            busy=n==23 and u>.56
            f.on(G,at=(1280,1060),d=-1,emo='smile' if busy else 'neutral',over=dict(
                reach={'l':(-.205,-.43-.065*sin(pi*u)),'r':(.295,-.412) if n==23 else (.14,-.33)},look=(-.91,-.32 if busy else .7)),after=milk)
            if n==23:f.on('MATH',at=(825,1060),emo='neutral',over=dict(
                mouth=.48*abs(sin(12*t)) if u<.5 else 0,look=(.9,.4),reach={'r':(.27,-.4-.11*sin(pi*u)),'l':(-.15,-.34)}))
        elif n in (27,28):
            def mobile(c,r):
                x,y=r['hands'][M.lead(-1)[0]]
                T.prop(c,'phone',x-8,y-27,1.4,label='VICKY VANCE')
            p=C.pose(B,t,1,'sad',f.version(B))
            if n==28:p.update(face_yaw=-.36,reach={'l':(-.255,-.37-.16*ramp(u,.05,.65)),'r':(.14,-.36)},look=(-.6,.75))
            def ben(c):
                r=T.carry(c,B,'spoon',1120,1100,t,1,s.scale(1100),p=p)
                if n==28:mobile(c,r);T.grip(c,B,r,*r['hands']['l'],-1)
                return r
            f.actor(B,1100,ben)
            if n==27:
                a=ramp(u,.04,.86)
                f.put(1300,lambda c:lc_final.schoolbus(c,1300+2500*a,1250,270,2500*a))
        else:
            f.opts.update(crowd=False)
            def abandoned(c):
                box(c,610,923,1170,119,'9faeba',6)
                T.prop(c,'folder',1200,816,2.8,label='RECIPES')
                box(c,1330,615,305,247,'fff5d5',5)
                for i in (-1,1):oval(c,1482+i*95,630,8,8,'934238',1)
                for i,word in enumerate(('SUN DEC 20','STADIUM','40,000 MEALS')):
                    T.text(c,1482,684+58*i,word,273,38)
            f.put(1200,abandoned)

WAIVE={
    'FROZEN':{'c08_n1_04'}, # Still baby photograph.
    'HEAD_EDGE':{'c08_n5_02'}, # Insert of Ben's wrist and the plate.
    'POP':{'c08_n7_01'}, # Frank is the last photo lifted into the insert, never a live actor.
    'FEET_OFF_FLOOR':{'c08_n7_01'}, # Portrait clipped inside its frame over the bag.
    'CUT_GONE':{'c08_n3_01','c08_n7_03'}, # Overhead cup insert and first reveal of Frank inside the frame.
}

COAT=dict(_outfit=dict(costume='coat',top='674250',net=False,glasses=False,scarf='bf91b0'))

def pack(c,u):
    # A rigid bag with the same two straps as the one Ben carries.
    T.prop(c,'bag',0,-61,4.3)
    oval(c,0,-7,113,21,'372c36',4)
    for i in range(4):
        a=u*4-i
        if not 0<=a<1:continue
        y=-149+271*ramp(a,.24,.91)
        c.save();c.translate(0,y)
        if i==0:
            line(c,[(-41,-41),(-31,-83),(29,-83),(41,-41)],'fff7d9',13)
            box(c,-83,-47,166,113,'fff7d9',10,5)
            box(c,-57,-8,114,48,'f3dfbc',5,3)
            line(c,[(-78,51),(76,51)],'987388',8)
        elif i==1:
            for d in (-1,1):
                line(c,[(d*90,-15),(d*44,-48),(d*16,-39)],'34303c',8)
                box(c,d*48-41,-27,82,57,'bcdae0',14,9)
            line(c,[(-9,-8),(9,-8)],'34303c',8)
        elif i==2:T.prop(c,'cup',-12,0,3.56)
        else:portrait(c,'FRANK',0,0,133,0)
        c.restore()
        q.finger(c,(38 if i==2 else 66)+470*ramp(a,.58,.92),y,.04,skin='dba37a',sleeve='94739f',s=1.08)
    c.save();c.rectangle(-148,1,296,350);c.clip()
    T.prop(c,'bag',0,-61,4.3)
    c.restore()
