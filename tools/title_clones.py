import json,subprocess,re,difflib,statistics as st
from concurrent.futures import ThreadPoolExecutor
Q=[("LIVE 2079","What If You Were the Strongest but Pretended to Be Weak?"),("LIVE 410","What If You Never Missed?"),("LIVE 363","What If You Got 10x Stronger Every Time You Lost?"),("LIVE 330","What If You Understood Every Language… Even Animals?"),("LIVE 290","What If You Were Reborn as a Famous YouTuber's Baby?"),("LIVE 133","What If You Could Copy Any Power?"),("LIVE 108","What If Your Backpack Got 10 Pounds Heavier Every Day?"),("LIVE 33","What If Your House Had 100x Gravity ?"),("LIVE 15","What If You Trained 1000 Years to Become the Dragon Warrior?"),("LIVE 7","What If Your Luck Doubled Every Day?"),("LIVE 6","What If You Had Infinite IQ on a Deserted Island?")]
import glob,os
for k in ("rankzero","lastplace","nolook","sayno"):
    Q.append(("NEXT "+k,open(os.path.expanduser(f"~/Desktop/YouTube_uzun_videolar/{k}/title.txt")).read().strip().splitlines()[0]))
import sys
if sys.argv[1:]: Q=[('CANDIDATE',a) for a in sys.argv[1:]]   # python3 tools/title_clones.py "Title 1" "Title 2"
n=lambda s:re.sub(r"[^a-z0-9 ]","",s.lower())
def go(a):
    k,q=a
    r=subprocess.run(["yt-dlp","--flat-playlist","-J","ytsearch40:"+q],capture_output=True,text=True,timeout=90).stdout
    try: E=json.loads(r)["entries"]
    except Exception: return k+" | search failed"
    pos=next((i for i,e in enumerate(E,1) if "WhatIfVille" in str(e.get("channel"))),None)
    c=[e for e in E if "WhatIfVille" not in str(e.get("channel")) and difflib.SequenceMatcher(None,n(q),n(e["title"])).ratio()>.86]
    v=sorted([e.get("view_count") or 0 for e in c],reverse=True)
    top=sorted(E,key=lambda e:-(e.get("view_count") or 0))[:4]
    v_top=" ; ".join(f"{e.get('view_count')} {e['title'][:70]}" for e in top)
    return f"{k} | {q}\n    top results: {v_top}\n    our place: {pos} of {len(E)} | near-same titles: {len(c)} | views {v[:12]} | under 1000: {sum(x<1000 for x in v)}"
with ThreadPoolExecutor(4) as p: print("\n".join(p.map(go,Q)))
