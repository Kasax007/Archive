"""Resolves block states to boxes with textures (from the jars' blockstate/model JSON) for render.cpp."""
import pickle, json, zipfile, io, re, os, struct, math
import numpy as np
from PIL import Image
SP='/tmp/claude-0/s/227496826151/scratchpad/'
IDX=pickle.load(open(SP+'base/assets.idx','rb')); _Z={}
def rd(n):
    k=IDX[n]
    if k not in _Z:
        z=zipfile.ZipFile(k[0]); _Z[k]=zipfile.ZipFile(io.BytesIO(z.read(k[1]))) if k[1] else z
    return _Z[k].read(n)
def js(n):
    if n not in IDX: return None
    try: return json.loads(rd(n).decode('utf-8-sig','replace'),strict=False)
    except Exception: return None
def nid(s,d='minecraft'):
    return s if ':' in s else d+':'+s
def parse(st):
    m=re.match(r'([a-z0-9_.:/-]+)(?:\[(.*)\])?',st); p={}
    if m.group(2):
        for kv in m.group(2).split(','):
            k,v=kv.split('='); p[k.strip()]=v.strip()
    return nid(m.group(1)),p
BLK={}
def load_blocks():
    f=SP+'base/blocks.jsonl'
    if os.path.exists(f) and not BLK:
        for l in open(f):
            o=json.loads(l); BLK[o['id']]=o
    return BLK
_M={}
def model(mid):
    """merged model: (elements, textures, extra)"""
    mid=nid(mid)
    if mid in _M: return _M[mid]
    ns,p=mid.split(':',1); d=js(f'assets/{ns}/models/{p}.json')
    if d is None: _M[mid]=(None,{},{}); return _M[mid]
    el=d.get('elements'); tx=dict(d.get('textures') or {}); ex={k:d[k] for k in('loader','type','connections') if k in d}
    par=d.get('parent')
    if par and not par.startswith('builtin/'):
        pe,pt,px=model(par)
        if el is None: el=pe
        tx={**pt,**tx}; ex={**px,**ex}
    _M[mid]=(el,tx,ex); return _M[mid]
def tref(tx,name):
    for _ in range(12):
        if isinstance(name,dict): name=name.get('sprite') or name.get('texture') or ''
        if not isinstance(name,str): return None
        if name.startswith('#'):
            n=tx.get(name[1:])
            if n is None: return None
            name=n
        else: return nid(name)
    return None
class Tex:
    def __init__(s): s.ids={}; s.img=[]; s.info=[]
    def add(s,key,img):
        if key in s.ids: return s.ids[key]
        s.ids[key]=len(s.img); s.img.append(np.asarray(img.convert('RGBA'),dtype=np.uint8)); return s.ids[key]
    def get(s,tid):
        if tid in s.ids: return s.ids[tid]
        ns,p=tid.split(':',1); n=f'assets/{ns}/textures/{p}.png'
        if n not in IDX: return s.color((255,0,255))
        try: im=Image.open(io.BytesIO(rd(n))).convert('RGBA')
        except Exception as e: print('BAD TEXTURE',n,rd(n)[:12]); im=Image.new('RGBA',(16,16),(150,150,150,255))
        mc=js(n+'.mcmeta') or {}
        w,h=im.size
        if 'animation' in mc or (h>w and h%w==0 and 'fusion' not in mc):
            fh=mc.get('animation',{}).get('height',w) if 'animation' in mc else w
            fr=mc.get('animation',{}).get('frames'); f0=0
            if fr: f0=fr[0] if isinstance(fr[0],int) else fr[0].get('index',0)
            if (f0+1)*fh<=h: im=im.crop((0,f0*fh,w,(f0+1)*fh))
        return s.add(tid,im)
    def color(s,c,a=255):
        k=('c',tuple(c),a)
        return s.add(k,Image.new('RGBA',(4,4),tuple(c)+(a,)))
