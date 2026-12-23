"""Building kit: a volume in local coordinates (x east, y up, z south; 0/0 = the plot's centre) and tools to paint it."""
import sys, json, math, re, gzip, struct, subprocess, os
import numpy as np
BASE=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,BASE)
HX,HZ=272,248; SX,SZ=544,496; Y0,Y1=32,319; SY=Y1-Y0+1
B={}
for _l in open(BASE+'/blocks.jsonl'):
    _o=json.loads(_l); B[_o['id']]=_o
S=['minecraft:air']; IX={'minecraft:air':0}; _C={}
V=np.zeros((SY,SZ,SX),np.uint16)
BE={}; ENT=[]; UNKNOWN=set()
DRY=('magic_vibe_decorations','additional_lights','betterarcheology','ubesdelight')
def sid(s):
    """index of a block state; missing properties get the block's defaults"""
    if isinstance(s,(int,np.integer)): return int(s)
    if s in _C: return _C[s]
    m=re.match(r'([a-z0-9_.:/-]+)(?:\[(.*)\])?$',s); b=m.group(1); b=b if ':' in b else 'minecraft:'+b
    o=B.get(b)
    if o is None: UNKNOWN.add(b); full=s if ':' in s else 'minecraft:'+s
    else:
        d=dict(kv.split('=') for kv in o['d'].split(',')) if o['d'] else {}
        if d.get('waterlogged')=='true' and b.split(':')[0] in DRY: d['waterlogged']='false'   # wet by default, but made for rooms: such a block would pour water
        for kv in (m.group(2) or '').split(','):
            if '=' in kv:
                k,v=kv.split('=')
                if k not in d or v not in o['p'][k]: UNKNOWN.add(f'{b}[{kv}]')
                else: d[k]=v
        full=b+('['+','.join(f'{k}={v}' for k,v in d.items())+']' if d else '')
    if full not in IX: IX[full]=len(S); S.append(full)
    _C[s]=IX[full]; return IX[full]
def st(b,**p):
    b=b if '[' not in b else b[:-1]+','
    return (b if b.endswith(',') else b+'[')+','.join(f'{k}={v}' for k,v in p.items())+']' if p else b.rstrip(',')
# ---------------------------------------------------------------- noise
def _h(x,y,z,s):
    x=x.astype(np.int64) if hasattr(x,'astype') else np.int64(x); y=y.astype(np.int64) if hasattr(y,'astype') else np.int64(y); z=z.astype(np.int64) if hasattr(z,'astype') else np.int64(z)
    h=(x*374761393+y*668265263+z*1274126177+s*974634539)&0xffffffff
    h=((h^(h>>13))*1103515245)&0xffffffff; h=((h^(h>>16))*2654435761)&0xffffffff
    return (h^(h>>15))&0xffffffff
def rnd(x,y,z,s=0): return (_h(x,y,z,s)/4294967296.0).astype(np.float32) if hasattr(_h(x,y,z,s),'astype') else float(_h(x,y,z,s))/4294967296.0
def _f(t): return t*t*t*(t*(t*6-15)+10)
def noise3(x,y,z,sc,s=0):
    x=np.asarray(x,np.float32)/sc; y=np.asarray(y,np.float32)/sc; z=np.asarray(z,np.float32)/sc
    xi,yi,zi=np.floor(x),np.floor(y),np.floor(z); u,v,w=_f(x-xi),_f(y-yi),_f(z-zi); r=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1): r=r+rnd(xi+a,yi+b,zi+c,s)*(u if a else 1-u)*(v if b else 1-v)*(w if c else 1-w)
    return r
def fbm(x,y,z,sc,o=3,s=0):
    r=0;a=.5;t=0
    for i in range(o): r=r+a*noise3(x,y,z,sc,s+i*17); t+=a; a*=.5; sc=sc/2
    return r/t
