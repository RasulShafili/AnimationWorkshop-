"""python3 look.py <film> OUT.jpg : 4 moments of each changed shot from the rendered frames"""
import sys;from pathlib import Path;from PIL import Image,ImageDraw
D=Path(__file__).resolve().parents[3]/"longform25"/sys.argv[1]/"out"
rows=[l.split() for l in (D/"changed.txt").read_text().splitlines() if l.strip()]
S=Image.new("RGB",(1600,len(rows)*244),"white");d=ImageDraw.Draw(S)
for i,(n,r) in enumerate(rows):
    a,b=map(int,r.split("-"))
    for j,t in enumerate((0,.33,.67,1)):
        k=round(a+(b-a)*t);S.paste(Image.open(D/f"frames/{k:05d}.jpg").resize((398,224)),(j*400,i*244+18))
    d.text((4,i*244+3),f"{n}  {r}",fill="black")
S.save(sys.argv[2],quality=86);print(S.size)
