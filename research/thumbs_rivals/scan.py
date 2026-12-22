"""Rivals of WhatIfVille: animated second-person "What If You ..." story channels. Newest 40 long videos each -> views against the channel median, thumbnails, sheets."""
import subprocess,json,statistics as st,concurrent.futures as cf,os,re,urllib.request
Y=os.path.expanduser("~/.local/bin/yt-dlp"); D=os.path.dirname(os.path.abspath(__file__))
Q=["what if you were the strongest but pretended to be weak animated","what if you had infinite iq animated story","what if you got stronger every time animated","what if you could copy any power animated","what if you were ranked last at hero school animated","what if you could fly animated story","what if you were the fastest human animated","what if your luck doubled every day","what if you never aged animated story","what if you trained 1000 years animated","IFNation what if you","what if you were invisible animated story"]
def flat(u,n):
    try: return json.loads(subprocess.run([Y,"--flat-playlist","--playlist-end",str(n),"-J",u],capture_output=True,text=True,timeout=50).stdout)
    except Exception: return {}
ch={}
with cf.ThreadPoolExecutor(8) as ex:
    for r in ex.map(lambda q:flat(f"ytsearch20:{q}",20),Q):
        for e in r.get("entries") or []:
            if e and (e.get("duration") or 0)>240 and e.get("channel_id") and re.search(r"what if|if you",e["title"],re.I):
                c=ch.setdefault(e["channel_id"],[e.get("channel"),0,0]); c[1]+=1; c[2]=max(c[2],e.get("view_count") or 0)
top=sorted(ch.items(),key=lambda x:(-min(x[1][1],4),-x[1][2]))[:26]
def scan(x):
    c,(n,h,_)=x; E=[e for e in (flat(f"https://www.youtube.com/channel/{c}/videos",40).get("entries") or []) if e and e.get("view_count") and (e.get("duration") or 0)>240]
    if len(E)<5: return None
    m=st.median(e["view_count"] for e in E); W=[e for e in E if re.search(r"what if|if you",e["title"],re.I)]
    if len(W)<len(E)*.4: return None
    return dict(ch=n,id=c,hits=h,med=m,vids=[dict(id=e["id"],t=e["title"],v=e["view_count"],x=e["view_count"]/m,k=k) for k,e in enumerate(E)])
with cf.ThreadPoolExecutor(8) as ex: R=[r for r in ex.map(scan,top) if r]
json.dump(R,open(D+"/rivals.json","w"))
for r in sorted(R,key=lambda r:-r["med"]): b=max(r["vids"],key=lambda v:v["v"]); print(f'{r["med"]/1e3:7.0f}k median | {len(r["vids"])} | {r["ch"][:26]:26} | best {b["v"]/1e3:.0f}k {b["t"][:70]}')
