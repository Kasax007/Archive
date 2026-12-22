"""Floating islands, trees, plants, paths, water."""
import math, random
import numpy as np
import kit
from kit import *
def erode(m,n=1):
    for _ in range(n):
        p=np.pad(m,1); m=m&p[2:,1:-1,1:-1]&p[:-2,1:-1,1:-1]&p[1:-1,2:,1:-1]&p[1:-1,:-2,1:-1]&p[1:-1,1:-1,2:]&p[1:-1,1:-1,:-2]
    return m
ROCK=dict(core='stone',shell=lambda s:Grad(lambda x,y,z:0*x,'stone'))
def rock(seed,ytop,depth,pal=None):
    """strata of rock from light (top) to dark (tip), in patches"""
    L=pal or [Mix(('stone',5),('andesite',3),('tuff',1.2),noise=7,seed=seed),Mix(('stone',4),('tuff',3),('andesite',2),('cobblestone',1),noise=8,seed=seed+1),Mix(('tuff',4),('deepslate',2.5),('stone',1.5),noise=8,seed=seed+2),Mix(('deepslate',5),('tuff',1.5),('blackstone',1.2),noise=8,seed=seed+3)]
    def f(x,y,z):
        t=(ytop-y)/max(depth,1)+.10*(fbm(x,y*0,z,24,2,seed+7)-.5)*2; k=np.clip(t*1.25*len(L),0,len(L)-1e-3).astype(int); o=np.zeros(len(x),np.uint16)
        for i,p in enumerate(L):
            m=k==i
            if m.any(): o[m]=p(x[m],y[m],z[m])
        return o
    return f
