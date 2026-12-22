"""ticksaved.py WORLD [N]: the block and fluid ticks a saved world still has waiting, per chunk and kind of block (local chunk numbers).
A chunk that is loaded but does not tick keeps them; a list that grows without end fills the memory of the server."""
import collections, json, os, re, struct, sys, zlib, gzip
SP='/tmp/claude-0/s/227496826151/scratchpad/'; W=sys.argv[1]; N=int(sys.argv[2]) if len(sys.argv)>2 else 12
P=json.load(open(SP+'base/private.json')); OX,OZ=P['ox'],P['oz']; CX0,CZ0=(OX-272)//16,(OZ-248)//16
def chunks(p):
    b=open(p,'rb').read()
    if len(b)<8192: return
    for i in range(1024):
        o=struct.unpack('>I',b[i*4:i*4+4])[0]; off,n=o>>8,o&255
        if not off: continue
        q=off*4096; l,c=struct.unpack('>IB',b[q:q+5]); d=b[q+5:q+4+l]
        try: yield i,(zlib.decompress(d) if c==2 else gzip.decompress(d) if c==1 else d if c==3 else lz4(d))
        except Exception as e: print('unreadable',i,c,type(e).__name__)
tot=collections.Counter(); per=collections.Counter(); kinds=collections.defaultdict(collections.Counter); same=collections.Counter()
R=SP+f'srv/{W}/dimensions/minecraft/overworld/region/' if '/' not in W else W
for f in sorted(os.listdir(R)):
    m=re.match(r'r\.(-?\d+)\.(-?\d+)\.mca$',f)
    if not m: continue
    for i,d in chunks(R+f):
        cx,cz=int(m[1])*32+i%32-CX0,int(m[2])*32+i//32-CZ0
        for k in(b'block_ticks',b'fluid_ticks'):
            q=d.find(b'\x09\x00\x0b'+k)
            if q<0: continue
            q+=14; t,n=struct.unpack('>BI',d[q:q+5]); q+=5
            if not n: continue
            tot[k.decode()]+=n; per[cx,cz]+=n; got=0
            for h in re.finditer(rb'\x08\x00\x01i\x00(.)',d[q:q+n*90],re.S):
                e=q+h.end(); s=d[e:e+h[1][0]].decode('latin1'); kinds[k.decode()][s]+=1; same[cx,cz,s]+=1; got+=1
                if got>=n: break
print(W,dict(tot),'chunks',len(per))
for k in kinds: print(k,kinds[k].most_common(N))
print('largest chunks (local numbers)',per.most_common(N)); print('largest lists',same.most_common(N))
