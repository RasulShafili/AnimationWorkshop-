import json,re,random
random.seed(7); C=json.load(open("channels.json")); S=[]
skip=re.compile(r"aumsum|peekaboo|^what if$|science|toi|slot studio",re.I)
for c in C:
    if skip.search(c["name"] or "") or c["med"]<20 : continue
    H=sorted([v for v in c["videos"] if v["v"]>=max(4*c["med"],40000) and v["d"]<2400],key=lambda v:-v["v"]/c["med"])[:3]
    F=[v for v in c["videos"] if v["v"]<=.4*c["med"] and v["k"]>=3 and v["d"]<2400]; random.shuffle(F)
    if H:
        for v in H: S.append(dict(v,ch=c["name"],cid=c["id"],med=c["med"],x=round(v["v"]/c["med"],1),kind="hit"))
        for v in F[:len(H)]: S.append(dict(v,ch=c["name"],cid=c["id"],med=c["med"],x=round(v["v"]/c["med"],2),kind="flop"))
h=sorted([s for s in S if s["kind"]=="hit"],key=lambda s:-(s["x"]**.5*s["v"]**.5))[:220]; ids={s["cid"] for s in h}
f=[s for s in S if s["kind"]=="flop" and s["cid"] in ids][:200]
json.dump(h+f,open("sample.json","w")); print(len(h),"hits",len(f),"flops",len(ids),"channels")
