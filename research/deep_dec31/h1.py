"""All what-if channels: up to 400 uploads each with views + approximate date. Resumable (one file per channel). Stops on bot check."""
import subprocess,json,os,re,sys
from concurrent.futures import ThreadPoolExecutor
os.makedirs("ch",exist_ok=True); bad=[0]
C=[c for c in json.load(open("../rivals/channels.json"))]
if os.path.exists("new_channels.json"): C+=json.load(open("new_channels.json"))
def go(c):
    f=f"ch/{c['id']}.json"
    if os.path.exists(f) or bad[0]>8: return
    r=subprocess.run(["yt-dlp","--flat-playlist","--extractor-args","youtubetab:approximate_date","--playlist-end","400","-J",f"https://www.youtube.com/channel/{c['id']}/videos"],capture_output=True,text=True,timeout=150)
    try:
        d=json.loads(r.stdout); json.dump(dict(id=c["id"],name=d.get("channel") or c["name"],subs=d.get("channel_follower_count"),desc=d.get("description"),v=[dict(id=e["id"],t=e["title"],v=e.get("view_count"),d=e.get("duration"),ts=e.get("timestamp")) for e in d["entries"] if e]),open(f,"w"))
    except Exception:
        e=r.stderr[-200:]; open("h1_err.log","a").write(c["id"]+" "+e+"\n"); bad[0]+=("bot" in e or "429" in e)
with ThreadPoolExecutor(5) as p: list(p.map(go,C))
print("channels",len(os.listdir("ch")),"bad",bad[0])
