import importlib.util
for p,keys in {'hidden':['c01_n4','c02_n4'],'loser':['c01_n4','c03_n1'],'island':['c01_n4','c03_n1'],'rankzero':['c01_n2','c01_n5','c02_n6'],'sayno':['c01_n2','c02_n9','c03_r1','c03_n3','c04_n3','c07_n9']}.items():
    s=importlib.util.spec_from_file_location(p,f'../../longform25/{p}/lines.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); n=0
    for c,i,sp,t in m.L:
        if i in keys: print(p,i,round(n/2.45),'s |',t[:100])
        n+=len(t.split())
