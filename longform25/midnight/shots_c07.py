"""Midnight on stage. All cuts and actions follow the aligned voice."""
from math import sin,cos,pi
import mn_kit as q
from mn_kit import Frame,ramp,bell,oval,line,local,A,K,M
CUTS,AIR,WAIVE,NEW_TIME=[],set(),{},set()
B,O='BEN','OMAR'
S='mn_hall:dusk+stage'
F=S.replace('stage','face')
N=S.replace('dusk','night')
H=N.replace('stage','face')
R=S.replace('stage','audience')
T=(1200,695,3.26)
L=(1040,665,3.95)
D=(1365,666,4.05)

def seq(lid,draw,views,*words):
    beats=[]
    for i,(stage,cam) in enumerate(views):
        name='mn7_'+lid+'_'+str(i)
        def shot(s,i=i):
            draw(s,i,s.u)
        globals()[name]=shot
        beats.append(q.cut(stage,name,cam,'close' if cam[2]>3 else 'medium'))
    CUTS.append(('c07_'+lid,beats,[(word,(i+1)/len(beats)) for i,word in enumerate(words)]))

def floor(c):
    for i,(x,y) in enumerate(cards_xy):
        with local(c,x,y,1,.08*sin(i)):
            c.scale(1,.4)
            q.card(c,0,0,.8,2+i,i*.89,i%3==0)

def seat(f,who,emo='sad',after=None,**kw):
    d=1 if who==B else -1
    def pose(p):
        a=dict(lean=0 if f.id=='c07_n7' else .024*sin(f.t*2.2),face_yaw=.39*d,look=(.58*d,0),mouth=f.voice(who),face_roll=.027*d*sin(f.t*2))
        a.update(kw)
        a.pop("feeling_start",None)
        if 'reach' in a:a.update(reach={**p['reach'],**a['reach']},arms_front=True)
        return a
    f.seat(who,'left' if d>0 else 'right',d=d,emo=emo,feeling_start=kw.get('feeling_start',0),over=pose,after=after)

def hall(s,**opt):
    f=Frame(s,**opt)
    f.put(998,floor)
    if f.id=='c07_n8' and s.stage==N:
        drop=min(1,s.u/.38)
        f.put(1101,lambda c:photo_floor(c,drop))
    elif s.stage.startswith("mn_hall:night"):f.put(1101,photo_floor)
    return f

def move(camera,shot,u):
    if shot.action.startswith("mn7_") and shot.camera!=q.PROMISE_CAM:
        camera=dict(camera,cx=shot.camera[0]+8*shot.drift*u/shot.camera[2])
    if shot.action=='mn7_n7_0' and shot.start/30+u>=q.count_cues()[0]:
        camera.update(cx=1040,cy=665,z=3.95)
    if shot.action=="mn7_n6_1":
        w={x.strip(".,").lower():a-shot.start/30 for a,b,x in shot.line["words"]}
        l=ramp(u,w["lip"]-.24,w["lip"])
        j=ramp(u,w["jam"]-.26,w["jam"])
        camera.update(cx=1430-89*l+122*j,cy=630+32*l+69*j,z=7.6+1.8*j)
    return camera

def count(s,i,t):
    with hall(s,rain=False) as f:
        def between(c):
            with local(c,0,-21):
                q._close_clock(c,f.panel)
        f.put(810,between)
        q.UNPAIR(f,preview=True)
        f.eye_cut=f.count==0
        seat(f,B,"sad" if f.count else "neutral",blink=0,mouth=.12 if f.count else 0,lean=.30 if f.count else 0,face_roll=-.23 if f.count else 0,face_yaw=.39 if f.count else 0,look=(.85 if f.count else 0,0))
        seat(f,O,'waiting',mouth=.12,lean=-.30,face_roll=.23,look=(-.85,0))
seq('n7',count,[(S,(1200,635,4.1))])

def reset(s,i,t):
    with hall(s,rain=bool(i)) as f:
        if not i:
            q.UNPAIR(f)
            seat(f,B,'neutral',face_yaw=0,look=(0,0),blink=0,face_roll=0)
            f.put(2510,lambda c:q.phone(c,885+32*ramp(t,2.43,2.9),936-164*ramp(t,.65,1.37)+220*ramp(t,2.43,2.95)**2,1.48,rot=-.26+.48*ramp(t,2.43,2.95)))
        else:
            seat(f,B,'shock',after=lambda c,r:gold(c,r,175*(1-ramp(t,f.said("gold"),f.said("head")))),look=(.6,-.8),mouth=.34)
            seat(f,O,'heartbroken')
