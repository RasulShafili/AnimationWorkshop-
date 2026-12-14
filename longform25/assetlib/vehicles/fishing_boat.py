"""Contacts in metres above still water. Rotate with hull for rock."""
from ..core import _save, _grad, _shape, _line, _box, _oval, _word, _path
from math import sin, cos, radians, pi

meta=dict(name="Harbor fishing boat",size_m=(6.5,3.95),anchor="waterline centre",
          contacts=dict(deck=.54,stand=((-2,.54),(-1.12,.54)),grip=(.94,1.79),bell_grip=(-.63,1.57)),
          animatable={"rock":(-1,1)})


def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    with _save(c):
        c.translate(x,ground_y)
        c.scale(facing*px_per_m/100,px_per_m/100)
        c.rotate(radians(4*max(-1,min(1,(state or {}).get("rock",0)))))
        c.set_line_join(1)
        c.set_line_cap(1)
        steel="46536a"
        trim="897d70"
        cream="fff4db"
        brass="99612f"
        def rod(pts,w=6):
            _line(c,pts,steel,w)
            _line(c,pts,"ccd6d6",w*.48)
        # Outboard, swivel bracket, skeg and propeller.
        _shape(c,[(-311,-24),(-276,-24),(-289,37),(-300,59),(-305,23)],steel,"303d52",2)
        _box(c,-319,21,33,10,5,"77879a",steel,2)
        for d in (-1,1):
            _oval(c,-318,26+d*10,5,12,"abbcc1",steel,2)
        rod([(-298,-32),(-275,-57),(-254,-46)],13)
        _box(c,-325,-82,55,61,13,_grad(-82,-20,"7788a0","344059"),"283345",2)
        _box(c,-324,-53,52,7,2,"ff8351")
        for y in (-70,-64):
            _line(c,[(-317,y),(-294,y)],"313c51",3)
        _box(c,-263,-54,486,12,2,"c38955",brass,2)
        for a in (-249,-151,-52,187,254):
            rod([(a,-55),(a,-115)])
        rod([(-249,-115),(-25,-115)])
        rod([(154,-115),(254,-115),(293,-91)])
        # Wheelhouse with open sliding side.
        _shape(c,[(-33,-58),(-24,-246),(133,-246),(174,-132),(178,-57)],
               _grad(-246,-58,cream,"dcccb2"),trim,2)
        _shape(c,[(-16,-233),(124,-233),(156,-136),(-20,-136)],_grad(-235,-130,"44708a","a3d6db"),steel,3)
        for a in (17,36,101):
            _shape(c,[(a,-230),(a+10,-230),(a-22,-140),(a-32,-140)],"f5ffff54")
        _box(c,59,-235,9,102,1,cream,trim,1.5)
        _box(c,-16,-133,79,77,3,"f9edd5",trim,1.5)
        _box(c,-10,-124,24,5,2,steel)
        for b in (-118,-80):
            _box(c,55,b,12,7,1,"afbac0",steel,1)
        _shape(c,[(105,-134),(119,-164),(151,-167),(165,-134)],steel)
        rod([(130,-149),(89,-159)],9)
        with _save(c):
            c.translate(89,-159)
            c.rotate(.23)
            _oval(c,0,0,10,21,"00000000","303c50",5)
            for a,b in ((0,-20),(-9,9),(9,9)):
                _line(c,[(0,0),(a,b)],steel,3)
            _oval(c,0,0,5,5,"deded3",steel,2)
        rod([(20,-244),(11,-336)],4)
        _box(c,71,-277,21,25,8,_grad(-277,-252,"ffe793","ff8033"),brass,2)
        _box(c,65,-261,33,9,3,steel)
        _box(c,-43,-258,198,15,6,_grad(-258,-243,"ff9861","dc5432"),"a33f2b",2)
        _line(c,[(-36,-254),(145,-254)],"ffce93",3)
        # Brass bell and knotted pull.
        rod([(-39,-68),(-39,-219),(-64,-219),(-64,-208)],7)
        _line(c,[(-63,-186),(-63,-157)],brass,4)
        _oval(c,-63,-157,5,6,"e9ac4d",brass,2)
        _shape(c,[(-83,-177),(-71,-188,-82,-207,-63,-208),(-44,-207,-55,-188,-43,-177)],
               _grad(-209,-177,"ffed98","efa635","ffda66"),brass,2)
        _box(c,-85,-181,44,6,2,"ffd675",brass,2)
        _line(c,[(-69,-201),(-72,-187)],"fff6bc",4)
        hull=[(-267,-75),(30,-65,199,-83,325,-107),(297,-36,257,10,200,34),(-235,34)]
        _shape(c,hull,_grad(-95,34,"fffdf0","eee3ce","c1b3a6"),trim,2)
        with _save(c):
            _path(c,hull)
            c.clip()
            _shape(c,[(-277,-37),(60,-29,197,-44,330,-80),(320,42),(-276,42)],_grad(-74,21,"35889a","13506c"))
            _box(c,-270,0,600,45,0,"ab4837")
            _box(c,-270,-4,600,7,0,"ffc266")
            _line(c,[(-259,-45),(53,-36,200,-51,321,-86)],"e87741",5)
        _line(c,hull[:2],steel,10)
        _line(c,hull[:2],"a6b6be",3)
        for a,b in [(-212,-74),(235,-92)]:
            rod([(a-13,b-7),(a+13,b-7)])
            rod([(a,b),(a,b-7)])
        for a,b in [(-163,-73),(159,-84)]:
            _line(c,[(a,-115),(a,b+14)],brass,4)
            _box(c,a-11,b+9,22,61,10,_grad(b+8,b+70,"fffef3","c0d6e2"),steel,2)
            for j in (10,59):
                _box(c,a-9,b+j,18,11,5,"355572")
            _line(c,[(a-6,b+25),(a-6,b+51)],"ffffff",3)
        for a,b in [(-105,-77),(202,-88)]:
            for i in range(4):
                _oval(c,a,b,20-4*i,26-4*i,"00000000",brass,6)
                _oval(c,a,b,20-4*i,26-4*i,"00000000","f6ca83",3)
            _line(c,[(a-7,b-19),(a+7,b-19)],brass,6)
