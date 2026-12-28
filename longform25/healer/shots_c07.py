"""The bank. Camera moves use plate pixels. Contacts use a common world-space grip."""
from math import sin,pi
from he_kit import Frame,cut,ramp,word,T,P,K,M,box,oval,line,label,poly,rect
import he_kit as q
import he_outside as B

CUTS=[]
V='he_valley:day'
D='he_bank:day'
E='he_bank:dusk'
R='he_room:day'
W=(1200,675,.8)
I=(1200,675,1.09)

def sequence(lid,cues,*views):
    beats=[]
    for key,cam,*pan in views:
        i=1+sum(len(row[1]) for row in CUTS)+len(beats)
        name='c07_'+str(i)
        globals()[name]=lambda s,n=i:stage(s,n)
        beats.append(cut(key,name,cam,'wide' if cam[2]<1 else 'close' if cam[2]>2 else 'medium',
                         lid[0]!='n',push=True,pan=pan[0] if pan else None,memory=i in (20,21)))
    CUTS.append(('c07_'+lid,beats,[(w,(j+1)/len(views)) for j,w in enumerate(cues)]))

sequence('n1',['three','the only'],(V,W),(D,W),('he_out:day',(1150,660,.92)))
sequence('r1',[],(R,(1740,880,1.37),(180,-80)))
sequence('b1',[],(R,(1610,736,2.17)))
sequence('n6',['off','jumps'],(R,(1100,905,1.39)),(V,W),(D,(1170,879,1.12)))
sequence('n3',['he stands','two'],(D,I),(D,(1190,999,1.54)),(D,(1200,732,.97)))
sequence('n4',['nia','at seven','at eleven'],(D,(1190,1013,1.51)),(D,(1190,1100,2.04)),(D,(1110,1110,2.16)),(D,I))
sequence('n5',['three','then'],(D,(970,993,3.57)),(D,W),(D,(1070,934,1.79)))
sequence('o1',[],(D,(1050,825,2.16)))
sequence('n7',[],('he_corridor_stairs:day',I))
sequence('n8',['nobody'],(D,I),(E,(1210,932,1.94)))
sequence('b2',[],(E,(1160,898,2.27)))
sequence('n9',['she grabs','nia grabs','mister'],(E,I),(E,(1115,941,2.19)),(E,(1458,995,2.29)),(E,(1617,947,3.35)))
sequence('o2',[],(E,(1050,761,1.42)))
sequence('n10',['he was','in the suit'],(E,(1200,901,2.01)),(E,(1200,1173,4.1),(0,-267)),(E,W))
sequence('n12',['hand to','down'],(E,(1160,949,2.15)),(E,(570,1050,1.69),(1110,-185)),('he_bank_sky:dusk',W))
sequence('n13',['everybody'],(E,(550,1050,1.94),(1290,-220)),(E,(1670,855,1.42),(-970,160)))
sequence('n14',['all'],(E,W),(E,q.VIEWS['YAWN_CLOSE']))
sequence('n15',['you don\'t'],(E,(1200,925,2.13)),(E,(1200,1010,1.53)))

def grip(f,names,xs,y=1255,links=None,dim=0):
    # Reach coordinates are fractions of height, shared by the two neighbouring IK solvers.
    hs=[K.height(w) for w in names]
    joints=[((a+b)/2,y-.473*min(h,k)) for a,b,h,k in zip(xs,xs[1:],hs,hs[1:])]
    def paint(c):
        for i,(name,x,h) in enumerate(zip(names,xs,hs)):
            reach={}
            for lab,j in [('l',i-1),('r',i)]:
                if 0<=j<len(joints):
                    u,v=joints[j]
                    k=links[j] if links else 1
                    reach[lab]=((u-x)/h*(.48+.52*k),-.35*(1-k)+(v-y)/h*k)
            ben=name=='BEN'
            r=P.draw(c,name,x,y,f.t,1 if i==0 or name=='PIKE' else -1,line_id=f.id,reach=reach,
                     arms_front=True,stick=False,motion_yaw=0,blink=dim if ben else 0,
                     emo=('sad' if ben and dim>.2 else 'focused' if name in ('VOSS','NIA','ROSIE','OMAR') and f.id!='c07_n15' else 'happy') if name!='PIKE' else 'shout',
                     face_roll=.14*dim if ben else 0,mouth=.8+.18*sin(f.t*19) if name=='PIKE' else .05)
            if name=='VOSS':
                a,b=r['collar']
                poly(c,[(a-6,b),(a+5,b-6),(a+100,b-36+14*sin(f.t*7)),(a+119,b-20+14*sin(f.t*7)),(a+107,b-12+14*sin(f.t*7))],'862f46',2)
                box(c,a-27,b+23,54,32,'fffef3',3,1)
                label(c,'412',a,b+39,22)
            if name=='PIKE':
                a,b=r['collar'];T.parrot(c,a+54,b+20,.74,1,f.t,.5+.5*sin(f.t*14))
        if f.id=='c07_n12':
            t=f.s.t-word(f.id,'gold')
            T.halo(c,*joints[0],190,165,'ffb027',T.pulse(t))
            T.halo(c,*joints[0],59,44,'ffffb2',T.pulse(t))
    f.put(1580,paint)

