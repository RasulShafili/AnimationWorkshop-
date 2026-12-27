"""Do the same people comment on several films of one channel? Author ids are hashed with a random salt that is thrown away. python3 -I returning.py"""
import json,subprocess,os,collections,threading,hashlib,secrets,itertools,sys
from concurrent.futures import ThreadPoolExecutor
os.chdir("/home/rasul/Desktop/Animations/research"); S=secrets.token_hex(8); stop=threading.Event()
C=json.load(open("rivals/channels.json")); C=C if isinstance(C,list) else list(C.values())
W=["IFNation","Miko","DOOMPERK","Born in Lore","ConChaser","Ifinite","Ifverse","Hypo Room"]
def last(name):
    c=next((x for x in C if x["name"].strip()==name),None)
    if not c: return name,[]
    u=c.get("id") or c.get("cid")
    r=subprocess.run(["yt-dlp","--no-warnings","--flat-playlist","-J","--playlist-end","30",f"https://www.youtube.com/channel/{u}/videos"],capture_output=True,text=True,timeout=60)
    try: return name,[(e["id"],e["title"],e.get("view_count")) for e in json.loads(r.stdout)["entries"]]
    except Exception: return name,[]
def com(a):
    n,(i,t,v)=a
    if stop.is_set(): return None
    try: r=subprocess.run(["yt-dlp","--no-warnings","--skip-download","--write-comments","--extractor-args","youtube:max_comments=100,100,0,0;comment_sort=top","--print","%(comments.:.{author_id,text,like_count,author_is_uploader})j","https://www.youtube.com/watch?v="+i],capture_output=True,text=True,timeout=75)
    except Exception: return None
    if "not a bot" in r.stderr: stop.set(); return None
    try: return n,i,t,v,[(hashlib.sha256((S+x["author_id"]).encode()).hexdigest()[:10],x["like_count"],x["text"][:240]) for x in json.loads(r.stdout) if not x.get("author_is_uploader")]
    except Exception: return None
with ThreadPoolExecutor(5) as p:
    U=dict(p.map(last,W)); jobs=[(n,x) for n,v in U.items() for x in v[1:6]]; R=[r for r in p.map(com,jobs) if r]
json.dump({n:[dict(id=i,title=t,views=v) for i,t,v in x] for n,x in U.items()},open("loyalty/uploads.json","w"),ensure_ascii=False,indent=0)
out=[]
for n in W:
    F=[r for r in R if r[0]==n]
    if len(F)<2: out.append(f"{n}: only {len(F)} films"); continue
    k=collections.Counter(a for r in F for a in {x[0] for x in r[4]}); m=sum(v>1 for v in k.values())
    out.append(f"{n}: {len(F)} films in a row, {len(k)} different commenters read (top 100 each), {m} = {100*m/len(k):.1f} % wrote under 2 or more, {sum(v>2 for v in k.values())} under 3 or more")
    rep={a for a,v in k.items() if v>1}
    json.dump([dict(film=r[2],who=x[0],likes=x[1],text=x[2]) for r in F for x in r[4] if x[0] in rep],open(f"loyalty/regulars_{n.replace(' ','_')}.json","w"),ensure_ascii=False,indent=0)
print("\n".join(out),"\nstopped by bot check" if stop.is_set() else ""); open("loyalty/RETURNING.txt","w").write("\n".join(out))
