"""logouts.py [DESIGN.npz]: who logged out inside the building area, and does the finished base leave them free to breathe?  PRIVATE: reads the players' files (only reads; the packed copy is removed again).
Prints numbers and local coordinates, never a name."""
import gzip, io, json, struct, sys
import numpy as np
BASE='/tmp/claude-0/s/227496826151/scratchpad/base/'
def nbt(b):
    """a compound of NBT as dict (big endian, as Minecraft writes files)"""
    p=[0]
    def u(f):
        n=struct.calcsize('>'+f); v=struct.unpack_from('>'+f,b,p[0])[0]; p[0]+=n; return v
    def st(): n=u('H'); s=b[p[0]:p[0]+n].decode('utf-8','replace'); p[0]+=n; return s
    def val(t):
        if t in(1,2,3,4,5,6): return u(' bhiqfd'[t])
        if t in(7,11,12): n=u('i'); f={7:'b',11:'i',12:'q'}[t]; v=struct.unpack_from('>%d%s'%(n,f),b,p[0]); p[0]+=n*struct.calcsize(f if f!='q' else '>q'); return list(v)
        if t==8: return st()
        if t==9: q=u('b'); n=u('i'); return [val(q) for _ in range(n)]
        if t==10:
            d={}
            while True:
                q=u('b')
                if q==0: return d
                k=st(); d[k]=val(q)
        raise ValueError(t)
    t=u('b'); st(); return val(t)
if __name__=='__main__':
    P=json.load(open(BASE+'private.json')); OX,OZ=P['ox'],P['oz']
    import panel
    if len(sys.argv)>2: import zipfile; Z=zipfile.ZipFile(sys.argv[2]); F,n={q:Z.read(q) for q in Z.namelist() if not q.endswith('/')},0     # a copy read before
    else: F,n=panel.packed('/world/players',['data'])
    print(len(F),'files in',n,'bytes')
    z=np.load(BASE+(sys.argv[1] if len(sys.argv)>1 else 'full.npz'),allow_pickle=True); V=z['v']; N=[str(q) for q in z['s']]
    seen=inside=0; bad=[]; dim={}
    for k,(name,b) in enumerate(sorted(F.items())):
        if not name.endswith('.dat'): continue
        try: d=nbt(gzip.decompress(b))
        except Exception as e: print('unreadable file',k,type(e).__name__); continue
        seen+=1; me=P['owner'] in name; q=d.get('Pos'); w=d.get('Dimension','minecraft:overworld')
        if not q or w!='minecraft:overworld': continue
        x,y,c=q[0]-OX,q[1],q[2]-OZ
        if not(-272<=x<272 and -248<=c<248): continue
        inside+=1; g=lambda dy: N[V[int(y+dy)-32,int(np.floor(c))+248,int(np.floor(x))+272]] if 32<=y+dy<320 else '-'
        print('player',k,'(the owner)' if me else '','local',round(x,1),round(y,1),round(c,1),'| design: below',g(-.5),'feet',g(.1),'head',g(1.6))
        r=d.get('respawn') or d.get('Respawn') or {}; r=r if isinstance(r,dict) else {}
        if r: print('    respawn point:',{a:(v if a!='pos' else [v[0]-OX,v[1],v[2]-OZ]) for a,v in r.items() if a in('pos','dimension','forced')})
    print(seen,'players read,',inside,'of them logged out over the building area')