_far={}
def sitter(c,i,x,y,h,t):
    d=1 if (i*7)%3 else -1
    pose=M.pose('sit_floor',t+i,d,B.adult(i))
    pose.update(emo=('sad','scared','sad','surprise')[i%4],face_roll=.05*sin(t*1.3+i),lean=pose.get('lean',0)+.03*sin(t*1.1+i*2))
    r=B.race(c,i,x,y,h,t,pose)
    if i%3==0:P.cast(c,r,'lr'[i%2])

def hurt_rows(c,t):
    """Seated runners with faces: a still far row (one cached picture) and a near row that breathes."""
    import cairo
    if 'im' not in _far:
        im=cairo.ImageSurface(cairo.FORMAT_ARGB32,4800,900);k=cairo.Context(im);k.scale(2,2);k.translate(0,-440)
        for j in range(27):
            x=40+j*92+17*sin(j*3)
            y=640+26*sin(j*1.9)+74*(1-x/2400)
            oval(k,x,y,50,9,'39452f',0,.22)
            sitter(k,60+j,x,y,138,0)
        _far['im']=im
    c.save();c.translate(0,440);c.scale(.5,.5);c.set_source_surface(_far['im'],0,0);c.paint();c.restore()
    for j in range(13):
        x=70+j*189+31*sin(j*4)
        y=742+22*sin(j*2.7)+62*(1-x/2400)
        oval(c,x,y,76,13,'39452f',0,.22)
        sitter(c,(100,101,102,103,105,106,108,109,110,111,112,113,115)[j],x,y,196,t)

