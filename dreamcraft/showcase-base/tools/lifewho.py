"""lifewho.py COPY ... : which creatures of the design (tag dclife) are missing in the copies chk/COPY, matched by the place they call home (local coordinates)"""
import sys, json, re, collections, math
from lifeeval import chunks, load, val, B, ox, oz
D=json.load(open(B+'out/d_life.diff.json'))['ents']; plan=[]
for t,x,y,z,nb in D:
    m=re.search(r'home_pos:\[I;@X\((-?\d+)\),(-?\d+),@Z\((-?\d+)\)\]',nb); r=re.search(r'home_radius:(\d+)',nb); plan.append((t,x,y,z,tuple(map(int,m.groups())) if m else None,int(r[1]) if r else 0,(re.search(r'CustomName:"([^"]*)"',nb) or ['',''])[1]))
for copy in sys.argv[1:]:
    E=[]
    def walk(e):
        e=val(e)
        if 'dclife' in [val(t) for t in val(e.get('Tags',[]))]: E.append(e)
        for r in val(e.get('Passengers',[])): walk(r)
    for k,q,c in chunks(f'{B}chk/{copy}/entities'):
        for e in val(load(q,c)['Entities']): walk(e)
    got=collections.defaultdict(list)
    for e in E:
        h=e.get('home_pos'); h=[int(val(v)) for v in val(h)] if h is not None else None
        got[(val(e['id']),(h[0]-ox,h[1],h[2]-oz) if h else None)].append([val(v) for v in val(e['Pos'])])
    print(copy,'planned',len(plan),'found',len(E)); miss=[]
    for t,x,y,z,h,r,n in plan:
        L=got.get((t,h),[])
        if not L: miss.append((t,round(x),y,round(z),n,h)); continue
        p=min(L,key=lambda p:math.dist(p,(x+ox,y,z+oz))); L.remove(p)
    for m in miss: print('  missing',*m)
    for (t,h),L in got.items():
        for p in L: print('  extra',t,h,[round(p[0]-ox),round(p[1]),round(p[2]-oz)])
