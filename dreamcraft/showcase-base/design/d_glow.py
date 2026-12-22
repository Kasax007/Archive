"""Buildings that shine at night: single stones of their ornaments turn into lamps of the same colour (gold, purple, white, red).  Lamps are
chosen where they light up the largest dark piece of the outside, together with their mirror images, so that the light is as regular as the
building.  Dark roofs get small white rods like the crockets of a gothic spire."""
import math, re, collections
import numpy as np
import kit, d_lamp
from kit import *
PEARL='pearlescent_froglight[axis=y]'; OCHRE='ochre_froglight[axis=y]'; SEA='sea_lantern'; MV='magic_vibe_decorations:'
GREEN=re.compile(r'leaves|blossom|grass|dirt|flower|fern|vine|sapling|petals|moss|podzol|mycelium|nylium|bamboo$|water|lava|tulip|daisy|poppy|bush|snow$|sand$')
ROOF=re.compile(r'roof')
def mirrors(c,ctr,quad):
    """the cell and its images on the other sides of the building"""
    if ctr is None: return [c]
    x,y,z=c; a,b=x-ctr[0],z-ctr[1]; out=[]
    for p,q in ((a,b),(-a,b),(a,-b),(-a,-b))+(((b,a),(-b,a),(b,-a),(-b,-a)) if quad else ()):
        d=(int(ctr[0]+p),y,int(ctr[1]+q))
        if d not in out: out.append(d)
    return out
class Face:
    """outside of the building in a box: which cells look out into free air and how much light arrives there"""
    def __init__(s,box,run=7,m=16):
        x0,y0,z0,x1,y1,z1=box; s.o=(max(32,y0-m),max(-248,z0-m),max(-272,x0-m)); e=(min(319,y1+m),min(247,z1+m),min(271,x1+m))
        W=kit.V[s.o[0]-32:e[0]-31,s.o[1]+248:e[1]+249,s.o[2]+272:e[2]+273]; em,op,air=TAB(); s.W=W; s.A=air[W]; s.O=op[W]; s.L=d_lamp.flood(em[W],s.O)
        F=np.zeros(W.shape,bool); inn=np.zeros(W.shape,bool); inn[y0-s.o[0]:y1-s.o[0]+1,z0-s.o[1]:z1-s.o[1]+1,x0-s.o[2]:x1-s.o[2]+1]=True; s.sides=[]
        for ax,d in((2,1),(2,-1),(1,1),(1,-1)):
            q=~s.A&inn
            for k in range(1,run+1):
                r=np.ones(W.shape,bool); a=[slice(None)]*3; b=[slice(None)]*3
                a[ax],b[ax]=(slice(None,-k),slice(k,None)) if d>0 else (slice(k,None),slice(None,-k)); r[tuple(a)]=s.A[tuple(b)]; q&=r
            s.sides.append((ax,d,q)); F|=q
        green=np.array([bool(GREEN.search(n.split('[')[0])) for n in kit.S]); s.C=np.argwhere(F&~green[W]); s.F=F; s.idx=[]
        for ax,d,q in s.sides:
            n=s.C.copy(); n[:,ax]=np.clip(n[:,ax]+d,0,W.shape[ax]-1); ok=q[s.C[:,0],s.C[:,1],s.C[:,2]]; s.idx.append((n,ok))
    def light(s):
        v=np.zeros(len(s.C),np.uint8)
        for n,ok in s.idx: v=np.maximum(v,np.where(ok,s.L[n[:,0],n[:,1],n[:,2]],0))
        return v
    def at(s,c): return (int(c[2])+s.o[2],int(c[0])+s.o[0],int(c[1])+s.o[1])
    def cell(s,p): return (p[1]-s.o[0],p[2]-s.o[1],p[0]-s.o[2])
_T={}
def TAB():
    if _T.get('n')!=len(kit.S): em,op,air,*_=d_lamp.tables(); _T.update(n=len(kit.S),t=(em,op,air))
    return _T['t']
