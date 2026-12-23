"""like tools/title_clones.py: near-same titles for new ideas (ratio >.86) + close ones (>.72) + what the search shows"""
import json,subprocess,re,difflib
from concurrent.futures import ThreadPoolExecutor
Q="""What If You Were 100x Heavier Than Everyone Else?
What If You Grew Up on the Moon and Moved to Earth?
What If You Had Infinite IQ but Forgot Everything at Midnight?
What If You Could See Who Saved Your Life?
What If You Were the Last Kid Who Could Read?
What If You Were Raised by the Monster Under Your Bed?
What If Your Dad Was the World's Worst Villain?
What If Your Little Sister Was the Strongest Person on Earth?
What If You Were Reborn as Your Grandpa's Best Friend?
What If You Could Only Use Your Power Once a Day?
What If You Trained in Secret for the School's Worst Team?
What If You Held Your Breath and Time Stopped?
What If You Were Raised by Your School?
What If You Woke Up and Everyone Had Forgotten How to Laugh?
What If You Had to Carry Your House Everywhere?
What If You Swapped Strength With Your Little Brother?
What If You Were the Weakest Kid on the Strongest Planet?
What If Your Mom Was Secretly the Strongest Person Alive?
What If You Had Infinite IQ on a Sinking Ship?
What If You Were the Last Human at a School for Robots?""".split('\n')
n=lambda s:re.sub(r"[^a-z0-9 ]","",s.lower())
def go(q):
    try: E=json.loads(subprocess.run(["yt-dlp","--flat-playlist","-J","ytsearch30:"+q],capture_output=True,text=True,timeout=50).stdout)["entries"]
    except Exception: return q+" | search failed"
    r=[(difflib.SequenceMatcher(None,n(q),n(e["title"])).ratio(),e.get("view_count") or 0,e["title"][:75],e.get("channel")) for e in E]
    a=sorted([x[1] for x in r if x[0]>.86],reverse=True); b=sorted([x for x in r if .72<x[0]<=.86],key=lambda x:-x[1])
    return f"{q}\n    found {len(E)} | near-same {len(a)} {a[:6]} | close {len(b)}: "+' ; '.join(f"{x[1]} {x[2]}" for x in b[:3])
with ThreadPoolExecutor(4) as p: print("\n".join(p.map(go,Q)))
