"""Inward. Each numbered beat corresponds to one storyboard row."""
import gr_kit as q
from gr_kit import T, P, ramp, oval, line, box
CUTS=[]
B,A,W='BEN','ARTHUR','WARDEN'
C='gr_cell:sunrise'
O=C+'+outside'
V=C+'+window'
H='gr_hall'
Y='gr_yard:storm+hole'
F='gr_yard:sunrise+fog'
def seq(lid,words,*shots):
    beats=[]
    for i,(key,view,fn) in enumerate(shots,1):
        name='inward_'+lid+str(i)
        def act(s,fn=fn):
            with q.Frame(s) as f:fn(f)
        globals()[name]=act
        dlg=lid in ('a1','b1')
        beats.append(q.reprise(key,name,view,dlg) if isinstance(view,str) and view in q.VIEWS else q.cut(key,name,view,dlg=dlg,push=True))
    CUTS.append(('c01_'+lid,beats,[(w,i/len(beats)) for i,w in enumerate(words.split('|') if words else [],1)]))

def wall(f):
    def inside(c):
        c.save()
        c.rectangle(574,152,864,540);c.clip()
        P.masonry(c,574,152,864,540,'night',108)
        P.lamp(c,1222,370,.69)
        c.restore()
    f.put(185,inside)

HEAD_DY,HEAD_K=345,1.25
def inward(f,start=0):
    wall(f)
    u=ramp(f.p)
    a=start+(1-start)*u
    bend=.54+.18*a
    f.opts.update(open=bend,bar_z=700)
    def back(c):
        T.place(c,1006,152,1.08,0)
        y=335-66*a
        # One knee comes to rest on the stone. The trailing foot follows.
        for d in (-1,1):
            knee=(d*53,480 if d>0 else y+187)
            shoe=(d*43,508-12*a if d>0 else y+256)
            for col,w in [('222034',48),('383543',39)]:
                line(c,[(d*23,y+105),knee,shoe],col,w)
            for j in range(3):
                h=(j+.4)/3
                x=d*(23+30*h)
                b=(y+105)*(1-h)+knee[1]*h
                line(c,[(x-17,b),(x+17,b)],'f3e7ce',11)
            oval(c,*shoe,24,17,'f7eee0',4)
            oval(c,shoe[0],shoe[1]+5,17,9,'b29d8b',2)
        for d in (-1,1):
            gy=280
            x=d*(80+160*bend*q.sin(q.pi*gy/500)**2)
            for col,w in [('1d263f',41),('2675cc',32)]:
                line(c,[(d*43,y),(d*104,y+48),(x,gy)],col,w)
            oval(c,x,gy,20,21,T.BEN,3)
            for j in (-1,0,1):T.finger(c,[(x+d*12,gy+j*9),(x-d*5,gy+j*9+1)],8)
        box(c,-64,y-30,128,159,'2274cf',27,5)
        # the head is the same rig back view as everywhere else in the film (hair, ears), clipped above the hood
        c.save();c.rectangle(-190,y-330,380,330);c.clip()
        q.K.draw(c,B,0,y+HEAD_DY,dict(q.C.pose(B,f.t,1,'worried',state='dry'),motion_yaw=0,lean=0,root_y=0),f.t,HEAD_K,view='back')
        c.restore()
        oval(c,0,y+1,74,44,'195299',5)
        line(c,[(-58,y-12),(0,y+6),(57,y-12)],'438fe2',7)
        T.prop(c,'jam',57,y+79,1.94,-.14)
        q.poly(c,[(13,y+83),(79,y+92),(70,y+125),(14,y+123)],'1c60af',3)
        c.restore()
    f.put(710,back)
seq('n1','morning',(V,(1200,660,.86),lambda f:q.BARS(f,.44+.22*ramp(f.p))),(O,(1006,482,1.45),lambda f:inward(f,.38)))
def oil(f):
    def tip(c,t):
        v=ramp(f.p,0,.38)
        box(c,-800,157,1600,400,'717a82')
        box(c,-363,-450,62,380,'394255')
        box(c,-400,-140,139,297,'8f5334')
        T.hold_hand(c,80-80*v,122-40*v,'oil',6)
        if f.p>.43:oval(c,-282,-105+40*ramp(f.p,.45,.72),7,11,'ffc047',1)
        T.prop(c,'jam',-481,58,5)
    q.insert(f,tip)
seq('n2','apart|you climb|then|they|you\'ve',
    (V,(1200,563,1.195),lambda f:q.BARS(f,.70+.20*ramp(f.p))),
    (V,(1200,649,1.34),lambda f:q.BARS(f,.90+.10*ramp(f.p))),
    (C,(1200,520,1.32),lambda f:q.climb(f,.50+.50*f.p)),
    (V,'BARS',lambda f:straighten(f)),
    (V,(1190,1036,1.65),lambda f:straighten(f,True)),
    (V,q.INSERT,oil))
def breakfast(f):
    f.seat(A,'arthur',emo='smile',over={'look':(-.7,.25)})
    f.carry(B,'jam',(1400,1060),emo='smile')
seq('a1','',(C,(1650,607,1.96),breakfast))
seq('b1','',(C,(1530,611,1.86),breakfast))
def stain(c,r):
    x,y,h=r['head']
    oval(c,x-.21*h,y+.76*h,.094*h,.075*h,'c62849',1)
    oval(c,x-.15*h,y+.82*h,.045*h,.069*h,'c62849',0,out=False)