def stage(s,n):
    with Frame(s) as f:
        p,t=f.p,f.t
        def since(w):return s.t-word(f.id,w)
        if f.key=='he_bank':
            # Principal plane in front of the distant, foreshortened bank.
            s.scale=lambda y:1
            if 8<=n<=23:f.opts.update(layout=1)
            if n not in (2,11,31,33,35,36,37):f.opts.update(runners=False)
        if n in (8,10,12,13,14,16,18,19,22,23,24,25,26,27,29,30,32,38,39,40):
            def distance(c):
                # Background plane follows the water's edge. Keep the foreground
                # clear of casualties and leave room for the principal chain.
                if n<28:
                    hurt_rows(c,t);return
                last=None
                for j in range(41):
                    x=50+j*57
                    y=643+51*sin(j*.19)+78*(1-x/2400)
                    h=95+19*sin(j*5)
                    B.runner(c,j,x,y,h,t,q._yawn(f) if n==38 else 0,n>=38,False)
                    if last:line(c,[last,(x-8,y-h*.61)],B.skins[j%5],6)
                    last=(x+8,y-h*.61)
            f.put(910,distance)
        if n==1:
            def banner(c):
                for x in (272,1000):rect(c,x,695,16,690,'664540')
                poly(c,[(265,735),(1020,786),(1008,939),(853,927),(816,879),(811,929),(265,884)],'bf343d',6)
                with T.at(c,636,831,1,1,.064):label(c,'CITY MARATHON',0,0,71,'ffffff')
            f.put(1500,banner)
        elif n==3:
            f.on('BEN',at=(1130,1165),emo='sad',look=(.7,.1),over=dict(lean=.03*sin(2*t)))
        elif n in (4,5):
            def wool(c,r):
                a,b=r['hands']['r' if r['who']=='BEN' else 'l']
                for j in (-1,1):T.glove(c,a+6*j,b,1.09,j,j==1,pi+j*.26)
                oval(c,a,b,11,10,K.CAST[r['who']]['skin'],1)
            giver=n==5 and p<.48
            f.on('BEN',at=(1490,1168),emo='sad',over=dict(lean=.07*sin(t*4),reach={'r':(.24-.08*ramp(p,.55,.92),-.48)}),
                 after=wool if giver else None)
            f.on('ROSIE',at=(1755 if n==5 else 1940,1168),d=-1,emo='scared',
                 after=wool if n==5 and not giver else None,
                 over=dict(la=(-1.24,-.26),ra=(.29,.13),reach={'l':(-.26+.078*ramp(p,.52,.94),-.536)} if n==5 else {}))
        elif n in (6,8):
            def bed(c):
                dx=0 if n==6 else -690*(1-ramp(p,0,.69))**2
                x=1220+dx;y=1220
                if n==8:
                    box(c,1488,1034,344,197,'d8a357',23,4)
                    for j in range(19):line(c,[(1505+16*j,1065),(1517+16*j,1201)],'f2c87d',5)
                    for a in (1550,1770):rect(c,a,1035,14,192,'996439')
                g=T.rolling_bed(c,x,y,travel=dx,t=t,riders=('BEN',) if n==6 else ('BEN','OMAR'),sparks=n==8 and p<.57)
                if n==6:
                    u=ramp(p,.65,.97)
                    foot=y+(g['top'][1]-y)*u-98*4*u*(1-u)
                    P.draw(c,'OMAR',820+282*u,foot,t,line_id=f.id,emo='focused',no_shadow=u>0,
                           _mq_air=0<u<1,la=(-.28-u,-.13),ra=(.3+1.59*u,.19),
                           ankles={'r':(.23-.12*u,-.05-.105*sin(pi*ramp(p,.25,.59))),'l':(-.09,-.04)})
                    line(c,[(1004,1197),(943,1194)],T.ink,11)
                    box(c,904,1184,94,17,'d74138',5,2)
            f.put(1600,bed)
        elif n==7:
            q.RACE(f)
            def sparks(c):
                with T.at(c,1200,1055,1,1,.185):
                    for axle in (-1,1):
                        x=-228+490*p+axle*329
                        for j in range(12):
                            u=(t*4+j*.317)%1
                            a=x-u*(115+7*j)
                            b=-u*(1-u)*(112+16*j)
                            line(c,[(a,b),(a+29,b+5)],'ff7432',7,1-u)
                            line(c,[(a,b),(a+23,b+4)],'fff2ce',3,1-u)
            f.put(1650,sparks)
        elif n==9:q.TOUCH(f,t=since('gold'),lift=144*(1-ramp(since('put'),0,.75)))
        elif n in (10,12,13,14,16):
            def patients(c):
                tired=n==16
                k=ramp(since('a nap'),-.32,.35) if tired else 0
                k*=1-ramp(p,.75,.86)
                r=P.draw(c,'BEN',1010,1250,t,line_id=f.id,move='kneel' if n!=12 else 'idle',
                       emo='sad' if tired else 'focused',blink=k,lean=.13+.29*k,face_roll=.26*k,
                       reach={'r':(.31,-.41 if n==12 else -.116)},arms_front=True)
                if n==13:
                    a=P.draw(c,'NIA',1325,1250,t,-1,line_id=f.id,move='sit_floor',emo='surprise',look=(-.8,0))
                    T.reflected(c,t+ .4,r,a)
                    for pt in a['ankles'].values():T.halo(c,*pt,96,66,'ffce36',T.pulse(t+.4))
                else:
                    for j in range(2 if n==12 else 1):
                        i=(3 if n==10 else 5 if n==12 else 8)+j
                        u=(since('he stands')*1.62 if n==10 else since(('two','three')[j])*1.65) if n in (10,12) else 0
                        pose=M.pose('get_up',max(0,u),-1,B.adult(i))
                        pose.update(emo='surprise' if u>.6 else 'sad')
                        a=B.race(c,i,1300+j*231,1245-42*j,435,t,pose)
                        if n==12:T.reflected(c,u*2,a)
                        if n==10:T.reflected(c,since('gold'),a,r)
            f.put(1500,patients)
        elif n==11:
            f.on('BEN',at=(850,1235),emo='sad',look=(.7*sin(t*1.6),-.1),over=dict(lean=.03*sin(2*t)))
            def bib(c):
                k=ramp(since('two'),-.1,.22);k+=.16*sin(pi*ramp(since('two'),-.1,.4))
                if k<=0:return
                with T.at(c,1790,850,k,1,-.05+.02*sin(3*t)):
                    box(c,-235,-150,470,300,'fffef6',22,8)
                    rect(c,-228,-143,456,62,'f7742f')
                    label(c,'299',0,72,170,'3a2f3d');label(c,'TO GO',0,-97,44,'ffffff')
                    for a in (-205,205):
                        for b in (-122,122):oval(c,a,b,9,9,'9aa3ad',3)
            f.put(3000,bib)
        elif n==15:q.TOUCH(f,t=(1.3+.5*sin(t*16)) if since('gold')>=0 and sin(t*19)>-.35 else 0)
        elif n==17:
            def eleven(c):
                # 289 casualties seen above a loose arc of eleven upright runners.
                for j in range(289):
                    x=188+((j*617)%2120)
                    y=668+j*.81+29*sin(j*4)
                    h=29+j*.16
                    oval(c,x,y,h*.48,h*.095,'52484a',0,.22)
                    line(c,[(x,y-.07*h),(x+.35*h,y-.04*h)],'463944',h*.13)
                    line(c,[(x,y-.1*h),(x-.044*h,y-.36*h)],'f28d46',h*.24)
                    oval(c,x-.05*h,y-.54*h,.14*h,.15*h,B.skins[j%5],.5)
                    oval(c,x-.061*h,y-.63*h,.14*h,.081*h,B.hair[j%6],0)
                for i in range(11):
                    pose=M.pose('idle',t+i,(-1)**i,B.adult(i+23))
                    pose.update(emo=('surprise','happy','focused')[i%3],face_roll=.14*sin(i+t*2))
                    B.race(c,23+i,150+210*i,1174+87*sin(i*7),254+32*sin(i*7),t,pose)
            f.put(1500,eleven)
        elif n in (18,19,28):
            k=ramp(since('picks'),-.35,.64) if n==18 else 1
            y=1066 if n==28 else 1245
            if n==18:
                f.put(1500,lambda c:T.kit(c,1035,1250,1,False))
                f.on('BEN','kneel',(1360,1250),emo='sad',over=dict(blink=p,lean=.3))
            if n==28:f.put(1010,lambda c:T.rolling_bed(c,1050,1250,riders=()))
            f.on('OMAR',at=(940,y),emo='focused',over=dict(arms_front=True,motion_yaw=0,
                reach={'r':(.205,-.32-.29*k)},la=(-.6-1.6*abs(sin(3*t)),.23) if n==28 else (-.4,-.1)),
                after=lambda c,r:T.grip(c,r,T.megaphone))
        elif n==20:
            second=since('husband')>=0
            if second:
                def relay(c):
                    for j,who in enumerate(('WIFE','HUSBAND')):
                        x=760+880*j
                        c.save()
                        c.rectangle(1200*j,0,1200,1350)
                        c.clip()
                        T.HANDS(c,1,x=x,s=1.63,who=who,t=since('husband')+.65-.62*j)
                        c.restore()
                    # The wife's cardigan is between the two joined hands.
                    col=K.CAST['WIFE']['top']
                    box(c,1034,-60,344,1530,col,94,6)
                    for y in (192,328,464,600,736,872,1008,1144,1280):
                        oval(c,1206,y,15,15,'ffe6c7',3)
                    line(c,[(1170,0),(1170,1350)],'8c3a60',6)
                    for x in (1025,1376):
                        box(c,x-35,551,72,298,col,18,5)
                    T.halo(c,1180,710,274,202,'ffcf46',T.pulse(since('husband')))
                f.put(3100,relay)
            else:q.HANDS(f,u=ramp(since('old'),0,.7),who='WIFE',t=since('old'))
        elif n==21:
            j=int(min(2,p*3))
            q.HANDS(f,1-ramp(p*3-j,.48,1),('PIKE','WIFE','HICCUP')[j])
        elif n in (22,23):
            f.on('BEN',at=(1040,1255),emo='sad',over=dict(arms_front=True,look=(.61,.6*(1-p)),reach={'r':(.26,-.49-.1*p)}))
            if n==22:f.walk('ROSIE',(1640,1255),(1310,1255),t0=0,emo='sad')
            else:f.on('ROSIE',at=(1310,1255),d=-1,emo='sad')
        elif n==24:q.HANDS(f)
        elif n in (25,26,27):
            grip(f,['ROSIE','NIA','TEO','PIKE'],[995,1244,1455,1655],links=[ramp(since(w),-.32,.22) for w in ('grabs','teo','mister')])
        elif n in (29,30):grip(f,['HUSBAND','VOSS','WIFE'],[938,1200,1460],links=[ramp(s.t-word(f.id,'voss'),-.12,.55),1])
        elif n==32:grip(f,['BEN','ROSIE'],[1040,1295],dim=ramp(t,0,.48))
        elif n in (35,36):
            f.opts['glow']=1-ramp(s.t,q.timing()[f.id][0][0],word(f.id,'everybody'))
            if n==35:
                def release(c):
                    for j in (2,4,6):
                        x,y=B.CHAIN[j];h=B.height(j)
                        k=ramp(p,(j-2)/7,(j-2)/7+.3)
                        if j==4:T.halo(c,x+.05*h,y-.2*h,.1*h,.13*h,'625182',1-k)
                        else:
                            with T.at(c,x+.055*h,y-(.19 if j==2 else .49)*h*(1-k)-.04*h*k,h/400,1,k*1.57):
                                box(c,-23,-60,46,114,'f7f3dc',8,2)
                                for a in range(-43,46,18):line(c,[(-20,a),(20,a+5)],'bbb4ab',3)
                f.put(1500,release)
            if n==36:
                def price(c):
                    for j in range(9):
                        x,y,w=B.hand_camera(j)
                        k=max(0,1-abs(8*(1-p)-j)/1.65)
                        T.halo(c,x,y,94,74,'d4eeff',k)
                        oval(c,x,y,22*k,10*k,'f4ffff',0,k)
                f.put(1650,price)
        elif n==37:q.YAWN(f)
        elif n==38:
            q.YAWN_CLOSE(f)
            f.opts['runners']=False
        elif n in (39,40):grip(f,['OMAR','BEN','ROSIE'],[945,1200,1455],dim=.8-.76*ramp(since('somebody'),-.8,.6))

