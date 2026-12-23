"""near.py COPY x,y,z,r ... : which creatures are near a place in the copy chk/COPY (local coordinates; type, tag dclife or not, position, health, air)"""
import sys, collections, math
from lifeeval import chunks, load, val, B, ox, oz
copy=sys.argv[1]; Q=[tuple(map(float,a.split(','))) for a in sys.argv[2:]]; E=[]
def walk(e):
    e=val(e); E.append(e)
    for r in val(e.get('Passengers',[])): walk(r)
for k,q,c in chunks(f'{B}chk/{copy}/entities'):
    for e in val(load(q,c)['Entities']): walk(e)
print(copy,'entities in all',len(E))
for x,y,z,r in Q:
    print('---',x,y,z,r); C=collections.defaultdict(list)
    for e in E:
        p=[val(v) for v in val(e['Pos'])]; p=(p[0]-ox,p[1],p[2]-oz)
        if math.dist(p,(x,y,z))<=r: C[(val(e['id']),'dclife' in [val(t) for t in val(e.get('Tags',[]))])].append((round(p[0]),round(p[1]),round(p[2]),val(e.get('Health',0)),val(e.get('Air',0))))
    for k,v in sorted(C.items()): print(' ',*k,len(v),v[:4])
