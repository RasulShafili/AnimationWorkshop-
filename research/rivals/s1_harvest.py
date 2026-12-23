"""Stage 1: many searches -> channels -> last 60 long videos each -> videos.json (no login, flat listings only)"""
import subprocess,json,re,sys,statistics as st,time
from concurrent.futures import ThreadPoolExecutor
def flat(u,n):
    for k in range(2):
        try:
            r=subprocess.run(["yt-dlp","--flat-playlist","--playlist-end",str(n),"-J",u],capture_output=True,text=True,timeout=120); return json.loads(r.stdout)
        except Exception: time.sleep(3)
    return {}
Q="""what if you had infinite iq|what if infinite iq in prison|what if infinite iq school|what if you were the strongest but pretended to be weak|what if you secretly trained for 10 years
what if you were raised by gods|what if you were reborn as|what if you were reborn 1000x stronger|what if you got stronger every day|what if you got 10x stronger every time
what if everyone forgot you|what if you were invisible for a day|what if you could stop time story|what if time stopped except you|what if everyone was asleep except you
what if you had the weakest power|what if you were the only human without powers|what if you were ranked last|what if you were the villain's son|what if you went undercover at a bully school
what if you were adopted by billionaires|what if your parents were secret agents|what if your grandma was a secret|what if your sister was|what if your best friend was secretly
what if you could hear thoughts animated|what if you could see everyone's|what if everyone had a number above their head|what if you knew when everyone would die|what if you could see the future animated
what if you grew up in 1000x gravity|what if you were raised by wolves animated|what if you were raised by monsters|what if you were raised by assassins|what if you were trapped in a game
what if you were stranded on an island|what if you woke up in the past animated|what if you woke up 100 years later|what if it never stopped raining|what if school never ended
what if you doubled in size every night|what if money doubled every day|what if you never slept|what if you never felt pain|what if you became a god
what if nobody could say no to you|what if everyone obeyed you|what if you could control everyone|what if you lied and it came true|what if everything you said came true
what if you were the fastest human alive|what if you could fly animated story|what if you could copy any power|what if you had every superpower|what if you had one superpower
in this world everyone is born with|in this town everybody except ben|in this world strength animated story|et si tu etais le plus fort|et si ta grand mere
y si fueras el mas fuerte animado|was waere wenn du animation geschichte|e se voce fosse o mais forte animado|what if animated story full movie|what if stick figure story
IFNation what if|Miko what if animation|DOOMPERK what if|TV Head Kid what if|what if you were a genius in kindergarten
what if your body adapted to everything|what if you had 1 in a billion genetics|what if you were immortal animated|what if you were the last kid on earth|what if your crush""".replace("\n","|").split("|")
ch={}
def sq(q): return q,[e for e in (flat("ytsearch40:"+q,40).get("entries") or []) if e and (e.get("duration") or 0)>=200 and e.get("channel_id")]
with ThreadPoolExecutor(8) as p:
    for q,E in p.map(sq,Q):
        for e in E: c=ch.setdefault(e["channel_id"],dict(name=e.get("channel"),hits=0,wi=0,best=0)); c["hits"]+=1; c["wi"]+=bool(re.search(r"what if|et si|y si |e se |was w|in this (world|town)",e["title"],re.I)); c["best"]=max(c["best"],e.get("view_count") or 0)
print(len(Q),"searches",len(ch),"channels",flush=True)
pick=sorted([(k,v) for k,v in ch.items() if v["wi"]>=1],key=lambda x:-(x[1]["wi"]*2+x[1]["best"]**.25))[:330]
def scan(x):
    k,v=x; d=flat(f"https://www.youtube.com/channel/{k}/videos",60); E=[e for e in (d.get("entries") or []) if e and (e.get("duration") or 0)>=200 and e.get("view_count") is not None]
    wi=sum(bool(re.search(r"what if|et si|y si |e se |was w|in this (world|town)|if you",e["title"],re.I)) for e in E)
    return dict(id=k,name=v["name"],subs=d.get("channel_follower_count"),n=len(E),wi=wi,med=st.median([e["view_count"] for e in E]) if E else 0,videos=[dict(id=e["id"],t=e["title"],v=e["view_count"],d=int(e["duration"]),k=i) for i,e in enumerate(E)])
with ThreadPoolExecutor(8) as p: C=[c for c in p.map(scan,pick) if c["n"]>=6 and c["wi"]/c["n"]>=.4]
json.dump(C,open("channels.json","w"))
V=sum(c["n"] for c in C); print(len(C),"niche channels",V,"videos")
for c in sorted(C,key=lambda c:-c["med"])[:45]: print(f'{c["name"][:24]:24} subs {c["subs"]} n {c["n"]} median {int(c["med"])} max {max(v["v"] for v in c["videos"])}')
