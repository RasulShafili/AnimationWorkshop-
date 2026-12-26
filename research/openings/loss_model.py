"""Run with python3 loss_model.py. Positive = more loss. Units are pp/s."""
import csv
from pathlib import Path
from statistics import median, mean

root = Path(__file__).parent
curves = {}
for line in (root/'OURS.txt').read_text().split('per 5 s (percent)')[1].split('==')[0].splitlines():
    if line.strip():
        film,*rates = line.split()
        assert len(rates)==24
        curves[film]=[float(v)/5 for v in rates]
assert len(curves)==10
rows=list(csv.DictReader((root/'ours_lines.csv').open()))
films=list(dict.fromkeys(r['film'] for r in rows))
jumps={}
for i,r in enumerate(rows):
    f=r['film']
    r['a']=float(r['start'])
    r['last']=i+1==len(rows) or rows[i+1]['film']!=f
    r['b']=120 if r['last'] else float(rows[i+1]['start'])
    r['seconds']=r['b']-r['a']
    r['tags']=[r['class'], 'character' if r['speaker']!='N' else 'narrator']
    if not r['last']:
        r['tags'].append('short' if r['seconds']<4 else 'medium' if r['seconds']<8 else 'long')
    if r['event']=='1':
        r['tags'].append('event')
    else:
        r['tags'].append('repeat' if i and rows[i-1]['film']==f and rows[i-1]['event']=='0' else 'first')
    if r['rewind']:
        jumps[f]=r['a']

def integrate(v,a,b):
    return sum(x*max(0,min(b,5*i+5)-max(a,5*i)) for i,x in enumerate(v))/(b-a)

def model(drop=None, bins=False):
    expected={f:[median(v[i] for k,v in curves.items() if k!=f and k!=drop)
                 for i in range(24)] for f in films if f!=drop}
    out={}
    for tag in sorted({t for r in rows for t in r['tags']}):
        group=[r for r in rows if tag in r['tags'] and r['film']!=drop]
        def score(r):
            actual=integrate(curves[r["film"]],r["a"],r["b"]) if bins else float(r["loss"])
            return actual-integrate(expected[r['film']],r['a'],r['b'])
        def pooled(g):
            return sum(score(r)*r['seconds'] for r in g)/sum(r['seconds'] for r in g)
        fs=set(r['film'] for r in group)
        if group:
            out[tag]=pooled(group)
            if not bins and not drop:
                equal=mean(pooled([r for r in group if r['film']==f]) for f in fs)
                print(tag,len(group),len(fs),round(equal,3))
    for x,y in [('long','short'),('repeat','first'),('character','narrator')]:
        out[x+'-'+y]=out[x]-out[y]
    for label,times,controls in [
        ('all',jumps,['language','youtuber']),
        ('three',{f:jumps[f] for f in ['hidden','loser','rankzero']},['language','youtuber']),
        ('late',{f:(next(r['b'] for r in rows if r['film']==f and r['rewind']) if f in ('nevermiss','backpack') else t) for f,t in jumps.items()},['language','youtuber']),
        ('clear',{f:t for f,t in jumps.items() if f not in ('nevermiss','backpack')},['language','youtuber']),
        ('implicit',dict(jumps,youtuber=27.3),['language'])]:
        controls=[f for f in controls if f!=drop]
        if not controls: continue
        for width in [5,10]:
            diffs=[]
            for f,t in times.items():
                if f==drop: continue
                def delta(k):
                    v=curves[k]
                    return integrate(v,t,t+width)-integrate(v,t-width,t)
                d=delta(f)-mean(map(delta,controls))
                diffs.append(d)
                if not bins and not drop and label=='all' and width==10:
                    print(f,round(delta(f),3),round(d,3))
            out[label+str(width)]=mean(diffs)
    return out

sensitivity=model(bins=True)
base=model()
runs={f:model(f) for f in curves}
for tag,x in base.items():
    vals={f:d[tag] for f,d in runs.items() if tag in d}
    print(tag,*(f'{v:+.3f}' for v in [x,min(vals.values()),max(vals.values())]),
          min(vals,key=vals.get),max(vals,key=vals.get),round(sensitivity[tag],3))
