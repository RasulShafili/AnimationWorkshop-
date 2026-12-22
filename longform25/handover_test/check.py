"""Nonvisual timing and pose validation. Run with PYTHONPATH=../pipeline."""
import json,re,wave
from filmkit import film,core
film.load('.')
reg=core.registry()
assert reg.shots[-1].stop==900 and len(reg.shots)==9
def tokens(s):
    return re.findall("[a-z]+",s.lower())
for l in reg.lines.values():
    assert tokens(l['text'])==tokens(' '.join(w[2] for w in l['words']))
    if l['who']: assert max(core.envelopes()[l['id']])>.9
with wave.open("out/audio.wav") as audio:
    assert audio.getnframes()==30*audio.getframerate()
assert len(json.load(open('out/audio_cues.json')))==6
from unittest.mock import Mock
cast,sets,shots=core.modules()
def actor(c,w,x,y,p,t,view):
    assert w in cast.HEIGHT
    return dict(hands={k:(x+a*cast.HEIGHT[w],y+b*cast.HEIGHT[w]) for k,(a,b) in p["reach"].items()})
cast.draw=actor
shots.moon=shots.cart=lambda *args:None
for i in range(900):
    s=reg.at(i)
    rigs={}
    shots.play(Mock(),s,(i-s.start)/30,i/30,rigs)
    assert len(rigs)==3
    if 362<=i<=406:
        x,y=rigs['BEN']['hands']['r']
        assert abs(y-953)<3 and abs(x-1400-28*shots.ease((i/30-12.75)/.8))<3
print("900 pose inputs, transcripts, dialogue envelopes, plug targets, audio length and cue count OK")
