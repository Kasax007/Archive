"""Organic sculptures: tubes along splines, membranes, ellipsoids, crystals"""
import math, random
import numpy as np
from kit import *
def spline(P,n=12):
    """Catmull-Rom through the points (any dimension)"""
    P=np.asarray(P,float); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); out=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for k in range(n): t=k/n; out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    out.append(P[-1]); return np.array(out)
def body(C,pal,belly=None,flat=1.,only=None,seed=0,n=14,noise=0):
    """C = [(x,y,z,r)…]; belly = palette for the underside; returns the spline samples"""
    S_=spline(C,n); lo=(S_[:,:3]-S_[:,3:]).min(0)-2; hi=(S_[:,:3]+S_[:,3:]).max(0)+2
    g=G(*[int(v) for v in lo],*[int(v)+1 for v in hi]); best=np.full(g.v.shape,9e9,np.float32); under=np.zeros(g.v.shape,np.float32); T=np.zeros(g.v.shape,np.float32); X=g.x; Y=g.y; Z=g.z
    for k,(x,y,z,r) in enumerate(S_):
        R=int(r+3); a=[max(0,int(y)-R-int(g.y.flat[0])),max(0,int(z)-R-int(g.z.flat[0])),max(0,int(x)-R-int(g.x.flat[0]))]; b=[a[0]+2*R+2,a[1]+2*R+2,a[2]+2*R+2]
        sl=(slice(a[0],b[0]),slice(a[1],b[1]),slice(a[2],b[2])); xx=X[:,:,sl[2]]-x; yy=Y[sl[0]]-y; zz=Z[:,sl[1]]-z
        d=np.sqrt(xx**2+(yy/flat)**2+zz**2)/max(r,.5); d=np.broadcast_to(d,best[sl].shape); m=d<best[sl]; best[sl]=np.where(m,d,best[sl]); under[sl]=np.where(m,np.broadcast_to(yy,m.shape)/max(r,.5),under[sl]); T[sl]=np.where(m,k/len(S_),T[sl])
    m=best<=1.
    if only is not None: m&=only(g)
    if belly is None: put(g,m,pal)
    else: put(g,m&(under>-.45),pal); put(g,m&(under<=-.45),belly)
    return S_
def ell(c,r,pal,yaw=0,pitch=0,cut=None):
    """rotated ellipsoid; r = (length, height, width) with length along yaw (0 = +x, 90 = +z)"""
    R=max(r)+2; g=G(int(c[0]-R),int(c[1]-R),int(c[2]-R),int(c[0]+R)+1,int(c[1]+R)+1,int(c[2]+R)+1); a,b=math.radians(yaw),math.radians(pitch)
    X,Y,Z=g.x-c[0],g.y-c[1],g.z-c[2]; h=X*math.cos(a)+Z*math.sin(a); w=-X*math.sin(a)+Z*math.cos(a); l=h*math.cos(b)+Y*math.sin(b); v=-h*math.sin(b)+Y*math.cos(b)
    m=(l/r[0])**2+(v/r[1])**2+(w/r[2])**2<=1
    if cut: m&=cut(l,v,w)
    put(g,np.broadcast_to(m,g.v.shape),pal)
def tri3(a,b,c,pal,th=.8,air=True):
    """filled triangle in space, about th blocks thick"""
    a,b,c=(np.asarray(p,float) for p in(a,b,c)); L=max(np.linalg.norm(b-a),np.linalg.norm(c-a),np.linalg.norm(c-b)); n=int(L*1.7)+2; U,W=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,n)); k=U+W<=1.0001; P=a+(b-a)*U[k][:,None]+(c-a)*W[k][:,None]
    N=np.cross(b-a,c-a); N=N/(np.linalg.norm(N)+1e-9); Q=[P] if th<=1 else [P+N*t for t in np.arange(-(th-1)/2,(th-1)/2+.01,.6)]
    for q in Q:
        for (x,y,z) in {tuple(v) for v in np.rint(q).astype(int)}:
            if not air or get(x,y,z)==0: put1(x,y,z,pick_(pal,x,y,z))
def pick_(p,x,y,z):
    from arch import pick
    return pick(p,x,y,z)
def line3(a,b,pal,r0=1.,r1=None):
    r1=r0 if r1 is None else r1; a,b=np.asarray(a,float),np.asarray(b,float); m=(a+b)/2; body([(*a,r0),(*m,(r0+r1)/2),(*b,r1)],pal,n=max(4,int(np.linalg.norm(b-a))))
def crystal(x,y,z,h,r,pal,lean=(0,0),seed=0,tip=None):
    """six-sided crystal shard"""
    g=G(int(x-r-abs(lean[0])*h-2),int(y-2),int(z-r-abs(lean[1])*h-2),int(x+r+abs(lean[0])*h+2),int(y+h+1),int(z+r+abs(lean[1])*h+2)); t=np.clip((g.y-y)/h,0,1); X=g.x-x-lean[0]*(g.y-y); Z=g.z-z-lean[1]*(g.y-y)
    q=np.maximum(np.abs(X),np.abs(X)*.5+np.abs(Z)*.866); rr=np.where(t<.62,r*(.8+.2*t/.62),r*(1-t)/.38); m=(q<=rr+.1)&(g.y<=y+h)&(g.y>=y-2); put(g,np.broadcast_to(m,g.v.shape),pal)
