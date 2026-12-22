"""camopt.py [names...] : checks the cameras of views.json against the built design and looks for free spots nearby (local coordinates)"""
import json,math,sys
import numpy as np
BASE='/tmp/claude-0/s/227496826151/scratchpad/base/'; d=np.load(BASE+'full.npz',allow_pickle=True); V=d['v']; S=[str(q) for q in d['s']]
SEE=('air','cave_air','light','water','barrier'); THIN=('glass','pane','_bars','fence','chain','lantern','torch','rail','flower','grass','fern','vine','petals','button','lever','carpet','coral')
B={}
for l in open(BASE+'blocks.jsonl'): q=json.loads(l); B[q['id']]=q
def nm(q): return q.split('[')[0]
OP=np.array([bool(q) and nm(q).split(':')[-1] not in SEE and not any(k in nm(q) for k in THIN) for q in S])      # hides the view
SO=np.array([bool(q) and nm(q).split(':')[-1] not in('air','cave_air','light') for q in S])                       # camera may not stand here
def idx(P): return np.clip(np.floor(P[...,1]).astype(int)-32,0,287),np.clip(np.floor(P[...,2]).astype(int)+248,0,495),np.clip(np.floor(P[...,0]).astype(int)+272,0,543)
def rays(c,t,fov=70,nx=9,ny=5):
    f=np.array(t,float)-c; f/=np.linalg.norm(f); r=np.cross(f,(0,1,0)); r/=np.linalg.norm(r); u=np.cross(r,f); h=math.tan(math.radians(fov/2)); a=16/9
    return np.array([(lambda v:v/np.linalg.norm(v))(f+r*(2*i/(nx-1)-1)*h*a*.9+u*(2*j/(ny-1)-1)*h*.9) for j in range(ny) for i in range(nx)])
def free(c,t,R=30,st=.4):
    D=rays(c,t); T=np.arange(st,R,st); P=np.array(c)[None,None,:]+D[:,None,:]*T[None,:,None]; H=OP[V[idx(P)]]; L=np.where(H.any(1),T[H.argmax(1)],R); return L
def roomy(c,m=.32):
    return not any(SO[V[idx(np.array([c[0]+a,c[1]+b,c[2]+e]))]] for a in(-m,0,m) for b in(-m,0,m) for e in(-m,0,m))
def score(c,t):
    L=free(c,t); D=math.dist(c,t); mid=L[len(L)//2]; return float(np.minimum(L,20).mean()/20*.5+(L>2.5).mean()+(.8 if mid>=D-1.5 else 0))
if __name__=='__main__':
    for n,c,t,w in json.load(open(BASE+'views.json')):
        if sys.argv[1:] and n not in sys.argv[1:]: continue
        s=score(c,t); ok=roomy(c)
        if not sys.argv[1:]:
            if s<1.75 or not ok: print(n,c,t,'score',round(s,2),'free spot',ok)
            continue
        best=[]
        for dx in np.arange(-9,9.1,1.5):
            for dz in np.arange(-9,9.1,1.5):
                for dy in(-2,-1,0,1,2,3):
                    q=(c[0]+dx,c[1]+dy,c[2]+dz)
                    if math.dist(q,t)<3 or not roomy(q): continue
                    best.append((round(score(q,t)-.012*math.dist(q,c),3),q))
        best.sort(key=lambda b:-b[0]); print(n,'now',round(s,2),ok,'better',[(b[0],tuple(round(float(v),1) for v in b[1])) for b in best[:4]])
