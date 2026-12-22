"""rects.py x0,z0,x1,z1 y0 y1 [n] [treesok] : largest free rectangles of natural ground (local coordinates); trees may count as free"""
import sys,json,numpy as np
BASE='/tmp/claude-0/s/227496826151/scratchpad/base/'; d=np.load(BASE+'full.npz',allow_pickle=True); V=d['v']; S=[str(q) for q in d['s']]
x0,z0,x1,z1=map(int,sys.argv[1].split(',')); y0,y1=int(sys.argv[2]),int(sys.argv[3]); n=int(sys.argv[4]) if len(sys.argv)>4 else 6; trees='treesok' in sys.argv
AIR=('','air','cave_air','void_air','light'); PL=('grass','fern','flower','dandelion','poppy','daisy','bush','petals','azure','allium','tulip','cornflower','orchid','lily','leaf_litter','clover','wildflowers','sprouts','snow','bluet','peony','lilac'); TR=('leaves','birch_wood','oak_wood','log','vine')
nm=[q.split('[')[0].split(':')[-1] for q in S]
kind=np.array([0 if q in AIR or any(q==p or q.endswith(p) for p in PL) else 1 if any(k in q for k in('grass_block','coarse_dirt','moss_block','podzol','rooted_dirt')) or q=='dirt' else 0 if trees and any(k in q for k in TR) else 2 for q in nm])
A=kind[V[y0-32:y1-32+1,z0+248:z1+249,x0+272:x1+273]]; top=np.zeros(A.shape[1:],int); H=np.zeros(A.shape[1:],int)
for k in range(A.shape[0]-1,-1,-1): m=(top==0)&(A[k]>0); top[m]=A[k][m]; H[m]=y0+k
free=top==1; out=[]
F=free.copy()
for _ in range(n):
    h=np.zeros(F.shape[1],int); best=(0,)
    for r in range(F.shape[0]):
        h=np.where(F[r],h+1,0)
        for a in range(F.shape[1]):
            m=h[a]
            for b in range(a,F.shape[1]):
                m=min(m,h[b])
                if m==0: break
                s=min(m,b-a+1); q=m*(b-a+1)*(1 if s>=6 else .3)
                if q>best[0]: best=(q,x0+a,z0+r-m+1,x0+b,z0+r)
    if best[0]<20: break
    _,a,b,c,e=best; hh=H[b-z0:e-z0+1,a-x0:c-x0+1]; print(f'x {a}..{c}  z {b}..{e}  = {c-a+1} x {e-b+1}   ground y {hh.min()}..{hh.max()}'); F[b-z0:e-z0+1,a-x0:c-x0+1]=False
