"""what sits at each film's top isolated peak: chapter name, caption words (if we have them), peak shape"""
import json,glob
S={r['id']:r for r in json.load(open('sample.json'))}; O=json.load(open('rvS_words_all.json'))
P=[p for p in json.load(open('peaks.json')) if p[3]>=10]; P.sort(key=lambda p:-p[0])
w=0
for k,p in enumerate(P):
    m=json.load(open(f'meta/{p[2]}.json')); h=[x['value'] for x in m['heatmap']]; j=p[3]; t0=m['heatmap'][j]['start_time']; t1=m['heatmap'][j]['end_time']
    ch=next((c['title'] for c in reversed(m['chapters'] or []) if c['start_time']<=t0+.1),'-')
    edge=min([abs(c['start_time']-t0) for c in m['chapters'] or []] or [99])
    say=' '.join(x for t,x in O[p[2]]['w'] if t0-6<=t<=t1+4) if p[2] in O else ''
    if k<70 or say: print(f"{k+1}. {p[2]} {j}% {int(t0)}-{int(t1)}s of {m['duration']} nb {h[j-1]:.2f}<{h[j]:.2f}>{h[j+1]:.2f} | {S[p[2]]['t'][:55]} | CH {ch[:45]} (edge {edge:.0f}s) | {say[:330]}")
