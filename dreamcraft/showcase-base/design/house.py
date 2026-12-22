"""Parametric houses with timber frames, jetties, dormers, chimneys and furnished rooms"""
import math, random
import numpy as np
from kit import *; from land import *; from arch import *
class Fr:
    """local frame of a building: u to the right along the facade, v up, w into the house; f = where the facade looks"""
    def __init__(s,x,y,z,f): s.x,s.y,s.z,s.f=x,y,z,f; s.r=RIGHT[f]; s.o=D4[f]
    def p(s,u,v,w): return s.x+s.r[0]*u-s.o[0]*w,s.y+v,s.z+s.r[1]*u-s.o[1]*w
    def set(s,u,v,w,q,be=None):
        X=s.p(u,v,w); put1(*X,pick(dirs(q,s.f) if isinstance(q,str) else q,*X),be)
    def get(s,u,v,w): return get(*s.p(u,v,w))
    def fill(s,u0,v0,w0,u1,v1,w1,q):
        a,b=s.p(u0,v0,w0),s.p(u1,v1,w1); q=dirs(q,s.f) if isinstance(q,str) else q
        fill(min(a[0],b[0]),min(a[1],b[1]),min(a[2],b[2]),max(a[0],b[0]),max(a[1],b[1]),max(a[2],b[2]),q)
    def box(s,u0,w0,u1,w1): a,b=s.p(u0,0,w0),s.p(u1,0,w1); return min(a[0],b[0]),min(a[2],b[2]),max(a[0],b[0]),max(a[2],b[2])
def fam(n): return tri(n)
TUDOR=dict(base=Mix(('stone_bricks',4),('cobblestone',2),('andesite',1),('mossy_stone_bricks',.6),noise=4,seed=3),wall=Mix(('dawnoftimebuilder:white_wattle_and_daub',4),('calcite',1),seed=4),post='stripped_dark_oak_log[axis=y]',beam='stripped_dark_oak_log[axis={a}]',beamw='stripped_dark_oak_log[axis={n}]',
    roof=fam('dawnoftimebuilder:roofing_slates'),trim=fam('dark_oak_planks'),floor='spruce_planks',door='spruce_door',shut='spruce_trapdoor',glass='glass_pane',box='spruce_trapdoor',flowers=['potted_poppy'],stair='spruce_stairs',slab='spruce_slab',fence='spruce_fence',chim=Mix(('bricks',3),('stone_bricks',1),seed=6),light='lantern',carpet='red_carpet',plank='spruce')