def dragon(path,scale=1.,pal=None,belly=None,wing=None,bone=None,eye='pearlescent_froglight[axis=y]',horn='bone_block[axis=y]',spike='obsidian',head=None,wings=((.36,1),(.36,-1)),span=30,up=.75,jaw=.35,back=.55,legs=True):
    """a dragon along path = [(x,y,z,r)…] from tail to neck; head = (yaw, pitch)"""
    S_=body(path,pal,belly); n=len(S_)
    # spikes along the back
    for k in range(4,n-3,max(2,int(3/scale))):
        x,y,z,r=S_[k]; d=S_[k+1,:3]-S_[k-1,:3]; d/=np.linalg.norm(d)+1e-9; up_=np.array([0,1,0.])-d*d[1]; up_/=np.linalg.norm(up_)+1e-9; h=1.2+r*.6
        for q in np.arange(r*.8,r+h,.7): p=np.array([x,y,z])+up_*q; put1(*np.rint(p).astype(int),spike)
    hx,hy,hz,hr=S_[-1]; yaw,pit=head; a=math.radians(yaw); F_=np.array([math.cos(a)*math.cos(math.radians(pit)),math.sin(math.radians(pit)),math.sin(a)*math.cos(math.radians(pit))]); Rr=np.array([-math.sin(a),0,math.cos(a)]); U_=np.cross(Rr,F_)*1.; U_=U_ if U_[1]>0 else -U_; o=np.array([hx,hy,hz]); s=scale
    ell(o+F_*3*s,(4.6*s,3*s,3.2*s),pal,yaw,pit)
    ell(o+F_*8.5*s+U_*.5*s,(5.6*s,1.7*s,2.3*s),pal,yaw,pit); ell(o+F_*7.6*s-U_*2.4*s,(5*s,1.*s,1.9*s),belly or pal,yaw,pit-jaw*45)
    ell(o+F_*7.4*s-U_*1.05*s,(4.4*s,.7*s,1.3*s),'magma_block',yaw,pit-jaw*20)
    for sd in(-1,1):
        e=o+F_*5.1*s+U_*1.7*s+Rr*sd*2.35*s
        for q in(0,1): put1(*np.rint(e+F_*q).astype(int),eye)
        for q in range(3): put1(*np.rint(e+F_*(q-.5)+U_*1.3).astype(int),spike)
        h0=o+F_*.8*s+U_*2.2*s+Rr*sd*2*s; body([(*h0,1.1*s),(*(h0-F_*4*s+U_*1.6*s+Rr*sd*1.2*s),.9*s),(*(h0-F_*8.5*s+U_*5*s+Rr*sd*1.6*s),.45*s)],horn)
        body([(*(o+F_*1.*s-U_*.6*s+Rr*sd*2.9*s),.8*s),(*(o-F_*3*s+Rr*sd*4.6*s),.6*s),(*(o-F_*5*s+U_*.6*s+Rr*sd*5.6*s),.4*s)],horn)
        put1(*np.rint(o+F_*13.4*s+U_*1.4*s+Rr*sd*1.1*s).astype(int),spike)
        for t in(9.5,11.2,12.6): put1(*np.rint(o+F_*t*s-U_*.9*s+Rr*sd*1.6*s).astype(int),'bone_block[axis=y]')
    # wings
    for (t,sd) in wings:
        k=int(t*(n-1)); x,y,z,r=S_[k]; d=S_[min(n-1,k+3),:3]-S_[max(0,k-3),:3]; d[1]*=.3; d/=np.linalg.norm(d); R2=np.cross(np.array([0,1.,0]),d)*sd; b=np.array([x,y,z])+R2*r*.7+np.array([0,r*.6,0]); L=span
        elb=b+R2*L*.34+np.array([0,L*.34*up,0])-d*L*.05; wr=b+R2*L*.62+np.array([0,L*.62*up,0])+d*L*.16
        tips=[wr+R2*L*.42+np.array([0,L*.10*up,0])-d*L*.10,wr+R2*L*.30-np.array([0,L*.30,0])-d*L*.34,wr+R2*L*.05-np.array([0,L*.5,0])-d*L*.5,elb-R2*L*.02-np.array([0,L*.46,0])-d*L*.46]
        body([(*b,1.9*s),(*elb,1.5*s),(*wr,1.2*s)],pal)
        root=np.array([x,y,z])-d*L*.26+R2*r*.5
        fan=[tips[0],tips[1],tips[2],tips[3],root]
        def scallop(p,q,c,depth=.24): return (p+q)/2+(c-(p+q)/2)*depth
        cs=[wr,wr,elb,elb]
        for i in range(4):
            p,q,c=fan[i],fan[i+1],cs[i]; m_=scallop(p,q,c); tri3(c,p,m_,wing); tri3(c,m_,q,wing)
        tri3(wr,elb,tips[2],wing); tri3(elb,b,root,wing); tri3(b,np.array([x,y,z]),root,wing)
        for tp,c in((tips[0],wr),(tips[1],wr),(tips[2],wr),(tips[3],elb)): body([(*c,.95*s),(*((c+tp)/2+np.array([0,1.2,0])),.8*s),(*tp,.45*s)],bone or pal)
        cl=wr+d*2+np.array([0,1.5,0]); put1(*np.rint(cl).astype(int),horn); put1(*np.rint(cl+np.array([0,1,0])+d).astype(int),horn)
    return S_
