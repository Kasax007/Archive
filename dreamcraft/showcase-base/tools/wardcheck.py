"""wardcheck.py DESIGN.npz: which dark spots (dark.npz, from dark.py) are kept free by wards that run all the time, whoever is where?"""
import sys, re, pickle, collections, numpy as np
B0='/tmp/claude-0/s/227496826151/scratchpad/base/'; sys.path[:0]=[B0]; import force, mkbase
f=sys.argv[1]; z=np.load(f,allow_pickle=True); V=z['v']; S=[str(q) for q in z['s']]; BE=pickle.load(open(f.replace('.npz','.pkl'),'rb'))['BE']
F=[tuple(q) for q in mkbase.functional(V,S,BE)]; T={(a+i,b+j) for a,b in F for i in(-1,0,1) for j in(-1,0,1)}
sp=np.unpackbits(np.load(B0+'dark.npz')['spot'])[:V.size].reshape(V.shape).astype(bool); sp[:60-32]=False; P=np.argwhere(sp); Y,Z,X=P[:,0]+32,P[:,1]-248,P[:,2]-272; ok=np.zeros(len(P),bool); cost=0
for (x,y,zz),nb in BE.items():
    if set(re.findall(r'rftoolsutility:(\w+)_module',nb))!={'peaceful'}: continue
    g=lambda k:int(re.search(r'\b%s:(-?\d+)'%k,nb)[1]); c=((x+272)//16,(zz+248)//16); r=g('radius'); lo=g('miny'); hi=g('maxy'); m=(X-x)**2+(Z-zz)**2<=(r-1)**2; m&=(Y>=lo)&(Y<=hi); e=.0015*3.14159*r*r*(hi-lo+1)*.75; cost+=e
    print('ward',(x,y,zz),'awake' if c in T else 'ASLEEP','radius',r,'y',lo,hi,'spots',int(m.sum()),'E/t',round(e)); ok|=m&(c in T)
print('forced',len(F),'ticking',len(T),'dark spots',len(P),'covered all the time',int(ok.sum()),'open',int((~ok).sum()),'energy',round(cost),'E/t')
G=collections.Counter(((int(x)//32*32,int(zz)//32*32),(int(y)//16*16)) for x,y,zz in zip(X[~ok],Y[~ok],Z[~ok])); print(G.most_common(14))
