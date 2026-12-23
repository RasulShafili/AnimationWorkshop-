import json,re,glob,statistics as st,collections,time
C=json.load(open("channels.json")); skip=re.compile(r"aumsum|peekaboo|^what if$|science|toi|slot studio",re.I)
W=set("what if you were was the a an and of in on to with your had could for but every everyone is it at were be got".split())
def tok(t): return frozenset(w for w in re.sub(r"[^a-z0-9 ]"," ",t.lower()).split() if w not in W)
A=[dict(v,ch=c["name"],m=c["med"],x=v["v"]/max(c["med"],1),k_=tok(v["t"])) for c in C if not skip.search(c["name"] or "") and c["n"]>=10 for v in c["videos"]]
A=[a for a in A if len(a["k_"])>=2]; inv=collections.defaultdict(list)
for i,a in enumerate(A):
    for w in a["k_"]: inv[w].append(i)
for i,a in enumerate(A):
    cnt=collections.Counter(j for w in a["k_"] if len(inv[w])<900 for j in inv[w] if j!=i)
    s=[j for j,n in cnt.items() if n/len(a["k_"]|A[j]["k_"])>=.6]; a["cl"]=len({A[j]["ch"] for j in s if A[j]["ch"]!=a["ch"]}); a["top"]=max([A[j]["v"] for j in s if A[j]["ch"]!=a["ch"]] or [0])
print("CLONES: other channels with near-same title (within our 7.5k list) vs result")
for nm,f in (("all channels",lambda a:a["m"]>=50),("small (median 50-1000)",lambda a:50<=a["m"]<1000),("mid (1k-30k)",lambda a:1000<=a["m"]<30000),("big (>30k)",lambda a:a["m"]>=30000)):
    print(" ",nm)
    for lo,hi in ((0,0),(1,2),(3,5),(6,12),(13,99)):
        B=[a for a in A if f(a) and a["k"]>=2 and lo<=a["cl"]<=hi]
        if len(B)>=20: print(f"   {lo}-{hi} clones: n {len(B):4} hit4x {100*sum(b['x']>=4 for b in B)/len(B):4.0f}%  flop {100*sum(b['x']<=.25 for b in B)/len(B):3.0f}%  >=100k views {100*sum(b['v']>=1e5 for b in B)/len(B):4.1f}%  median views {st.median(b['v'] for b in B):.0f}")
print("small channels: a proven topic (some clone >=300k) vs never proven")
for nm,f in (("0 clones",lambda a:a["cl"]==0),("1-5 clones, one >=300k",lambda a:1<=a["cl"]<=5 and a["top"]>=3e5),("6+ clones, one >=300k",lambda a:a["cl"]>=6 and a["top"]>=3e5),("1+ clones, none >=300k",lambda a:a["cl"]>=1 and a["top"]<3e5)):
    B=[a for a in A if 20<=a["m"]<1000 and a["k"]>=2 and f(a)]; print(f"   {nm:26} n {len(B)} hit4x {100*sum(b['x']>=4 for b in B)/max(1,len(B)):.0f}% >=50k {100*sum(b['v']>=5e4 for b in B)/max(1,len(B)):.1f}%")
g=collections.Counter()
for a in A: g[" ".join(sorted(a["k_"]))]+=1
print("MOST COPIED:",[(k,n) for k,n in g.most_common(14)])
now=time.time(); M=[json.load(open(f)) for f in glob.glob("meta/*.json")]; M=[m for m in M if m.get("timestamp")]
age=[(now-m["timestamp"])/86400 for m in M]; sub=[m["channel_follower_count"] for m in M if m.get("channel_follower_count")]
print("HITS meta n",len(M),"age days q25/50/75",[round(q) for q in st.quantiles(age,n=4)],"subs q",[round(q) for q in st.quantiles(sub,n=4)],"subs<5k:",sum(s<5000 for s in sub),"<1k:",sum(s<1000 for s in sub),"dur min q",[round(q/60,1) for q in st.quantiles([m["duration"] for m in M],n=4)])
print("weekday UTC",collections.Counter(time.strftime("%a",time.gmtime(m["timestamp"])) for m in M).most_common(),"\nhour UTC",sorted(collections.Counter(int(time.strftime("%H",time.gmtime(m["timestamp"])))//3*3 for m in M).items()))
print("like% median",round(st.median(100*m["like_count"]/m["view_count"] for m in M if m.get("like_count")),2),"tags median",st.median(len(m["tags"] or []) for m in M),"0 tags",sum(not m["tags"] for m in M),"desc chars",st.median(len(m["description"] or "") for m in M),"chapters",sum(bool(m.get("chapters")) for m in M),"age limit",sum(bool(m.get("age_limit")) for m in M),collections.Counter((m["categories"] or ["-"])[0] for m in M).most_common(5))
S={s["id"]:s for s in json.load(open("sample.json"))}
print("SMALL CHANNEL hits:"); 
for m in sorted([m for m in M if (m.get("channel_follower_count") or 9e9)<6000 and m["view_count"]>=80000],key=lambda m:-m["view_count"])[:28]: print(f'  {m["view_count"]/1e3:6.0f}k subs {m["channel_follower_count"]:5} age {int((now-m["timestamp"])/86400):4}d {m["duration"]//60:2}m | {m["title"][:85]}')
