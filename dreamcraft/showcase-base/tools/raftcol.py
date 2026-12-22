import sys, struct, zlib, gzip, nbtio
val=lambda t: t.v if hasattr(t,'v') else t
def chunk(f,cx,cz):
    with open(f,'rb') as h:
        i=(cx&31)+(cz&31)*32; h.seek(i*4); o=struct.unpack('>I',h.read(4))[0]
        if not o: return None
        h.seek((o>>8)*4096); n,c=struct.unpack('>IB',h.read(5)); q=h.read(n-1)
    r=nbtio.loads(zlib.decompress(q) if c==2 else gzip.decompress(q) if c==1 else q); r=r[1] if isinstance(r,tuple) else r; return val(r)
D=sys.argv[1]+'/dimensions/raft/raftdim/region/'
def col(X,Z):
    c=chunk(D+f'r.{X>>9}.{Z>>9}.mca',X>>4,Z>>4)
    if c is None: return None
    out={}
    for q in val(c['sections']):
        q=val(q); Y=val(q['Y'])
        if 'block_states' not in q: continue
        s=val(q['block_states']); pal=[val(p) for p in val(s['palette'])]
        for y in range(16):
            i=y*256+(Z&15)*16+(X&15); n=0
            if len(pal)>1:
                bits=max(4,(len(pal)-1).bit_length()); per=64//bits; w=val(s['data'])[i//per]&0xffffffffffffffff; n=(w>>(bits*(i%per)))&((1<<bits)-1)
            p=pal[n]; nm=p if isinstance(p,str) else val(p[''] if '' in p else p.get('Name',p.get('id','?'))); pr=None if isinstance(p,str) else p.get('Properties',p.get('properties'))
            out[Y*16+y]=nm+('' if pr is None else '['+','.join(f'{k}={val(v)}' for k,v in val(pr).items())+']')
    return out,val(c.get('Status','?'))
R=15360
for X,Z in((R-20,R+20),(R-40,R+60),(R+130,R+20),(R+200,R+100)):
    r=col(X,Z)
    if not r: print(X-R,Z-R,'no chunk'); continue
    o,s=r; run=[]; 
    for y in sorted(o):
        if not run or run[-1][0]!=o[y]: run.append([o[y],y,y])
        else: run[-1][2]=y
    print(X-R,Z-R,s,[tuple(q) for q in run if q[2]>=30][:12])
