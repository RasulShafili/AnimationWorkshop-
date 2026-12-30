"""no look-ahead: the trigger is ANY new film of a channel that is reliably big (median of its other recent films >=100k), whatever this film did later"""
import io,contextlib,statistics as st,collections,math,json,glob
with contextlib.redirect_stdout(io.StringIO()):
    import v3
v1=v3.v1;G=v3.G
P=collections.defaultdict(list); [P[x['c']].append(x) for x in v1.A]
T=[]
for c,v in P.items():
    if len(v)>=4:
        for x in v:
            o=[y['v'] for y in v if y is not x and y['a']>=3]
            if len(o)>=3 and st.median(o)>=1e5: T.append(x)
print("reliably big channels",len({x['c'] for x in T}),"their films",len(T))
inv=collections.defaultdict(list); [inv[z].append(i) for i,b in enumerate(T) for z in b['k']]
for x in G:
    x['r']=[]
    for i in {i for z in x['k'] for i in inv[z]}:
        b=T[i]; s=v1.w(x['k']&b['k'])/v1.w(x['k']|b['k'])
        if b['c']!=x['c'] and s>=.3: x['r'].append((b['a']-x['a'],s))
def row(n,f):
    q=[x for x in G if f(x)]; D=collections.defaultdict(lambda:([],[])); [D[x['c']][0 if f(x) else 1].append(math.log2(1+x['v'])) for x in G]; L=[st.mean(a)-st.mean(b) for a,b in D.values() if a and b]
    if q and len(L)>3: print(f"{n:34} films {len(q):5} >=10k {100*st.mean(x['v']>=1e4 for x in q):4.1f}% >=1k {100*st.mean(x['v']>=1e3 for x in q):4.1f}% median {st.median(x['v'] for x in q):4.0f} | inside x{2**st.mean(L):.2f} (se {st.stdev(L)/len(L)**.5:.2f}, n {len(L)})")
h=lambda x,a,b,s=.3:any(a<=d<=b and q>=s for d,q in x['r'])
row("0-2 days after a big channel",lambda x:h(x,-.6,2.5)); row("  same, similar >=.5",lambda x:h(x,-.6,2.5,.5)); row("3-6 days",lambda x:h(x,2.5,6.5) and not h(x,-.6,2.5)); row("7-25 days",lambda x:h(x,6.5,25) and not h(x,-.6,6.5)); row("never",lambda x:not h(x,-.6,25))
