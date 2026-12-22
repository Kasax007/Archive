"""Architecture: stamps from ASCII art, roofs from height fields, round towers, arches, domes."""
import math, random
import numpy as np
from kit import *
import kit
RIGHT={'south':(1,0),'north':(-1,0),'east':(0,-1),'west':(0,1)}   # to the right as seen from outside
NAME={(0,-1):'north',(0,1):'south',(-1,0):'west',(1,0):'east'}
def dirs(st_,f):
    r=NAME[RIGHT[f]]; return st_.replace('{f}',f).replace('{b}',OPP[f]).replace('{r}',r).replace('{l}',OPP[r]).replace('{a}','x' if f in('north','south') else 'z').replace('{n}','z' if f in('north','south') else 'x')
def pick(p,x,y,z):
    return p if isinstance(p,(str,int,np.integer)) else int(p(np.array([int(x)]),np.array([int(y)]),np.array([int(z)]))[0])
def stamp(x,y,z,f,layers,leg,center=True,only_air=False):
    """layers: {depth: 'rows from top to bottom'}; depth 0 = wall plane, 1 = one block outside, -1 inside. y = lowest row. ' ' = leave, '.' = air"""
    rx,rz=RIGHT[f]; ox,oz=D4[f]
    for d,art in layers.items():
        rows=[r for r in art.strip('\n').split('\n')]; w=max(map(len,rows)); h=len(rows)
        for j,row in enumerate(rows):
            for i,c in enumerate(row):
                if c==' ': continue
                u=i-(w//2 if center else 0); px,pz=x+rx*u+ox*d,z+rz*u+oz*d; py=y+h-1-j
                if only_air and get(px,py,pz): continue
                s='air' if c=='.' else leg[c]
                if isinstance(s,str): s=dirs(s,f)
                put1(px,py,pz,pick(s,px,py,pz))
# ---------------------------------------------------------------- footprints (2D masks) and walls
class Foot:
    """a footprint: boolean mask over a local grid"""
    def __init__(s,x0,z0,x1,z1,fn):
        s.x=np.arange(int(math.floor(x0))-1,int(math.ceil(x1))+2); s.z=np.arange(int(math.floor(z0))-1,int(math.ceil(z1))+2); s.X,s.Z=np.meshgrid(s.x,s.z); s.m=fn(s.X,s.Z)
    def edge(s,m=None,n=1,diag=False):
        m=s.m if m is None else m; e=m.copy()
        for _ in range(n):
            p=np.pad(e,1); e=e&p[2:,1:-1]&p[:-2,1:-1]&p[1:-1,2:]&p[1:-1,:-2]
            if diag: e=e&p[2:,2:]&p[:-2,2:]&p[2:,:-2]&p[:-2,:-2]
        return m&~e
    def grow(s,n=1):
        m=s.m.copy()
        for _ in range(n): p=np.pad(m,1); m=p[1:-1,1:-1]|p[2:,1:-1]|p[:-2,1:-1]|p[1:-1,2:]|p[1:-1,:-2]
        return m
    def fill(s,m,y0,y1,pal,only_air=False):
        g=G(s.x[0],y0,s.z[0],s.x[-1],y1,s.z[-1])
        mm=np.broadcast_to(m[None],g.v.shape)
        if only_air: mm=mm&(g.v==0)
        put(g,mm,pal)
def circle(cx,cz,r): return Foot(cx-r,cz-r,cx+r,cz+r,lambda X,Z:np.hypot(X-cx,Z-cz)<=r+.35)
def rect(x0,z0,x1,z1): return Foot(x0,z0,x1,z1,lambda X,Z:(X>=x0)&(X<=x1)&(Z>=z0)&(Z<=z1))
def octagon(cx,cz,r): return Foot(cx-r,cz-r,cx+r,cz+r,lambda X,Z:(np.abs(X-cx)<=r+.3)&(np.abs(Z-cz)<=r+.3)&(np.abs(X-cx)+np.abs(Z-cz)<=r*1.4142+.3))
# ---------------------------------------------------------------- roofs
def roof(foot,H,full,stair,slab,m=None,thick=1,inner=None,trim=None,trimmask=None,ymin=None,solid=False):
    """roof from a height field H(X,Z) (top surface, float) over foot.m; pal arguments: state or palette"""
    m=foot.m if m is None else m; h=np.where(m,H(foot.X,foot.Z) if callable(H) else H,-1e9); P=np.pad(h,1,constant_values=-1e9); M=np.pad(m,1)
    for a,b in zip(*np.nonzero(m)):
        x,z=int(foot.x[b]),int(foot.z[a]); c=h[a,b]; N={d:(P[a+1+dz,b+1+dx],M[a+1+dz,b+1+dx]) for d,(dx,dz) in D4.items()}
        g=[]
        for d in('north','east'):
            u,ub=N[d]; v,vb=N[OPP[d]]
            s=((u-v)/2 if ub and vb else (u-c) if ub else (c-v) if vb else 0); g.append((abs(s),d if s>0 else OPP[d]))
        g.sort(key=lambda t:-t[0]); sl,up=g[0]; lo,hi=c-sl/2,c+sl/2
        F,T,L=(trim if trim is not None and trimmask is not None and trimmask[a,b] else (full,stair,slab))
        if sl>=.72: b0=math.floor(lo+.3); n=max(1,int(round(hi-lo))); top=b0+n-1; kind='stair'
        else:
            k=int(round(2*c)); top=(k-1)//2 if k%2 else k//2-1; kind='slab' if k%2 else 'full'; b0=top
        dn=min([v for v,ok in N.values() if ok] or [c]); bot=min(b0,int(math.floor(dn))-(0 if thick==1 else thick-1)); bot=max(bot,top-14)
        if ymin is not None: bot=max(bot,ymin)
        for y in range(bot,top): put1(x,y,z,pick(F,x,y,z))
        if kind=='stair': put1(x,top,z,dirs(st(T,facing=up,half='bottom'),up))
        elif kind=='slab': put1(x,top,z,st(L,type='bottom'))
        else: put1(x,top,z,pick(F,x,top,z))
def tri(name_,ns=None):
    """(full, stairs, slab) of a family"""
    q=name_ if ':' in name_ else 'minecraft:'+name_
    for base in(q,q.rstrip('s'),q.replace('_block',''),q.replace('_planks',''),q.replace('bricks','brick'),q.replace('tiles','tile')):
        if base+'_stairs' in B: return (q,base+'_stairs',base+'_slab')
    raise KeyError(name_)
def wallof(n):
    q=n if ':' in n else 'minecraft:'+n
    for base in(q,q.rstrip('s'),q.replace('_block',''),q.replace('bricks','brick'),q.replace('tiles','tile')):
        if base+'_wall' in B: return base+'_wall'
    raise KeyError(n)
def gable(x0,z0,x1,z1,y,axis,R,steep=1.25,over=1,flare=1.,trim=None,sag=.0):
    """gable roof over the walls x0..x1/z0..z1 (outer wall faces); eaves at y; axis = ridge direction"""
    if axis=='x': f=rect(x0-over,z0-over,x1+over,z1+over); c=(z0+z1)/2; w=(z1-z0)/2+over; D=lambda X,Z:w-np.abs(Z-c); ends=lambda X,Z:(X==x0-over)|(X==x1+over)
    else: f=rect(x0-over,z0-over,x1+over,z1+over); c=(x0+x1)/2; w=(x1-x0)/2+over; D=lambda X,Z:w-np.abs(X-c); ends=lambda X,Z:(Z==z0-over)|(Z==z1+over)
    f.m&=(f.X>=x0-over)&(f.X<=x1+over)&(f.Z>=z0-over)&(f.Z<=z1+over)
    def H(X,Z): d=D(X,Z)+.5; q=np.clip(d/(w+.5),0,1); return y+steep*d*(1-flare*.35*(1-q)**2)-.5
    roof(f,H,*R,trim=trim,trimmask=ends(f.X,f.Z) if trim else None); return y+steep*(w+.5)
def gable_wall(x0,z0,x1,z1,y,axis,pal,steep=1.25,over=1,flare=1.):
    """fills the triangles under a gable at both ends (wall plane)"""
    if axis=='x': c=(z0+z1)/2; w=(z1-z0)/2+over; cells=[(x,z,w-abs(z-c)) for x in(x0,x1) for z in range(z0,z1+1)]
    else: c=(x0+x1)/2; w=(x1-x0)/2+over; cells=[(x,z,w-abs(x-c)) for z in(z0,z1) for x in range(x0,x1+1)]
    for x,z,d in cells:
        d+=.5; q=min(1,d/(w+.5)); h=y+steep*d*(1-flare*.35*(1-q)**2)-.5
        for yy in range(y,int(math.floor(h-steep*.5))+1):
            if get(x,yy,z)==0: put1(x,yy,z,pick(pal,x,yy,z))
def cone(cx,cz,r,y,h,R,over=1.2,flare=.5,tip=None,power=1.):
    """round conical roof with a flared brim"""
    rr=r+over; f=circle(cx,cz,rr)
    def H(X,Z): t=np.clip(1-np.hypot(X-cx,Z-cz)/(rr+.6),0,1); return y+h*(t**power)*(1-flare*(1-t)**2.2)
    roof(f,H,*R)
    top=int(round(y+h))
    if tip:
        for i,s in enumerate(tip): put1(cx,top+i-1,cz,s)
    return top
def dome(cx,cz,r,y,h,pal,shell=1,ribs=None,nrib=8,foot=None):
    g=G(cx-r-1,y,cz-r-1,cx+r+1,y+h+1,cz+r+1); q=((g.x-cx)/(r+.4))**2+((g.z-cz)/(r+.4))**2+((g.y-y)/(h+.4))**2; i=((g.x-cx)/(r+.4-shell))**2+((g.z-cz)/(r+.4-shell))**2+((g.y-y)/(h+.4-shell))**2
    m=(q<=1)&(i>1); put(g,m,pal)
    if ribs is not None:
        a=np.arctan2(g.z-cz,g.x-cx); k=np.abs(((a/(2*math.pi)*nrib+.5)%1)-.5)*2*math.pi/nrib*np.maximum(np.hypot(g.x-cx,g.z-cz),.1); put(g,m&(k<.62),ribs)
def arch(x,y,z,f,w,h,pal,depth=1,fillw=None,point=.0,trim=None):
    """an opening w wide, h high (round or pointed top) cut into a wall, with a frame"""
    rx,rz=RIGHT[f]; ox,oz=D4[f]; r=w/2; 
    def inside(u,v,g=0):
        rr=r+g; 
        if v<0 or abs(u)>rr: return False
        base=h-r*(1+point)
        if v<=base: return True
        return (u/rr)**2+((v-base)/((rr)*(1+point)))**2<=1.02
    for u2 in range(-int(r)-2,int(r)+3):
        u=u2 if w%2 else u2+.5
        for v in range(0,int(h+2)):
            for d in range(depth):
                px,py,pz=x+rx*u2-ox*d,y+v,z+rz*u2-oz*d
                if inside(u,v): put1(px,py,pz,'air' if fillw is None else pick(fillw,px,py,pz) if d==depth-1 or depth==1 else 'air')
                elif trim is not None and inside(u,v,1.0) and d==0: put1(px,py,pz,pick(trim,px,py,pz))
def spiral(cx,cz,r,y0,y1,R,a0=0,turn=1,core=None,width=2,rail=None,a1=None):
    """spiral stairs around a core (r = outer radius); a0 = direction of the lowest step, a1 = direction of the highest one (the stair turns a little faster or slower to end there)"""
    n=y1-y0; per=2*math.pi*(r-width/2); rate=1.15/(r-width/2)
    if a1 is not None: k=round((n*rate-turn*(a1-a0))/(2*math.pi)); rate=(turn*(a1-a0)+2*math.pi*k)/n
    for i in range(int(n*2)+1):
        a=a0+turn*(i/2)*rate; y=y0+i/2
        for q in np.arange(r-width+.3,r+.3,.5):
            x,z=round(cx+math.cos(a)*q),round(cz+math.sin(a)*q); yy=int(math.floor(y)); half=(y-yy)>=.5
            put1(x,yy,z,st(R[2],type='top' if half else 'bottom'))
            for k in(1,2,3): put1(x,yy+k,z,'air')
    if core: fill(cx,y0,cz,cx,y1,cz,core)
def helix(cx,cz,r,h0,h1,R,turns,a0=0,width=None,core=None,turn=1,axis=None,keep=None):
    """comfortable spiral stair of half slabs: every column gets the height of its own direction, so a walker never has to jump.
    h0, h1 = height of the floor below and above (top of the blocks); a0 = direction in which it starts, turns = how often it goes round, turn = +1/-1 its sense;
    r = outer radius (a number or a function of the height), width = how far it reaches inwards (all the way to the core without it),
    axis = function height -> (dx,dz) for a leaning tower, keep(x,y,z) = True where a block must stay (walls).  Returns the steps (height, x, y, z)"""
    ro=r if callable(r) else (lambda H:r); ax=axis or (lambda H:(0,0)); n=int(round((h1-h0)*2)); hs=[h0+i/2 for i in range(n+1)]
    A=[(H,*ax(H),ro(H),2*math.pi*turns*(H-h0)/(h1-h0)) for H in hs]; m=int(max(q[3]+max(abs(q[1]),abs(q[2])) for q in A))+2; out=[]
    for x in range(round(cx)-m,round(cx)+m+1):
        for z in range(round(cz)-m,round(cz)+m+1):
            p=None
            for H,dx,dz,rr,want in A:
                u,w=x-cx-dx,z-cz-dz; q=math.hypot(u,w); e=(turn*(math.atan2(w,u)-a0)-want+math.pi)%(2*math.pi)-math.pi
                if p is not None and p>=0>e and p-e<math.pi:
                    h=H if -e<=p else H-.5
                    if h>h0 and .4<q<=rr+.35 and(width is None or q>rr-width+.4):
                        y=math.ceil(h)-1
                        if not(keep and any(keep(x,y+k,z) for k in(0,1,2,3))): out.append((h,x,y,z))
                p=e
    for H,x,y,z in out:
        for k in(1,2,3):
            if get(x,y+k,z): put1(x,y+k,z,'air')
    for H,x,y,z in out: put1(x,y,z,st(R[2],type='top' if H==int(H) else 'bottom'))
    if core: fill(round(cx),int(h0),round(cz),round(cx),int(h1)-1,round(cz),core)
    return out
def lathe(cx,cz,y0,prof,pal):
    """turned shape: list of (height, radius) -> solid of revolution"""
    H=prof[-1][0]; R=max(r for _,r in prof); g=G(cx-R-1,y0,cz-R-1,cx+R+1,y0+H,cz+R+1); hs=[a for a,_ in prof]; rs=[b for _,b in prof]; rr=np.interp((g.y-y0).astype(float),hs,rs); put(g,np.hypot(g.x-cx,g.z-cz)<=rr+.1,pal)
def bridge(p,q,width,style,rise=6,step=7,seed=0,lamp=None,rail=None,thin=1.,ease=1.):
    """arched bridge between two points (x,y,z): deck of slabs/blocks, railings, arches underneath. style: dict(deck, edge, under, rail, slab)"""
    (x0,y0,z0),(x1,y1,z1)=p,q; L=math.hypot(x1-x0,z1-z0); ux,uz=(x1-x0)/L,(z1-z0)/L; nx,nz=-uz,ux; hw=width/2
    X0,X1=sorted((x0,x1)); Z0,Z1=sorted((z0,z1)); f=Foot(X0-width-2,Z0-width-2,X1+width+2,Z1+width+2,lambda X,Z:0*X>1); dx,dz=f.X-x0,f.Z-z0; t=(dx*ux+dz*uz)/L; o=dx*nx+dz*nz
    m=(t>=0)&(t<=1)&(np.abs(o)<=hw+.5); H=y0+(y1-y0)*(ease*t*t*(3-2*t)+(1-ease)*t) + rise*4*t*(1-t); H=np.where(m,H,0)
    styles=style; per=max(2,round(L/ (step*2.6))); arc=np.abs(((t*per)%1)-.5)*2; low=1+ (arc**2.2)*min(9,L/per*.32)
    for a,b in zip(*np.nonzero(m)):
        x,z=int(f.x[b]),int(f.z[a]); h=H[a,b]; k=int(round(h*2)); top=(k-1)//2 if k%2 else k//2-1; edge=abs(o[a,b])>hw-.5; bot=int(round(h-low[a,b]*thin))
        if isinstance(styles,(list,tuple)): style=styles[int(np.clip(t[a,b]+(rnd(x,5,z,seed)-.5)*.22,0,.999)*len(styles))]
        for y in range(min(bot,top),top): 
            if get(x,y,z)==0: put1(x,y,z,pick(style['under'],x,y,z))
        if k%2: put1(x,top,z,st(style['slab'] if not edge else style.get('eslab',style['slab']),type='bottom'))
        else: put1(x,top,z,pick(style['edge'] if edge else style['deck'],x,top,z))
        for y in range(top+1,top+5):
            if y>top+1 or not edge: 
                if get(x,y,z): put1(x,y,z,'air')
        if edge:
            yy=top+1 if not k%2 else top
            if k%2: put1(x,top,z,pick(style['edge'],x,top,z)); yy=top+1
            put1(x,yy,z,style['rail'])
    if lamp:
        n=max(2,int(L/step/1.6))
        for i in range(n+1):
            tt=(i+.5)/(n+1); 
            for sd in(-1,1):
                x,z=round(x0+ux*L*tt+nx*sd*hw),round(z0+uz*L*tt+nz*sd*hw); a,b=z-f.z[0],x-f.x[0]
                if 0<=a<m.shape[0] and 0<=b<m.shape[1] and m[a,b]:
                    y=surf(x,z,int(H[a,b])-3,int(H[a,b])+3); lamp(x,(y or int(H[a,b])),z)
    return f,m,H