seq('n8',reset,[(H,L),(N,(1200,584,.86))],'now')

def stranger(s,i,t):
    if i:return q.promise_right(s)
    with hall(s,rain=False) as f:
        seat(f,B,'stranger',reach={'r':(.17+.19*ramp(t,0,.65),-.42)},after=q._offer)
        seat(f,O,'heartbroken')
seq('n9',stranger,[(N,(1325,708,4.28)),(N,q.PROMISE_CAM)],'boy')

def gold(c,r,dy=0):
    x,y,h=r['head']
    with local(c,x+.35*h,y-1.04*h-dy,1,.43):
        q.box(c,-11,-5,22,10,'ffcf40',1,0)

def bite(c):
    with local(c,0,0):
        q._mouth_space(c,True,K._theta(dict(face_yaw=-.39)))
        oval(c,0,.034,.16,.064,'862d3e')
        q.box(c,-.073,-.028,.112,.079,'fff7ee',.014,.009)
        line(c,[(-.15,.06),(-.02,.072),(.12,.054)],'cd7461',.026)

def wet_lids(amount,spill=0):
    # Ben's three-quarter turn toward Omar.
    def paint(c):
        for x in (-.12,.74):
            oval(c,x,.169,.099,.038,'97daf5',a=.85*amount)
            oval(c,x-.026,.153,.045,.021,'ffffff',a=amount)
        if spill:
            line(c,[(-.17,.19),(-.18,.19+.18*spill)],'a3e4fa',.042,spill)
            oval(c,-.18,.19+.18*spill,.036,.05,'daf7ff',a=spill)
    return paint

def study(s,i,t):
    with hall(s,rain=False) as f:
        if not i:
            wet=ramp(t,f.said('look'),f.said('hard'))
            seat(f,B,'sad',look=(.72,-.05),blink=.13*(1-wet),mouth=.12*wet,
                face_roll=-.057*wet,shrug=.016*bell(t,.3,2.4),head_overlay=wet_lids(.58+.42*wet,.65*wet))
        else:
            up=ramp(t,f.said('jam')-.55,f.said('jam'))
            seat(f,O,head_overlay=bite,reach={'r':(.24,-.28-.26*up)})
seq('n6',study,[(F,(1060,667,4.41)),(F,(1410,645,5.55))],'the coin')

def eyes(s,i,t):
    with hall(s,rain=False) as f:
        a=bell(t,f.said('one')-.33,f.said('other'))
        b=bell(t,f.said('other')-.36,f.said('eye',1)+.6)
        seat(f,O,'smile',reach={'l':(-.23,-.34-.35*a),'r':(.21,-.36-.34*b)},face_roll=.05-.11*b)
seq('o2',eyes,[(F,(1360,682,3.96))])

def deduction(s,i,t):
    if not i:
        with hall(s,rain=False) as f:
            # Ben's mental click converges on the printed name.
            def focus(c):
                u=t-f.said("poster")
                if not 0<u<1.1:return
                for d in (-1,1):
                    x=442+d*(117+90*(1-ramp(u,0,.66)))
                    line(c,[(x-d*18,595),(x,595),(x,666),(x-d*18,666)],'fff7be',6,1-ramp(u,.8,1.1))
            f.put(811,focus)
        return
    with hall(s,rain=False) as f:
        if i==1:
            seat(f,O,'heartbroken',face_roll=-.09*ramp(t,1,2),look=(-.55,.55-.68*ramp(t,.8,1.5)))
        else:
            # Wind the forced expression back into a smile, then let it fail.
            smile=ramp(t,.12,f.said('smile')+.36)
            drop=ramp(t,f.said('perfectly')-.32,s.length-.24)
            phase=.65-.30*smile+.59*drop
            seat(f,B,'forced',blink=.2*(1-smile)+.56*bell(t,2.96,3.42),
                 face_roll=-.072*smile+.12*drop,look=(.58,.94*drop),
                 mouth=0,feeling_start=t-phase)
