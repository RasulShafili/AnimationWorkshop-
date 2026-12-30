"""Less biased channel discovery: searches limited to uploads of this week / this month, take EVERY channel, however small."""
import subprocess,json,re,time,urllib.parse
from concurrent.futures import ThreadPoolExecutor
Q="what if you|what if you were|what if you had|what if you could|what if your|what if everyone|what if nobody|what if animated story|what if animation|what if you woke up|what if you got stronger|what if infinite iq|what if you were reborn|what if you were raised by|what if strongest pretended to be weak|what if every day|what if you never|what if the world|what if secret power|what if your family".split("|")
SP={"week":"EgQIAxAB","month":"EgQIBBAB","weeklong":"EgYIAxABGAI%3D","monthlong":"EgYIBBABGAI%3D"}
def go(a):
    q,(n,sp)=a
    u=f"https://www.youtube.com/results?search_query={urllib.parse.quote(q)}&sp={sp}"
    r=subprocess.run(["yt-dlp","--flat-playlist","--playlist-end","100","-J",u],capture_output=True,text=True,timeout=120)
    try: return q,n,json.loads(r.stdout)["entries"]
    except Exception: return q,n,[]
ch={}
with ThreadPoolExecutor(5) as p:
    for q,n,E in p.map(go,[(q,s) for q in Q for s in SP.items()]):
        for i,e in enumerate(E):
            if not e or not e.get("channel_id") or (e.get("duration") or 0)<200: continue
            c=ch.setdefault(e["channel_id"],dict(id=e["channel_id"],name=e.get("channel"),n=0,vid=[])); c["n"]+=1; c["vid"].append((e["title"],e.get("view_count"),i))
old={c["id"] for c in json.load(open("../rivals/channels.json"))}
new=[c for c in ch.values() if c["id"] not in old]
json.dump(new,open("disc.json","w"))
print(len(ch),"channels seen,",len(new),"new; views of the films seen:"); 
v=sorted(x[1] or 0 for c in ch.values() for x in c["vid"]); print(len(v),[v[int(len(v)*q)] for q in (.1,.25,.5,.75,.9)])
