"""Stage 4: download small copies, measure picture rhythm + sound, keep contact sheets + 16k audio of the first 180 s, delete the video"""
import json,subprocess,os,re,sys,glob
import numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
S=json.load(open("sample.json")); H=[s for s in S if s["kind"]=="hit"][:95]; ids={s["cid"] for s in H}
F=[s for s in S if s["kind"]=="flop" and s["cid"] in ids][:55]; J=[]
for i in range(95): J+=H[i:i+1]+F[i:i+1]
def pcm(f,a=0,n=None,sr=16000):
    c=["ffmpeg","-v","error","-ss",str(a)]+(["-t",str(n)] if n else [])+["-i",f,"-ac","1","-ar",str(sr),"-f","s16le","-"]
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.int16).astype(np.float32)/32768
def pitch(x,sr=16000):
    P=[]; w=1024
    for i in range(0,len(x)-2*w,1600):
        y=x[i:i+2*w]; 
        if np.sqrt((y**2).mean())<.03: continue
        y=y-y.mean(); r=np.fft.irfft(abs(np.fft.rfft(y,8192))**2)[:400]; k=50+int(np.argmax(r[50:267])); 
        if r[k]>.45*r[0]: P.append(sr/k)
    return P
def go(s):
    i=s["id"]; o=f"media/{i}.json"
    if os.path.exists(o): return
    f=f"media_work/{i}.mkv"
    r=subprocess.run(["yt-dlp","-q","-f","bv*[height<=360][height>=240]+ba[abr<=140]/b[height<=360]/b","--js-runtimes","node","--merge-output-format","mkv","-o",f,f"https://www.youtube.com/watch?v={i}"],capture_output=True,text=True)
    if not os.path.exists(f): open("media_err.log","a").write(i+" "+r.stderr[-200:].replace("\n"," ")+"\n"); return
    try:
        e=subprocess.run(["ffmpeg","-hide_banner","-threads","2","-i",f,"-an","-vf","scale=192:108,select='gt(scene,0.22)',showinfo","-f","null","-"],capture_output=True,text=True).stderr
        cut=[float(x) for x in re.findall(r"pts_time:([\d.]+)",e)]; d=s["d"]
        x=pcm(f); n=1600; R=np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1))+1e-6; db=20*np.log10(R)
        P=pitch(x[:16000*180]); lo,hi=np.percentile(db,10),np.percentile(db,90)
        def cpm(a,b): return round(60*sum(a<=c<b for c in cut)/(b-a),1)
        g=[b-a for a,b in zip([0]+cut,cut+[d])]
        L=subprocess.run(["ffmpeg","-hide_banner","-i",f,"-vn","-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr
        q=dict(id=i,kind=s["kind"],ch=s["ch"],t=s["t"],v=s["v"],x=s["x"],d=d,cuts=len(cut),cpm=round(60*len(cut)/d,1),cpm30=cpm(0,30),cpm120=cpm(30,120),cpm_mid=cpm(d*.4,d*.6),med_shot=round(float(np.median(g)),2),max_shot=round(max(g),1),
          f0=round(float(np.median(P)),0) if P else None,f0_iqr=round(float(np.percentile(P,75)-np.percentile(P,25)),0) if P else None,bed_gap=round(float(hi-lo),1),silent=round(float((db<-50).mean()*100),1),lufs=float((re.findall(r"I:\s+(-?[\d.]+) LUFS",L) or [0])[-1]),lra=float((re.findall(r"LRA:\s+([\d.]+) LU",L) or [0])[-1]))
        subprocess.run(["ffmpeg","-v","error","-y","-t","180","-i",f,"-vn","-ac","1","-ar","16000",f"media/{i}.wav"])
        T=[1,3,5,8,11,15,20,25,30,40,50,60]+[d*k/12 for k in range(2,12)]+[d-15,d-4]; W=Image.new("RGB",(6*256,4*158),"black")
        for k,t in enumerate(T):
            b=subprocess.run(["ffmpeg","-v","error","-ss",f"{t:.1f}","-i",f,"-frames:v","1","-vf","scale=256:144:force_original_aspect_ratio=decrease,pad=256:144:-1:-1","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
            if len(b)==256*144*3: W.paste(Image.frombytes("RGB",(256,144),b),(k%6*256,k//6*158)); ImageDraw.Draw(W).text((k%6*256+3,k//6*158+145),f"{int(t)//60}:{int(t)%60:02d}",fill="white")
        W.save(f"media/{i}.jpg",quality=80); json.dump(q,open(o,"w"))
    finally: os.remove(f)
with ThreadPoolExecutor(5) as p: list(p.map(go,J))
print("done",len(glob.glob("media/*.json")))