WAIVE={
 # Bank's navigation polygon is just the front 90 px. B.aid, B.CHAIN and
 # the kneeling patients are on visible grass further up the slope. In the
 # race Omar rides the mattress and Rosie runs on the rotated road.
 'FEET_OFF_FLOOR':{'c07_2','c07_6','c07_7','c07_10','c07_11','c07_12','c07_13',
                   'c07_14','c07_17','c07_18','c07_28','c07_31','c07_33',
                   'c07_35','c07_36','c07_37',
                   # hurt_rows: runners sit on the visible grass up the slope
                   'c07_8','c07_16','c07_19','c07_22','c07_23','c07_24','c07_25','c07_26','c07_27'},
 # one far face touches the bubble box behind it
 'BUBBLE_OVER_HEAD':{'c07_23'},
 # The surfer travels with the rolling chassis with his stance planted.
 'SLIDE_NO_STEPS':{'c07_7'},
 # B.aid seated runners brace forearms under foil, arms covered by blankets.
 'ELBOW':{'c07_2','c07_11','c07_17'},
 # Camera climbs from shoes to the bib, crossing Voss's chin on the tilt.
 'HEAD_EDGE':{'c07_30'},
 # Separate planes: through-the-legs POV, sequential patients in the count,
 # the eleven-wide to the bag insert, and the two sides of the hand macro.
 'CUT_GONE':{'c07_11','c07_12','c07_13','c07_14','c07_18','c07_24','c07_25'},
}
