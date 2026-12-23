import json,subprocess,os,time,threading
from concurrent.futures import ThreadPoolExecutor
S=json.load(open("sample.json")); bad=[0]
def go(s):
    i=s["id"]; f=f"meta/{i}.json"
    if not os.path.exists(f"thumbs/{i}.jpg"): subprocess.run(["curl","-sf","-m","20","-o",f"thumbs/{i}.jpg",f"https://i.ytimg.com/vi/{i}/hqdefault.jpg"])
    if os.path.exists(f) or bad[0]>12: return
    r=subprocess.run(["yt-dlp","--skip-download","-J","--write-auto-subs","--write-subs","--sub-langs","en","--sub-format","vtt","--no-simulate","-o",f"meta/{i}",f"https://www.youtube.com/watch?v={i}"],capture_output=True,text=True)
    try:
        d=json.loads(r.stdout); json.dump({k:d.get(k) for k in "id title channel channel_follower_count view_count like_count comment_count duration timestamp upload_date description tags categories language heatmap chapters age_limit".split()},open(f,"w"))
    except Exception:
        e=r.stderr[-300:]; open("meta_err.log","a").write(i+" "+e+"\n"); bad[0]+=("bot" in e or "429" in e)
with ThreadPoolExecutor(6) as p: list(p.map(go,S))
print("done",len([x for x in os.listdir("meta") if x.endswith(".json")]),"bad",bad[0])
