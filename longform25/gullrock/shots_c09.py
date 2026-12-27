"""Wednesday. The last light and the choice."""
import gr_kit as q
from gr_kit import Frame, T, P, C, K, box, rect, oval, line, halo, ramp, sin, pi
B,A='BEN','ARTHUR'
cell='gr_cell:storm'
win=cell+'+window'
side=cell+'+side'
wall='gr_seawall+storm'
long='gr_seawall+long'
hall='gr_corridor:storm'
CUTS=[]
def seq(lid,start,views,*words):
    beats=[]
    for i,(stage,cam) in enumerate(views,start):
        name='c09_'+str(i)
        if cam in ('BARS','LAMP'):beats.append(q.reprise(stage,name,cam))
        else:beats.append(q.cut(stage,name,cam,dlg=lid[0]!='n'))
    CUTS.append(('c09_'+lid,beats,[(w,i/len(views)) for i,w in enumerate(words,1)]))
seq('n1',1,[('gr_cell:day',(1410,740,1.12)),('gr_cell:day',q.INSERT),('gr_cell:day',(1270,760,1.48))],'he wrote','but')
seq('n2',4,[('gr_pier+cell',(1200,675,1.05)),('gr_pier',(1200,720,1.94)),('gr_pier+rain',(1190,863,2.05))],"she's put","she only")
seq('n3',7,[('gr_pier+rain',(1200,1050,2.9)),('gr_pier+storm','wide')],'by ten')
seq('n4',9,[(win,'LAMP'),('gr_elsie+window',(762,650,2.6))],"it's very")
seq('n5',11,[(win,'LAMP')])
seq('n6',12,[(cell,(1530,756,1.1)),(cell,(1480,664,2.55))],'in')
seq('n7',14,[(hall,(1180,761,1.39)),(wall,(1200,658,1.7)),('gr_flood+square','wide'),(long,(1200,675,.81))],'the sea','half','every')
seq('n8',18,[(win,'BARS'),(cell+'+outside',(1000,531,1.19)),(long,(1200,675,.82))],'one leg',"there's a white")
seq('n9',21,[(wall,(1200,774,1.52)),(long,(1200,675,.82)),(win,(1200,673,1.1))],'but','and')
seq('n10',24,[(side,(1200,672,1.19)),(hall,(1200,650,.81))],'behind')
for i,lid in enumerate(('a1','b1','a2'),26):seq(lid,i,[(side,(1347,623,1.98 if i==27 else 2.14))])
seq('n11',29,[(cell,(1200,580,1.09)),(cell+'+reverse',(1190,707,1.42)),(hall,(1215,687,1.19))],'you go','you take it')
PAN={'c09_25':(0,0),'c09_15':(0,-135)}
def note(f):
    f.opts["suitcase"]=False
    f.put(1120,lambda c:T.suitcase(c,1830,1000,1.66,True,False))
    f.put(765,lambda c:T.prop(c,'letter',1190,748,1.55,-.06,name='ELSIE'))
    f.on(A,at=(1540,1053),d=-1,emo='worried',over=dict(look=(-.65,.5)))
def c09_1(s):
    with Frame(s,drawer=.75) as f:note(f)
def c09_2(s):
    with Frame(s) as f:q.letter(f)
def c09_3(s):
    with Frame(s) as f:
        note(f)
        f.walk(B,(1370,1190),(650,1190),emo='holding')
def c09_4(s):
    with Frame(s,dot=True):pass
def c09_5(s):
    with Frame(s) as f:
        f.on('ELSIE',at=(1200,978),emo='worried',over=dict(reach={"r":(.139,-.404-.018*sin(f.t*4))},elbows={"r":(.21,-.41)},arms_front=True,look=(.85,-.2)))
        f.put(1320,lambda c:q.poly(c,[(0,780),(730+720*f.p,780),(1290+740*f.p,1350),(0,1350)],'273851',0,.22))
def c09_6(s):
    with Frame(s,rain=.01+.16*ramp(s.u,1.22,2.6)) as f:
        f.walk('ELSIE',(1200,978),(830,978),t0=1.42,emo='worried')
def c09_7(s):
    with Frame(s,rain=.16+.74*ramp(s.u,1,4)) as f:
        def rings(c):
            for i in range(47):
                u=(f.t*2+i*.381)%1
                oval(c,800+i*173%800,926+i*73%270,29*u,6*u,'c8f4ff',0,(1-u)*.68)
        f.put(1300,rings)
def c09_8(s):
    with Frame(s):pass
def c09_9(s):
    with Frame(s) as f:
        q.LAMP(f,True)
        if s.t<next(t for t,_,w in s.shot.line['words'] if w=='out.'):
            def town(c):
                for i in range(20,38):
                    x=240+(i*42-795)*2.4
                    y=75+(274-i*17%34)*2.4
                    halo(c,x,y,45,36,'ffc255',.7)
                    rect(c,x,y,14,16,'ffe09a')
            f.put(160,town)
