"""shut.py NPZ [MIN]: roofed places with a built floor that nobody can reach on foot from the court of worlds (lifts, ladders and stairs count).
Finds doors that furniture blocks and rooms without a door.  Places in local coordinates (feet)."""
import sys, collections, numpy as np
import walk, t_net
MIN=int(sys.argv[2]) if len(sys.argv)>2 else 9
walk.load(sys.argv[1]); best=t_net.run((60,160,34)); V,S=walk.V,walk.S
top=np.array([b for a,b in walk.SH],np.float32); low=np.array([a for a,b in walk.SH],np.float32); n=[s.split('[')[0].split(':')[-1] for s in S]
NAT=np.array([any(q in k for q in('grass_block','dirt','leaves','podzol','moss_block','mycelium','nylium','gravel','sand','mud','_log','_wood','ice','roots','farmland','path')) or k in('stone','deepslate','tuff','andesite','diorite','granite','calcite','end_stone','netherrack','basalt','blackstone','snow_block','cobbled_deepslate','clay','magma_block','barrier') for k in n])
T=top[V]; H,D,W=V.shape; g=np.zeros((H,D,W),bool)                 # g[y]: feet stand on the top of cell y
f1=np.zeros((H,D,W),np.float32); f1[:-1]=T[1:]; f2=np.zeros((H,D,W),np.float32); f2[:-2]=T[2:]
g=(T>=.4)&(T<=1.07)&(f1<=.2)&(f2<=.2)&~NAT[V]
roof=np.zeros((H,D,W),bool); full=(T>=1)&np.array([walk.SH[i]!=(0,0) for i in range(len(S))])[V]
c=np.zeros((D,W),np.int16)-99
for y in range(H-1,-1,-1):
    roof[y]=(c-y<=14)&(c>=0); c=np.where(full[y],y,c)
g&=roof; r=np.zeros_like(g)
for x,z,f in best:
    y=int(np.ceil(f-.07))-1-32      # tatami floors are 1/16 higher than their block
    for a in(y,y+1):
        if 0<=a<H: r[a,z+248,x+272]=True
left=g&~r; print('roofed places',int(g.sum()),'reached',int((g&r).sum()),'not reached',int(left.sum()))
P=set(map(tuple,np.argwhere(left).tolist())); out=[]
while P:
    q=[P.pop()]; comp=[q[0]]
    while q:
        y,z,x=q.pop()
        for dz,dx in((1,0),(-1,0),(0,1),(0,-1)):
            for dy in(0,1,-1):
                k=(y+dy,z+dz,x+dx)
                if k in P: P.remove(k); q.append(k); comp.append(k)
    if len(comp)>=MIN: out.append(comp)
for comp in sorted(out,key=len,reverse=True)[:70]:
    a=np.array(comp); lo,hi=a.min(0),a.max(0); k=collections.Counter(n[V[tuple(q)]] for q in comp).most_common(3)
    print(len(comp),'x',lo[2]-272,hi[2]-272,'y',lo[0]+33,hi[0]+33,'z',lo[1]-248,hi[1]-248,k)
