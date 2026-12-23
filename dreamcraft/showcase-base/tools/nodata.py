"""nodata.py : blocks that can hold something (contents, picture, book) but have no data in the design: what looks empty? design coordinates"""
import numpy as np, pickle, json, collections, sys, re
b='/tmp/claude-0/s/227496826151/scratchpad/base/'
z=np.load(b+'live.npz',allow_pickle=True); s=[str(q) for q in z['s']]; v=z['v'].copy(); BE=dict(pickle.load(open(b+'live.pkl','rb'))['BE'])
idx={q:i for i,q in enumerate(s)}
for m in('d_bounce','d_life','d_home'):
    for x,y,zz,q,nb,old in json.load(open(b+f'out/{m}.diff.json'))['blocks']:
        if q not in idx: idx[q]=len(s); s.append(q)
        v[y-32,zz+248,x+272]=idx[q]
        if nb: BE[(x,y,zz)]=nb
        else: BE.pop((x,y,zz),None)
PAT=re.compile(sys.argv[1] if len(sys.argv)>1 else r'chest|barrel|crate|basket|shelf|lectern|frame|portrait|pot$|cabinet|drawer|rack|board|jar|pedestal|display|case|dispenser|hopper|furnace|smoker|toy_box|bowl|plate|tray|stand|keg|barrel|cooler|fridge|oven|sink|tank|vase|mirror|altar|table')
C=collections.Counter(); P=collections.defaultdict(list); T=collections.Counter()
ids=[i for i,q in enumerate(s) if PAT.search(q.split('[')[0])]
for y,zz,x in np.argwhere(np.isin(v,ids)):
    p=(int(x)-272,int(y)+32,int(zz)-248); n=s[v[y,zz,x]].split('[')[0]; T[n]+=1
    if p not in BE: C[n]+=1; P[n].append(p)
for n,c in C.most_common(): print(f'{n} {c} of {T[n]}',P[n][:4])