def c09_10(s):
    with Frame(s,lamp=False) as f:
        f.actor('ELSIE',920,lambda c:q.M.draw(c,'sit','ELSIE',624,816,f.t,1,.78,seat=(624,730),over=dict(C.wardrobe('ELSIE','coat','dry'),emo='worried',reach={'r':(.35,-.5+.05*sin(f.t*2))})))
        f.put(935,lambda c:T.lamp(c,818,740,1.75,True,f.t))
def c09_11(s):
    with Frame(s) as f:q.LAMP(f)
def c09_12(s):
    with Frame(s) as f:s.rise(A,'arthur',(1480,1050),t0=.04,**f._args(A,dict(emo='worried')))
def c09_13(s):
    with Frame(s) as f:f.on(A,at=(1480,1050),d=-1,emo='holding',over=dict(reach={"l":(-.35,-.68)},look=(-.85,-.4)))
def radio(c,x,y,t):
    line(c,[(x+34,y),(x+31+3*sin(t*30),y-148)],'162027',9)
    box(c,x-39,y-58,84,112,'263039',10,5)
    rect(c,x-25,y-42,53,24,'abd487')
    for k in range(4):line(c,[(x-25,y+k*9),(x+27,y+k*9)],'111824',5)
    oval(c,x+30,y-47,6,6,'ff9230')
def c09_14(s):
    with Frame(s) as f:
        for j,x in enumerate((763,1015,1340,1590)):
            f.on('GUARD'+str(j+1),at=(x,1000+35*(j%2)),d=1 if j<2 else -1,emo='worried',
                 over=dict(look=(.6 if j<2 else -.6,.4),**({'reach':{'r':(.215,-.5)},'arms_front':True} if j==1 else {})),
                 after=(lambda c,r:radio(c,*r['hands']['r'],f.t)) if j==1 else None)
def c09_15(s):
    with Frame(s,crack=ramp(s.u,0,1.25)):pass
def c09_16(s):
    with Frame(s):pass
def crew(f):
    def draw(c,i,k,t):
        if i in (2,5,8,12,16,19,24):
            c.scale(k,k)
            # Tiny town fire crew, helmets and high visibility bands.
            c.rotate(.08*sin(i+2*t))
            for d in (-1,1):
                line(c,[(d*39,-156),(d*57,-85),(d*80,-13)],'242e3c',41)
                line(c,[(d*80,-13),(d*94,-13)],'111d2b',32)
            box(c,-68,-277,136,140,'674a34',22,6)
            rect(c,-68,-211,136,24,'fbd85b')
            for d in (-1,1):
                line(c,[(d*51,-240),(d*113,-209),(d*111,-308)],'785237',34)
                oval(c,d*111,-315,21,25,P.ink)
            oval(c,0,-322,71,70,('bf7852','905237','dfad7f')[i%3],6)
            oval(c,0,-351,84,59,'f8bb42',6)
            box(c,-96,-343,192,25,'ffcd54',8,5)
    f.opts.update(pusher=draw)
def c09_17(s):
    with Frame(s) as f:crew(f)
def c09_18(s):
    with Frame(s) as f:q.BARS(f,.71*ramp(f.p),False)
def c09_19(s):
    with Frame(s) as f:
        q.climb(f,.58-.15*ramp(f.p,0,.6),out=True,jar=False)
        flash(f,'lightning')
def flash(f,word):
    dt=f.s.t-next(t for t,_,w in f.s.shot.line['words'] if w.lower().startswith(word))
    f.put(2100,lambda c:rect(c,0,0,2400,1350,'e4fdff',max(0,.65-abs(dt)*4,.37-abs(dt-.25)*6)))
def seam(f,p):
    crew(f)
    def draw(c):
        pts=[(x,531+.039*x+(1-x/2400)*sin(x*.16)*12) for x in range(0,int(2100*p)+1,18)]
        if len(pts)>1:line(c,pts,'ecffff',10)
    f.put(765,draw)
def c09_20(s):
    with Frame(s) as f:seam(f,.13+.87*ramp(f.p))
def c09_21(s):
    with Frame(s,crack=1) as f:
        def firefighter(c,j):
            r=q.brace(c,'GUARD'+str(j+1),1010+j*382,1050,1,f.t,.6+.4*sin(f.t*3))
            x,y,h=r['head']
            oval(c,x,y-.55*h,1.09*h,.84*h,'f6b733',5)
            box(c,x-1.19*h,y-.29*h,2.38*h,.27*h,'ffd15c',9,4)
            box(c,x-.15*h,y-1.46*h,.3*h,1.14*h,'ffc852',7,4)
            line(c,[(x-.98*h,y-.59*h),(x+.98*h,y-.59*h)],'fff3a2',9)
        for j in range(2):f.put(1050,lambda c,j=j:firefighter(c,j))