def shine(label,box,stones,ctr=None,quad=False,want=8,run=7,least=12,most=400,rods=None,part=None,say=print):
    """stones={name of a stone: lamp}; rods=(lamp state,wanted light) for roofs"""
    f=Face(box,run); N=[name(q) if q else '' for q in range(len(kit.S))]; nm=np.array([q.split('[')[0].replace('minecraft:','') for q in kit.S]); v=f.light(); C=f.C; mat=nm[f.W[C[:,0],C[:,1],C[:,2]]]
    roof=np.array([bool(ROOF.search(q)) for q in mat]); n0=int(((v<want)&~roof).sum()); done=collections.Counter(); H=[]
    def go(cand,need,R,count,setter,low,limit):
        """cand: cells in the world where a lamp may be; count: indices of the outside cells that shall be bright"""
        have=set(cand); orb={}
        for c in cand:
            g=[q for q in mirrors(c,ctr,quad) if q in have]; orb.setdefault(min(g),g)
        if not orb: return
        keys=list(orb); P=np.array([f.cell(c) for k in keys for c in orb[k]],np.int16); own=np.repeat(np.arange(len(keys)),[len(orb[k]) for k in keys]); size=np.array([len(orb[k]) for k in keys]); D=C[count].astype(np.int16)
        M=np.zeros((len(P),len(D)),bool)
        for i in range(0,len(P),256): M[i:i+256]=(np.abs(P[i:i+256,None,:]-D[None,:,:]).sum(2,dtype=np.int16)<=R)
        dark=f.light()[count]<need; gain=M[:,dark].sum(1).astype(np.int64); dead=np.zeros(len(keys),bool); n=0
        while n<limit:
            g=np.bincount(own,weights=gain,minlength=len(keys))/size; g[dead]=-1; k=int(np.argmax(g))
            if g[k]<low: break
            dead[k]=True
            for c in orb[keys[k]]:
                q=f.cell(c)
                if f.L[q]>=14: continue
                done[setter(c)]+=1; n+=1; H.append(c); f.L[q]=0; d_lamp.shine(f.L,f.O,q,15 if setter is stone else 14)
            now=f.light()[count]<need; new=np.flatnonzero(dark&~now); gain-=M[:,new].sum(1); dark=now
    S_={k.replace('minecraft:',''):w for k,w in stones.items()}
    def stone(c): t=S_[nm[get(*c)]]; put1(*c,t); return t.split('[')[0]
    def rod(c): put1(*c,rods[0]); return rods[0].split('[')[0]
    busy=set(kit.BE)
    if part is not None: keep=np.array([part(*f.at(c)) for c in C],bool)
    else: keep=np.ones(len(C),bool)
    cand=[f.at(c) for c,t,k in zip(C,mat,keep) if k and t in S_ and f.at(c) not in busy]
    go(cand,want,14-want,np.flatnonzero(~roof&keep),stone,least,most)
    if rods:
        cand=[]
        for c,r in zip(C,roof):
            if r:
                x,y,z=f.at(c); q=(c[0]+1,c[1],c[2])
                if q[0]<f.A.shape[0]-1 and f.A[q] and f.A[q[0]+1,q[1],q[2]] and (x,y+1,z) not in busy: cand.append((x,y+1,z))
        go(cand,rods[1],13-rods[1],np.flatnonzero(roof),rod,rods[2],most)
    v=f.light(); say('glow',label,'outside',len(C),'dark before',n0,'after',int(((v<want)&~roof).sum()),'| roof',int(roof.sum()),'dark',int(((v<(rods[1] if rods else want))&roof).sum()),'|',dict(done)); return H
