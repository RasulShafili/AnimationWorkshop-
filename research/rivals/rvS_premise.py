"""premise classes over ALL videos of the 264 channels (k = place in the channel list, newest first; k<3 skipped). hit = >=4x channel median and >=40k views; flop = <=0.4x"""
import json,re,statistics as st,collections,math
C=json.load(open('channels.json')); S=json.load(open('sample.json'))
P={'infinite iq / genius':r'infinite iq|smartest|genius|\biq\b|100x smarter','gravity / weights':r'gravity|pound weight|weighted','see a number over people':r"see (everyone|how|people|every)|see everyone",'crush / girlfriend':r'crush|girlfriend|only guy|only boy|dating','last human / vanished':r'last (man|girl|guy|human|person|kid|woman|boy)|only (man|person|human)|disappeared|vanish','reborn / born as':r'reborn|born (as|with|wear|to)','family (mom dad sister)':r'\b(mom|dad|mother|father|sister|brother|parents|family|mamá|papá)\b','stronger/faster ability':r'stronger|strongest|faster|reflex|reaction|punch','breathe underwater / ocean':r'underwater|ocean|\bsea\b','money':r'\bmoney\b|\$|\brich\b|billion(?!.*gravity)|million','future / past / time':r'\byear \d|years? (in the future|ago)|future|time travel|back (to|in)|went back|frozen','zombie / alien / disaster':r'zombie|alien|apocalypse|invasion|outbreak','every day/time it grows':r'every (time|day|night|single day|hour|second|midnight)','no / never / can\'t':r"never|couldn.?t|no one|nobody|can.?t",'read minds / secrets':r'\bminds?\b|thoughts|\bl(ie|ies|ied|ying)\b|secret|deleted','school':r'school|teacher|class|college|kindergarten','animals raise you':r'\bwol(f|ves)\b|\blions?\b|raised by|\banimals?\b','immortal':r'immortal|never die|live forever','number in title':r'\d','hidden strength / pretend':r'pretend|secretly|hidden|hiding|doesn.t know','you (2nd person)':r'\byou\b','body change':r'\bhearts?\b|blood|\bskin\b|x-ray|shr[iu]nk|\binch\b|\bheal'}
V=[]
for c in C:
    if not c['med'] or c['med']<20 or c['n']<8: continue
    for v in c['videos']:
        if v['k']>=3 and v['d']>=180 and v['d']<2400: V.append((v['t'].lower(),v['v']/c['med'],v['v'],c['id']))
hit=lambda v:v[1]>=4 and v[2]>=40000
flop=lambda v:v[1]<=.4
b=sum(map(hit,V))/len(V); f=sum(map(flop,V))/len(V)
print(f'videos {len(V)} channels {len({v[3] for v in V})} | base hit {100*b:.1f}% flop {100*f:.1f}%')
rows=[]
for k,r in P.items():
    A=[v for v in V if re.search(r,v[0])]; ch={v[3] for v in A}; B=[v for v in V if v[3] in ch and not re.search(r,v[0])]
    # within channel: in channels that have both kinds
    if len(A)<15: rows.append((0,f'{k:28} n{len(A)} too few')); continue
    h=sum(map(hit,A))/len(A); hb=sum(map(hit,B))/max(1,len(B)); fl=sum(map(flop,A))/len(A); se=math.sqrt(h*(1-h)/len(A)+hb*(1-hb)/max(1,len(B)))
    s=[x for x in S if re.search(r,x['t'].lower())]; sh=sum(x['kind']=='hit' for x in s)
    rows.append((h-hb,f"{k:28} n{len(A):5} ch{len(ch):4} hit {100*h:4.1f}% vs {100*hb:4.1f}% same channels, diff {100*(h-hb):+5.1f} (z {(h-hb)/max(se,1e-9):+.1f}) flop {100*fl:.0f}% | sample {sh}/{len(s)} hits {100*sh/max(1,len(s)):.0f}%"))
for r in sorted(rows,reverse=True): print(r[1])
