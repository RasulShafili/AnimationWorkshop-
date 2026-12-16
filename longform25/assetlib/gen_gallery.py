import glob,os,re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
names={"01":"Xəbər / yanğın / təcili yardım","02":"Minik maşınları","03":"Avtobus, furqon, velosiped, motosiklet","04":"Küçə əşyaları",
"05":"Mağazalar, poçt qutusu, konus, baryer","06":"Qonaq otağı","07":"Mətbəx","08":"Yataq otağı","09":"Məktəb və idman","10":"Kiçik əşyalar","11":"Təbiət","12":"Heyvanlar","13":"Personaj + asset","heavy":"Ağır ev (heavyhouse) — sahibin təsdiqini gözləyir"}
h=['<!doctype html><meta charset=utf-8><title>Asset kitabxanası</title><style>body{background:#222;color:#eee;font-family:sans-serif;margin:16px}h2{margin-top:40px}img{width:100%;max-width:1920px;display:block;margin:12px 0;border:1px solid #444}</style><h1>Asset kitabxanası — hazır olanlar</h1>',
'<h2>Yük maşını (təsdiqlənib)</h2><img src="approved/box_truck_v1.png">']
for k,t in names.items():
    fs=sorted(f for f in glob.glob(f"review/{k}_*.png"))
    if fs: h.append(f'<h2>{k} {t}</h2>'); h+= [f'<img src="{f}" loading=lazy>' for f in fs]
open('gallery.html','w').write('\n'.join(h))
