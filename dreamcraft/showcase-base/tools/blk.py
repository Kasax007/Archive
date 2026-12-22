"""blk.py WORLD x,y,z [x,y,z ...] : block state (and block entity) at single places of a saved world, local coordinates; reads one chunk per place"""
import sys, json, struct, zlib, gzip, nbtio
P=json.load(open('/tmp/claude-0/s/227496826151/scratchpad/base/private.json')); ox,oz=P['ox'],P['oz']
val=lambda t: t.v if hasattr(t,'v') else t
def text(t):
    t=val(t)
    if isinstance(t,dict): return '{'+','.join(f'{k}:{text(q)}' for k,q in t.items() if k not in('x','y','z'))+'}'
    if isinstance(t,(list,tuple)): return '['+','.join(text(q) for q in t)+']'
    return str(t)
C={}
def chunk(world,cx,cz,kind='region'):
    k=(cx,cz)
    if k in C: return C[k]
    f=f'{world}/dimensions/minecraft/overworld/{kind}/r.{cx>>5}.{cz>>5}.mca'
    with open(f,'rb') as h:
        i=(cx&31)+(cz&31)*32; h.seek(i*4); o=struct.unpack('>I',h.read(4))[0]
        if not o: return None
        h.seek((o>>8)*4096); n,c=struct.unpack('>IB',h.read(5)); q=h.read(n-1)
    r=nbtio.loads(zlib.decompress(q) if c==2 else gzip.decompress(q) if c==1 else q); r=r[1] if isinstance(r,tuple) else r; C[k]=val(r); return C[k]
def state(world,x,y,z):
    X,Z=x+ox,z+oz; c=chunk(world,X>>4,Z>>4)
    if c is None: return 'no chunk',None
    s=None
    for q in val(c['sections']):
        q=val(q)
        if val(q['Y'])==y>>4 and 'block_states' in q: s=val(q['block_states'])
    b='air'
    if s:
        pal=[val(q) for q in val(s['palette'])]; i=(y&15)*256+(Z&15)*16+(X&15); n=0
        if len(pal)>1:
            bits=max(4,(len(pal)-1).bit_length()); per=64//bits; w=val(s['data'])[i//per]&0xffffffffffffffff; n=(w>>(bits*(i%per)))&((1<<bits)-1)
        p=pal[n]; b=p if isinstance(p,str) else None
        if b is None:
            nm=val(p[''] if '' in p else p.get('Name',p.get('id','?'))); pr=p.get('Properties',p.get('properties')); b=nm+('['+','.join(f'{k}={val(v)}' for k,v in val(pr).items())+']' if pr is not None else '')
    be=None
    for q in val(c.get('block_entities',[])):
        q=val(q)
        if (val(q['x']),val(q['y']),val(q['z']))==(X,y,Z): be=text(q)
    return b,be
if __name__=='__main__':
    for a in sys.argv[2:]:
        x,y,z=map(int,a.split(',')); b,be=state(sys.argv[1],x,y,z); print((x,y,z),b,(be or '')[:300])
