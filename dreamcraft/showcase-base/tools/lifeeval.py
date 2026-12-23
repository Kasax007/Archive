"""lifeeval.py A B : compares two copies of the test world (chk/A, chk/B): which blocks changed (local coordinates), and where every creature with the tag dclife is (distance from its home)"""
import sys, os, json, struct, zlib, gzip, math, collections, nbtio
import numpy as np
B='/tmp/claude-0/s/227496826151/scratchpad/base/'; P=json.load(open(B+'private.json')); ox,oz=P['ox'],P['oz']; val=lambda t:t.v if hasattr(t,'v') else t
def chunks(folder):
    for f in sorted(os.listdir(folder)):
        if not f.endswith('.mca'): continue
        rx,rz=map(int,f.split('.')[1:3]); d=open(os.path.join(folder,f),'rb').read()
        if len(d)<8192: continue
        for i in range(1024):
            o=struct.unpack('>I',d[i*4:i*4+4])[0]
            if not o: continue
            p=(o>>8)*4096; n,c=struct.unpack('>IB',d[p:p+5]); q=d[p+5:p+4+n]
            yield (rx*32+i%32,rz*32+i//32),q,c
def load(q,c):
    r=nbtio.loads(zlib.decompress(q) if c==2 else gzip.decompress(q) if c==1 else q); return val(r[1] if isinstance(r,tuple) else r)
def nm(p):
    if isinstance(p,str): return p
    n=val(p[''] if '' in p else p.get('Name',p.get('id','?'))); pr=p.get('Properties',p.get('properties')); return n+('['+','.join(f'{k}={val(v)}' for k,v in sorted(val(pr).items()))+']' if pr is not None else '')
def secs(c):
    out={}
    for q in val(c['sections']):
        q=val(q)
        if 'block_states' not in q: continue
        s=val(q['block_states']); pal=[nm(val(w)) for w in val(s['palette'])]
        if len(pal)==1: out[val(q['Y'])]=(pal,None); continue
        bits=max(4,(len(pal)-1).bit_length()); per=64//bits; a=np.array(val(s['data']),dtype=np.int64).astype(np.uint64)
        idx=((a[:,None]>>(np.arange(per,dtype=np.uint64)*np.uint64(bits)))&np.uint64((1<<bits)-1)).reshape(-1)[:4096].astype(np.int32); out[val(q['Y'])]=(pal,idx)
    return out
if __name__=='__main__':
    a,b=sys.argv[1:3]; A={k:(q,c) for k,q,c in chunks(f'{B}chk/{a}/region')}; ch=[]; n=0
    for k,q,c in chunks(f'{B}chk/{b}/region'):
        if k not in A or A[k][0]==q: continue
        s0,s1=secs(load(*A[k])),secs(load(q,c)); n+=1
        for y in s1:
            if y not in s0: continue
            (p0,i0),(p1,i1)=s0[y],s1[y]
            if p0==p1 and (i0 is None)==(i1 is None) and (i0 is None or np.array_equal(i0,i1)): continue
            i0=np.zeros(4096,int) if i0 is None else i0; i1=np.zeros(4096,int) if i1 is None else i1
            U={v:j for j,v in enumerate(dict.fromkeys(p0+p1))}; m0=np.array([U[v] for v in p0])[i0]; m1=np.array([U[v] for v in p1])[i1]; R=list(U)
            for t in np.nonzero(m0!=m1)[0]:
                t=int(t); ch.append((k[0]*16+(t&15)-ox,y*16+(t>>8),k[1]*16+(t>>4&15)-oz,R[m0[t]],R[m1[t]]))
    print('chunks compared',n,'changed blocks',len(ch)); base=lambda s:s.split('[')[0].replace('minecraft:','')
    same=collections.Counter(base(o) for *_,o,w in ch if base(o)==base(w)); diff=[(x,y,z,o,w) for x,y,z,o,w in ch if base(o)!=base(w)]
    print('only the state changed:',same.most_common(40)); print('another block:',collections.Counter((base(o),base(w)) for *_,o,w in diff).most_common(40))
    json.dump(ch,open(B+f'out/life_{a}_{b}.json','w'))
    # creatures
    D=json.load(open(B+'out/d_life.diff.json'))['ents']; E=[]
    def walk(e,mx=None):
        e=val(e); tags=[val(t) for t in val(e.get('Tags',[]))]
        if 'dclife' in tags: E.append((val(e['id']),[val(p) for p in val(e['Pos'])],val(e.get('Health',0)),e))
        for r in val(e.get('Passengers',[])): walk(r)
    for k,q,c in chunks(f'{B}chk/{b}/entities'):
        for e in val(load(q,c)['Entities']): walk(e)
    print('creatures in the design',len(D),'found',len(E)); w=collections.Counter(d[0] for d in D); g=collections.Counter(e[0] for e in E)
    for t in w:
        if w[t]!=g[t]: print('  !!',t,'planned',w[t],'there',g[t])
    pool=collections.defaultdict(list); far=[]
    for d in D: pool[d[0]].append(d)
    for t,p,h,e in E:
        hp=e.get('home_pos')
        if hp is not None: q=[val(v) for v in val(hp)]; r=val(e.get('home_radius',0)); dist=math.hypot(p[0]-q[0],p[2]-q[2]); dy=p[1]-q[1]
        else:
            o=min(pool[t],key=lambda d:math.hypot(d[1]+ox-p[0],d[3]+oz-p[2])) if pool[t] else None
            if not o: continue
            r=0; dist=math.hypot(o[1]+ox-p[0],o[3]+oz-p[2]); dy=p[1]-o[2]
        far.append((dist-r,t,round(dist,1),r,round(dy,1),(round(p[0]-ox),round(p[1]),round(p[2]-oz)),round(h,1)))
    far.sort(key=lambda q:-max(q[0],abs(q[4]) if q[3]==0 else abs(q[4])-6)); print('farthest (over the radius, kind, distance, radius, dy, place, health):')
    for q in far[:28]: print('  ',round(q[0],1),*q[1:])
