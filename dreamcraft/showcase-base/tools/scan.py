import pickle,json,zipfile,io,collections
idx=pickle.load(open('assets.idx','rb')); Z={}
def rd(n):
    j,ne=idx[n]
    k=(j,ne)
    if k not in Z:
        z=zipfile.ZipFile(j); Z[k]=zipfile.ZipFile(io.BytesIO(z.read(ne))) if ne else z
    return Z[k].read(n)
load=collections.Counter(); keys=collections.Counter(); ex={}
bskeys=collections.Counter(); bsx={}
for n in idx:
    if not n.endswith('.json'): continue
    if '/models/block' in n:
        try: d=json.loads(rd(n).decode('utf-8','replace'),strict=False)
        except Exception as e: load['BAD']+=1; continue
        ns=n.split('/')[1]
        for k in d:
            if k not in('parent','textures','elements','display','ambientocclusion','gui_light','__comment','credit','comment','texture_size','groups'): keys[(ns,k,str(d[k])[:40] if isinstance(d[k],str) else type(d[k]).__name__)]+=1; ex.setdefault((ns,k),n)
        p=d.get('parent','')
    elif '/blockstates/' in n:
        try: d=json.loads(rd(n).decode('utf-8','replace'),strict=False)
        except Exception: continue
        ns=n.split('/')[1]
        for k in d:
            if k not in('variants','multipart'): bskeys[(ns,k,str(d[k])[:60])]+=1; bsx.setdefault((ns,k),n)
print(load); 
for k,v in sorted(keys.items(),key=lambda x:-x[1])[:60]: print(v,k,ex.get(k[:2]))
print('BLOCKSTATE KEYS')
for k,v in sorted(bskeys.items(),key=lambda x:-x[1])[:30]: print(v,k,bsx.get(k[:2]))
m=collections.Counter()
for n in idx:
    if n.endswith('.png.mcmeta') and '/textures/' in n:
        try: d=json.loads(rd(n).decode('utf-8','replace'),strict=False)
        except Exception: continue
        for k in d: m[(n.split('/')[1],k,json.dumps(d[k])[:70] if k!='animation' else '')]+=1
print('MCMETA'); 
for k,v in m.most_common(25): print(v,k)