class Isle:
    def __init__(s,cx,cz,R,ytop,depth,seed,ex=1.,ez=1.,rot=0.,wob=.34,amp=4,rim=5,sc=46,edge=2.5):
        s.cx,s.cz,s.R,s.y,s.depth,s.seed,s.rim=cx,cz,R,ytop,depth,seed,rim
        m=int(R*1.4*max(ex,ez))+4; s.x=np.arange(max(cx-m,-HX),min(cx+m,HX-1)+1); s.z=np.arange(max(cz-m,-HZ),min(cz+m,HZ-1)+1); X,Z=s.X,s.Z=np.meshgrid(s.x,s.z)
        dx,dz=X-cx,Z-cz; c,n=math.cos(rot),math.sin(rot); u=(dx*c+dz*n)/ex; v=(-dx*n+dz*c)/ez; d=np.hypot(u,v)/R
        s.f=1-d+wob*(n2(X,Z,R*.6,3,seed)-.5)*2+.08*(n2(X,Z,10,2,seed+3)-.5)*2-.05
        # keep clear of the plot's border
        s.f=np.minimum(s.f,np.minimum(np.minimum(X+HX-4,HX-5-X),np.minimum(Z+HZ-4,HZ-5-Z))/R)
        s.land=s.f>0
        s.top=ytop+amp*(n2(X,Z,sc,3,seed+9)-.5)*2*1.6*smooth(.03,.4,s.f)-edge*(1-smooth(0,.12,s.f)); s.water=np.full(X.shape,-999)
        t=np.clip(s.f,0,1); r=n2(X,Z,max(R*.22,7),3,seed+21); r2=1-np.abs(n2(X,Z,max(R*.15,6),2,seed+31)-.5)*2
        g=t**.62*(.50+.85*r**1.5+.35*r2**4); s.bot=ytop-rim-depth*g*1.15-3*(n2(X,Z,5,2,seed+41)-.5)
        s.keep=np.zeros(X.shape,bool)
    def i(s,x,z): return int(np.clip(round(z)-s.z[0],0,len(s.z)-1)),int(np.clip(round(x)-s.x[0],0,len(s.x)-1))
    def h(s,x,z): return int(round(s.top[s.i(x,z)]))
    def on(s,x,z): a,b=s.i(x,z); return bool(s.land[a,b]) and s.x[0]<=x<=s.x[-1] and s.z[0]<=z<=s.z[-1]
    def flat(s,x,z,r,y,blend=10,ex=1,ez=1):
        d=np.hypot((s.X-x)/ex,(s.Z-z)/ez); w=1-smooth(r,r+blend,d); s.top=s.top*(1-w)+y*w
    def flatbox(s,x0,z0,x1,z1,y,blend=8):
        d=np.hypot(np.maximum(np.maximum(x0-s.X,s.X-x1),0),np.maximum(np.maximum(z0-s.Z,s.Z-z1),0)); w=1-smooth(0,blend,d); s.top=s.top*(1-w)+y*w
    def add(s,x,z,r,extra=.5):
        """pushes the land out so that this spot is land for sure"""
        d=np.hypot(s.X-x,s.Z-z); s.f=np.maximum(s.f,(1-d/r)*extra); s.land=s.f>0; s.bot=np.where(d<r,np.minimum(s.bot,s.y-s.rim-s.depth*.5*np.clip(1-d/r,0,1)**.6),s.bot)
    def pond(s,x,z,r,y,deep=4,seed=0,ex=1,ez=1):
        d=np.hypot((s.X-x)/ex,(s.Z-z)/ez)/r+.35*(n2(s.X,s.Z,r*.8,2,s.seed+77+seed)-.5)*2; w=(d<1)&(s.f>.05)
        s.top=np.where(w,np.minimum(s.top,y-1-deep*(1-np.clip(d,0,1)**2)),s.top); s.water=np.where(w,y,s.water); nr=(d>=1)&(d<1.35); s.top=np.where(nr&(s.top<y+.6),y+.6,s.top)
        s.top=np.where(nr,s.top*(1-.6)+.6*np.maximum(y+.6,np.minimum(s.top,y+2)),s.top)
    def paint(s,top=None,under=None,sub=None,core='stone',subn=3,bed=None):
        T=np.round(s.top).astype(int); b=np.minimum(np.round(s.bot).astype(int),T-s.rim+1); s.T=T; s.B=b; L=s.land; y0=int(b[L].min()); y1=int(max(T[L].max(),s.water.max()))
        g=G(s.x[0],y0,s.z[0],s.x[-1],y1,s.z[-1]); Y=g.y; m=L[None]&(Y<=T[None])&(Y>=b[None]); inner=erode(m,2)
        put(g,inner,core); sh=m&~inner; put(g,sh,under or rock(s.seed,s.y,s.depth))
        d=T[None]-Y; slope=np.zeros(T.shape); P=np.pad(T,1,mode='edge')
        for a,c in((0,1),(2,1),(1,0),(1,2)): slope=np.maximum(slope,T-P[a:a+T.shape[0],c:c+T.shape[1]])
        steep=slope>2; wet=s.water>T
        put(g,m&(d>=1)&(d<=subn)&~steep[None],sub or Mix(('dirt',5),('coarse_dirt',2),('rooted_dirt',1),noise=5,seed=s.seed+50))
        put(g,m&(d==0)&~steep[None]&~wet[None],top or Mix(('grass_block',9),('moss_block',1.6),noise=9,seed=s.seed+51,jit=.2))
        if wet.any(): put(g,m&(d<=1)&wet[None],bed or Mix(('sand',3),('gravel',2),('clay',1),noise=5,seed=s.seed+52)); put(g,L[None]&wet[None]&(Y>T[None])&(Y<=s.water[None]),'water[level=0]')
        s.steep=steep; s.wet=wet; return s
    def rocks(s,n=8,seed=0,pal=None,top='grass_block'):
        """little rocks floating around the rim"""
        R=random.Random(s.seed+seed); k=0
        for _ in range(n*6):
            a=R.uniform(0,2*math.pi); d=s.R*R.uniform(1.02,1.38); x,z=s.cx+math.cos(a)*d,s.cz+math.sin(a)*d; r=R.uniform(2,5.5)
            if s.on(x,z) or abs(x)>HX-9 or abs(z)>HZ-9: continue
            y=s.y-R.uniform(-4,s.depth*.6); rockball(x,y,z,r,r*R.uniform(.8,1.5),s.seed+k,pal,cap=R.random()<.7,top=top); k+=1
            if k>=n: break
def rockball(x,y,z,r,h,seed=0,pal=None,cap=True,top='grass_block'):
    g=G(x-r-2,y-h*1.6-2,z-r-2,x+r+2,y+2,z+r+2)
    if not g.ok: return
    d=np.hypot(g.x-x,g.z-z)/(r*(.8+.5*n2(g.x,g.z,4,2,seed))); t=(y-g.y)/h; m=(g.y<=y)&(d<np.clip(1-t/1.5,0,1)**.7)
    put(g,m,pal or rock(seed,y+6,h*3))
    if cap: put(g,m&(g.y>=int(y)),top)
