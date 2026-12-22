"""scale.py K : dialogue lines of c07/c08 K times as long, everything behind them moves (temp copy of the timeline only)"""
import json,sys
k=float(sys.argv[1]); B='/tmp/nld/nolook/out/'
g=json.load(open('/tmp/nld/orig_global.json')); env=json.load(open('/tmp/nld/orig_env.json'))
sh=0.; allw=[]
for l in g['lines']:
    a,b=l['t0'],l['t1']; f=k if l['who'] and l['ch'] in('c07','c08') else 1.
    l['words']=[[a+sh+(x-a)*f,a+sh+(y-a)*f,w] for x,y,w in l['words']]
    l['t0']=a+sh; l['t1']=a+sh+(b-a)*f; sh+=(b-a)*(f-1); allw+=l['words']
    if f!=1 and l['id'] in env:
        e=env[l['id']]; n=max(1,int(len(e)*f)); env[l['id']]=[e[min(len(e)-1,int(i/f))] for i in range(n)]
g['total']+=sh
json.dump(g,open(B+'global.json','w')); json.dump(allw,open(B+'words.json','w')); json.dump(env,open(B+'env.json','w'))
print(k,round(sh,2),[x for x in g if x not in('lines',)])