seq('n10',deduction,[(N.replace('stage','poster'),(442,573,2.32)),(H,(1360,645,4.56)),(H,(1060,660,4.55))],"he's been","you could")

def ink(s,i,t):
    with hall(s,rain=False) as f:
        if not i:
            a=ramp(t,f.said('see')-.28,f.said('hand')+.2)
            def stain(c,r):
                x,y=r['hands']['r']
                line(c,[(x-7,y-4),(x+4,y-8)],'353452',4)
            seat(f,O,'heartbroken')
            seat(f,B,'sad',look=(.5,.95),face_roll=-.12*a,reach={'r':(.19,-.29-.19*a)},after=stain)
        else:
            a=ramp(t,0,.43)
            f.put(2000,lambda c:q.P.hall_reverse_bg(c,'night'))
            f.put(2010,lambda c:q.palm(c,1190,716+36*(1-a),2.84,rot=-.1*(1-a),time=f.data['time']))
seq('n11',ink,[(H,(1040,703,3.98)),(H,(1200,742,2.65))],'four')

def question(s,i,t):
    with hall(s,rain=False) as f:
        a=ramp(t,f.said('ben'),f.said('who'))
        seat(f,B,'neutral',reach={'r':(.055+.246*a,-.49+.055*a)},face_roll=-.105*a,after=q._offer if a>.65 else None)
        seat(f,O,'heartbroken')
seq('b3',question,[(H,T)])

def answer(s,i,t):
    with hall(s,rain=False) as f:
        a=ramp(t,.35,f.said('changes')+.18)
        seat(f,O,'heartbroken' if a<.47 else 'relief',face_roll=-.14*a,
             lean=-.064*bell(t,.5,1.62),blink=bell(t,.28,1.09),mouth=.14+.76*a)
seq('n12',answer,[(H,(1360,644,4.65))])

def name(s,i,t):
    if i:return eyes(s,i,t)
    with hall(s,rain=False) as f:
        f.put(810,lambda c:q._close_clock(c,f.panel))
        seat(f,B,'smile')
        a=bell(t,.3,s.length)
        seat(f,O,'smile',reach={'l':(-.19+.13*a,-.32-.17*a)})
seq('o3',name,[(N,(1200,685,3.06)),(H,D)],'what')

def rubber(c,r):
    x,y=r['hands']['l']
    q.ear(c,x+12,y-23,1.32,.41)
    q.grasp(c,O,r,'l')

def shrug(s,i,t):
    with hall(s,rain=False) as f:
        if not i:
            a=bell(t,.05,1.03)+bell(t,1.05,2.56)
            seat(f,B,'surprise',face_roll=.11*a,reach={k:(d*(.19+.12*a),-.33-.14*a) for k,d in zip('lr',[-1,1])})
        else:
            a=ramp(t,.18,f.said('mouth'))
            seat(f,O,'smile',lean=0,reach={'l':(-.14-.011*a,-.327-.202*a)},after=rubber,look=(-.6,.85*(1-a)))
seq('n13',shrug,[(H,L),(H,(1316,706,3.86))],'so')

def punch(s,i,t):
    with hall(s,rain=False) as f:
        a=ramp(t,f.said('smells'),f.said('smells')+.37)
        laugh=t>f.said('smells')+.42
        seat(f,B,'laughing' if laugh else 'surprise' if a<.7 else 'smile',blink=a*.62,lean=.065-.17*a,mouth=0)
        seat(f,O,'laughing' if laugh else 'smile',lean=0,reach={'l':(-.151-.049*a,-.529+.109*a)},
             after=rubber,face_roll=-.1*a,blink=.55*a,mouth=.62*f.voice(O))
seq('o4',punch,[(H,T)])