# ---------------------------------------------------------------- plants
def scatter(isle,table,dens=.35,sc=14,seed=0,where=None,ok=('grass_block','moss_block')):
    """plants on the island's free top: table of (state, weight[, tall upper state]) in patches"""
    I=isle; ids={IX.get(st(o)) for o in ()}; okb=set(ok)
    n=n2(I.X,I.Z,sc,2,I.seed+seed+300); r=rnd(I.X,7,I.Z,I.seed+seed+301); r2=rnd(I.X,9,I.Z,I.seed+seed+302)
    W=np.cumsum([e[1] for e in table]); W=W/W[-1]; m=I.land&~I.wet&(r<dens*(.35+1.3*n)); 
    if where is not None: m&=where(I.X,I.Z)
    okid=np.array([name(i).replace('minecraft:','') in okb for i in range(len(S))]); blend=np.clip((n2(I.X,I.Z,sc*.8,2,I.seed+seed+303)-.5)*2.2+.5,0,.999)*.75+r2*.25
    for a,b in zip(*np.nonzero(m)):
        x,z=int(I.x[b]),int(I.z[a]); y=int(I.T[a,b])
        if not okid[V[y-Y0,z+HZ,x+HX]] or V[y+1-Y0,z+HZ,x+HX]: continue
        e=table[int(np.searchsorted(W,blend[a,b],side='right'))]
        if len(e)>2:
            if V[y+2-Y0,z+HZ,x+HX]: continue
            V[y+2-Y0,z+HZ,x+HX]=sid(e[2])
        V[y+1-Y0,z+HZ,x+HX]=sid(e[0])
def line3(p,q,step=.5):
    p,q=np.array(p,float),np.array(q,float); n=max(2,int(np.linalg.norm(q-p)/step)); return [tuple(p+(q-p)*i/n) for i in range(n+1)]
def ball(x,y,z,r,pal,ry=None,only_air=False,rough=0,seed=0,mask=None):
    ry=ry or r; g=G(x-r-1,y-ry-1,z-r-1,x+r+1,y+ry+1,z+r+1)
    if not g.ok: return
    d=((g.x-x)/r)**2+((g.y-y)/ry)**2+((g.z-z)/r)**2
    if rough: d=d+rough*(rnd(g.x+0*g.y+0*g.z,g.y+0*g.x,g.z+0*g.x,seed)-.5)*2
    m=d<=1
    if only_air: m=m&(g.v==0)
    if mask is not None: m=m&mask(g)
    put(g,m,pal)
def tube(P,r,pal,only_air=False):
    """a tube along points; r: number or function of t in 0..1"""
    n=len(P)
    for i,(x,y,z) in enumerate(P):
        q=r(i/max(1,n-1)) if callable(r) else r
        if q<.8: put1(round(x),round(y),round(z),pal if isinstance(pal,str) else pal(np.array([round(x)]),np.array([round(y)]),np.array([round(z)]))[0])
        else: ball(x,y,z,q,pal,only_air=only_air)
def bez(P,n=24):
    P=[np.array(p,float) for p in P]; out=[]
    for i in range(n+1):
        t=i/n; Q=P[:]
        while len(Q)>1: Q=[a*(1-t)+b*t for a,b in zip(Q,Q[1:])]
        out.append(tuple(Q[0]))
    return out
def tree(x,y,z,h=9,crown=4,wood='oak_wood',leaf=None,seed=0,trunk=.7,branches=4,flat=.62,lean=1.2,roots=True,hang=None):
    """a hand-built looking tree: bent trunk, branches, leaf clouds"""
    R=random.Random(seed*7919+int(x)*31+int(z)); leaf=leaf or 'oak_leaves[persistent=true]'; a=R.uniform(0,6.28); lx,lz=math.cos(a)*lean,math.sin(a)*lean
    T=bez([(x,y,z),(x-lx*.6,y+h*.4,z-lz*.6),(x+lx,y+h,z+lz)],int(h*2)); tubes=[(T,lambda t:trunk*(1.35-.75*t))]; pads=[(T[-1],crown*R.uniform(.85,1.05))]
    for k in range(branches):
        t=R.uniform(.45,.92); b=T[int(t*(len(T)-1))]; an=a+k*2.4+R.uniform(-.5,.5); l=crown*R.uniform(.8,1.35); e=(b[0]+math.cos(an)*l,b[1]+l*R.uniform(.25,.75),b[2]+math.sin(an)*l)
        tubes.append((bez([b,((b[0]+e[0])/2,b[1]+l*.12,(b[2]+e[2])/2),e],int(l*2)),lambda t:max(.5,trunk*.55*(1-t*.5)))); pads.append((e,crown*R.uniform(.5,.78)))
    for (p,r) in pads:
        for j in range(3): ball(p[0]+R.uniform(-.35,.35)*r,p[1]+R.uniform(-.15,.35)*r,p[2]+R.uniform(-.35,.35)*r,r*R.uniform(.72,.95),leaf,ry=r*flat*R.uniform(.8,1.1),only_air=True,rough=.28,seed=seed+j)
    for P,r in tubes: tube(P,r,wood)
    if roots and trunk>=.9:
        for k in range(5): an=a+k*1.257; tube(bez([(x,y+1.5,z),(x+math.cos(an)*trunk*1.6,y+1,z+math.sin(an)*trunk*1.6),(x+math.cos(an)*trunk*3.2,y-1.5,z+math.sin(an)*trunk*3.2)],8),max(.6,trunk*.45),wood)
    if hang:
        for (p,r) in pads:
            for j in range(int(r*3)):
                an=R.uniform(0,6.28); d=r*R.uniform(.4,1); hx,hz=round(p[0]+math.cos(an)*d),round(p[2]+math.sin(an)*d)
                for yy in range(int(p[1]),int(p[1]-r*1.5),-1):
                    if get(hx,yy,hz)==0 and get(hx,yy+1,hz) and 'leaves' in name(get(hx,yy+1,hz)) or (get(hx,yy,hz)==0 and 'blossom' in name(get(hx,yy+1,hz))): hang(hx,yy,hz,R); break
