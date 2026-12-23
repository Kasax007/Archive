"""mkscan.py OUTDIR: adds read-only checks to the data pack: is there anything in the claim that the untouched terrain does not have?
Boxes of 32x32x32 that are empty in the untouched terrain are compared with an empty box of the sky; boxes with terrain are copied to a far corner of
the Endless Sea and read from there (one small region file).  PRIVATE: OUTDIR contains coordinates.
  function base:scan    -> "SCAN HIT n" per box with something in it, "SCAN DONE"
  function base:unscan  -> clears the copies"""
import json, os, sys
import numpy as np
import exp
from exp import BASE
from mkbase import force, note
RX,RZ=15360,15360     # corner of the copies in raft:raftdim: regions 30,30 and 30,32, copies of unexpected boxes 32,30.  The game makes ~10 rings of half finished chunks around them, 4 KiB each: in the corner of a region they spread over four files, and the panel reads files only up to 4 MiB
AREAS=((RX,RZ,96),(RX,RZ+1024,96),(RX+1024,RZ,192))
Y0,NJ,NC,NH=104,4,24,96     # the copies hang above the sea (its surface is at y 99): four boxes per column, 4x6 columns, places for unexpected boxes
def boxes():
    t=np.load(BASE+'/terrain/all.npz',allow_pickle=True); air=np.array([str(q).split('[')[0].split(':')[-1] in('air','cave_air','void_air') for q in t['s']]); m=~air[t['v']]   # y,z,x
    d=np.load(BASE+'/full.npz',allow_pickle=True); f=lambda A:np.array(['' if (not str(q) or str(q).split('[')[0].split(':')[-1] in('air','cave_air','void_air')) else str(q) for q in A],object)
    low=f(d['s'])[d['v'][:32]]!=f(t['s'])[t['v'][:32]]
    E,C=[],[]
    for i in range(17):
        for k in range(16):
            x0,x1=-272+32*i,-272+32*i+31; z0=-248+32*k; z1=min(z0+31,247)
            if x1>271: x1=271
            for j in range(8):
                y0=64+32*j; y1=y0+31; q=m[y0-32:y1-31,z0+248:z1+249,x0+272:x1+273]
                (C if q.any() else E).append((x0,y0,z0,x1,y1,z1))
            if low[:,z0+248:z1+249,x0+272:x1+273].any(): C.append((x0,32,z0,x1,63,z1))     # under the sea only where the design changes something
    return E,C
def place(a):
    """place of the copy of the a-th box with terrain"""
    c,j=divmod(a,NJ); r=c//4; return (RX+32*(c%4),Y0+32*j,RZ+1024*(r//3)+32*(r%3))
def slot(k):
    """place of the copy of the k-th box with something in it"""
    c,j=divmod(k,NJ); return (RX+1024+32*(c%4),Y0+32*j,RZ+32*(c//4))
def main(out):
    P=json.load(open(BASE+'/private.json')); ox,oz=P['ox'],P['oz']; E,C=boxes(); d=out+'/data/base/function'; os.makedirs(d+'/s',exist_ok=True); open(out+'/pack.mcmeta','w').write('{"pack":{"description":"base","min_format":[107,1],"max_format":999}}')
    def w(n,L): open(f'{d}/{n}.mcfunction','w').write('\n'.join(L)+'\n')
    # place of every copy: columns of 32x32 (the Endless Sea ends at y 255)
    pos={}; cols=(len(C)+NJ-1)//NJ; n=4
    for a,b in enumerate(C): pos[b]=place(a)
    assert cols<=NC,cols
    tiles={}
    for a,b in enumerate(E): tiles.setdefault(((b[0]+272)//136,(b[2]+248)//128),[]).append((b,a,None))
    for b in C: tiles.setdefault(((b[0]+272)//136,(b[2]+248)//128),[]).append((b,None,pos[b]))
    K=sorted(tiles); W=lambda b:(b[0]+ox,b[1],b[2]+oz,b[3]+ox,b[4],b[5]+oz)
    w('scan',['scoreboard objectives add base.scan dummy','scoreboard players set #h base.scan 0','data modify storage base:scan hits set value []','data modify storage base:scan done set value 0b','function base:s/far'])
    force(w,'s/far',[(X,Z,X+127,Z+n-1) for X,Z,n in AREAS],'schedule function base:s/wait 10t','execute in raft:raftdim run ',2)
    w('s/wait',[f'execute in raft:raftdim unless loaded {X+8+16*a} 64 {Z+8+16*b} run return run schedule function base:s/wait 1s' for X,Z,n in AREAS for a in range(8) for b in range(n//16)]+['function base:s/0'])
    # a box that should be empty but is not: copied to the next free place behind the others, its number is kept in the storage base:scan
    w('s/hit',['$data modify storage base:scan hits append value $(a)']+[f'$execute if score #h base.scan matches {k} run clone from minecraft:overworld $(s) to raft:raftdim {" ".join(map(str,slot(k)))} strict' for k in range(NH)]+['scoreboard players add #h base.scan 1'])
    for i,k in enumerate(K):
        L=tiles[k]; x0,z0=min(b[0] for b,_,_ in L),min(b[2] for b,_,_ in L); x1,z1=max(b[3] for b,_,_ in L),max(b[5] for b,_,_ in L); X0,_,Z0,X1,_,Z1=W((x0,0,z0,x1,0,z1))
        force(w,f's/{i}',[(X0,Z0,X1,Z1)],f'schedule function base:s/{i}w 10t')
        w(f's/{i}w',[f'execute unless loaded {cx*16+8} 64 {cz*16+8} run return run schedule function base:s/{i}w 1s' for cx in range(X0>>4,(X1>>4)+1) for cz in range(Z0>>4,(Z1>>4)+1)]+note('scan',f'tile {i+1}/{len(K)}')+[f'schedule function base:s/{i}r 1t'])
        R=[]
        for b,a,p in L:
            q=W(b); s=' '.join(map(str,q))
            if p is None:
                # masked: only what is not air in the box counts; compared with the top layer of the neighbouring box
                nx=q[0]+32 if b[0]+63<=x1 else q[0]-32; ry=288 if b[1]!=288 else 256
                R.append(f'execute unless blocks {s} {nx} {ry} {q[2]} masked run function base:s/hit {{a:{a},s:"{s}"}}')
            else: R.append(f'clone from minecraft:overworld {s} to raft:raftdim {p[0]} {p[1]} {p[2]} strict')
        w(f's/{i}r',R+[f'forceload remove {X0} {Z0} {X1} {Z1}',f'schedule function base:s/{i+1} 2t' if i+1<len(K) else '\n'.join(['data modify storage base:scan done set value 1b']+note('scan','DONE'))])
    w('unscan',[f'execute in raft:raftdim run fill {p[0]} {p[1]} {p[2]} {p[0]+31} {p[1]+31} {p[2]+31} air strict' for p in list(pos.values())+[slot(k) for k in range(NH)]]+[*[f'execute in raft:raftdim run forceload remove {X} {Z} {X+127} {Z+n-1}' for X,Z,n in AREAS],'data remove storage base:scan hits','scoreboard objectives remove base.scan',*note('scan','CLEARED')])
    json.dump(dict(E=E,C=[(b,pos[b]) for b in C]),open(BASE+'/scan.json','w')); print('empty boxes',len(E),'copied boxes',len(C),'columns',cols,'square',n,'tiles',len(K))
if __name__=='__main__': main(sys.argv[1])
