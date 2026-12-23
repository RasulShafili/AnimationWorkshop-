import re,importlib.util
for p in "hidden loser island rankzero sayno".split():
    s=importlib.util.spec_from_file_location(p,f'../../longform25/{p}/lines.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
    n=0;out=[];ch={}
    for c,i,sp,t in m.L:
        k=n/2.45; ch.setdefault(c,k); out.append((k,i)); n+=len(t.split())
    print(p,'words',n,'est min',round(n/2.45/60,1),'N share',round(sum(len(l[3].split()) for l in m.L if l[2]=='N')/n,2),'chapter start s',{c:round(k) for c,k in ch.items()},'words in c01',round(ch['c02']*2.45), 'end',m.L[-1][3][:90])
