"""First snow. The opening worm and mop are match cuts later on."""
from math import sin,cos,pi
import lc_kit as q
from lc_kit import Frame,box,line,oval,rect,T,grad,INSERT,ramp
CUTS=[]
B='BEN'
def hall(v):return 'lc_cafeteria+'+v+'+withsnow'
K='lc_kitchen+snow'
S='lc_kitchen+sink+withsnow'
P='lc_kitchen+stove+withsnow'
H=hall('dance')
L=hall('low')
A='lc_cafeteria+snow'
Z='lc_stadium'
def seq(lid,keys,views,*words):
    beats=[]
    for key,v in zip(keys,views):
        n=1+sum(len(row[1]) for row in CUTS)+len(beats)
        name=f'c01_{n}'
        globals()[name]=lambda s,n=n:draw(s,n)
        beats.append(q.cut(key,name,v,push=v!='wide'))
    CUTS.append(('c01_n'+str(lid),beats,[(w,(i+1)/len(beats)) for i,w in enumerate(words)]))
seq(1,[L,H,hall('six'),L,L],[q.LENSES['WORM'],'wide',(710,638,1.23),(1110,1110,2.03),(1242,1120,3.08)],'dancing','tables',"headmaster's",'worm')
seq(2,[A,A],[INSERT,INSERT],"it's beans")
seq(3,[A]*4,[(439,698,2.23),(363,632,3.42),(318,729,2.53),(488,814,1.91)],'laughing','has','radiator')
seq(4,[hall('gallery'),P,S,S,S],['wide',(707,790,1.66),(1020,742,1.26),(746,628,3.35),q.LENSES['MOP']],'cook','you','hairnet','mop')
seq(5,[P,S,A,A,A,P,A],[(877,684,1.86),(1160,721,.99),'wall',(1635,773,2.70),(1650,817,2.68),(950,658,2.45),(1635,747,3.18)],'nobody','because','eat','they','felt','made')
seq(6,[S],[(984,729,1.64)])
seq(7,['lc_town',Z,Z,Z],[INSERT,q.LENSES['BOWL'],(1190,593,2.74),'wide'],'forty','cry',"it'll")
def calendar(c,t):
    grad(c,-700,-400,1400,800,'594133','c88250')
    box(c,-418,-224,836,448,'fff5d8',19,6)
    box(c,-418,-224,836,96,'b73939',16,4)
    T.text(c,0,-177,'TOWN HALL     •     NOV / DEC',704,47,'ffffff')
    for j in range(7):
        x=-326+108*j
        box(c,x-48,-60,96,142,'f7deb6',8,2)
        T.text(c,x,13,str([3,10,17,24,1,8,20][j]),81,60)
        if t>j*.19:line(c,[(x-35,56),(x+34,-34)],'c44531',9)
    T.text(c,-154,149,'NOVEMBER',344,35)
    T.text(c,215,149,'DECEMBER',265,35)
def math(f,n):
    t=f.t
    u=ramp(t,0,.53) if n==10 else float(n>10)
    def rail(c):
        for j in range(9):
            box(c,26+32*j,804,31,298,'ddd6bd',14,4)
        box(c,19,800,305,27,'fff6db',10,4)
    f.put(1031,rail)
    def paper(c,r):
        x,y=r['hands']['l']
        if n<11:
            c.save();c.translate(x-52+60*u,y-39+470*u*u);c.rotate(-.14+.19*u)
            box(c,-80,-58,160,116,'fff4d9',3,3)
            T.text(c,0,0,'2 + 2 = 5',144,31)
            c.restore();q.M._hands(c,dict(who='MATH',r=r))
    def grip(p):
        return q.A.touch(dict(p,emo='laugh',root_y=.012*sin(t*17)+.019*u), 'MATH',365,1060,f.s.scale(1060),l=(233,737+72*u),r=(307,813)) if n>=10 else q.A.touch(dict(p,emo='laugh' if n==9 else 'neutral',blink=int(n==9)),'MATH',365,1060,f.s.scale(1060),l=(249,754))
    f.on('MATH',at=(365,1060),d=-1,emo='laugh',over=grip,after=paper)
def draw(s,n):
    t=s.u
    for num,lens,dt in pickups(s.shot,t):n=num
    with Frame(s,set_live=n!=25) as f:
        if n<25:f.opts.update(steam=False,crowd=n in (1,2,3,4,5,12,18),mood="dance")
        if n in (1,4,5):q.WORM(f)
        elif n in (2,3,12):q.DANCE(f)
        elif n==6:q.sign(f,'TUESDAY   NOV 3')
        elif n==7:q.BEANS(f)
        elif n<=11:math(f,n)
        elif n in (13,17,22):
            if n!=13:f.on(B,at=(1015,1050),emo='laugh',over={'blink':1,'root_y':.015*sin(8*t)})
            f.put(1800,lambda c:T.steam(c,743,817,'joy',1,t,scale=3))
        elif n in (14,15,16,18):
            if n==16:q.MOP(f)
            else:f.carry(B,'mop','left',emo='surprise' if n==15 else 'neutral')
        elif n in (19,20,21,23):
            phase=(s.u+s.shot.start/30-next(x for x,y,w in s.shot.line['words'] if w=='eat')+.34) if n!=23 else 3
            f.taste('DEX','joy',at='wall',seat='left',kind='beans',start=t-phase)
            f.seat('NIA','right','table',eat=False,emo='surprise')
            f.put(1310,lambda c:T.dish(c,'beans',1828,981,'joy',t,1.23,bitten=t+phase>.55))
        elif n==24:
            f.actor(B,1040,lambda c:T.carry(c,B,'mop',740,1040,t,1,s.scale(1040),p=dict(q.C.pose(B,t,1,'laugh','net'),lean=.15*sin(6*t),root_y=.023*sin(12*t)),angle=.12*sin(6*t)))
        elif n==25:q.insert(f,calendar)
        elif n==26:q.BOWL(f)
        else:
            f.opts=dict(view='mic',mic=False,screen='',cry=ramp(t,0,1) if n==27 else 1,snow=1)
            if n==27:f.on('DEX',emo='cry',over={'look':(0,-.5)})

# A few cutaways last less than filmkit's minimum 48-frame slot.
# Retain each lens inside the same plate and cut on its aligned word.
PICKUPS={}
for idx,groups in [(0,[(3,4)]),(2,[(0,1),(2,3)]),(3,[(2,3)]),(4,[(2,3),(2,4)])]:
    lid,beats,cues=CUTS[idx]
    for a,b in groups:
        assert beats[a][0]==beats[b][0]
        PICKUPS.setdefault(beats[a][3],[]).append((cues[b-1][0],beats[b][1],int(beats[b][3][4:])))
    for a,b in reversed(groups):
        del beats[b],cues[b-1]
def pickups(shot,u):
    for word,lens,num in PICKUPS.get(shot.action,()):
        when=next(a for a,b,w in shot.line['words'] if w.lower().strip('.,!?')==word)-shot.start/30
        if u>=when:yield num,lens,u-when
def move(cam,shot,u):
    for n,(x,y,z),dt in pickups(shot,u):
        cam=dict(cam,cx=x,cy=y,z=z*(1+.025*dt))
    return cam

# Gallery dancers are on the transformed table banks. The tiny dancers
# beyond the sink are through the hatch on cafeteria tables, not kitchen tile.
WAIVE={'FEET_OFF_FLOOR':{'c01_12','c01_18'}}