T=Tex()
CTM=[]; CTMK={}
def ctm_for(tid,mode):
    """index of a 5-tile set (none, all, vertical, horizontal, inner corners) or -1"""
    if tid in CTMK: return CTMK[tid]
    ns,p=tid.split(':',1); n=f'assets/{ns}/textures/{p}.png'; r=-1
    mc=js(n+'.mcmeta') or {}
    f=mc.get('fusion')
    if f and f.get('type')=='connecting' and n in IDX:
        im=Image.open(io.BytesIO(rd(n))).convert('RGBA'); w,h=im.size; lay=f.get('layout','full')
        if lay=='pieced' and w>=5*h:
            t=[T.add((tid,k),im.crop((k*h,0,(k+1)*h,h))) for k in range(5)]; r=len(CTM); CTM.append(t)
        elif lay=='full':
            s=w//8; t=[T.add((tid,k),im.crop((a*s,b*s,a*s+s,b*s+s))) for k,(a,b) in enumerate([(0,0),(4,3) if False else (1,1),(0,0),(0,0),(1,1)])]; r=-2-t[1]
        elif lay in('horizontal','vertical','simple'):
            s=min(w,h); t=T.add((tid,0),im.crop((0,0,s,s))); r=-2-t
    CTMK[tid]=r; return r
DIRS={'down':0,'up':1,'north':2,'south':3,'west':4,'east':5}
def defuv(d,f,t):
    x0,y0,z0=f; x1,y1,z1=t
    return {'down':(x0,16-z1,x1,16-z0),'up':(x0,z0,x1,z1),'north':(16-x1,16-y1,16-x0,16-y0),'south':(x0,16-y1,x1,16-y0),'west':(z0,16-y1,z1,16-y0),'east':(16-z1,16-y1,16-z0,16-y0)}[d]
GRASS=(0x7c/255,0xbd/255,0x5e/255); FOL=(0x6a/255,0xb0/255,0x3c/255); WATER=(0x35/255,0x86/255,0xd8/255)
def tint(bid,idx,tid):
    n=bid.split(':')[1]
    if idx is None or idx<0: return (1,1,1)
    if 'water' in n and 'lily' not in n: return WATER
    if n in('lily_pad',): return (0x20/255,0x80/255,0x30/255)
    if n=='spruce_leaves': return (0x61/255,0x99/255,0x61/255)
    if n=='birch_leaves': return (0x80/255,0xa7/255,0x55/255)
    if 'redstone_wire' in n: return (.8,.1,.05)
    if 'stem' in n: return (.6,.7,.2)
    im=T.img[T.get(tid)] if isinstance(tid,str) else None
    if im is not None:
        a=im[im[...,3]>20][:,:3].astype(float)
        if len(a) and np.mean(a.max(1)-a.min(1))>28: return (1,1,1)
    if 'leaves' in n or 'vine' in n: return FOL
    return GRASS
def variant(bid,pr):
    ns,p=bid.split(':',1); d=js(f'assets/{ns}/blockstates/{p}.json')
    if d is None: return None,None
    out=[]
    def pick(m):
        return m[0] if isinstance(m,list) else m
    if 'variants' in d:
        for k,m in d['variants'].items():
            ok=True
            for kv in filter(None,k.split(',')):
                a,_,b=kv.partition('=')
                if pr.get(a.strip(),b)!=b.strip(): ok=False; break
            if ok: out.append(pick(m)); break
    def cond(w):
        if 'OR' in w: return any(cond(x) for x in w['OR'])
        if 'AND' in w: return all(cond(x) for x in w['AND'])
        for a,b in w.items():
            b=str(b).lower() if isinstance(b,bool) else str(b); neg=b.startswith('!'); vs=b.lstrip('!').split('|'); v=pr.get(a)
            if (v in vs)==neg: return False
        return True
    for c in d.get('multipart',[]):
        if 'when' not in c or cond(c['when']): out.append(pick(c['apply']))
    return out,d