def n2(x,z,sc,o=3,s=0): return fbm(x,np.float32(0.5)*np.ones((1,)*np.ndim(np.asarray(x)+np.asarray(z))) if 0 else 0*np.asarray(x)+7.3,z,sc,o,s)
def smooth(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
# ---------------------------------------------------------------- painting
class G:
    """a clipped box with coordinate arrays (broadcastable) and a view on the volume"""
    def __init__(s,x0,y0,z0,x1,y1,z1):
        x0,x1=sorted((int(math.floor(x0)),int(math.ceil(x1)))); y0,y1=sorted((int(math.floor(y0)),int(math.ceil(y1)))); z0,z1=sorted((int(math.floor(z0)),int(math.ceil(z1))))
        x0=max(x0,-HX);x1=min(x1,HX-1);y0=max(y0,Y0);y1=min(y1,Y1);z0=max(z0,-HZ);z1=min(z1,HZ-1)
        s.b=(x0,y0,z0,x1,y1,z1); s.ok=x1>=x0 and y1>=y0 and z1>=z0
        s.y,s.z,s.x=np.ogrid[y0:y1+1,z0:z1+1,x0:x1+1]
        s.v=V[y0-Y0:y1-Y0+1,z0+HZ:z1+HZ+1,x0+HX:x1+HX+1]
    def put(s,mask,pal,only=None):
        if not s.ok: return
        mask=np.broadcast_to(mask,s.v.shape)
        if only is not None: mask=mask&only
        put(s,mask,pal)
def put(g,mask,pal):
    if isinstance(pal,(str,int,np.integer)): g.v[mask]=sid(pal); return
    idx=np.nonzero(mask)
    if len(idx[0])==0: return
    x=idx[2]+g.b[0]; y=idx[0]+g.b[1]; z=idx[1]+g.b[2]
    g.v[idx]=pal(x,y,z)
class Mix:
    """random mix; noise>0: patches of that size instead of single blocks. entries: (state,weight)"""
    def __init__(s,*e,noise=0,seed=0,jit=.35): s.i=np.array([sid(a) for a,_ in e],np.uint16); w=np.array([b for _,b in e],float); s.c=np.cumsum(w)/w.sum(); s.n=noise; s.s=seed; s.j=jit
    def __call__(s,x,y,z):
        r=rnd(x,y,z,s.s)
        if s.n: q=fbm(x,y,z,s.n,2,s.s+5); q=np.clip((q-.5)*2.1+.5,0,.9999); r=np.clip(q*(1-s.j)+r*s.j,0,.9999)
        return s.i[np.searchsorted(s.c,r,side='right').clip(0,len(s.i)-1)]
class Grad:
    """gradient over f(x,y,z) in 0..1 with dithering"""
    def __init__(s,f,*states,dither=.12,seed=3): s.f=f; s.p=[(sid(a) if isinstance(a,(str,int)) else a) for a in states]; s.d=dither; s.s=seed
    def __call__(s,x,y,z):
        t=np.clip(s.f(x,y,z)+(rnd(x,y,z,s.s)-.5)*2*s.d,0,.9999)*len(s.p); k=t.astype(int); out=np.zeros(len(x),np.uint16)
        for i,p in enumerate(s.p):
            m=k==i
            if m.any(): out[m]=p if isinstance(p,int) else p(x[m],y[m],z[m])
        return out
def put1(x,y,z,s,be=None):
    x,y,z=int(x),int(y),int(z)
    if -HX<=x<HX and Y0<=y<=Y1 and -HZ<=z<HZ:
        V[y-Y0,z+HZ,x+HX]=sid(s)
        if be is not None: BE[(x,y,z)]=be
        elif (x,y,z) in BE: del BE[(x,y,z)]
def get(x,y,z):
    x,y,z=int(x),int(y),int(z)
    return int(V[y-Y0,z+HZ,x+HX]) if -HX<=x<HX and Y0<=y<=Y1 and -HZ<=z<HZ else 0
def name(i): return S[i].split('[')[0]
def fill(x0,y0,z0,x1,y1,z1,pal):
    g=G(x0,y0,z0,x1,y1,z1)
    if g.ok: put(g,np.ones(g.v.shape,bool),pal)
def ent(t,x,y,z,nbt=''): ENT.append((t,float(x),float(y),float(z),nbt))
def surf(x,z,y0=Y0,y1=Y1,skip=()):
    """highest non-air y of a column"""
    c=V[y0-Y0:y1-Y0+1,int(z)+HZ,int(x)+HX]; n=np.nonzero(c)[0]
    return int(n[-1])+y0 if len(n) else None
# ---------------------------------------------------------------- directions
D4={'north':(0,-1),'south':(0,1),'west':(-1,0),'east':(1,0)}; OPP={'north':'south','south':'north','west':'east','east':'west'}
CW={'north':'east','east':'south','south':'west','west':'north'}; CCW={v:k for k,v in CW.items()}
# ---------------------------------------------------------------- connections (preview; the game computes the real ones)
def _cls():
    n=len(S); fam=np.zeros(n,np.uint8); solid=np.zeros(n,bool); stair=np.zeros(n,bool)
    for i,s in enumerate(S):
        o=B.get(s.split('[')[0]); 
        if not o: continue
        solid[i]=o['full'] and 'leaves' not in s; p=o['p']; c=o['cls']
        if p.get('north')==['none','low','tall'] and 'up' in p and 'bottom' not in p: fam[i]=3
        elif set(p.get('north',()))=={'true','false'} and 'east' in p and 'up' not in p: fam[i]=1 if 'Fence' in c or 'fence' in s.split('[')[0] else 2
        stair[i]='shape' in p and 'half' in p and 'facing' in p
    return fam,solid,stair
def connect(box=None):
    """fills in fence, pane, wall and stair connections inside the box"""
    g=G(*(box or(-HX,Y0,-HZ,HX-1,Y1,HZ-1))); v=g.v; fam,solid,stair=_cls(); F=fam[v]; W=np.pad(solid[v],((0,0),(1,1),(1,1))); FP=np.pad(F,((0,0),(1,1),(1,1)))
    pos=np.argwhere(F>0); cache={}
    for y,z,x in pos:
        i=v[y,z,x]; f=F[y,z,x]; con=[]
        for dz,dx in((-1,0),(1,0),(0,-1),(0,1)):
            nf=FP[y,z+1+dz,x+1+dx]; con.append(bool(W[y,z+1+dz,x+1+dx] or nf==f or (f==2 and nf==3) or (f==3 and nf==2)))
        up=None; hi=False
        if f==3:
            ab=bool(y+1<v.shape[0] and v[y+1,z,x]); n_,s_,w_,e_=con; up=ab or not((n_ and s_ and not w_ and not e_) or (w_ and e_ and not n_ and not s_)); hi=bool(ab and solid[v[y+1,z,x]])   # a full block above: the sides reach up to it
        k=(i,*con,up,hi)
        if k not in cache:
            b,p=S[i].split('[')[0],dict(kv.split('=') for kv in S[i][S[i].index('[')+1:-1].split(','))
            for d,c in zip(('north','south','west','east'),con): p[d]=(('tall' if hi else 'low') if c else 'none') if f==3 else ('true' if c else 'false')
            if f==3: p['up']='true' if up else 'false'
            cache[k]=sid(b+'['+','.join(f'{a}={c}' for a,c in p.items())+']')
        v[y,z,x]=cache[k]
    fam,solid,stair=_cls(); T=stair[v]; info={}
    for i in np.unique(v[T]): p=dict(kv.split('=') for kv in S[i][S[i].index('[')+1:-1].split(',')); info[int(i)]=(p['facing'],p['half'],p)
    for y,z,x in np.argwhere(T):
        i=int(v[y,z,x]); fc,hf,p=info.get(i) or (None,None,None)
        if fc not in D4: continue
        def at(d):
            dx,dz=D4[d]; zz,xx=z+dz,x+dx
            if 0<=zz<v.shape[1] and 0<=xx<v.shape[2]: return info.get(int(v[y,zz,xx]))
        sh='straight'; q=at(fc)
        if q and q[1]==hf and q[0] in(CW[fc],CCW[fc]):
            r=at(OPP[q[0]])
            if not(r and r[1]==hf and r[0]==fc): sh='outer_left' if q[0]==CCW[fc] else 'outer_right'
        if sh=='straight':
            q=at(OPP[fc])
            if q and q[1]==hf and q[0] in(CW[fc],CCW[fc]):
                r=at(q[0])
                if not(r and r[1]==hf and r[0]==fc): sh='inner_left' if q[0]==CCW[fc] else 'inner_right'
        if sh!=p['shape']:
            k=dict(p,shape=sh); j=sid(S[i].split('[')[0]+'['+','.join(f'{a}={c}' for a,c in k.items())+']'); v[y,z,x]=j; info[j]=(fc,hf,k)
# ---------------------------------------------------------------- pictures
def shot(out,cam=None,look=None,box=None,ortho=None,size=(1280,720),spp=3,ao=3,sun=(150,48),night=False,fov=70,fog=None,yaw=None,pitch=None,th=3):
    """a picture; cam/look in local coordinates"""
    import models as m
    from PIL import Image
    b=box or(-HX,Y0,-HZ,HX-1,Y1,HZ-1); g=G(*b); u,inv=np.unique(g.v,return_inverse=True); f=f'/dev/shm/dc_{os.getpid()}'
    m.write_scene(f+'.bin',inv.reshape(g.v.shape).astype(np.uint16),[S[i] for i in u],(g.b[0],g.b[1],g.b[2]))
    if yaw is None:
        dx,dy,dz=[l-c for l,c in zip(look,cam)]; yaw=math.degrees(math.atan2(-dx,dz)); pitch=-math.degrees(math.atan2(dy,math.hypot(dx,dz)))
    a=['nice','-n','10',BASE+'/render',f+'.bin',f+'.ppm','--cam',*map(str,cam),str(yaw),str(pitch),'--size',str(size[0]),str(size[1]),'--spp',str(spp),'--ao',str(ao),'--threads',str(th),'--sun',str(sun[0]),str(sun[1]),'--fov',str(fov)]
    if ortho: a+=['--ortho',str(ortho)]
    if night: a+=['--night']
    if fog: a+=['--fog',str(fog)]
    r=subprocess.run(a,capture_output=True,text=True)
    if r.returncode: print('RENDER',r.stderr[-300:])
    raw=open(f+'.ppm','rb').read(); h=raw.split(b'\n',3); w_,h_=map(int,h[1].split()); Image.frombytes('RGB',(w_,h_),h[3][:w_*h_*3]).save(out); os.remove(f+'.bin'); os.remove(f+'.ppm'); return out
def load_tile(path,ox,oz):
    """a saved volume (world coordinates) into V; ox/oz = world position of local 0/0"""
    with gzip.open(path) as f: d=f.read()
    x0,y0,z0,sx,sy,sz,n=struct.unpack('>7i',d[:28]); p=28; names=[]
    for _ in range(n): l=struct.unpack('>H',d[p:p+2])[0]; names.append(d[p+2:p+2+l].decode()); p+=2+l
    a=np.frombuffer(d,'>i4',sx*sy*sz,p).reshape(sy,sz,sx); p+=4*sx*sy*sz; m=np.array([sid(q) for q in names],np.uint16)
    lx,lz=x0-ox,z0-oz; X0=max(lx,-HX);X1=min(lx+sx,HX);Z0=max(lz,-HZ);Z1=min(lz+sz,HZ); A=max(y0,Y0); E=min(y0+sy-1,Y1)
    if X1>X0 and Z1>Z0: V[A-Y0:E-Y0+1,Z0+HZ:Z1+HZ,X0+HX:X1+HX]=m[a[A-y0:E-y0+1,Z0-lz:Z1-lz,X0-lx:X1-lx]]
    k=struct.unpack('>i',d[p:p+4])[0]; p+=4
    for _ in range(k):
        l=struct.unpack('>i',d[p:p+4])[0]; x,y,z,q=d[p+4:p+4+l].decode().split(' ',3); p+=4+l; x,z=int(x)-ox,int(z)-oz
        if -HX<=x<HX and -HZ<=z<HZ: BE[(x,int(y),z)]=q
