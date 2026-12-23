"""wardmove.py DESIGN.npz : which single small move of one ward closes the gaps without opening others?  (needs dark.npz of the same design; local coordinates only)"""
import sys, re, io, contextlib, numpy as np
B0='/tmp/claude-0/s/227496826151/scratchpad/base/'; src=open(B0+'gaps.py').read(); src=src[:src.index("print('wards'")]; g={}
exec(compile(src,'gaps.py','exec'),g); X,Y,Z=(np.asarray(g[k],float) for k in 'XYZ'); W=g['W']; BE=g['BE']
lim={}
for (x,y,zz),nb in BE.items():
    if set(re.findall(r'rftoolsutility:(\w+)_module',nb))=={'peaceful'}: k=lambda q:int(re.search(r'\b%s:(-?\d+)'%q,nb)[1]); lim[(x,zz)]=(k('miny'),k('maxy'))
C=[((X-x)**2+(Z-z)**2<=r*r)&(Y>=lim[(x,z)][0])&(Y<=lim[(x,z)][1]) for x,z,r in W]; n=np.sum(C,0); print('spots',len(X),'open',int((n==0).sum()))
O=n==0; print('open ones: x',X[O].min(),X[O].max(),'y',Y[O].min(),Y[O].max(),'z',Z[O].min(),Z[O].max())
for i,(x,z,r) in enumerate(W):
    rest=n-C[i]; need=rest==0; a,b,c=X[need],Y[need],Z[need]; best=[]
    for dx in range(-24,25,2):
        for dz in range(-24,25,2):
            d=(a-x-dx)**2+(c-z-dz)**2<=99**2; best.append((int((~(d&(b>=min(60,lim[(x,z)][0]))&(b<=285))).sum()),abs(dx)+abs(dz),x+dx,z+dz))
    best.sort(); print((x,z),'y',lim[(x,z)],'alone covers',int(need.sum())-int(O.sum()),'best',best[:3])
