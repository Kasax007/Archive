"""DecoCraft's furniture for the previewer: reads its Blockbench models (front = north, turned like vanilla blocks)"""
import json, os, io, math
import numpy as np
from PIL import Image
R='/tmp/claude-0/s/227496826151/scratchpad/base/deco/assets/decocraft/'
DEF={}; _C={}
def defs():
    if not DEF:
        for f in('items.json','beds.json','lighting.json','decobenches.json','vehicles.json'):
            for m in json.load(open(R+f)).get('models',[]):
                if 'model' in m: DEF[m.get('decoref') or m['name'].lower().replace(' ','_')]=m
    return DEF
def tex(T,n):
    p=R+f'textures/block/{n}.png'
    if not os.path.exists(p): return T.color((200,120,200))
    im=Image.open(p).convert('RGBA'); w,h=im.size
    return T.add('decocraft:'+n,im)
def rmat(r):
    """x first, then y, then z"""
    a,b,c=[math.radians(q) for q in r]; X=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]); Y=np.array([[math.cos(b),0,math.sin(b)],[0,1,0],[-math.sin(b),0,math.cos(b)]]); Z=np.array([[math.cos(c),-math.sin(c),0],[math.sin(c),math.cos(c),0],[0,0,1]]); return Z@Y@X
def els(T,name):
    """list of (from, to, rot, faces) in block space 0..16"""
    if name in _C: return _C[name]
    m=defs().get(name); out=[]
    if m is None: _C[name]=None; return None
    d=json.load(open(R+f"models/bbmodel/{m['model']}.bbmodel")); mat=m['material']; mat=[mat] if isinstance(mat,str) else mat; mat=[q if isinstance(q,str) else (q.get('texture') or q.get('id') or '') for q in mat]
    tx=d.get('textures',[]); res=d.get('resolution',{'width':16,'height':16}); par={}
    GR={g['uuid']:g for g in d.get('groups',[]) if isinstance(g,dict) and 'uuid' in g}   # since Blockbench 5 the groups live in their own list
    def walk(o,rot):
        for q in o:
            if isinstance(q,dict):
                q=dict(q,**{k:v for k,v in GR.get(q.get('uuid'),{}).items() if k!='children'}); r=q.get('rotation'); walk(q.get('children',[]),rot+[(r,q.get('origin') or [0,0,0])] if r and any(abs(v)>1e-3 for v in r) else rot)
            else: par[q]=rot
    walk(d.get('outliner',[]),[])
    used=sorted({int(q['texture']) for e in d['elements'] for q in (e.get('faces') or {}).values() if q.get('texture') is not None}); slot={u:mat[min(i,len(mat)-1)] for i,u in enumerate(used)}
    for e in d['elements']:
        if e.get('type','cube')!='cube' or 'from' not in e: continue
        i=e.get('inflate',0) or 0; f=[a-i for a in e['from']]; t=[a+i for a in e['to']]; f=[f[0]+8,f[1],f[2]+8]; t=[t[0]+8,t[1],t[2]+8]; fc={}
        for s,q in (e.get('faces') or {}).items():
            k=q.get('texture')
            if k is None: continue
            k=int(k); t_=tx[k] if k<len(tx) else {}; w=t_.get('uv_width') or res['width']; h=t_.get('uv_height') or res['height']; u=q['uv']
            fc[s]=(tex(T,slot[k]),(u[0]/w*16,u[1]/h*16,u[2]/w*16,u[3]/h*16),int(q.get('rotation',0)),(1,1,1),-1)
        r=e.get('rotation'); L=([(r,e.get('origin',[0,0,0]))] if r and any(r) else [])+par.get(e.get('uuid'),[])[::-1]; rr=None
        if L:
            M=np.eye(3); t0=np.zeros(3)
            for r,o in L: o=np.array([o[0]+8,o[1],o[2]+8],float); Q=rmat(r); M=Q@M; t0=Q@(t0-o)+o
            rr=(9,[float(q) for q in M.reshape(-1)],[float(q) for q in t0])
        if fc: out.append((tuple(f),tuple(t),rr,fc))
    _C[name]=out; return out
def size(name):
    """bounding box in blocks (front = north)"""
    class D:
        def add(s,*a): return 0
        def color(s,*a): return 0
    o=els(D(),name); _C.pop(name,None)
    if not o: return None
    P=[]
    for f,t,rr,_ in o:
        for c in range(8):
            v=np.array([t[i] if c>>i&1 else f[i] for i in range(3)],float); P.append(np.array(rr[1]).reshape(3,3)@v+np.array(rr[2]) if rr else v)
    P=np.array(P)/16; return [float(q) for q in P.min(0)]+[float(q) for q in P.max(0)]

TURN={'north':0,'east':90,'south':180,'west':270}
def turned(name,f):
    """bounding box in the world directions for a piece whose front looks to f"""
    b=size(name); a=math.radians(TURN[f]); c,s_=round(math.cos(a)),round(math.sin(a)); P=[]
    for x in(b[0],b[3]):
        for z in(b[2],b[5]): X,Z=x-.5,z-.5; P.append((c*X-s_*Z+.5,s_*X+c*Z+.5))
    return [min(q[0] for q in P),b[1],min(q[1] for q in P),max(q[0] for q in P),b[4],max(q[1] for q in P)]
def cells(name,f):
    """cells next to the block that the game fills with 'decocraft:filler'"""
    b=turned(name,f); R=[]
    for i in range(3):
        m=min(.25,b[i+3]-b[i]); e=1e-9 if m<.25 else 0; R.append(range(max(math.floor(b[i]+m-e),-4),min(math.ceil(b[i+3]-m+e)-1,4)+1))
    return [(x,y,z) for x in R[0] for y in R[1] for z in R[2] if (x,y,z)!=(0,0,0)]
def shift(E,off):
    """the same elements seen from the cell off (blocks) next to it"""
    o=[]; c=np.array([8.,8.,8.])
    for e in E:
        a=math.radians(e['m'][1]); C,S_=round(math.cos(a)),round(math.sin(a)); M=np.array([[C,0,-S_],[0,1,0],[S_,0,C]],float); r=e['rot']
        if r is None: R0,t0=np.eye(3),np.zeros(3)
        elif r[0]==9: R0,t0=np.array(r[1]).reshape(3,3),np.array(r[2])
        else: continue
        q=M@R0; t=M@(t0-c)+c-16*np.array(off,float); o.append(dict(e,m=(0,0,0),rot=(9,[float(v) for v in q.reshape(-1)],[float(v) for v in t])))
    return o