def style(base=TUDOR,**k): d=dict(base); d.update(k); return d
def house(x,y,z,f,w=11,d=9,floors=2,s=TUDOR,seed=0,ridge='auto',steep=1.3,over=1,jetty=True,chimney=True,porch=False,dormers=0,balcony=False,role=None,fh=5,door=True,snow=False,flare=1.,bay=4,wins=True):
    """x/z = middle of the facade, y = floor block level; w odd"""
    R=random.Random(seed*977+int(x)*13+int(z)); F=Fr(x,y,z,f); hw=w//2; e=0
    axis_u='x' if f in('north','south') else 'z'; axis_w='z' if axis_u=='x' else 'x'
    if ridge=='auto': ridge='u' if w>=d else 'w'
    # foundation
    F.fill(-hw,-4,0,hw,-1,d-1,s['base']); F.fill(-hw,0,0,hw,0,d-1,s['base']); F.fill(-hw+1,0,1,hw-1,0,d-2,s['floor'])
    F.fill(-hw-1,1,-1,hw+1,fh*floors+2,d,'air')
    top=0
    for fl in range(floors):
        j=1 if(jetty and fl>0) else 0; a,b=-hw-j,hw+j; c,g=-j,d-1+j; v0=1+fl*fh; v1=v0+fh-1; wl=s['wall'] if fl or s.get('ground') is None else s['ground']
        if fl:   # floor and jetty beams
            F.fill(a,v0-1,c,b,v0-1,g,s['floor']); F.fill(a,v0-1,c,b,v0-1,c,s['beam']); F.fill(a,v0-1,g,b,v0-1,g,s['beam']); F.fill(a,v0-1,c,a,v0-1,g,s['beamw']); F.fill(b,v0-1,c,b,v0-1,g,s['beamw'])
            if j:
                for u in range(a,b+1,2): F.set(u,v0-2,c,dirs(st(s['trim'][1],facing='{b}',half='top'),f)); F.set(u,v0-2,g,dirs(st(s['trim'][1],facing='{f}',half='top'),f))
        F.fill(a+1,v0,c+1,b-1,v1,g-1,'air')
        for side in range(4):
            L=(b-a) if side<2 else (g-c); n=max(2,round(L/bay)); posts=sorted({round(i*L/n) for i in range(n+1)})
            for i in range(L+1):
                P=(a+i,c) if side==0 else (a+i,g) if side==1 else (a,c+i) if side==2 else (b,c+i)
                po=i in posts
                for v in range(v0,v1+1): F.set(P[0],v,P[1],s['post'] if po else (s['beam'] if side<2 else s['beamw']) if v==v1 else wl)
            if not wins: continue
            for p0,p1 in zip(posts,posts[1:]):   # windows between posts
                m=(p0+p1)/2; ww=2 if (p1-p0)%2 else 1
                if p1-p0<3: ww=1
                if side==0 and fl==0 and door and p0-.1<=-a+0<=p1+.1 and 0: continue
                cells=[int(math.floor(m)),int(math.floor(m))+1] if ww==2 else [int(round(m))]
                if side==0 and fl==0 and door and any(abs(a+q)<=1 for q in cells): continue
                if side==1 and fl==0 and R.random()<.4: continue
                dsd={0:f,1:OPP[f],2:NAME[tuple(-t for t in RIGHT[f])],3:NAME[RIGHT[f]]}[side]
                for q in cells:
                    P=(a+q,c) if side==0 else (a+q,g) if side==1 else (a,c+q) if side==2 else (b,c+q)
                    for v in(v0+1,v0+2): F.set(P[0],v,P[1],s['glass'])
                    X=F.p(P[0],v0,P[1]); o=D4[dsd]
                    if R.random()<.8 or fl: put1(X[0]+o[0],X[1],X[2]+o[1],dirs(st(s['box'],facing=dsd,half='top',open='false') if 'trapdoor' in s['box'] else s['box'],dsd)) if 0 else None
                    # flower box: planter of leaves/flowers on a trapdoor-edged ledge
                    if get(X[0]+o[0],X[1],X[2]+o[1])==0 and (fl or side!=0): put1(X[0]+o[0],X[1],X[2]+o[1],pick(s.get('boxfill','flowering_azalea_leaves[persistent=true]'),*X)) if R.random()<.75 else None
                # shutters
                for q,sd in((cells[0]-1,-1),(cells[-1]+1,1)):
                    if q in posts and p1-p0<4 and False: continue
                    P=(a+q,c) if side==0 else (a+q,g) if side==1 else (a,c+q) if side==2 else (b,c+q)
                    X=F.p(P[0],v0+1,P[1]); o=D4[dsd]
                    for k in(0,1):
                        if get(X[0]+o[0],X[1]+k,X[2]+o[1])==0: put1(X[0]+o[0],X[1]+k,X[2]+o[1],st(s['shut'],facing=dsd,half='bottom',open='true'))
        top=v1
    a,b=(-hw-(1 if jetty and floors>1 else 0),hw+(1 if jetty and floors>1 else 0)); c,g=(-(1 if jetty and floors>1 else 0),d-1+(1 if jetty and floors>1 else 0))
    # roof
    x0,z0,x1,z1=F.box(a,c,b,g); ry=y+top+1; ax=axis_u if ridge=='u' else axis_w; 
    tr=s['trim']; peak=gable(x0,z0,x1,z1,ry,ax,s['roof'],steep=steep,over=over,trim=tr,flare=flare); gable_wall(x0,z0,x1,z1,ry,ax,s.get('gwall',s['wall']),steep=steep,over=over,flare=flare)
    span=(g-c if ridge=='u' else b-a)
    # attic: gable windows and posts
    ends=[('l',a),('r',b)] if ridge=='u' else [('f',c),('b',g)]
    mid=(c+g)/2 if ridge=='u' else (a+b)/2
    for nm,e in ends:
        for v in range(top+1,top+2+int(span*steep/2)-1):
            for q in({int(math.floor(mid)),int(math.ceil(mid))}):
                P=(e,q) if ridge=='u' else (q,e)
                if F.get(P[0],v,P[1]): F.set(P[0],v,P[1],s['glass'] if v in(top+2,top+3) and span>=7 else s['post'])
    # attic floor
    F.fill(a+1,top+0,c+1,b-1,top+0,g-1,s['floor']) if False else F.fill(a+1,top+1,c+1,b-1,top+1,g-1,st(s['slab'],type='bottom'))
    if door:
        F.fill(0,1,0,0,2,0,'air'); F.set(0,1,0,st(s['door'],facing='{b}',half='lower',hinge='left')); F.set(0,2,0,st(s['door'],facing='{b}',half='upper',hinge='left')); F.set(-1,3,0,s['beam']); F.set(1,3,0,s['beam']); F.set(0,3,0,s['beam'])
        for v in(1,2): F.set(-1,v,0,s['post']); F.set(1,v,0,s['post'])
        F.set(0,0,-1,st(s['stair'],facing='{b}',half='bottom')); F.set(-1,0,-1,s['base']); F.set(1,0,-1,s['base'])
        if porch:
            for u in(-2,2):
                for v in(1,2,3): F.set(u,v,-3,s['fence'])
            F.fill(-3,0,-3,3,0,-1,s['floor'])
            for k,wv in enumerate((-4,-3,-2,-1)):
                for u in range(-3,4): F.set(u,4+(k//2),wv,st(s['slab'],type='bottom' if k%2==0 else 'top'))
            F.set(0,3,-2,st(s['light'],hanging='true')); F.set(0,0,-4,st(s['stair'],facing='{b}',half='bottom'))
        else: 
            for u in(-1,0,1): F.set(u,4,-1,st(s['stair'],facing='{b}',half='bottom')) if F.get(u,4,-1)==0 else None
            F.set(-2,3,-1,st(s['light'],hanging='false')) if False else None
    if chimney:
        cu=b-2 if R.random()<.5 else a+2; cw=g-2 if ridge=='u' else (c+g)//2
        F.fill(cu,1,cw,cu,int(peak-y)+2,cw,s['chim']); F.set(cu,int(peak-y)+3,cw,'campfire[lit=true]'); F.set(cu,1,cw-1 if ridge=='u' else cw+1,'air')
        for (du,dw) in((1,0),(-1,0),(0,1),(0,-1)): F.set(cu+du,int(peak-y)+3,cw+dw,st('spruce_trapdoor',facing=NAME[(F.p(cu+du,0,cw+dw)[0]-F.p(cu,0,cw)[0],F.p(cu+du,0,cw+dw)[2]-F.p(cu,0,cw)[2])],open='true',half='bottom'))
    if dormers and ridge=='u':
        for k in range(dormers):
            u=round((k+1)*(b-a)/(dormers+1)+a); 
            for wd in range(-1,int(span/2)+1):
                for du in range(-2,3):
                    v=top+4-abs(du)+1
                    if abs(du)<=1:
                        for vv in range(top+1,v): 
                            if wd>=0: F.set(u+du,vv,wd,'air' if wd>0 and du==0 else (s['glass'] if du==0 and vv in(top+2,top+3) else s['wall']) if wd==0 else (s['wall'] if F.get(u+du,vv,wd)==0 and du else 'air' if du==0 else s['wall']))
                    if wd<=span/2-(1 if abs(du)<2 else 2) and (F.get(u+du,v,wd)==0 or wd<2): F.set(u+du,v,wd,dirs(st((tr if wd==-1 else s['roof'])[1],facing='{l}' if du>0 else '{r}',half='bottom'),f) if du else (tr if wd==-1 else s['roof'])[0])
    if balcony and floors>1:
        F.fill(-2,fh,-3 if jetty else -2,2,fh,-1,st(s['slab'],type='top'))
        for u in range(-2,3): F.set(u,fh+1,-3 if jetty else -2,s['fence'])
        for q in((-2,-2),(2,-2)): F.set(q[0],fh+1,q[1],s['fence'])
        F.fill(0,fh+1,c,0,fh+2,c,'air'); F.set(0,fh+1,c,st(s['door'],facing='{b}',half='lower')); F.set(0,fh+2,c,st(s['door'],facing='{b}',half='upper'))
    # inside: stairs, lights, furniture
    for fl in range(floors):
        v0=1+fl*fh; F.set(0,v0+fh-2,d//2,st(s['light'],hanging='true'))
        if fl<floors-1:
            for k in range(fh):
                F.set(-hw+1,v0+k,d-2-k if d-2-k>=1 else 1,st(s['stair'],facing='{f}',half='bottom'))
                for vv in range(v0+k+1,v0+k+4): 
                    if d-2-k>=1: F.set(-hw+1,vv,d-2-k,'air')
    if role: furnish(F,hw,d,floors,fh,s,role,R)
    F.top=top; F.peak=peak; F.hw=hw; F.d=d; F.a,F.b,F.c,F.g=a,b,c,g; return F
def furnish(F,hw,d,floors,fh,s,role,R):
    P=s['plank']; MF='mcwfurnitures:'+P
    def row(L,v,w,step=1,u0=None):
        u=-hw+1 if u0 is None else u0
        for q in L:
            if q and u<=hw-1 and F.get(u,v,w)==0: F.set(u,v,w,q)
            u+=step
    F.fill(-1,1,2,1,1,d-3,s['carpet'])
    if role=='home':
        row([None,'crafting_table','furnace[facing={f}]','smoker[facing={f}]',None,f'{MF}_bookshelf[facing={{f}}]' if MF+'_bookshelf' in B else 'bookshelf','bookshelf','barrel'],1,d-2)
        for q in((hw-1,2),(hw-1,3)): F.set(q[0],1,q[1],'barrel[facing=up]') if F.get(q[0],1,q[1])==0 else None
        F.set(hw-2,1,2,'potted_fern')
        if floors>1: F.set(hw-1,1+fh,d-2,'red_bed[facing={b},part=head]'); F.set(hw-1,1+fh,d-3,'red_bed[facing={b},part=foot]'); F.set(hw-2,1+fh,d-2,'bookshelf'); F.set(hw-1,1+fh,1,'chest[facing={b}]')
def snowtop(x0,y0,z0,x1,y1,z1,p=.9,seed=0,layers=(1,1,2),skip=('ice','path','water')):
    """snow on everything that has a full top face under open sky"""
    g=G(x0,y0,z0,x1,y1,z1); v=g.v; full=np.array([bool(B.get(s.split('[')[0],{}).get('full')) and not any(k in s for k in skip) or 'slab[type=top' in s for s in S]); air=v==0
    sky=np.cumprod(air[::-1],axis=0)[::-1].astype(bool)
    ok=np.zeros(v.shape,bool); ok[1:]=full[v[:-1]]&sky[1:]&air[1:]; r=rnd(g.x+0*g.y+0*g.z,g.y+0*g.x,g.z+0*g.x,seed+91); m=ok&(r<p); idx=(rnd(g.x+0*g.y+0*g.z,g.y+0*g.x,g.z+0*g.x,seed+92)*len(layers)).astype(int)
    for k,l in enumerate(layers): v[m&(idx==k)]=sid(f'snow[layers={l}]')