ROD=('end_rod[facing=up]',5,30)
round_=lambda x,z,r:(lambda a,b,c:math.hypot(a-x,c-z)<=r)
def sails(x,y,z,U=(4.5,7.5,10.5,13.5,16.5),turn=72.6,say=print):
    """lights along the outer edge of the windmill's four sails (they stand in the plane x)"""
    n=0; W=[(c-z,b-y) for c in range(z-20,z+21) for b in range(y-20,y+21) if get(x,b,c) and name(get(x,b,c))=='minecraft:white_wool']
    for k in range(4):
        t=math.radians(turn+90*k); d=(math.cos(t),math.sin(t)); q=(d[1],-d[0]); S=[(a*d[0]+b*d[1],a*q[0]+b*q[1],a,b) for a,b in W]
        for u in U:
            C=[e for e in S if abs(e[0]-u)<=.9 and 0<e[1]<8]
            if C: _,_,a,b=max(C,key=lambda e:e[1]-abs(e[0]-u)*.5); put1(x,y+b,z+a,OCHRE); n+=1
    say('glow windmill sails',n); return n
def build(say=print):
    H=[]; G={'purpur_block':PEARL,'rechiseled:gold_block_polished':OCHRE,'gold_block':OCHRE}; W={'white_concrete':SEA,'light_gray_concrete':SEA,'calcite':SEA}
    H+=shine('citadel',(14,165,-82,108,262,22),G,(60,-30),rods=ROD,say=say)
    H+=shine('court',(34,158,23,88,192,68),G,(60,40),want=7,rods=ROD,say=say)
    H+=shine('dome',(164,157,143,208,182,187),{'white_concrete':SEA,'cyan_concrete':MV+'aquamarine_crystal_lamp'},(186,165),True,want=7,part=round_(186,165,21.5),say=say)
    H+=shine('cooling tower',(150,154,115,174,185,139),dict(W,red_concrete=MV+'rubellite_crystal_lamp'),(162,127),True,want=7,part=round_(162,127,12.5),say=say)
    H+=shine('small cooling tower',(178,154,109,198,178,129),dict(W,red_concrete=MV+'rubellite_crystal_lamp'),(188,119),True,want=7,part=round_(188,119,10.5),say=say)
    H+=shine('rocket',(214,155,185,234,206,205),{'white_concrete':SEA,'red_concrete':MV+'rubellite_crystal_lamp'},(224,195),True,want=7,part=round_(224,195,9),say=say)
    H+=shine('lighthouse',(-128,70,-182,-108,101,-162),{'white_concrete':SEA,'red_concrete':MV+'rubellite_crystal_lamp'},(-118,-172),True,want=7,part=round_(-118,-172,8),say=say)
    H+=shine('end tower',(204,194,-170,236,270,-138),{'purpur_block':PEARL,'purpur_pillar':PEARL,'purple_concrete':MV+'ender_amethyst_crystal_lamp'},(220,-154),True,want=7,part=round_(220,-154,15),say=say)
    H+=shine('forge',(180,146,-10,222,200,36),{'rechiseled:gold_block_polished':OCHRE,'chiseled_nether_bricks':'shroomlight'},want=6,say=say)
    H+=shine('mast',(221,152,126,231,215,136),{'white_concrete':SEA,'red_concrete':MV+'rubellite_crystal_lamp'},(226,131),True,want=6,run=4,least=5,say=say)
    sails(2,171,206,say=say); return H
if __name__=='__main__':
    import sys, pickle, time, tech; t=time.time(); f=sys.argv[1]
    d=np.load(f,allow_pickle=True); m=np.array([sid(str(q)) for q in d['s']],np.uint16); kit.V[:]=m[d['v']]; del d; P=pickle.load(open(f.replace('.npz','.pkl'),'rb')); kit.BE.update({k:1 for k in P['BE']}); del P
    print('loaded',round(time.time()-t,1),flush=True); H=build(); print(round(time.time()-t,1),'s',kit.UNKNOWN,len(H)); np.savez(sys.argv[2],v=kit.V,s=np.array(kit.S,object)); print('saved',round(time.time()-t,1))
