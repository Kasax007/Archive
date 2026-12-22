"""Index of every jar's assets (blockstates, models, block textures) of the pack and Minecraft."""
import glob, io, json, os, pickle, sys, zipfile, collections
SP='/tmp/claude-0/s/227496826151/scratchpad/'
def jars():
    v=[p for p in glob.glob('/root/.gradle/caches/fabric-loom/26.3/**/minecraft-client*.jar',recursive=True) if 'sources' not in p]
    L=v[:1]+sorted(glob.glob(SP+'maj/jars173/*.jar'))+sorted(glob.glob(SP+'new1222/jars/*.jar'))+glob.glob('/home/user/Kasax_Raft_Mod/build/libs/raft-3.4.15+26.3.jar')
    return L
def build():
    idx={}; nested=[]
    def add(zf,label):
        for n in zf.namelist():
            if n.startswith('assets/') and ('/blockstates/' in n or '/models/' in n or '/textures/' in n) and not n.endswith('/'):
                idx.setdefault(n,label)
            elif n.startswith('META-INF/jars/') and n.endswith('.jar'): nested.append((label,n))
    for j in jars():
        with zipfile.ZipFile(j) as z: add(z,(j,None))
    for (lab,n) in list(nested):
        try:
            with zipfile.ZipFile(lab[0]) as z, zipfile.ZipFile(io.BytesIO(z.read(n))) as z2: add(z2,(lab[0],n))
        except Exception as e: print('nested',n,e)
    pickle.dump(idx,open(SP+'base/assets.idx','wb')); return idx
if __name__=='__main__':
    idx=build(); c=collections.Counter()
    for n in idx:
        if '/blockstates/' in n: c[n.split('/')[1]]+=1
    print(len(idx),'files,',sum(c.values()),'blockstates in',len(c),'namespaces'); print(c.most_common(80))
