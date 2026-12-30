"""python3 longform25/pipeline/dupshots.py <film> : shots the engine split in two with the same action (the picture starts again = seen twice)."""
import sys,os
from collections import defaultdict
HERE=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[HERE]
from filmkit import film
film.load(os.path.abspath(sys.argv[1]))
from filmkit import core
S=core.registry().shots;d=defaultdict(list)
for s in S:d[s.action].append(s)
n=0
for a,v in d.items():
    if len(v)>1:n+=1;print(a,[round(s.duration,1) for s in v],'at',round(v[0].start/30 if v[0].start>2000 else v[0].start,1),v[0].line['text'][:80])
print(len(S),'shots,',n,'shown more than once')
