"""wardpick.py DESIGN.npz [N]: where should the wards stand?  dark.npz (from dark.py) knows every spot where a monster could appear at night.  Takes the chunks that tick anyway
(force.py), looks for solid rock there, and picks as few places as possible so that circles of 100 blocks cover all dark spots of the base.  Local coordinates."""
import sys, re, collections, pickle, numpy as np
B0='/tmp/claude-0/s/227496826151/scratchpad/base/'; sys.path[:0]=[B0]; import force
f=sys.argv[1]; z=np.load(f,allow_pickle=True); V=z['v']; S=[str(q) for q in z['s']]; BE=pickle.load(open(f.replace('.npz','.pkl'),'rb'))['BE']
sp=np.unpackbits(np.load(B0+'dark.npz')['spot'])[:V.size].reshape(V.shape).astype(bool); sp[:60-32]=False      # below the sea the world stays as it is
import json; F=[tuple(q) for q in json.load(open(B0+'out/force13.json'))]; T=sorted({(a+i,b+j) for a,b in F for i in(-1,0,1) for j in(-1,0,1) if 0<=a+i<34 and 0<=b+j<31})
ROCK='stone deepslate dirt andesite calcite tuff diorite granite blackstone basalt smooth_basalt end_stone sandstone cobbled_deepslate netherrack packed_ice sand coarse_dirt gravel clay gray_concrete'.split()
ok=np.array([s.split('[')[0] in tuple('minecraft:'+q for q in ROCK) for s in S]); r=ok[V]; c=r.copy()
for ax in(1,2): c=c&np.roll(c,1,ax)&np.roll(c,-1,ax)
c=c&np.roll(c,1,0)&np.roll(c,-1,0)&np.roll(c,-2,0); c[:8]=False; c[-60:]=False; c[:,[0,-1]]=False; c[:,:,[0,-1]]=False
# the dark spots per column: lowest and highest, and how many
P=np.argwhere(sp.any(0)); n=sp.sum(0)[P[:,0],P[:,1]]; hi=287-sp[::-1].argmax(0)[P[:,0],P[:,1]]+32; lo=sp.argmax(0)[P[:,0],P[:,1]]+32; print('dark columns',len(P),'spots',int(n.sum()),'ticking chunks',len(T))
R2=99**2; EXTRA=float(sys.argv[3]) if len(sys.argv)>3 else 500      # a place in a chunk that is not awake costs as much as leaving that many spots open
C=[]; TS=set(T); IS={(a,b) for a in range(34) for b in range(31)}
for a,b in sorted(IS):
    q=np.argwhere(c[:,b*16+1:b*16+15,a*16+1:a*16+15])
    if not len(q): continue
    for w in((3,3),(3,11),(11,3),(11,11),(7,7)):
        d=(q[:,1]-w[0])**2+(q[:,2]-w[1])**2; m=d==d.min()
        if d.min()>18: continue
        y,j,i=q[m][-1]; C.append((a*16+1+int(i),b*16+1+int(j),int(y)+32,(a,b)))
C=sorted(set(C)); X=np.array([q[0] for q in C]); Z=np.array([q[1] for q in C]); fee=np.array([0 if q[3] in TS else EXTRA for q in C]); print('places',len(C),'of them asleep',int((fee>0).sum()))
M=np.zeros((len(C),len(P)),bool)
for k in range(len(C)): M[k]=(P[:,1]-X[k])**2+(P[:,0]-Z[k])**2<=R2
W=n.astype(np.float32); MF=M.astype(np.float32); N=int(sys.argv[2]) if len(sys.argv)>2 else 10
def value(sel): return float(W[M[sel].any(0)].sum())-float(fee[sel].sum()) if len(sel) else 0.
sel=[]
for _ in range(N):
    left=W*~M[sel].any(0) if sel else W; g=MF@left-fee; k=int(g.argmax())
    if g[k]<=30: break
    sel.append(k)
best=value(sel); print('greedy',len(sel),'value',best)
for turn in range(6):                                                # move one place at a time as long as it helps
    old=best
    for i in range(len(sel)):
        rest=sel[:i]+sel[i+1:]; left=W*~M[rest].any(0); g=MF@left-fee; k=int(g.argmax()); v=value(rest+[k])
        if v>best+.5: sel=rest[:i]+[k]+rest[i:]; best=v
    if best<=old+.5: break
print('after moving',best,'open',int(W[~M[sel].any(0)].sum()))
for k in sorted(sel,key=lambda k:-float((MF[k]*W).sum())):
    m=M[k]; o=M[[q for q in sel if q!=k]].any(0); lo_,hi_=int(lo[m].min()),int(hi[m].max()); print((int(X[k])-272,C[k][2],int(Z[k])-248),'chunk',C[k][3],'awake' if fee[k]==0 else 'ASLEEP','spots',int(W[m].sum()),'only here',int(W[m&~o].sum()),'y',lo_,hi_,'E/t',round(.0015*3.14159*1e4*(hi_-lo_+2)*.75))
left=~M[sel].any(0); G=collections.Counter()
for (b_,a_),k in zip(P[left],n[left]): G[(int(a_-272)//32*32,int(b_-248)//32*32)]+=int(k)
print('open after that:',G.most_common(12))
