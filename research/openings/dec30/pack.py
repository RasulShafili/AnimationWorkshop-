#!/usr/bin/env python3
"""python3 research/openings/dec30/pack.py <film>...  : puts the re-cut film, finger thumbnails, shifted chapters and a sheet into the package.
Old thumbnails move to research/thumbs_v4/package_old/<film>/."""
import json, shutil, subprocess, sys
from pathlib import Path
R=Path(__file__).resolve().parents[3]; P=Path.home()/"Desktop/YouTube_uzun_videolar"; TV=R/"research/thumbs_v4"
def dur(p): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(p)],capture_output=True,text=True,check=True).stdout)
def pick(f,k):
    for n in "32":
        if (q:=TV/f"{f}_{k}{n}.png").exists(): return q
    raise SystemExit(f"no thumbnail {f}_{k}")
for f in sys.argv[1:]:
    D=R/"longform25"/f; new=D/"out/recut/final.mp4"; pk=P/f; mp4=[*pk.glob("*.mp4")]
    assert len(mp4)==1,(f,mp4); assert new.stat().st_mtime>(D/"out/final.mp4").stat().st_mtime-1,f"{f}: recut is older than final"
    blocks=json.loads((D/"recut.json").read_text())["blocks"]
    def m(t):                                                    # source second -> new second; a dropped start moves to the next kept frame
        s=t*30; at=0
        for a,b in blocks:
            if s<a: return at/30
            if b<0 or s<b: return (at+s-a)/30
            at+=b-a
        return at/30
    src=R/"research/openings/dec30/chapters_src"/f"{f}.txt"  # times of the film before the cuts
    if src.exists():
        L=[]
        for l in src.read_text().splitlines():
            if not l.strip(): continue
            t,name=l.split(" ",1); a,b=map(int,t.split(":")); n=int(m(a*60+b)) if L else 0; L.append(f"{n//60}:{n%60:02d} {name}")
        (pk/"chapters.txt").write_text("\n".join(L)+"\n"); print("\n".join(L))
    old=TV/"package_old"/f; old.mkdir(parents=True,exist_ok=True)
    for t in [*pk.glob("*thumbnail*.png")]:
        if not (old/t.name).exists(): shutil.move(t,old/t.name)
        else: t.unlink()                                         # second run: only my own new files are here
    for n,k in ((1,"p"),(2,"q")):
        s=pick(f,k); shutil.copy(s,pk/f"thumbnail_{n}.png")
        subprocess.run(["ffmpeg","-v","error","-y","-i",str(s),"-q:v","2",str(R/f"research/upload_jpg/{f}_{n}.jpg")],check=True)
    tmp=pk/"new.part"; shutil.copy(new,tmp); tmp.replace(mp4[0])
    if (s:=D/"out/recut/sheet.jpg").exists(): shutil.copy(s,pk/"final_sheet.jpg")
    d=dur(mp4[0]); print(f"{f}: {int(d//60)}:{d%60:04.1f}  {mp4[0].stat().st_size/1e6:.0f} MB  {mp4[0].name}")