def tumble(s,i,t):
    with hall(s,rain=False) as f:
        u=t-f.said('fall')
        k=ramp(u,-.14,.57)
        a=ramp(u,-.29,.36)
        def slip(p):
            base=M.sit(t,1,B)
            land=M._floor_sit(1,B,bell(u,.08,.81))
            p=M._mix(base,land,k,B)
            p.update(lean=-.07-.43*bell(u,-.56,.7)-.10*k+.05*sin(t*9),
                     face_roll=.12*sin(t*7),face_yaw=.32,emo='laughcry')
            return p
        f.on(B,'sit_floor',(1030-260*a,970+67*a),over=slip,emo='laughing')
        seat(f,O,'laughing',lean=-.13-.19*k+.045*sin(t*10),face_roll=-.1,reach={'l':(-.2,-.42+.06*ramp(u,.52,.91))},after=rubber)
seq('n14',tumble,[(N,(1100,811,1.63)),(N,(1020,831,1.79))],"it")

def photo_floor(c,drop=1):
    x,y=1018+70*drop,799+261*drop**2
    if drop>.8:oval(c,x+3,y+13,88,19,'4a2436',None,a=.42)
    with local(c,x,y):
        c.scale(1,1-.64*drop)                                # it lands flat on the boards
        c.rotate(.22+1.05*drop)
        q.phone(c,0,0,.91)

# Before Ben volunteers the left chair is tucked against Omar's.
P=S+'+withpull'
J=F+'+withpull'
cards_xy=[(1160,1060),(1470,1100),(1760,1040),(934,1090),(1270,1030),(1590,1075),(1340,1110)]
def deck(s,i,t):
    with Frame(s,pull=0) as f:
        j=sin(42*t)*(6 if i==1 else 1.4)
        def shake(p):
            return A.touch(p,O,1492,987,s.scale(987),l=(1461+j,802+j),r=(1527+j,799-j))
        def pack(c,r):
            x,y=r['hands']['r']
            if i<2:
                for a in range(6):q.card(c,x-35+a*1.7,y-14+a,.8,7,.05*a-.22,True)
                q.grasp(c,O,r,'l',1)
                q.grasp(c,O,r,'r',-1)
                return
            for a,(X,Y) in enumerate(cards_xy):
                u=max(0,min(1,(t-.035*a)/(.76+.036*a)))
                with local(c,1490+(X-1490)*(1-(1-u)**1.6),794+(Y-794)*u*u-64*sin(pi*u),1,.08*sin(a)*u):
                    c.scale(1,1-.6*ramp(u,.68,1))
                    q.card(c,0,0,.8,2+a,a*.89*u,a%3==0)
        f.on(O,at=(1492,987),d=-1,emo='scared',over=shake,after=pack)
seq('n1',deck,[(P,(1160,556,.93)),(J,(1495,795,7.45)),(P,(1450,842,1.71))],'his hands','the cards')

def volunteer(s,i,t):
    with hall(s,pull=0) as f:
        a=ramp(t,.16,.78)
        f.on(O,at=(1492,987),d=-1,emo='scared',over=dict(face_yaw=-.24+.5*a,look=(-.68+1.41*a,.22),
             mouth=f.voice(O),face_roll=-.08*bell(t,.3,1.5)))
seq('o1',volunteer,[(J,(1545,675,3.85))])

@q.lru_cache(1)
def guests():
    ages=('adult','teen')
    # These three adult rigs miss the seat on the fixed hall benches.
    skip=("X7874:adult","X7894:adult","X6914:adult")
    near=K.crowd(40,71,ages,avoid=skip)
    people=K.crowd(40,81,ages,avoid=near+list(skip))+near
    return A.Audience(A.rows(108,2292,542,1090,8,10,147,324,jitter=.08,seed=18,taper=.34),
                      71,people=people,ages=ages,bench='9b4950')

def bow(p,person,k):
    # Turn toward a shoe and fold forward. Keep the hips on the bench.
    d=person['d']
    p.update(emo='sad',look=(-.46*d,1),blink=.53*k,face_yaw=.47*d*k,
             face_roll=.16*d*k,lean=-.08*d*k,shrug=.032*k,head_x=.03*d*k)

    if k:
        def downward(c):
            who=person['who']
            spec=K.spec(who)
            pose=dict(p,_who=who,_s=spec,_back=False)
            c.save()
            K._head_path(c,spec['male'])
            c.clip()
            K._skin_ball(c,K.C(spec['skin']),spec['male'])
            c.translate(0,.37*k)
            c.scale(1-.08*k,1-.25*k)
            K._anime_face(c,pose,0)
            if spec.get('glasses') or spec.get('shades'):
                K._glasses(c,pose,bool(spec.get('shades')))
            c.restore()
            K._draw_hair(c,pose,'front')
            K._head_wear(c,pose,'front')
        p['head_overlay']=downward

