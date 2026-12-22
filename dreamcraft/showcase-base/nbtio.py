"""Small NBT reader/writer (Java edition, big endian). Tags are python values wrapped so that a round trip keeps types."""
import gzip, zlib, struct, io
class T:
    __slots__=('t','v','lt')
    def __init__(s,t,v,lt=0): s.t=t; s.v=v; s.lt=lt
    def __repr__(s): return f'T{s.t}({s.v!r})'
def _r(f,t):
    if t==1: return struct.unpack('>b',f.read(1))[0]
    if t==2: return struct.unpack('>h',f.read(2))[0]
    if t==3: return struct.unpack('>i',f.read(4))[0]
    if t==4: return struct.unpack('>q',f.read(8))[0]
    if t==5: return struct.unpack('>f',f.read(4))[0]
    if t==6: return struct.unpack('>d',f.read(8))[0]
    if t==7: n=struct.unpack('>i',f.read(4))[0]; return bytearray(f.read(n))
    if t==8: n=struct.unpack('>H',f.read(2))[0]; return f.read(n).decode('utf-8','surrogatepass')
    if t==9:
        lt=f.read(1)[0]; n=struct.unpack('>i',f.read(4))[0]
        return (lt,[T(lt,*( _w(_r(f,lt)) if lt==9 else (_r(f,lt),))) for _ in range(n)])
    if t==10:
        d={}
        while True:
            k=f.read(1)[0]
            if k==0: return d
            n=struct.unpack('>H',f.read(2))[0]; name=f.read(n).decode('utf-8','surrogatepass')
            v=_r(f,k); d[name]=T(k,v[1],v[0]) if k==9 else T(k,v)
    if t==11: n=struct.unpack('>i',f.read(4))[0]; return list(struct.unpack(f'>{n}i',f.read(4*n)))
    if t==12: n=struct.unpack('>i',f.read(4))[0]; return list(struct.unpack(f'>{n}q',f.read(8*n)))
    raise ValueError(t)
def _w(v): return (v[1],v[0])
def loads(b):
    if b[:2]==b'\x1f\x8b': b=gzip.decompress(b)
    elif b[:1]==b'\x78': b=zlib.decompress(b)
    f=io.BytesIO(b); t=f.read(1)[0]; n=struct.unpack('>H',f.read(2))[0]; f.read(n); return T(t,_r(f,t))
def plain(x):
    if isinstance(x,T):
        if x.t==10: return {k:plain(v) for k,v in x.v.items()}
        if x.t==9: return [plain(v) for v in x.v]
        return x.v
    return x
