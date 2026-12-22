"""rc.py NPZ OUT x,y,z[;n] ...: pictures of closed rooms. x,y,z = any free cell of the room at foot level; the camera is put into the corner that sees most of it (n = 2: also from the opposite corner)"""
import sys, collections, os, numpy as np, kit
from kit import *
from PIL import Image, ImageDraw
d=np.load(sys.argv[1],allow_pickle=True); m=np.array([sid(str(q)) for q in d['s']],np.uint16); kit.V[:]=m[d['v']]
THIN=[i for i,q in enumerate(S) if any(k in q for k in('carpet','air','pressure_plate'))]
free=np.isin(kit.V,np.array(THIN,np.uint16)) if len(THIN)>1 else kit.V==0
def fr(x,y,z): return bool(free[y-32,z+248,x+272])
W_,H_=800,560; P=[]
for q in sys.argv[3:]:
    a=q.split(';'); x,y,z=map(int,a[0].split(',')); n=int(a[1]) if len(a)>1 else 1; y+=1; Q=collections.deque([(x,z)]); seen={(x,z)}
    if not fr(x,y,z): print('not free',q,name(get(x,y,z))); continue
    while Q:
        c=Q.popleft()
        for i,k in((1,0),(-1,0),(0,1),(0,-1)):
            e=(c[0]+i,c[1]+k)
            if e not in seen and max(abs(e[0]-x),abs(e[1]-z))<=14 and fr(e[0],y,e[1]): seen.add(e); Q.append(e)
    L=np.array(sorted(seen),float); C=np.median(L,0)
    def sees(c):
        k=0
        for t in L[::max(1,len(L)//160)]:
            n_=int(max(abs(t-c))*2)+1; ok=True
            for s in range(1,n_):
                p=c+(t-c)*s/n_
                if not fr(int(np.floor(p[0]+.5)),y,int(np.floor(p[1]+.5))): ok=False; break
            k+=ok
        return k
    cand=[c for c in L if np.hypot(*(c-C))>1.2] or list(L); best=sorted(cand,key=lambda c:-(sees(c)*10+np.hypot(*(c-C))))[:max(1,1)]
    c=best[0]; P.append((q,c,C))
    if n==2:
        far=sorted(cand,key=lambda e:-(np.hypot(*(e-c))*3+sees(e)))[0]; P.append((q,far,C))
S_=Image.new('RGB',(W_*2 if len(P)>1 else W_,H_*((len(P)+1)//2)))
for i,(q,c,C) in enumerate(P):
    y=int(q.split(';')[0].split(',')[1]); cam=[c[0]+.5,y+1.75,c[1]+.5]; look=[C[0]+.5,y+.9,C[1]+.5]; r=40
    if np.hypot(cam[0]-look[0],cam[2]-look[2])<.5: look[0]+=1
    b=(max(-272,int(cam[0]-r)),max(32,int(cam[1]-30)),max(-248,int(cam[2]-r)),min(271,int(cam[0]+r)),min(319,int(cam[1]+30)),min(247,int(cam[2]+r)))
    o=f'/dev/shm/rc_{os.getpid()}.png'; shot(o,cam=cam,look=look,box=b,fov=88,size=(W_,H_),spp=2,ao=2,th=3); im=Image.open(o).convert('RGB'); ImageDraw.Draw(im).text((8,6),q,fill=(255,255,0)); S_.paste(im,((i%2)*W_,(i//2)*H_)); os.remove(o)
S_.save(sys.argv[2],quality=88); print(sys.argv[2],S_.size,[(q,c.tolist()) for q,c,C in P])
