import collections,statistics as st,datetime as D,sys,os
S=sys.argv[1]
ch=collections.defaultdict(list)
for l in open(S+'/up/exact.txt'):
    p=l.rstrip('\n').split('|',6)
    if len(p)<7 or not p[1].isdigit(): continue
    ch[p[0]].append((int(p[1]),int(p[2]) if p[2].isdigit() else 0,int(p[3]) if p[3].isdigit() else 0,p[5],p[6]))
tot={}
tz=D.timezone(D.timedelta(hours=4))
f=lambda t:D.datetime.fromtimestamp(t,tz).strftime('%d %b %H:%M')
for c,v in ch.items():
    v.sort(); t0=v[0][0]
    print(f"\n=== {c} subs {v[0][3]} | exact {len(v)} | first {f(t0)} last {f(v[-1][0])}")
    gaps=[(b[0]-a[0])/3600 for a,b in zip(v,v[1:])]
    print(' gap median all %.1f h'%st.median(gaps) if gaps else '')
    for w in range(0,10):
        x=[r for r in v if t0+w*604800<=r[0]<t0+(w+1)*604800]
        if x: 
            g=[(b[0]-a[0])/3600 for a,b in zip(x,x[1:])]
            print(f"  week{w+1} {f(t0+w*604800)[:6]}: {len(x)} videos ({len(x)/7:.1f}/day) gap med {st.median(g) if g else 0:.1f}h | views med {st.median(r[1] for r in x):,.0f} max {max(r[1] for r in x):,} | len med {st.median(r[2] for r in x)/60:.1f}m")
    print('  first 12:',[ (f(r[0]),r[1]) for r in v[:12]])
