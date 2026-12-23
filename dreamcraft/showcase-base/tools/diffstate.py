"""diffstate.py WORLD MODULE… : how much of an addition (out/MODULE.diff.json) stands in a world of the test server (or a path): cells with the new block, with the old one, with something else (local coordinates)"""
import sys, os, json, struct, collections
from lifeeval import load, secs, B, ox, oz
w=sys.argv[1]; W=w if '/' in w else os.path.dirname(B.rstrip('/'))+'/srv/'+w; R=next(p for p in(W+'/dimensions/minecraft/overworld/region',W+'/region') if os.path.isdir(p)); C={}
def chunk(cx,cz):
    if (cx,cz) not in C:
        C.clear() if len(C)>40 else None; f=f'{R}/r.{cx>>5}.{cz>>5}.mca'; C[(cx,cz)]=None
        if os.path.exists(f):
            with open(f,'rb') as h:
                h.seek(((cx&31)+(cz&31)*32)*4); o=struct.unpack('>I',h.read(4))[0]
                if o: h.seek((o>>8)*4096); n,c=struct.unpack('>IB',h.read(5)); C[(cx,cz)]=secs(load(h.read(n-1),c))
    return C[(cx,cz)]
def at(x,y,z):
    X,Z=x+ox,z+oz; s=chunk(X>>4,Z>>4)
    if s is None: return None
    q=s.get(y>>4)
    if not q: return 'minecraft:air'
    pal,idx=q; return pal[0 if idx is None else int(idx[((y&15)<<8)|((Z&15)<<4)|(X&15)])]
base=lambda s:s.split('[')[0]
if __name__=='__main__':
    for m in sys.argv[2:]:
        n=collections.Counter(); odd=[]
        for x,y,z,q,nb,o in sorted(json.load(open(f'{B}out/{m}.diff.json'))['blocks'],key=lambda c:((c[0]+ox)>>4,(c[2]+oz)>>4)):
            h=at(x,y,z); k='no chunk' if h is None else 'new' if base(h)==base(q) else 'old' if base(h)==base(o) or (base(h).endswith('air') and base(o).endswith('air')) else 'other'; n[k]+=1
            if k=='other': odd.append(((x,y,z),h[:50],q[:40],o[:40]))
        print(w,m,dict(n)); [print('   ',*o) for o in odd[:12]]