def c09_22(s):
    with Frame(s) as f:seam(f,1)
def c09_23(s):
    with Frame(s,open=.71) as f:
        def palms(c):
            for d in (-1,1):
                c.save();c.translate(1200+d*285,852+64*f.p);c.scale(d*4,4)
                T.palm(c)
                T.finger(c,[(6,10),(-15,18),(-29,7)],11)
                for i in range(4):T.finger(c,[(i*9-4,-8),(i*10-6,-34),(i*11-8,-48+f.p*19+abs(i-1)*4)],8)
                c.restore()
        f.put(1190,palms)
def choice(s):
    with Frame(s,open=.71,set_live=False) as f:
        # Opposite wall axis, with the door to Ben's right.
        def mirror(z,fn):
            def paint(c):
                c.save();c.translate(2400,0);c.scale(-1,1);fn(c);c.restore()
            f.put(z,paint)
        mirror(-1,lambda c:(c.set_source_surface(__import__('filmkit.core',fromlist=['background']).background(side,'medium',1)),c.paint()))
        P.cell_live(mirror,f.t,'storm','side',open=.71,lamp_on=False,suitcase=False)
        f.on(B,at=(1190,1030),emo='holding',over=dict(look=(.77,.28)))
        f.on(A,at=(1505,1030),d=-1,emo='worried' if f.id=='c09_a1' else 'holding',over=dict(look=(-.8,-.25)))
c09_24=c09_26=c09_27=c09_28=choice
def c09_25(s):
    with Frame(s) as f:
        for i,who in enumerate(('TINA','BORIS',None,'FINCH','GR001','GR002')):
            if who:
                def bars(c,i=i):
                    x=220+i*390
                    box(c,x-134,341,268,80,P.iron,2,3)
                    for dx in (-117,-79,69,107):box(c,x+dx,416,13,460,P.light,3,3)
                    box(c,x-134,866,268,58,P.iron,2,3)
                    for d in (-1,1):
                        for j in range(3):line(c,[(x+75*d-9,692+j*9),(x+75*d+9,692+j*9)],K.CAST[who]['skin'],8)
                x=220+i*390
                def prisoner(c,x=x,who=who):
                    p=C.pose(who,f.t,1,'worried')
                    p.update(motion_yaw=0,face_yaw=0,reach=dict(l=(-.22,-.58),r=(.22,-.58)),elbows=dict(l=(-.28,-.425),r=(.28,-.425)))
                    return K.draw(c,who,x,922,p,f.t,.87)
                f.actor(who,960,prisoner)
                f.put(961,bars)
def c09_29(s):
    with Frame(s) as f:
        if f.p<.64:q.climb(f,.52+.48*ramp(f.p,0,.64),jar=False)
        else:
            a=ramp(f.p,.64,.98)
            f.opts['open']=.32
            f.actor(B,1128,lambda c:K.draw(c,B,1200-222*a,756+316*a-65*sin(pi*a),
                    dict(C.pose(B,f.t,-1,'holding'),root_y=.076*(1-a)+.05*sin(pi*a),
                         face_yaw=.36-1.14*a,motion_yaw=-.84*a,lean=.024-.09*sin(pi*a)),
                    f.t,1.19-.11*a))
def c09_30(s):
    with Frame(s) as f:
        # A glance at the latch, then he takes the upright instead.
        lift=ramp(f.p,.37,.62)
        change=ramp(f.p,.70,.91)
        h=K.height(B,s.scale(960))
        def upright(c):
            for y in (583,775):box(c,1418,y,44,34,P.iron,4,4)
            box(c,1427,584,18,224,P.light,5,4)
        f.put(311,upright)
        def grasp(c,r):
            if change>.95:
                x,y=r['hands']['r']
                for i in range(3):T.finger(c,[(x-10,y-7+i*8),(x+11,y-7+i*8)],7)
        f.walk(B,(773,960),(1284,960),emo='holding',after=grasp,
               over=lambda p:dict(look=(.8,-.31+.4*change),reach={
                   "r":(.14*(1-lift)+(73+79*change)*lift/h,-.31*(1-lift)-(405-104*change)*lift/h)}))
def c09_31(s):
    with Frame(s) as f:q.unhinge(f)

AIR={'c09_18','c09_19','c09_29'}  # window and table
def move(camera,shot,u):
    if shot.action=="c09_25":return dict(camera,cx=1200,cy=650,z=.805+.009*u)
    if shot.action in ('c09_24','c09_25','c09_26','c09_27','c09_28','c09_13','c09_19','c09_30'):
        return dict(camera,cx=shot.camera[0],cy=shot.camera[1])
    return camera

WAIVE={'FEET_OFF_FLOOR':{
    'c09_12', # Starts seated on the actual right bed, off the aisle polygon.
    'c09_25', # The five people are inside the cells on the raised threshold.
}}
