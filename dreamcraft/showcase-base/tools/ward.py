"""greedy choice of a few peaceful-only controllers (radius up to 100) that cover the dark spots above the sea.  Local coordinates."""
import numpy as np, json, collections
BASE='/tmp/claude-0/s/227496826151/scratchpad/base/'; d=np.load(BASE+'full_b5.npz',allow_pickle=True); V=d['v']; S=[str(q) for q in d['s']]
k=np.load(BASE+'dark.npz'); sp=np.unpackbits(k['out'])[:V.size].reshape(V.shape).astype(bool); P=np.argwhere(sp); P=P[P[:,0]+32>=60]
pts=np.stack([P[:,2]-272,P[:,1]-248,P[:,0]+32],1); print('spots above the sea',len(pts))
B={}
for l in open(BASE+'blocks.jsonl'): q=json.loads(l); B[q['id']]=q
rock=np.array([s.split('[')[0] in('minecraft:stone','minecraft:deepslate','minecraft:dirt','minecraft:andesite','minecraft:calcite','minecraft:tuff','minecraft:diorite','minecraft:granite','minecraft:packed_ice','minecraft:blackstone','minecraft:basalt','minecraft:smooth_basalt','minecraft:end_stone','minecraft:sandstone','minecraft:cobbled_deepslate') for s in S])[V]
# a column is a candidate when a 3x5x3 box of rock lies in it above the sea
r=rock.copy()
for ax,n in((0,2),(1,1),(2,1)):
    q=r.copy()
    for s in range(1,n+1): a=np.roll(r,s,ax); b=np.roll(r,-s,ax); q&=a&b
    r=q
cand={}
for y,z,x in np.argwhere(r[30:,::4,::4]): cand.setdefault((int(x)*4-272,int(z)*4-248),[]).append(int(y)+62)
C=np.array(list(cand)); print('candidates',len(C))
left=np.ones(len(pts),bool)
for n in range(9):
    D=((C[:,None,0]-pts[None,left,0])**2+(C[:,None,1]-pts[None,left,1])**2<=100**2).sum(1); i=int(D.argmax()); c=tuple(int(q) for q in C[i])
    m=((pts[:,0]-c[0])**2+(pts[:,1]-c[1])**2<=100**2)&left; ys=pts[m,2]; far=np.sqrt(((pts[m,:2]-np.array(c))**2).sum(1).max())
    print(c,'rock y',min(cand[c]),max(cand[c]),'covers',int(m.sum()),'y',ys.min(),ys.max(),'radius needed',round(float(far),1),'cost',round(3.1416*far*far*(ys.max()-ys.min()+3)*.001*.75)); left&=~m
    if left.sum()<100: break
print('left',int(left.sum()),pts[left][:20].tolist())
