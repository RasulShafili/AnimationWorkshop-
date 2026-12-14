"""Stage at 155 px/m for a 1920 wide crop. Floor y is the seating baseline."""
from ..core import _save, _grad, _shape, _line, _box, _oval, _word, _path
from math import sin, cos, radians, pi

meta=dict(name="Gate 12",size_m=(12.39,6.97),contacts=dict(seat=.46,counter=1.08,
          seats=tuple(((a-960)/155,.46) for a in (682,790,898,1006,1192,1300,1408))),
          suitcase_m=(.46,1.05),animatable=("suitcase",))
metal="53677c"
navy="253950"
silver="dce6ea"


def draw_suitcase(c,x,ground_y,px_per_m,facing=1,state=None):
    with _save(c):
        c.translate(x,ground_y)
        c.scale(facing*px_per_m/100,px_per_m/100)
        for d in (-1,1):
            _box(c,8*d-1.4,-101,2.8,39,.5,silver,metal,.7)
            _box(c,16*d-3,-9,6,6,1,metal,navy,.6)
            _oval(c,16*d,-3.3,3.2,3,navy,metal,.5)
            _oval(c,16*d,-3.3,1.3,1.3,"94a7b6")
        _box(c,-11,-105,22,6,2,metal,navy,.8)
        _box(c,-8,-75,16,6,2,metal,navy,.7)
        _box(c,-23,-71,46,64,7,_grad(-71,-7,"ffaf60","ed6438","c74b30"),"993f30",.9)
        _box(c,-21,-69,37,59,6,_grad(-69,-10,"ffbb6a","ef6f3f"),"c95431",.8)
        for i in range(-15,15,7):
            _box(c,i,-62,3,45,1.5,"dd6034")
            _box(c,i,-62,1,44,.5,"ffce86")
        _box(c,17,-66,2,53,1,metal)
        _box(c,16,-52,4,8,1,silver,metal,.6)
        _line(c,[(7,-74),(13,-63)],navy,1)
        c.translate(12,-64)
        c.rotate(-.24)
        _box(c,-4,0,8,13,1,"fff5d2","aa723f",.5)
        _oval(c,0,2,1,1,metal)
        for i in (5,7,9):
            _line(c,[(-2,i),(2,i)],metal,.5)


def _plane(c):
    edge="798fa4"
    for a in (195,615,645):
        _box(c,a-6,84,12,61,1,silver,metal,3)
        _line(c,[(a,131),(a+22,90)],metal,5)
        _oval(c,a,144,15,15,"394659",navy,2)
        _oval(c,a,144,7,7,"aebcc9")
    _shape(c,[(838,24),(1004,-142),(1057,-142),(1023,43)],_grad(-140,30,"358fc5","22518e"),"285887",3)
    _shape(c,[(929,-37),(1047,-105),(1040,-75)],"9ce0eb")
    body=[(0,69),(0,50,49,41,85,12),(111,-6,150,-7,198,-7),(835,-7),
          (939,-7,998,12,1095,32),(1006,73,849,102,762,102),(145,102),(70,101,0,95,0,69)]
    _shape(c,body,_grad(-5,100,"ffffff","f4f7fa","a4bccb"),edge,2)
    _shape(c,[(10,57),(780,57),(880,57,996,41,1084,31),(929,70),(750,73),(2,68)],"307bbb")
    _shape(c,[(53,36),(87,13),(136,13),(124,34)],navy)
    _line(c,[(98,11),(87,37)],"f6fcff",5)
    for a in range(216,866,21):
        if not 492<a<555:
            _box(c,a,22,11,18,5,metal,edge,1)
    for a in (158,503,875):
        _box(c,a,10,32,73,5,"edf3f6",edge,2)
        _box(c,a+9,21,13,16,4,metal)
        _box(c,a+19,47,8,3,1,edge)
    _shape(c,[(928,41),(1102,-9),(1145,-9),(1018,47)],silver,edge,2)
    _shape(c,[(421,77),(827,17),(858,-5),(848,24),(588,88)],silver,edge,2)
    _shape(c,[(435,79),(583,79),(685,60),(581,95)],edge)
    _shape(c,[(390,73),(482,74),(546,97),(533,120),(402,133)],_grad(73,133,"ffffff","79a0bd"),metal,2)
    _oval(c,394,103,20,31,silver,edge,2)
    _oval(c,394,103,14,25,navy)
    _oval(c,397,103,5,8,edge)


def _plant(c,x,y,s):
    with _save(c):
        c.translate(x,y)
        c.scale(s,s)
        for i in range(-3,4):
            a=i*12
            b=-141+abs(i)*19
            _line(c,[(0,-40),(a,b)],"397566",2)
            _shape(c,[(0,-50),(a-19,b+27,a-12,b+24,a,b),(a+20,b+20,a+13,b+31,0,-50)],
                   "54a879" if i%2 else "338b73","29725d",1)
            _line(c,[(0,-50),(a,b+9)],"a3d583",1)
        _shape(c,[(-27,-51),(27,-51),(20,0),(-20,0)],_grad(-51,0,"bbcbd1","fdf9eb"),"92a6ac",1)
        _box(c,-29,-54,58,8,2,"fffdf0","9cadb1",1)