WATERY={'minecraft:kelp','minecraft:kelp_plant','minecraft:seagrass','minecraft:tall_seagrass','minecraft:bubble_column'}
INVIS={'minecraft:air','minecraft:cave_air','minecraft:void_air','minecraft:barrier','minecraft:light','minecraft:structure_void','minecraft:moving_piston'}
def box(f,t,tex,tnt=(1,1,1),kind=0):
    return dict(f=f,t=t,rot=None,m=(0,0,0),uvlock=False,kind=kind,faces={d:(tex,defuv(d,f,t),0,tnt,-1) for d in DIRS})
def col(bid,default=(140,140,140)):
    c=load_blocks().get(bid,{}).get('col')
    return default if not c else ((c>>16)&255,(c>>8)&255,c&255)
def resolve(st):
    bid,pr=parse(st)
    b=load_blocks().get(bid)
    if b:
        full=dict(kv.split('=') for kv in b['d'].split(',')) if b['d'] else {}
        full.update(pr); pr=full
    if bid in INVIS: return []
    n=bid.split(':')[1]
    if bid=='minecraft:water' or bid.endswith('_water') and False:
        lv=int(pr.get('level','0')); h=14.2 if lv==0 else (16 if lv>=8 else max(2,14-1.7*lv))
        return [box((0,0,0),(16,h,16),T.get('minecraft:block/water_still'),WATER,1)]
    if bid=='minecraft:lava':
        lv=int(pr.get('level','0')); h=14.2 if lv==0 else (16 if lv>=8 else max(2,14-1.7*lv)); return [box((0,0,0),(16,h,16),T.get('minecraft:block/lava_still'))]
    E=[]
    if pr.get('waterlogged')=='true' or bid in WATERY: E.append(box((0,0,0),(16,16,16),T.get('minecraft:block/water_still'),WATER,1))
    if bid.startswith('decocraft:'):
        import deco; L=deco.els(T,n)
        if L:
            for f,t,rr,fc in L: E.append(dict(f=f,t=t,rot=rr,m=(0,{'north':0,'east':90,'south':180,'west':270}.get(pr.get('facing','north'),0),0),uvlock=False,kind=0,faces=fc))
            return E
    vs,bs=variant(bid,pr)
    ath=(bs or {}).get('athena:loader') if bs else None
    if ath in('athena:ctm','athena:carpet_ctm') and bs.get('ctm_textures'):
        c=bs['ctm_textures']; key=(bid,'ath')
        if key not in CTMK:
            CTMK[key]=len(CTM); g=lambda k:T.get(nid(c.get(k) or c.get('particle') or c.get('center')))
            CTM.append([g('particle'),g('empty'),g('vertical'),g('horizontal'),g('center')])
        e=box((0,0,0),(16,1 if 'carpet' in ath else 16,16),CTM[CTMK[key]][1]); e['faces']={d:(f[0],f[1],0,f[3],CTMK[key]) for d,f in e['faces'].items()}
        return E+[e]
    if ath=='athena:giant' and bs.get('ctm_textures'):
        c=bs['ctm_textures']; k=sorted((x for x in c if x!='particle'),key=lambda s:int(re.sub(r'\D','',s) or 0)); w=int(bs.get('width',2)); h=int(bs.get('height',2)); key=(bid,'gi')
        if key not in CTMK:
            CTMK[key]=len(CTM); ids=[T.get(nid(c[x])) for x in k[:w*h]]; CTM.append([-w,-h]+ids)
        e=box((0,0,0),(16,16,16),T.get(nid(c.get('particle') or c[k[0]]))); e['faces']={d:(f[0],f[1],0,f[3],CTMK[key]) for d,f in e['faces'].items()}
        return E+[e]
    got=False
    for v in vs or []:
        if not isinstance(v,dict) or 'model' not in v: continue
        el,tx,ex=model(v['model']); fus=ex.get('loader')=='fusion:model'
        rx,ry,rz=int(v.get('x',0)),int(v.get('y',0)),int(v.get('z',0))
        for e in el or []:
            f,t=e['from'],e['to']; fc={}
            for d,q in (e.get('faces') or {}).items():
                if d not in DIRS or not isinstance(q,dict): continue
                tid=tref(tx,q.get('texture','')) 
                if tid is None: continue
                ci=-1; ti=None
                cm=ctm_for(tid,0)
                if cm>=0: ci=cm; ti=CTM[cm][1]
                elif cm<=-2: ti=-2-cm
                if ti is None: ti=T.get(tid)
                uv=q.get('uv') or defuv(d,f,t)
                fc[d]=(ti,tuple(uv),int(q.get('rotation',0)),tint(bid,q.get('tintindex'),tid),ci)
            if not fc: continue
            r=e.get('rotation'); rr=None
            if r:
                o=r.get('origin',[8,8,8])
                if 'axis' in r: rr=('xyz'.index(r['axis']),float(r.get('angle',0)),o,bool(r.get('rescale')))
                elif any(k in r for k in'xyz'):
                    k=max('xyz',key=lambda k:abs(r.get(k,0))); rr=('xyz'.index(k),float(r.get(k,0)),o,bool(r.get('rescale')))
                if rr and rr[1]==0: rr=None
            E.append(dict(f=tuple(f),t=tuple(t),rot=rr,m=(rx,ry,rz),uvlock=bool(v.get('uvlock')),kind=0,faces=fc)); got=True
    if not got:
        # block entities drawn by code: rough boxes in the right colour
        c=col(bid); tx=T.color(c)
        if 'chest' in n: E.append(box((1,0,1),(15,14,15),T.color((150,104,46)) if c==(140,140,140) else tx)); E.append(box((7,7,0),(9,11,16),T.color((190,190,190))))
        elif 'shulker_box' in n: E.append(box((0,0,0),(16,16,16),T.get(f'minecraft:block/{n}') if f'assets/minecraft/textures/block/{n}.png' in IDX else tx))
        elif n.endswith('_bed'): E.append(box((0,3,0),(16,9,16),tx))
        elif 'sign' in n: E.append(box((0,7,7),(16,15,9),tx))
        elif 'banner' in n: E.append(box((1,0,7),(15,16,9),tx))
        elif 'head' in n or 'skull' in n: E.append(box((4,0,4),(12,8,12),tx))
        elif n=='decorated_pot': E.append(box((1,0,1),(15,16,15),T.color((148,84,64))))
        elif n in('end_portal','end_gateway','nether_portal'): E.append(box((0,6,0),(16,12,16),T.color((20,10,40))))
        elif b and b.get('be') : E.append(box((1,0,1),(15,15,15),tx))
        elif b is None or vs is None: E.append(box((3,3,3),(13,13,13),T.color((255,0,255))))
    return E
