"""ents.py WORLD: entities of the saved world inside the claim: type counts, lost design entities, items lying around.  Local coordinates only."""
import sys,json,os,struct,zlib,gzip,collections,pickle,nbtio
P=json.load(open('private.json')); ox,oz=P['ox'],P['oz']; D=sys.argv[1]+'/dimensions/minecraft/overworld/entities'
def chunks(p):
    b=open(p,'rb').read()
    if len(b)<8192: return
    for i in range(1024):
        o=struct.unpack('>I',b[i*4:i*4+4])[0]; s=o>>8
        if not s: continue
        n,c=struct.unpack('>IB',b[s*4096:s*4096+5]); q=b[s*4096+5:s*4096+4+n]
        try: yield nbtio.loads(zlib.decompress(q) if c==2 else gzip.decompress(q) if c==1 else q)
        except Exception as e: print('chunk',i,'compression',c,e)
def val(t): return t.v if hasattr(t,'v') else t
E=[]
for f in sorted(os.listdir(D)):
    a=f.split('.'); 
    if len(a)<4: continue
    rx,rz=int(a[1]),int(a[2])
    if not (rx*512<=ox+272 and rx*512+511>=ox-272 and rz*512<=oz+248 and rz*512+511>=oz-248): continue
    for c in chunks(D+'/'+f):
        c=c[1] if isinstance(c,tuple) else c; c=val(c)
        for e in val(c['Entities']):
            d=val(e); pos=[val(q) for q in val(d['Pos'])]; E.append((val(d['id']),pos[0]-ox,pos[1],pos[2]-oz,d))
I=[e for e in E if -272<=e[1]<272 and -248<=e[3]<248]; print(len(I),'entities in the claim')
tag=lambda d:'dcbase' in [val(q) for q in val(d['Tags'])] if 'Tags' in d else False
c=collections.Counter((e[0],tag(e[4])) for e in I); print([(k[0].replace('minecraft:',''),'design' if k[1] else 'other',n) for k,n in c.most_common(60)])
de=pickle.load(open('full.pkl','rb'))['ENT']; w=collections.Counter(q[0] for q in de); have=collections.Counter(e[0] for e in I if tag(e[4])); print('design',dict(w)); print('missing',{k:n-have.get(k,0) for k,n in w.items() if n!=have.get(k,0)})
it=[e for e in I if e[0]=='minecraft:item']; k=collections.Counter(); ex={}
for e in it: s=val(e[4]['Item']); n=val(s['id']); k[n]+=val(s['count']) if 'count' in s else 1; ex.setdefault(n,[]).append(tuple(round(q) for q in e[1:4]))
print('item entities',len(it)); [print('  ',n,i,len(ex[i]),ex[i][:3]) for i,n in k.most_common(40)]

# LOST: design entities without a partner of the same kind close by
B_=collections.defaultdict(list)
for e in I: B_[e[0]].append(e[1:4])
L_=[q for q in de if not any(abs(a-q[1])<1.6 and abs(b-q[2])<1.6 and abs(c-q[3])<1.6 for a,b,c in B_.get(q[0],[])) and not q[0].split(':')[1] in('villager','wandering_trader','chicken','cow','sheep','pig','rabbit','cat','fox','parrot','bee','axolotl')]
for q in L_: print('LOST',q[0],[round(a,1) for a in q[1:4]],q[4][:110].replace('\n',' '))
fb=[e for e in I if e[0]=='minecraft:falling_block']; c=collections.Counter()
for e in fb: c[(int(e[1])//16*16,int(e[2])//16*16,int(e[3])//16*16)]+=1
print('falling blocks',len(fb),c.most_common(12))
sh=collections.Counter()
for q in de:
    if q[0] not in('minecraft:text_display','minecraft:item_display','minecraft:block_display'): continue
    C=[tuple(round(a-b,2) for a,b in zip(p,q[1:4])) for p in B_.get(q[0],[]) if abs(p[0]-q[1])<.9 and abs(p[1]-q[2])<.05 and abs(p[2]-q[3])<.9]
    if len(C)==1: sh[C[0]]+=1
print('shift of the displays against the design',sh.most_common(5))
