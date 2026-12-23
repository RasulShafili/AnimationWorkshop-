"""like tools/title_clones.py: near-same titles for new ideas (ratio >.86) + close ones (>.72) + what the search shows"""
import json,subprocess,re,difflib
from concurrent.futures import ThreadPoolExecutor
Q="""What If Your Baby Brother Was Heavier Than a Truck?
What If You Were the Last Kid Who Could Whistle?
What If You Were Raised by a Lighthouse Ghost?
What If You Got Weaker Every Time You Lied?
What If You Were Hired as a Teacher at a Villain School?
What If You Were Reborn as Your Dad's Teacher?
What If You Could See the Last Time Everyone Would Do Something?
What If Your Grandma Trained in 100x Gravity?""".split('\n')
n=lambda s:re.sub(r"[^a-z0-9 ]","",s.lower())
def go(q):
    try: E=json.loads(subprocess.run(["yt-dlp","--flat-playlist","-J","ytsearch30:"+q],capture_output=True,text=True,timeout=50).stdout)["entries"]
    except Exception: return q+" | search failed"
    r=[(difflib.SequenceMatcher(None,n(q),n(e["title"])).ratio(),e.get("view_count") or 0,e["title"][:75],e.get("channel")) for e in E]
    a=sorted([x[1] for x in r if x[0]>.86],reverse=True); b=sorted([x for x in r if .72<x[0]<=.86],key=lambda x:-x[1])
    return f"{q}\n    found {len(E)} | near-same {len(a)} {a[:6]} | close {len(b)}: "+' ; '.join(f"{x[1]} {x[2]}" for x in b[:3])
with ThreadPoolExecutor(4) as p: print("\n".join(p.map(go,Q)))
