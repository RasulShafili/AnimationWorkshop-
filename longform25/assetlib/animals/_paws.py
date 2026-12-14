"""Side-view canine and feline leg contours. Local units are unscaled rig units."""
from math import cos, pi, sin

from ..core import _grad, _line, _path, _save, _shape


def step(phase, reach, clearance):
    """Fore/aft displacement and clearance. Stance lasts 56% of a cycle."""
    t = phase % 1
    if t < .56:
        return reach * (1 - 2*t/.56), 0
    u = (t-.56)/.44
    return -reach*cos(pi*u), clearance*sin(pi*u)**2


def leg(c, x, ground, scale, coat, stride=(0, 0), *, rear=False, far=False, stripe=None, flex=0):
    """Draw a continuous outline from shoulder/hip to toes, leaving the root open.

    The elbow trails the shoulder. The stifle projects forward and the hock
    back. The wrist folds back on recovery. Distances are relative to the paw.
    """
    top, low, shade, edge = coat
    d, lift = stride
    with _save(c):
        c.translate(x, ground)
        c.scale(*scale)
        y = -lift
        # P is the base of the pastern. The sole is flat through stance.
        p = d - (36 if rear else 0)
        w = p*.91 - lift*.21 + 32*flex
        p -= 14*flex
        if rear:
            k = 40 + d*.47 + lift*.63
            h = -55 + d*.78 + lift*.15
            b = -142 - lift*.69
            a = -246 - lift*.35
            left = [(-70,-409),(-106,-315,k-98,a-30,k-80,a+10),
                    (k-64,a+47,h-28,b-27,h-23,b),
                    (h-20,b+28,p-18,y-76,p-21,y-41)]
            right = [(p+19,y-76,h+14,b+27,h+24,b+8),
                     (h+36,b-15,k+33,a+43,k+36,a+10),
                     (k+44,a-25,81,-330,54,-388)]
            shadow = [(h+3,b+20),(h-4,b-14,k-27,a+36,k-13,a+15),
                      (k-76,a-12,-62,-327,-77,-344)]
            bands = [(-52,-300), (k-43,a-9)]
        else:
            e = -18 + d*.39 - lift*.54
            a = -238 - lift*.27
            b = y-78
            left = [(-42,-388),(-66,-338,e-47,a-38,e-36,a),
                    (e-26,a+40,w-22,b-36,w-24,b),
                    (w-24,b+15,p-21,y-57,p-21,y-41)]
            right = [(p+20,y-59,w+24,b+14,w+23,b),
                     (w+21,b-33,e+35,a+56,e+42,a+1),
                     (e+51,a-37,75,-328,48,-389)]
            shadow = [(w-5,b),(w-9,b-42,e+3,a+27,e-7,a),
                      (e-25,a-48,e-25,-310,e-42,-327)]
            bands = [(e-13,a+26),(w-3,b-65)]
        paw = [(p-22,y-19,p-24,y-3,p-9,y-2),(p+50,y-2),
               (p+64,y-2,p+66,y-17,p+58,y-29),
               (p+51,y-41,p+41,y-42,p+31,y-43),
               (p+23,y-44,p+22,y-47,p+21,y-50)]
        # Fold the toes down and back around the pastern during recovery.
        def tuck(points):
            if not flex:
                return points
            def point(u, v):
                return u - .38*flex*(v-y+41), v + .29*flex*(u-p)
            return [tuple(n for pair in zip(row[::2],row[1::2]) for n in point(*pair))
                    for row in points]
        contour = left + tuck(paw) + right
        cap = [(0,-428,-30,-421,*left[0])] if rear else [(24,-430,-23,-433,*left[0])]
        outline = contour + cap
        _shape(c, outline, _grad(-360,-60,top,low))
        with _save(c):
            _path(c, outline)
            c.clip()
            _shape(c, [(-270,-236),(-270,0),(p+2,0),*shadow],shade)
            if stripe:
                for u,v in bands:
                    _shape(c,[(u-58,v-30),(u-17,v-18,u+5,v-5,u+28,v-13),
                              (u+12,v+9,u-28,v+9,u-58,v+5)],stripe)
            sock = ('dcd2b9' if stripe else 'e6bd88') if far else 'fff4de'
            _shape(c,[(p-112,y-92),(p-55,y-58,p+3,y-59,p+12,y-81),
                      (p+14,y-73),(p+33,y-76,p+52,y-101,p+111,y-118),
                      (p+123,y+26),(p-110,y+26)],sock)
            _shape(c,tuck([(p-52,y-72),(p-9,y-66),(p-10,y-27,p-2,y-14,p+22,y-13),
                      (p+74,y-11),(p+73,y+5),(p-45,y+5)]),
                   ('b8aa8d' if stripe else 'bf8653') if far else 'ebceb2')
        _line(c,contour,edge,3.6)
        for t in (25,44):
            _line(c,tuck([(p+t,y-3),(p+t-2,y-10,p+t,y-17,p+t+6,y-21)]),'ad8b7e',2.9)
