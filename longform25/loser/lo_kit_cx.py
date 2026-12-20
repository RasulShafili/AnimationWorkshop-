"""Shared beat and contact helpers for the finale."""
import lo_kit as K
import lo_fx as F


def beat(stage, action, x, y, z, dialogue=False):
    return K.B(stage,x,y,z,action,"close" if z>=3 else "medium" if z>=2 else "full" if z>1.1 else "wide",dialogue)


def cue(k, word, fallback):
    return next((k.t-a for a,_,w in k.shot.line['words'] if w.lower().strip('.,!?')==word), k.lu-fallback)


def watch(k, first, last, target, fallback, bg):
    age=cue(k,target,fallback)+1.15
    F.watch_insert(k.c,2400,1350,age,first,last,k.t,bg,dur=1.)


def reach(x,y,h,point):
    return ((point[0]-x)/h,(point[1]-y)/h)


def flashes(k,rate=10):
    F.crowd_flashes(k.c,100,120,2310,592,k.t,rate=rate)
