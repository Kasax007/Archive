"""scanread.py REGIONFILE: reads the copies made by `function base:scan` (one region file of raft:raftdim) and compares them with the untouched
terrain.  Prints what players have built or dug inside the claim, in local coordinates only."""
import sys, json, struct, zlib, gzip, collections
import numpy as np
import nbtio
from exp import BASE
RX,RZ=15360,15360
def val(t): return t.v if hasattr(t,'v') else t
def chunks(p):
    b=open(p,'rb').read()
    for i in range(1024):
        o=struct.unpack('>I',b[i*4:i*4+4])[0]; s=o>>8
        if not s: continue
        n,c=struct.unpack('>IB',b[s*4096:s*4096+5]); q=b[s*4096+5:s*4096+4+n]
        if c==4: raise SystemExit('lz4 chunk')
        yield i%32,i//32,nbtio.loads(zlib.decompress(q) if c==2 else gzip.decompress(q) if c==1 else q)
def sid(e):
    e=val(e)
    if isinstance(e,str): return e if ':' in e else 'minecraft:'+e
    if '' in e: return sid(e[''])          # lists with strings and compounds: strings are wrapped
    n=val(e.get('id',e.get('Name'))); p=val(e.get('properties',e.get('Properties',{}))) or {}
    n=n if ':' in n else 'minecraft:'+n
    return n+('['+','.join(f'{k}={val(v)}' for k,v in sorted(p.items()))+']' if p else '')
def read(p):
    V=np.zeros((320,512,512),np.uint16); S=['minecraft:air']; M={'minecraft:air':0}; BE={}
    for cx,cz,c in chunks(p):
        c=val(c[1] if isinstance(c,tuple) else c)
        for s in val(c['sections']):
            s=val(s); y=int(val(s['Y']))
            if not 0<=y<20 or 'block_states' not in s: continue
            bs=val(s['block_states']); pal=[sid(e) for e in val(bs['palette'])]; ix=[]
            for q in pal:
                if q not in M: M[q]=len(S); S.append(q)
                ix.append(M[q])
            ix=np.array(ix,np.uint16)
            if 'data' in bs:
                d=np.array(val(bs['data']),np.int64).astype(np.uint64); n=max(4,int(np.ceil(np.log2(len(pal))))); per=64//n
                a=((d[:,None]>>(np.arange(per,dtype=np.uint64)*np.uint64(n)))&np.uint64((1<<n)-1)).reshape(-1)[:4096].astype(np.int64); g=ix[a].reshape(16,16,16)
            else: g=np.full((16,16,16),ix[0],np.uint16)
            V[y*16:y*16+16,cz*16:cz*16+16,cx*16:cx*16+16]=g
        for e in val(c.get('block_entities',[])) or []:
            e=val(e); BE[(int(val(e['x']))-RX,int(val(e['y'])),int(val(e['z']))-RZ)]=val(e['id'])
    return V,S,BE
if __name__=='__main__':
    V,S,BE=read(sys.argv[1]); t=np.load(BASE+'/terrain/all.npz',allow_pickle=True); T,ts=t['v'],[str(q) for q in t['s']]; J=json.load(open(BASE+'/scan.json')); R=collections.Counter(); D=[]; n=0
    norm=lambda q:q.split('[')[0].replace('cave_air','air').replace('void_air','air')
    for b,p in J['C']:
        x0,y0,z0,x1,y1,z1=b; a=V[p[1]:p[1]+y1-y0+1,p[2]-RZ:p[2]-RZ+z1-z0+1,p[0]-RX:p[0]-RX+x1-x0+1]; q=T[y0-32:y1-31,z0+248:z1+249,x0+272:x1+273]; n+=a.size
        A=np.array([norm(s) for s in S],object); Q=np.array([norm(s) for s in ts],object)
        w=A[a]!=Q[q]
        for y,z,x in np.argwhere(w): D.append((x+x0,y+y0,z+z0,S[a[y,z,x]],ts[q[y,z,x]])); R[(Q[q[y,z,x]],A[a[y,z,x]])]+=1
    print('cells compared',n,'different',len(D),'block entities',len(BE)); [print(c,k) for k,c in R.most_common(40)]
    json.dump([[int(d[0]),int(d[1]),int(d[2]),d[3],d[4]] for d in D],open(BASE+'/chk/scan.json','w'))
    if D: L=np.array([d[:3] for d in D]); print('box',L.min(0),L.max(0))
