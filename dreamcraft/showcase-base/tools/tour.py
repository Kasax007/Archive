"""tour.py NAME: writes the plan for a walk through the base with the real game client (PRIVATE: world coordinates, only in out/) and the
script for the local server.  Cameras: chosen views of every district and, by greedy cover, the views that show the most signs."""
import json, math, pickle, re, sys
import numpy as np
BASE='/tmp/claude-0/s/227496826151/scratchpad/base/'; P=json.load(open(BASE+'private.json')); OX,OZ=P['ox'],P['oz']
d=np.load(BASE+'full.npz',allow_pickle=True); V=d['v']; S=[str(q) for q in d['s']]; F=pickle.load(open(BASE+'full.pkl','rb')); E=F['ENT']; BE=F['BE']
B={}
for l in open(BASE+'blocks.jsonl'): q=json.loads(l); B[q['id']]=q
AIR=np.array([not q or q.split('[')[0] in('minecraft:air','minecraft:cave_air','minecraft:light') for q in S]); OCC=np.array([bool(q) and bool(B.get(q.split('[')[0],{}).get('occ')) for q in S])
def at(A,x,y,z):
    x,y,z=math.floor(x)+272,math.floor(y)-32,math.floor(z)+248
    return bool(A[V[y,z,x]]) if 0<=x<544 and 0<=y<288 and 0<=z<496 else True
def free(x,y,z): return at(AIR,x,y,z)
def sight(a,b,skip=.35):
    L=math.dist(a,b); n=max(2,int(L/.2))
    for k in range(1,n):
        t=k/n
        if L*(1-t)<skip: break
        if at(OCC,*(a[i]+(b[i]-a[i])*t for i in range(3))): return False
    return True
def look(c,t):
    dx,dy,dz=(t[i]-c[i] for i in range(3)); return round(math.degrees(math.atan2(-dx,dz)),1),round(-math.degrees(math.atan2(dy,math.hypot(dx,dz))),1)
def tp(c,yp): return {'tp':[round(c[0]+OX,2),round(c[1]-1.62,2),round(c[2]+OZ,2),*yp],'t':12}
def signs(limit):
    T=[]
    for e in E:
        if e[0]!='minecraft:text_display': continue
        yaw=float(re.search(r'Rotation:\[(-?[\d.]+)f',e[4])[1]); s=float(re.search(r'scale:\[([\d.]+)f',e[4])[1]); T.append((e[1],e[2]+.1*s,e[3],yaw,s,re.search(r'text:"([^"]*)"',e[4])[1]))
    C=[]
    for x,y,z,yaw,s,t in T:
        n=(-math.sin(math.radians(yaw)),math.cos(math.radians(yaw)))
        for r in(1.8,2.6,3.6,5,7,10,14):
            if r>max(2.7,19*s): continue
            for dy in(0,-.6,-1.4):
                c=(x+n[0]*r,y+dy,z+n[1]*r)
                if free(*c) and sight(c,(x,y,z)): C.append((c,look(c,(x,y,z)))); break
    A=np.array([q[:5] for q in T],float); see=[]
    for c,(yaw,pit) in C:
        D=A[:,:3]-np.array(c); L=np.sqrt((D**2).sum(1)); w=np.degrees(np.arctan2(-D[:,0],D[:,2])); dw=(w-yaw+180)%360-180; p=-np.degrees(np.arctan2(D[:,1],np.hypot(D[:,0],D[:,2])))-pit
        nx,nz=-np.sin(np.radians(A[:,3])),np.cos(np.radians(A[:,3])); face=-(D[:,0]*nx+D[:,2]*nz)/np.maximum(L,.1)
        ok=(L<=np.maximum(2.7,19*A[:,4]))&(abs(dw)<46)&(abs(p)<30)&(face>.35); see.append({int(j) for j in np.nonzero(ok)[0] if sight(c,tuple(A[j,:3]))})
    left=set(range(len(T))); out=[]
    while left and len(out)<limit:
        k=max(range(len(C)),key=lambda i:len(see[i]&left)); g=see[k]&left
        if not g: break
        out.append((C[k],len(g),T[min(g)][5])); left-=g
    print('signs',len(T),'views',len(out),'not shown',len(left),[T[j][5] for j in sorted(left)][:12]); return out
VIEWS=json.load(open(BASE+'views.json'))
def near(c):
    if free(*c): return c
    for r in range(1,7):
        for q in sorted(((dx,dy,dz) for dx in range(-r,r+1) for dy in range(-r,r+1) for dz in range(-r,r+1) if max(abs(dx),abs(dy),abs(dz))==r),key=lambda q:sum(a*a for a in q)):
            if free(c[0]+q[0],c[1]+q[1],c[2]+q[2]): return (c[0]+q[0],c[1]+q[1],c[2]+q[2])
    return c
def views(names=None):
    L=[{'hud':False},{'c':'gamemode spectator @p','t':5}]; last=None
    for n,c,t,rd in VIEWS:
        if names and n not in names: continue
        c=near([q+.5 for q in c]); 
        if rd!=last: L.append({'rd':rd,'t':5}); last=rd
        L+=[tp(c,look(c,[q+.5 for q in t])),{'w':20},{'drawn':1},{'w':6},{'shot':n}]
    return L
if __name__=='__main__':
    name=sys.argv[1]; limit=int(sys.argv[2]) if len(sys.argv)>2 else 40; L=views(sys.argv[3].split(',') if len(sys.argv)>3 else None); L.append({'rd':6,'t':5})
    for k,(c,n,t) in enumerate(signs(limit)): L+=[tp(*c),{'w':16},{'drawn':1},{'w':4},{'shot':'sign%02d'%k}]
    plan=dict(setup=['time set 5000','weather clear','gamerule advance_time false','gamerule advance_weather false'],tests=[dict(mod='tour',steps=L)])
    json.dump(plan,open(BASE+f'out/{name}.plan.json','w')); print('steps',len(L),'pictures',sum('shot' in q for q in L))
    open(BASE+f'out/{name}.srv.txt','w').write('op Dreamer\n@until 1500 Dreamer joined the game\n@until 3000 Dreamer left the game\ntick query\nsave-all flush\n@wait 6\n')