def spruce(x,y,z,h=14,r=4,seed=0,leaf='spruce_leaves[persistent=true]',wood='spruce_log[axis=y]',snow=0):
    R=random.Random(seed*31+int(x)*7+int(z)); q=0
    for i in range(int(h*.93)): put1(x,y+i,z,wood)
    yy=y+int(h*.18); top=y+h
    while yy<=top:
        t=(top-yy)/(h*.82); rr=max(.6,r*(t**.8)*(1 if q%2==0 else .62)); g=G(x-rr-1,yy,z-rr-1,x+rr+1,yy,z+rr+1); d=np.hypot(g.x-x,g.z-z)+rnd(g.x+0*g.z,yy,g.z+0*g.x,seed)*.9; put(g,(d<=rr+.35)&(g.v==0),leaf); yy+=1; q+=1
    put1(x,top,z,leaf)
    if snow:
        g=G(x-r-1,y,z-r-1,x+r+1,top+2,z+r+1); lid=sid(leaf); a=g.v[:-1]==lid; b=(g.v[1:]==0)&a&(rnd(g.x+0*g.y[1:]+0*g.z,g.y[1:]+0*g.x,g.z+0*g.x,seed+5)<snow); g.v[1:][b]=sid('snow[layers=1]')
# ---------------------------------------------------------------- paths and bridges
def path(isle,P,w=2.2,pal=None,edge=None,seed=0,n=40,lamps=None,every=14):
    """a winding path on an island through the points P (smooth curve); pal/edge palettes"""
    C=smoothline(P,n); pal=pal or Mix(('dirt_path',5),('gravel',2),('coarse_dirt',2),('packed_mud',1.5),noise=3,seed=5+seed); I=isle; d=np.full(I.X.shape,99.)
    for (x,z) in C: d=np.minimum(d,np.hypot(I.X-x,I.Z-z))
    q=w*(.85+.4*n2(I.X,I.Z,6,2,seed+4)); m=(d<=q)&I.land&~I.wet; e=(d>q)&(d<=q+1)&I.land&~I.wet&(rnd(I.X,3,I.Z,seed+8)<.55)
    for mm,p in((m,pal),(e,edge)):
        if p is None or not mm.any(): continue
        a,b=np.nonzero(mm); x,z,y=I.x[b],I.z[a],I.T[a,b]; V[y-Y0,z+HZ,x+HX]=p(x,y,z) if callable(p) else sid(p)
    I.path=(getattr(I,'path',np.zeros(I.X.shape,bool)))|m
    if lamps:
        L=0; last=None; side=1
        for i,(x,z) in enumerate(C[1:-1]):
            if last is not None: L+=math.hypot(x-last[0],z-last[1])
            last=(x,z)
            if L>=every:
                L=0; dx,dz=C[i+2][0]-C[i][0],C[i+2][1]-C[i][1]; k=math.hypot(dx,dz) or 1; px,pz=round(x-dz/k*(w+1.6)*side),round(z+dx/k*(w+1.6)*side); side=-side
                if I.on(px,pz) and get(px,I.h(px,pz)+1,pz)==0 or 1: lamps(px,surf(px,pz) or I.h(px,pz),pz)
    return C
def smoothline(P,n=40):
    P=[np.array(p,float) for p in P]
    if len(P)==2: return [tuple(P[0]+(P[1]-P[0])*i/n) for i in range(n+1)]
    Q=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; out=[]
    for a,b,c,d in zip(Q,Q[1:],Q[2:],Q[3:]):
        for i in range(n): t=i/n; out.append(tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3)))
    return out+[tuple(P[-1])]
def fall(x,z,y0,y1=62,w=2,dx=1,dz=0,seed=0):
    """a waterfall from the rim at y0 down to y1: sources on top, falling water below"""
    for k in range(-w,w+1):
        px,pz=(x+(0 if dx else k),z+(k if dx else 0)); cut=int(rnd(k,1,x+z,seed)*2)
        for y in range(y0-cut,y1,-1):
            if get(px,y,pz)==0: put1(px,y,pz,'water[level=8]')
            elif name(get(px,y,pz))=='minecraft:water': break
