"""export: design (full.npz, full.pkl) against the natural terrain -> boxes -> functions of a data pack"""
import numpy as np, pickle, collections, sys, re, os, json, subprocess, time, shutil
BASE=os.path.dirname(os.path.abspath(__file__)); HX,HZ,Y0=272,248,32
ROCK=re.compile(r'^minecraft:(stone|deepslate\[axis=y\]|tuff|andesite|diorite|granite|calcite|blackstone|basalt\[axis=y\]|smooth_basalt|dirt|coarse_dirt|sandstone|sand|gravel|netherrack|end_stone|cobblestone|cobbled_deepslate|mossy_cobblestone|obsidian|packed_ice|blue_ice|snow_block|gray_concrete)$|^raft:(coral_stone|shell_sand)$|^betterend:(umbralith|violecite)$|^minecraft:[a-z_]*_ore(\[lit=false\])?$|^techreborn:[a-z_]*_ore$|^minecraft:(clay|mud|terracotta|dripstone_block|amethyst_block)$')
def load():
    o=__import__('os').environ.get('BASE_OUT','full'); d=np.load(BASE+'/'+o+'.npz',allow_pickle=True); v=d['v']; s=[str(x) for x in d['s']]
    t=np.load(BASE+'/terrain/'+(__import__('os').environ.get('BASE_TERRAIN') or 'all')+'.npz',allow_pickle=True); ts=[str(x) for x in t['s']]; m={q:i for i,q in enumerate(s)}
    b=np.array([m.get(q,65535) for q in ts],np.uint16)[t['v']]; p=pickle.load(open(BASE+'/'+o+'.pkl','rb')); tb=json.loads(str(t['be'])); tb={tuple(map(int,k.split())):q for k,q in tb.items()}
    return v,s,b,p,tb,t['v'],ts
def blocks():
    B={}
    for l in open(BASE+'/blocks.jsonl'):
        o=json.loads(l); B[o['id']]=o
    return B
def short(st,B):
    """state without default properties and without the minecraft namespace"""
    i=st.split('[')[0]; o=B.get(i); n=i[10:] if i.startswith('minecraft:') else i
    if '[' not in st: return n
    d=dict(kv.split('=') for kv in o['d'].split(',')) if o and o['d'] else {}
    p=[kv for kv in st[:-1].split('[')[1].split(',') if d.get(kv.split('=')[0])!=kv.split('=')[1]]
    return n+('['+','.join(p)+']' if p else '')
def targets(v,s,b,B,BE,tb):
    """what has to be painted; hidden rock may be anything rocky"""
    full=np.array([bool(B.get(q.split('[')[0],{}).get('full')) and bool(B.get(q.split('[')[0],{}).get('occ')) for q in s]); rock=np.array([bool(ROCK.match(q)) for q in s])
    F=full[v]; hid=np.zeros(v.shape,bool); hid[1:-1,1:-1,1:-1]=F[1:-1,1:-1,1:-1]&F[2:,1:-1,1:-1]&F[:-2,1:-1,1:-1]&F[1:-1,2:,1:-1]&F[1:-1,:-2,1:-1]&F[1:-1,1:-1,2:]&F[1:-1,1:-1,:-2]
    hid&=rock[v]; T=np.where(v!=b,v.astype(np.int32),-1); br=np.zeros(65536,bool); br[:len(s)]=rock; wasrock=br[b]
    T[hid&(v!=b)&~wasrock]=-2; T[hid&(v!=b)&wasrock]=-3; T[hid&(v==b)]=-3
    for (x,y,z),n in BE.items():
        if tb.get((x,y,z))!=n: T[y-Y0,z+HZ,x+HX]=v[y-Y0,z+HZ,x+HX]
    return T,rock
if __name__=='__main__':
    t=time.time(); v,s,b,p,tb,_,_=load(); B=blocks(); BE=p['BE']; T,rock=targets(v,s,b,B,BE,tb); n=len(s)
    new={k:q for k,q in BE.items() if tb.get(k)!=q}; print('cells',int((T>=0).sum()),'hidden rock',int((T==-2).sum()),'BE',len(new),round(time.time()-t,1),'s')
    # block entities are placed one by one at the end; their cells must stay out of the boxes
    U=T.copy()
    for (x,y,z) in new: U[y-Y0,z+HZ,x+HX]=n-1+1 if False else U[y-Y0,z+HZ,x+HX]
    c=np.bincount(T[T>=0],minlength=n); rk=np.empty(n,np.int32); rk[np.argsort(-c,kind='stable')]=np.arange(n)
    with open('/dev/shm/box.in','wb') as f: np.array([v.shape[2],v.shape[0],v.shape[1],n],np.int32).tofile(f); T.astype(np.int32).tofile(f); rk.astype(np.int32).tofile(f); rock.astype(np.int32).tofile(f)
    subprocess.run([BASE+'/boxes','/dev/shm/box.in','/dev/shm/box.out'],check=True); a=np.fromfile('/dev/shm/box.out',np.int32); k=a[0]; A=a[1:].reshape(k,7); print('boxes',k,round(time.time()-t,1),'s')
    np.save('/dev/shm/boxes.npy',A); q=[(s[i] if i<n else 'ROCK',int(m)) for i,m in collections.Counter(A[:,0].tolist()).most_common(25)]; print(q)
    L=[]
    for r in A[:]:
        st_=short(s[r[0]],B) if r[0]<n else 'stone'; x0,y0,z0,x1,y1,z1=r[1]-HX,r[2]+Y0,r[3]-HZ,r[4]-HX,r[5]+Y0,r[6]-HZ
        L.append(len(st_)+ (len(f'setblock ~{x0} ~{y0} ~{z0}  strict\n') if (x0,y0,z0)==(x1,y1,z1) else len(f'fill ~{x0} ~{y0} ~{z0} ~{x1} ~{y1} ~{z1}  strict\n')))
    print('MB',round(sum(L)/1e6,2),round(time.time()-t,1),'s')
