#!/usr/bin/env python3
"""WAVE RADAR: which new films of big what-if channels are taking off right now (last 3 days)?
Why: 31 Dec 2026 study (research/deep_dec31): on small channels a film that comes out 0-2 days after a big
film of the same topic gets about 1.5-1.8x the channel's own level; after a week nothing is left of it.
  python3 tools/wave_radar.py            read the channels again (about 1 min) and print
  python3 tools/wave_radar.py --days 5   wider window
Channels: tools/wave_channels.json (reliably big, median of recent films >= 100K). Read only, no account needed.
Stops when YouTube asks for a bot check. The owner's topic rules still decide (flag '!')."""
import json,re,subprocess,sys,time,os,statistics as st
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)); days=float(sys.argv[sys.argv.index('--days')+1]) if '--days' in sys.argv else 3
C=json.load(open(H+'/wave_channels.json')); stop=[]
BAD=re.compile(r"\b(god|gods|goddess|demon|devil|angel|heal|healed|creat(e|ed|or)|resurrect|reaper|zeus|hades|afterlife|hell|heaven|magic|witch|wife|husband|married|marry|marriage|kiss|pregnant|sexy?|alcohol|casino|gambl\w*)\b",re.I)
IP=re.compile(r"\b(gojo|goku|naruto|sukuna|godzilla|scp|minecraft|roblox|spider-?man|batman|superman|marvel|pok[eé]mon|mrbeast|one piece|demon slayer|jujutsu|gta|fortnite|squid game|harry potter|transformers?|titan|saitama|solo leveling|ben ?10|kratos|hulk|thanos|sonic|backrooms)\b",re.I)
def go(c):
    if stop: return []
    r=subprocess.run(["yt-dlp","--flat-playlist","--extractor-args","youtubetab:approximate_date","--playlist-end","12","-J",f"https://www.youtube.com/channel/{c['id']}/videos"],capture_output=True,text=True,timeout=60)
    if re.search(r"not a bot|429",r.stderr): stop.append(1)
    try: E=[e for e in json.loads(r.stdout)["entries"] if e and e.get("timestamp")]
    except Exception: return []
    old=[e.get("view_count") or 0 for e in E if time.time()-e["timestamp"]>4*86400]; m=st.median(old) if len(old)>2 else c["median"]
    return [dict(ch=c["name"],t=e["title"],v=e.get("view_count") or 0,age=(time.time()-e["timestamp"])/86400,m=m,id=e["id"],min=(e.get("duration") or 0)/60) for e in E if time.time()-e["timestamp"]<=days*86400+3600]
if __name__=="__main__":
    with ThreadPoolExecutor(5) as p: F=[x for l in p.map(go,C) for x in l]
    F.sort(key=lambda x:-x["v"]/max(1,x["m"])/max(.5,x["age"])**.5)
    print(f"{len(C)} channels, {len(F)} films in the last {days:g} days"+("  STOPPED: YouTube asked for a bot check" if stop else ""))
    print("  views   age  vs own median  min  | title | channel      (! = breaks an owner rule, IP = borrowed characters)")
    for x in F[:45]: print(f"{x['v']:8} {x['age']:4.1f}d {x['v']/max(1,x['m']):6.1f}x {x['min']:9.0f}  | {'! ' if BAD.search(x['t']) else ''}{'IP ' if IP.search(x['t']) else ''}{x['t'][:80]} | {x['ch'][:22]}")
