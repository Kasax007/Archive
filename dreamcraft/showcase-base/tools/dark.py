"""dark.py [NPZ]: places in the base where hostile mobs could appear at night: no block light, solid floor, two free cells, outside the
range of every environmental controller with the peaceful module.  Local coordinates only."""
import sys, json, re, pickle, collections
import numpy as np
BASE='/tmp/claude-0/s/227496826151/scratchpad/base/'; f=sys.argv[1] if len(sys.argv)>1 else BASE+'full.npz'
d=np.load(f,allow_pickle=True); V=d['v']; S=[str(q) for q in d['s']]; BE=pickle.load(open(f.replace('.npz','.pkl'),'rb'))['BE']; B={}
for l in open(BASE+'blocks.jsonl'): q=json.loads(l); B[q['id']]=q
n=len(S); em=np.zeros(n,np.uint8); op=np.zeros(n,np.uint8); air=np.zeros(n,bool); fl=np.zeros(n,bool)
for i,s in enumerate(S):
    b=s.split('[')[0]; p=dict(q.split('=') for q in s.split('[')[1][:-1].split(',')) if '[' in s else {}; q=B.get(b) or {}
    air[i]=not s or b.split(':')[-1] in('air','cave_air','void_air')
    l=int(q.get('lmax') or 0)
    if p.get('lit')=='false' or p.get('active')=='false' or p.get('powered')=='false' and p.get('lit') is None and 'lamp' in b: l=0
    if b=='minecraft:light': l=int(p.get('level',15))
    if b=='minecraft:sea_pickle': l=3+3*int(p.get('pickles',1)) if p.get('waterlogged')=='true' else 0
    if 'candle' in b and p.get('lit')=='true': l=3*int(p.get('candles',1))
    em[i]=l; leaves='leaves' in b
    op[i]=15 if q.get('occ') else 1 if leaves or b=='minecraft:water' else 0
    fl[i]=bool(q.get('full')) and bool(q.get('occ')) and not leaves and b not in('minecraft:bedrock','minecraft:barrier','minecraft:magma_block')
E=em[V]; O=op[V]; L=E.copy()
for k in range(15):
    M=L.copy()
    for ax in range(3):
        a=[slice(None)]*3; b=[slice(None)]*3; a[ax]=slice(1,None); b[ax]=slice(None,-1); a,b=tuple(a),tuple(b)
        cost=np.maximum(O,1)
        M[a]=np.maximum(M[a],np.where(L[b]>cost[a],L[b]-cost[a],0)); M[b]=np.maximum(M[b],np.where(L[a]>cost[b],L[a]-cost[b],0))
    if (M==L).all(): break
    L=M
A=air[V]; F=fl[V]; spot=np.zeros(V.shape,bool); spot[1:-1]=F[:-2]&A[1:-1]&A[2:]&(L[1:-1]==0)
t=np.load(BASE+'terrain/all.npz',allow_pickle=True)
T=t['v']; ts=[str(q).split('[')[0] for q in t['s']]; same=np.array([s.split('[')[0] for s in S],object)[V]==np.array(ts,object)[T] if 0 else None
P=np.zeros(V.shape,bool); y,z,x=np.ogrid[32:32+V.shape[0],-248:-248+V.shape[1],-272:-272+V.shape[2]]; R=[]
for (a,b,c),nb in BE.items():
    if 'environmental_data' not in nb or 'peaceful' not in nb: continue
    r=int(re.search(r'radius:(\d+)',nb)[1]); lo=int(re.search(r'miny:(-?\d+)',nb)[1]); hi=int(re.search(r'maxy:(\d+)',nb)[1]); R.append((a,b,c,r,lo,hi)); P|=((x-a)**2+(z-c)**2<=r*r)&(y>=lo)&(y<=hi)
print('controllers',len(R),'dark spots',int(spot.sum()),'outside the peaceful ranges',int((spot&~P).sum()))
G=collections.Counter(); q=np.argwhere(spot&~P)
for y_,z_,x_ in q: G[((x_-272)//32*32,(z_-248)//32*32,(y_+32)//16*16)]+=1
for (a,b,c),k in G.most_common(45): print(k,'x',a,a+31,'z',b,b+31,'y',c,c+15)
np.savez_compressed(BASE+'dark.npz',spot=np.packbits(spot),out=np.packbits(spot&~P),L=L[::1].astype(np.uint8))
