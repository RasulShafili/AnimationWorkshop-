"""Reads each film while s4_media.py has it on disk (open file handle, no extra download): full 16k audio as opus + 18 frames around the top heatmap peak"""
import os,time,json,subprocess,glob
from concurrent.futures import ThreadPoolExecutor
PK={}
for p in json.load(open("peaks.json")): PK[p[2]]=p
def go(i,fd):
    try:
        src=f"/proc/{os.getpid()}/fd/{fd}"
        subprocess.run(["ffmpeg","-v","error","-y","-i",src,"-vn","-ac","1","-ar","16000","-c:a","libopus","-b:a","24k",f"rvS_full/{i}.opus"])
        if i in PK:
            t=PK[i][4]; subprocess.run(["ffmpeg","-v","error","-y","-ss",str(max(0,t-12)),"-t","36","-i",src,"-an","-vf","fps=1/2,scale=256:144:force_original_aspect_ratio=decrease,pad=256:144,tile=6x3","-frames:v","1",f"rvS_peaks/{i}.jpg"])
        print(i,i in PK,flush=True)
    finally: os.close(fd)
seen=set(); idle=0
with ThreadPoolExecutor(3) as P:
    while idle<1800:
        n=0
        for f in glob.glob("media_work/???????????.mkv"):
            i=f[11:-4]
            if i in seen: continue
            try: fd=os.open(f,os.O_RDONLY)
            except OSError: continue
            seen.add(i); n+=1; P.submit(go,i,fd)
        idle=0 if n else idle+1; time.sleep(1)
