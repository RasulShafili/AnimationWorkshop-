"""Public comments (top 60, few replies) of strong rival films + ours. Stops at the first bot check. python3 -I grab.py"""
import json,glob,subprocess,os,collections,threading
from concurrent.futures import ThreadPoolExecutor
os.chdir("/home/rasul/Desktop/Animations/research")
M=[json.load(open(f)) for f in glob.glob("rivals/meta/*.json")]
by=collections.defaultdict(list)
for d in M:
    if (d.get("comment_count") or 0)>=40: by[d["channel"]].append(d)
pick=[]
for c,v in by.items(): pick+=sorted(v,key=lambda d:-(d["view_count"] or 0))[:3 if c=="IFNation" else 2]
pick=sorted(pick,key=lambda d:-(d["view_count"] or 0))[:44]
stop=threading.Event()
def go(d):
    o=f"loyalty/comments/{d['id']}.json"
    if os.path.exists(o) or stop.is_set(): return "skip"
    r=subprocess.run(["yt-dlp","--no-warnings","--skip-download","--write-comments","--extractor-args","youtube:max_comments=70,45,25,5;comment_sort=top","--print","%(.{id,title,channel,channel_follower_count,view_count,like_count,comment_count,duration,upload_date,description})j","--print","%(comments.:.{id,parent,author_is_uploader,is_pinned,like_count,text})j","https://www.youtube.com/watch?v="+d["id"]],capture_output=True,text=True,timeout=90)
    if "not a bot" in r.stderr: stop.set(); return "BOTCHECK"
    try: a,b=r.stdout.strip().split("\n")[:2]; x=json.loads(a); x["comments"]=json.loads(b); json.dump(x,open(o,"w"),ensure_ascii=False); return "ok"
    except Exception: return "err "+r.stderr[-120:]
with ThreadPoolExecutor(4) as p: R=list(p.map(go,pick))
print(collections.Counter(R)); print(len({d["channel"] for d in pick}),"channels",[d["channel"] for d in pick])