def strength(f):
    breakfast(f)
    def lid(c):
        x,y=f.s.rigs[B]['prop']
        k=ramp(f.p,.19,.57)
        T.prop(c,"jam",x,y-8,1.85)
        T.finger(c,[(x-22,y+4),(x-10,y+10),(x+2,y+9)],12)
        box(c,x-14,y-51,48,14,'8e3038',3,2)
        x+=13
        y-=48+23*k
        line(c,[(x-16,y),(x,y+15*k),(x+15,y)],'6f3824',11)
        line(c,[(x-16,y),(x,y+15*k),(x+15,y)],'ffcf42',7)
        T.finger(c,[(x-20,y+24+20*k),(x-22,y+7),(x-13,y)],10)
    f.put(1750,lid)
    f.put(1800,lambda c:stain(c,f.s.rigs[B]))
def nest(f,out):
    if out:
        wall(f)
        q.climb(f,.48-.25*f.p,jar=False)
    else:inward(f)
    def bird(c):
        T.gull(c,1510,1098,'stand',1.45,f.t,-1)
        if out:oval(c,1397,1070,21,28,'fff3ce')
        else:T.gull(c,1397,1098,'stand',.63,f.t,1)
    f.put(1200,bird)
seq('n3',"there's|you escape|every",
    (C,(1450,643,2.78),strength),('gr_rock:sunrise+cliff',(1080,603,.94),lambda f:f.put(1230,lambda c:T.gull(c,847,555,'stand',2,f.t,-1))),
    ('gr_cell:night+outside',(1030,612,.875),lambda f:(wall(f),q.climb(f,.70-.22*f.p,jar=False))),('gr_cell:night+outside',(1160,681,.82),lambda f:nest(f,True)))
def holt(f):
    q.LINE(f)
    f.carry(W,'clicker',(1590,1260),emo='focused',n=209)
seq('n4','because|somebody',(O,(1160,681,.82),lambda f:nest(f,False)),(H,'LINE',q.LINE),(H,(1610,667,2.18),holt))
def count(f):
    q.LINE(f)
    q.CLICK(f)
seq('w1','two hundred and eleven|two hundred and twelve',(H,'CLICK',count),(H,(1199,689,1.39),count),(H,'CLICK',count))
def chin(f):
    q.LINE(f,[211])
    def draw(c):
        p=f.pose(B,-1,'worried')
        p.update(look=(-.45,ramp(f.p,.42,.64)*.6))
        r=q.K.draw(c,B,*P.spot(211),p,f.t,.64)
        stain(c,r)
        return r
    f.actor(B,1131,draw)
seq('n5',"you've",(H,(2178,930,4.05),chin),(H,(2280,902,8.3),chin))
def file(f):
    for i,who in enumerate((B,'BORIS','TINA','FINCH')):
        x=1480-i*294
        f.walk(who,(x,1170),(x+1030,1170),t0=0,emo='worried')
seq('n6','all|walk|and in|the warden',(H,'BOARD',q.BOARD),(Y,'LINE',q.LINE),(Y,(1430,1111,2.35),file),
    ('gr_rock:sunrise+fog','wide',lambda f:None),(F,(1210,705,1.37),lambda f:f.on(W,at=(1200,1190),emo='focused')))

# Deliberate cuts through the rank behind Holt, her counter and Ben.
# GR004, GR009-015 and Finch continue beyond frame. All speaking faces are clear.
_ranks={'inward_w11','inward_w12','inward_w13','inward_n51','inward_n52'}
WAIVE={
    # n2_02 tracks the two thumb pads, leaving Ben's hair beyond the top.
    'HEAD_EDGE':_ranks|{'inward_n43','inward_n22'},
    'EDGE_CUT':_ranks,
    # LINE looks through Holt's eyes before the reverse angle includes her.
    'CUT_GONE':{'inward_n43'},
    # Ben climbs on the window sill outside; only his head is the rig (clipped), there is no floor under it.
    'FEET_OFF_FLOOR':{'inward_n12','inward_n41'},
}

def straighten(f,test=False):
    # POV from inside. Hands come from the room side now. The sine profile
    # also governs the lower grip, where the bar barely deflects.
    u=f.p
    flex=.08*q.sin(5*q.pi*u)*(1-u) if test else 1-ramp(u,.04,.84)
    f.opts.update(open=flex,bar_z=700)
    def grip(c):
        T.prop(c,'jam',746,1164,5.6)
        for d in (-1,1):
            y=250+159*ramp(u,.76,1) if not test else 409
            x=1200+d*2.4*(80+160*flex*q.sin(y*q.pi/500)**2)
            y=75+2.4*y
            T.place(c,x,y,1)
            c.scale(d,1)
            for w,col in [(164,'173969'),(143,'2675d6')]:
                line(c,[(44,52),(223,192),(508,710)],col,w)
            oval(c,34,19,83,86,T.BEN,5)
            for j in range(4):
                yy=-57+34*j
                T.finger(c,[(66,yy+7),(-12,yy),(-42,yy+6)],35)
            T.finger(c,[(70,59),(69,-16),(30,-74),(5,-80)],44)
            c.restore()
    f.put(740,grip)