def back_rows(c,g,u,early,strain):
    left,top,right,_=c.clip_extents()
    for start in range(0,70,10):
        seats=g.seats[start:start+10]
        g._row(c,u,'watch',seats,[],1)
        for j,m in enumerate(g.people[start:start+10]):
            x,y,who=m['x'],m['y'],m['who']
            h=m['h']*m['k']
            if start==60 and j==4:x-=72
            if y+.15*h<top or x+.55*h<left or x-.55*h>right:continue
            if early:
                k=ramp(u-m['lag'],.14,.81)
                p=M.sofa(u,m['d'],who)
                bow(p,m,k)
                p.update(mouth=0,no_shadow=True)
                seat=A._seat(x,y-m['h']*M.SOFA_SEAT(B),y)
                M.draw(c,'sofa',who,x,y,u,m['d'],h/K.height(who,1),seat=seat,p=p)
            else:
                reaction=('watch','gasp','bored','gasp') if strain else ('clap','cheer','smile','cheer')
                mood=reaction[int(m['quiet']*4)] if u>m['lag']+.16 else 'watch'
                A.member(c,who,mood,x,y,h,u+m['off'],True,m['d'])

def reverse(s,i,t):
    with Frame(s,set_live=False) as f:
        early=f.id=='c07_n2'
        strain=f.id=='c07_n4'
        state=[(0,'watch'),(.45,'bored')] if early else [(0,'watch'),(.13,'gasp' if strain else 'cheer')]
        def audience(c):
            g=guests()
            u=t+f.s.t-f.t-s.shot.line['t0']
            back_rows(c,g,u,early,strain)
            g._row(c,t,state,g.seats[-10:],[],1)
            for j,person in enumerate(g.people[-10:]):
                ben=early and j==4
                if not early and j==4:continue
                who=B if ben else person['who']
                h=324 if ben else 324*person['k']
                x=person['x']
                k=ramp(u-person['lag'],.36,.86)
                p=M.sofa(t,1,who)
                p.update(emo='neutral',mouth=0,look=(0,-.45),arms_front=True)
                if ben:
                    a=ramp(u,f.said('hand')+u-t,f.said('up')+u-t+.28)
                    p['reach']['l']=(-.14-.15*a,-.26-.61*a)
                    p.update(emo='sad',face_roll=-.08*a)
                elif early:
                    bow(p,person,k)
                    p['ankles']['l']=(-.085-.065*bell(u,1.27+.1*j,2.3+.1*j),-.031-.043*bell(u,1.27+.1*j,2.3+.1*j))
                else:
                    beat=sin(6*u-person['lag'])
                    p.update(emo='surprise',mouth=.14+(.23 if strain else .4+.32*beat)*k,
                             lean=.08*k*person['d'],face_roll=.07*sin(u*3+j))
                    side='l' if j%3==0 else 'r'
                    lift=(.27 if strain else .48+.05*beat) if j%4 else .13
                    p['reach'][side]=((-.23 if side=='l' else .23),-.32-lift*k)
                r=M.draw(c,'sofa',who,x,1090,t,1,h/K.height(who,1),seat=A._seat(x,1090-324*M.SOFA_SEAT(B),1090),p=p)
                if ben:q.detail(c,r,B,f.data)
        f.put(1125,audience)
seq('n2',reverse,[(R,(1200,767,.81)),(R,(1145,1054,3.33)),(R,(1110,900,2.78))],'shoes','and you')

def welcome(s,i,t):
    with hall(s,pull=0) if not i else hall(s,pull=ramp(t,f_start(s),f_start(s)+.85)) as f:
        if not i:
            f.walk(B,(599,985),(859,985),0,emo='sad',over=dict(look=(.65,0)))
            f.on(O,at=(1250,946),d=-1,emo='sad',over=dict(look=(-.75,.06),mouth=.16*bell(t,.2,1.1)))
        else:
            a=ramp(t,f_start(s),f_start(s)+.85)
            f.on(B,at=(859,985),emo='sad',over=dict(look=(.62,.27)))
            def reach(p):
                return A.touch(p,O,1250,946,s.scale(946),l=(1200-120*a,970-255*q.P.cam.ppm(970)/250))
            f.on(O,at=(1250,946),d=-1,emo='sad',over=reach)
