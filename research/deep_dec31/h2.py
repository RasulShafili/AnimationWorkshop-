"""recent-upload channels (disc.json): full upload list for a RANDOM sample of what-if channels -> chn/ (unbiased by success)"""
import subprocess,json,os,re,random,sys
from concurrent.futures import ThreadPoolExecutor
k=re.compile(r"\bwhat if\b.*\b(you|your|everyone|nobody)\b|\bif you (were|had|could)\b",re.I)
D=[c for c in json.load(open('disc.json')) if any(k.search(t[0]) for t in c['vid'])]
random.seed(7); random.shuffle(D); D=D[:int(sys.argv[1])]; os.makedirs('chn',exist_ok=True); bad=[0]
def go(c):
    f=f"chn/{c['id']}.json"
    if os.path.exists(f) or bad[0]>8: return
    r=subprocess.run(["yt-dlp","--flat-playlist","--extractor-args","youtubetab:approximate_date","--playlist-end","200","-J",f"https://www.youtube.com/channel/{c['id']}/videos"],capture_output=True,text=True,timeout=150)
    try:
        d=json.loads(r.stdout); json.dump(dict(id=c["id"],name=d.get("channel") or c["name"],v=[dict(id=e["id"],t=e["title"],v=e.get("view_count"),d=e.get("duration"),ts=e.get("timestamp")) for e in d["entries"] if e]),open(f,"w"))
    except Exception:
        e=r.stderr[-200:]; open("h2_err.log","a").write(c["id"]+" "+e+"\n"); bad[0]+=("bot" in e or "429" in e)
with ThreadPoolExecutor(4) as p: list(p.map(go,D))
print("channels",len(os.listdir("chn")),"bad",bad[0])