def draw_hall(c,W,H,px_per_m,floor_y):
    with _save(c):
        c.set_line_join(1)
        c.set_line_cap(1)
        s=px_per_m/155
        c.translate(W/2,floor_y)
        c.scale(s,s)
        c.translate(-960,-755)
        left,top,right,bottom=c.clip_extents()
        bottom=max(bottom,755+(H-floor_y)/s)
        _box(c,left,top,right-left,580-top,0,_grad(35,540,"73bde9","fff8e2"))
        for a,b in [(1230,198),(630,319),(1820,266)]:
            for dx,r in [(-90,39),(-36,68),(33,54),(98,31)]:
                _oval(c,a+dx,b-r*.4,r,r*.62,"fffdf5")
        _box(c,left,448,right-left,141,0,"aebec8")
        for a in range(int(left),int(right),137):
            _box(c,a,408+a%31,130,46,0,"9fb8c7")
            _box(c,a,421+a%31,130,7,0,"7995ae")
            _box(c,a,481,95,6,0,"fff8df")
        _line(c,[(0,545),(1920,545)],"ffdf83",6)
        with _save(c):
            c.translate(663,357)
            _plane(c)
        for a in range(-2130,4000,363):
            _shape(c,[(a+190,50),(a+264,50),(a+27,580),(a-47,580)],"ffffff29")
            _box(c,a,0,17,590,0,silver,metal,1.6)
            _box(c,a+12,0,5,590,0,"91a6b6")
        for b,h in [(0,60),(264,12),(562,24)]:
            _box(c,left,b,right-left,h,0,_grad(b,b+h,"f5faf8","b3c4cc"),metal,2)
        for a in range(55,1950,370):
            _box(c,a,16,238,14,6,"fffdea","aabcc7",2)
        _box(c,left,586,right-left,bottom-586,0,_grad(586,bottom,"bdcdd3","f2efe4"))
        for a in range(-3100,5100,190):
            _line(c,[(a,586),(a+(a-960)*(bottom-586)/440,bottom)],"95acb9",1.6)
        for b in (608,649,713,813,970):
            _line(c,[(left,b),(right,b)],"95acb9",2)
        # Suspended departures display.
        for a in (131,604):
            _box(c,a,0,12,118,1,metal,navy,2)
        _box(c,45,91,649,290,12,metal,navy,3)
        _box(c,54,100,631,271,6,"172e46")
        _word(c,"DEPARTURES",78,117,243,25,"ffd566")
        for a,t,w in zip((80,212,417,529),("TIME","CITY","GATE","STATUS"),(51,48,52,76)):
            _word(c,t,a,157,w,13,"97bed5")
        for i,row in enumerate([("09:10","LONDON","08","ON TIME"),("09:35","ATHENS","12","BOARDING"),
                                ("10:00","PARIS","04","ON TIME"),("10:45","ROME","16","ON TIME")]):
            b=180+i*46
            _box(c,64,b,611,41,3,"167c74" if i==1 else "273f59")
            for a,t,w in zip((79,211,418,530),row,(79,len(row[1])*16,82,len(row[3])*15)):
                _word(c,t if a!=418 else "GATE "+t,a,b+11,w,18,"ffdc73" if i==1 else "f4fafb")
        # Gate marker and staffed counter.
        _box(c,1801,186,18,503,2,silver,metal,2)
        _box(c,1774,680,72,10,4,metal)
        _box(c,1717,97,184,132,10,navy,metal,4)
        _word(c,"12",1756,122,103,78,"ffdb63")
        _box(c,57,555,445,165,9,_grad(555,720,"b0c0c8","f3f7f3"),metal,2)
        _box(c,69,579,421,102,6,"277487","235066",2)
        _word(c,"CHECK-IN",181,615,196,29,"ffffff")
        _box(c,50,545,460,21,6,navy)
        _box(c,67,710,425,10,2,metal)
        _box(c,159,491,18,55,2,metal)
        _box(c,81,430,176,99,7,navy,metal,3)
        _box(c,144,473,52,8,4,metal)
        for i in range(3):
            _box(c,372,512+11*i,81,10,2,"fff4d6","b09e83",1)
        _plant(c,551,696,1.32)
        _plant(c,1803,755,1.1)
        for start,n in [(682,4),(1192,3)]:
            for a in (start,start+108*(n-1)):
                _box(c,a-9,683,18,67,3,silver,metal,2)
                _box(c,a-39,746,78,9,4,metal)
            _box(c,start-48,682,108*n-12,17,4,metal,navy,2)
            for a in range(start,start+n*108,108):
                _box(c,a-49,594,98,83,12,_grad(594,677,"5386ac","284d78"),navy,2)
                _line(c,[(a-40,613),(a-40,608,a-38,603,a-32,603),(a+33,603)],"8abbce",3)
                _box(c,a-50,674,100,15,6,"42769d",navy,2)
            for a in range(start-54,start+n*108,108):
                _box(c,a-4,641,8,53,2,silver,metal,2)
                _box(c,a-8,637,16,10,4,navy)
        draw_suitcase(c,1534,756,155)
        draw_suitcase(c,1624,737,135,-1)


def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    with _save(c):
        c.translate(x,ground_y)
        width=12.39*px_per_m
        c.translate(-width/2,0)
        draw_hall(c,width,6.97*px_per_m,px_per_m,0)