def f_start(s):
    return max(.07,next(a for a,b,w in s.shot.line['words'] if w.lower()=='pulls')-s.shot.start/30)
seq('n3',welcome,[(J,(1005,647,2.13)),(P,(1060,789,1.88))],'but')

def switch(s,i,t):
    if i==1:return reverse(s,i,t)
    with hall(s) as f:
        if not i:
            click=f.said('off')
            a=ramp(t,click-.42,click)
            def press(p):
                return A.touch(p,B,1560,1010,s.scale(1010),r=(1634+49*a,703-67*a))
            f.on(B,at=(1560,1010),over=press,emo='sad')
            f.put(1011,lambda c:q.mic_switch(c,on=t<click))
        else:
            seat(f,B,look=(.53,.36))
            seat(f,O,'waiting')
seq('n4',switch,[(S,(1646,648,8)),(R,(1200,786,.91)),(S,(1200,563,.96))],"this","you have")

def truth(s,i,t):
    with hall(s) as f:
        roof=bell(t,f.said('about'),f.said('and')+.48)
        cake=bell(t,f.said('and'),f.said('birthday')+.84)
        bow=ramp(t,f.said("i'm")-.12,f.said('sorry')+.32)
        hand=bell(t,f.said("remember")-.4,f.said("i'm")+.22)
        seat(f,B,reach={'r':(.16+.12*roof+.08*cake+.13*hand,-.42-.24*roof-.1*cake-.045*hand)},
             face_roll=.143*bow-.049*roof,blink=.84*bow,look=(.56,.8*bow),
             shrug=.02*bell(t,f.said('single'),f.said('sorry')),head_overlay=wet_lids(ramp(t,0,1.16),bow) if i else None)
        seat(f,O,'waiting',look=(-.64,.19*cake))
seq('b1',truth,[(F,T),(F,(1057,665,4.45))],"i don't")

def friend(s,i,t):
    with hall(s) as f:
        a=ramp(t,0,f.said('breakfast')+.23)
        b=bell(t,f.said('still')-.3,f.said('friend')+.81)
        seat(f,B,look=(.54,.74*(1-a)),face_roll=.14*(1-a)-.08*b,
             blink=0 if i else .84*(1-ramp(t,0,.41)),head_overlay=wet_lids(1,1-.55*a),
             lean=.22*b,reach={'r':(.15+.292*b,-.36-.08*b)})
        seat(f,O,'waiting',reach={'l':(-.16-.282*b,-.29-.15*b)},lean=-.22*b,face_roll=.08*b)
seq('b2',friend,[(F,(1040,666,4.6)),(F,T)],'and')

def wait(s,i,t):
    if i==2:return reverse(s,i,t)
    with hall(s) as f:
        if i==1 and t<f.said('jumps'):
            # Carry the warning time forward until the spoken jump.
            elapsed=int(s.t-q.timeline()['c07_n4']['t0'])
            f.panel=f'11:58:{elapsed:02}'
            f.data['time']=f'23:58:{elapsed:02}'
        seat(f,B)
        seat(f,O,head_overlay=bite,face_roll=-.068*bell(t,0,1.8))
seq('n5',wait,[(F,D),(S,(1200,470,1.14)),(R,(1200,784,.88))],'behind','and eighty')

# Ben slides off the chair, kicks up both shoes, and lands on his bottom.
AIR.add('mn7_n14_0')
# Detail inserts intentionally isolate deck, shoes, mic switch and coin/lip/jam.
WAIVE['HEAD_EDGE']={'mn7_n1_1','mn7_n2_1','mn7_n4_0','mn7_n6_1'}
# Cut away from the switch to the hall while Ben stays beside the stand.
WAIVE['EDGE_CUT']={'mn7_n4_0'}
# Hold the two silhouettes through the last count and the live thumbnail tableau.
# Clock, eyes and light carry the reset, without body movement.
WAIVE['FROZEN']={'mn7_n7_0','mn7_n9_1'}