def light(st):
    bid,pr=parse(st); b=load_blocks().get(bid)
    if not b or not b.get('lmax'): return 0
    full=dict(kv.split('=') for kv in b['d'].split(',')) if b['d'] else {}; full.update(pr); k=','.join(f'{a}={full[a]}' for a in full)
    l=b.get('l',{})
    if k in l: return l[k]
    return 0 if l else b['lmax']
CLIME=None      # (biome number of every cell of 4x4x4 blocks [y,z,x] from local -272/32/-248 on, {number:(grass,leaves,water)})
def climate(vol,states,origin):
    """every plant and every water that takes its colour from the biome gets a state of its own per biome"""
    C,P=CLIME; i=lambda o,n,d,m:np.clip((np.arange(n)+int(o)-d)//4,0,m-1); lab=C[np.ix_(i(origin[1],vol.shape[0],32,C.shape[0]),i(origin[2],vol.shape[1],-248,C.shape[1]),i(origin[0],vol.shape[2],-272,C.shape[2]))]
    out=vol.copy(); states=list(states); R={}
    for n,s in enumerate(list(states)):
        if not any(q and q[3] in(GRASS,FOL,WATER) for e in resolve(s) for q in e['faces'].values()): continue
        m=vol==n
        for l in np.unique(lab[m]):
            if l: R[len(states)]=dict(zip((GRASS,FOL,WATER),P[int(l)])); out[m&(lab==l)]=len(states); states.append(s)
    return out,states,R
def write_scene(path,vol,states,origin):
    """vol: uint16 array [y,z,x]; states: list of state strings (index = id)"""
    els=[]; st=[]; groups={}; virt={}; states=list(states); hue={}
    if CLIME is not None: vol,states,hue=climate(vol,states,origin)
    fl=[i for i,s in enumerate(states) if s.startswith('decocraft:filler')]
    if fl:
        import deco; vol=vol.copy(); src=vol.copy()
        for i in fl:
            p=parse(states[i])[1]; o=[4-int(p.get(k,4)) for k in('dx','dy','dz')]   # this cell seen from the main block
            for y,z,x in np.argwhere(src==i):
                Y,Z,X=y-o[1],z-o[2],x-o[0]
                if 0<=Y<vol.shape[0] and 0<=Z<vol.shape[1] and 0<=X<vol.shape[2] and states[src[Y,Z,X]].startswith('decocraft:'):
                    k=(int(src[Y,Z,X]),tuple(o))
                    if k not in virt: virt[k]=len(states); states.append(states[k[0]])
                    vol[y,z,x]=virt[k]
    back={v:k for k,v in virt.items()}
    for n_,s in enumerate(states):
        E=resolve(s); bid=parse(s)[0]
        if n_ in back: E=deco.shift(E,back[n_][1])
        if n_ in hue: E=[dict(e,faces={d:q and (*q[:3],hue[n_].get(q[3],q[3]),*q[4:]) for d,q in e['faces'].items()}) for e in E]
        g=groups.setdefault(bid,len(groups)); solid=0
        if len(E)==1 and E[0]['rot'] is None and E[0]['f']==(0,0,0) and E[0]['t']==(16,16,16) and len(E[0]['faces'])==6 and E[0]['kind']==0:
            if all((T.img[f[0]][...,3]>=250).all() for f in E[0]['faces'].values()): solid=1
        st.append((len(els),len(E),solid,light(s),g)); els+=E
    with open(path,'wb') as f:
        sy,sz,sx=vol.shape
        f.write(struct.pack('<4siii iii iiii',b'DCB1',sx,sy,sz,*origin,len(st),len(els),len(T.img),len(CTM)))
        for a in st: f.write(struct.pack('<5i',*a))
        for e in els:
            r=e['rot'] or (-1,0,(8,8,8),False); full_=None
            if r[0]==9: full_=r; r=(9,0,(0,0,0),False)
            f.write(struct.pack('<6f i f 3f i 3i i i',*[v/16 for v in e['f']],*[v/16 for v in e['t']],r[0],math.radians(r[1]),*[v/16 for v in r[2]],int(r[3]),*e['m'],int(e['uvlock']),e['kind']))
            if full_: f.write(struct.pack('<9f3f',*full_[1],*[v/16 for v in full_[2]]))
            for d in DIRS:
                q=e['faces'].get(d)
                if q is None: f.write(struct.pack('<i4fi3fi',-1,0,0,0,0,0,1,1,1,-1))
                else: f.write(struct.pack('<i4fi3fi',q[0],*[u/16 for u in q[1]],q[2]//90,*q[3],q[4]))
        for c in CTM: f.write(struct.pack('<i',len(c))); f.write(struct.pack(f'<{len(c)}i',*c))
        for im in T.img: h,w=im.shape[:2]; f.write(struct.pack('<ii',w,h)); f.write(im.tobytes())
        f.write(vol.astype('<u2').tobytes())
