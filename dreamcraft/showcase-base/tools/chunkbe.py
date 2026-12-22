"""chunkbe.py WORLD x0 z0 : lists every block entity saved in the chunk with the local corner x0/z0 (local coordinates only)"""
import sys, collections
a=sys.argv; import importlib; blk=None
sys.argv=['blk.py',a[1]]
src=open('blk.py').read().split("\nfor ")[0]
ns={}; exec(compile(src,'blk','exec'),ns)
val=ns['val']; ox,oz=ns['ox'],ns['oz']; x0,z0=int(a[2]),int(a[3]); c=ns['chunk'](a[1],(x0+ox)>>4,(z0+oz)>>4)
L=[]
for e in val(c['block_entities']):
    e=val(e); L.append((val(e['x'])-ox,val(e['y']),val(e['z'])-oz,val(e['id'])))
print(len(L),'block entities'); print(collections.Counter(q[3] for q in L)); [print(q) for q in sorted(L,key=lambda q:q[3])[:80]]
