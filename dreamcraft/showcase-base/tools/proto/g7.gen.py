"""g7.gen.py: rehearsal with a player on the server: they stand in the tavern while the three additions are placed around them, then look around (out/g7.plan.json, PRIVATE)"""
import json
b='/tmp/claude-0/s/227496826151/scratchpad/base/'; P=json.load(open(b+'private.json')); OX,OZ=P['ox'],P['oz']
tp=lambda x,y,z,yaw,pitch: {'tp':[round(x+OX,2),y,round(z+OZ,2),yaw,pitch],'t':14}
pos=lambda L: [[x+OX,y,z+OZ] for x,y,z in L]
S=[{'c':'gamemode survival @p','t':5},{'rd':8,'t':5},tp(34.5,147.05,154.5,180,5),{'w':40},{'drawn':1},{'w':10},{'shot':'before'},{'c':'say PLAYER READY','t':5},
 {'until':'Starting in 30 seconds','max':240,'name':'the warning arrives'},{'until':'Done - thank you','max':300,'shots':'during','name':'the additions are placed, still connected'},{'w':60},{'drawn':1},{'w':10},{'shot':'after'}]
T=[dict(mod='tavern',steps=S)]
A=json.load(open(b+'out/st1.plan.json')); V={}; last=None
for t in A['tests']:
    for s in t['steps']:
        if 'tp' in s: last=s
        if str(s.get('shot','')).startswith('view_'): V[s['shot'][5:]]=last
# --- one container of every kind is opened (the client itself looks for the aim from up to six standing places)
import sys, math, re, collections
sys.path.insert(0,b); sys.argv=['x']
import numpy as np, tour, walk
d=np.load(b+'d_home.npz',allow_pickle=True); V3=d['v']; SN=[str(q) for q in d['s']]; tour.V,tour.S=V3,SN
tour.AIR=np.array([not q or q.split('[')[0] in('minecraft:air','minecraft:cave_air','minecraft:light') for q in SN]); tour.OCC=np.array([bool(q) and bool(tour.B.get(q.split('[')[0],{}).get('occ')) for q in SN]); walk.init(V3,SN)
D={(x,y,z):(q,nb,o) for x,y,z,q,nb,o in json.load(open(b+'out/d_home.diff.json'))['blocks'] if nb}; N=dict(north=(0,-1),south=(0,1),west=(-1,0),east=(1,0))
def stands(p,front):
    """places around a block where a player can stand and see it; those in front of it and about two blocks away come first"""
    x,y,z=p; c=(x+.5,y+.5,z+.5); L=[]; fx,fz=N.get(front,(0,0))
    for i in range(-6,7):
        for j in range(-6,7):
            cx,cz=x+.5+i*.5,z+.5+j*.5; r=math.hypot(cx-c[0],cz-c[2])
            if not .8<r<3.1: continue
            cells={(math.floor(cx+a),math.floor(cz+e)) for a in(-.3,.3) for e in(-.3,.3)}
            for f in sorted({h for q in cells for h,_,_ in walk.floors(*q,y-3,y+1.2)},reverse=True):
                if all(walk.free(q[0],f,q[1]) for q in cells):
                    eye=(cx,f+1.62,cz)
                    if math.dist(eye,c)<4.2 and tour.sight(eye,c,.7): L.append((-((cx-c[0])*fx+(cz-c[2])*fz)/r*1.5+abs(r-1.9),round(cx+OX,2),round(f+.02,2),round(cz+OZ,2))); break
    L.sort(); out=[]
    for q in L:
        if all(math.hypot(q[1]-o[1],q[3]-o[3])>.9 for o in out): out.append(q)
        if len(out)==6: break
    return [list(q[1:]) for q in out]
def ids(nb): return re.findall(r'\{Slot:\d+b,id:"([^"]+)"',nb)
KIND=collections.defaultdict(list)
for p,(q,nb,o) in D.items():
    if ids(nb): KIND[q.split('[')[0]].append((p,q,nb))
# the lower half of a two-part piece or a different kind may hold the list: only those with a list of their own are opened
KO=[]; nk=0
for k in sorted(KIND):
    if re.search('chiseled|decorated_pot|cutting_board|serving_plate|shelf$',k) and k not in('mcwfurnitures:dark_oak_bookshelf','storagedelight:dark_oak_bookshelf_with_door'): continue
    for p,q,nb in KIND[k][:12]:
        f=re.search(r'facing=(\w+)',q); s=stands(p,f[1] if f else None)
        if not s: continue
        I=ids(nb); KO+=[{'aimat':[p[0]+OX,p[1],p[2]+OZ],'stands':s,'name':f'stand before {k} {p}'},{'use':1,'t':16},{'slots':len(I),'has':sorted(set(I))[:4],'name':f'open {k} {p}'},{'shot':re.sub(r'\W+','_',k)},{'esc':1,'t':5}]; nk+=1; break
    else: print('no place to stand for',k,len(KIND[k]))
print(nk,'kinds to open'); T.append(dict(mod='open',steps=[{'c':'clear @p','t':4},{'c':'gamemode creative @p','t':4},{'rd':6,'t':5}]+KO))
R=[{'hud':False},{'c':'gamemode spectator @p','t':5}]
for nm in('bar','hut','surf','pets_1','pets_2','kitchen','alchemy','candles','sakura'):
    R+=[V[nm],{'w':60},{'drawn':1},{'w':10}]+([{'clientbe':pos([(-201,197,z) for z in range(158,173,2)])}] if nm.startswith('pets') else [])+[{'shot':nm}]
R+=[{'hud':True}]; T.append(dict(mod='look',steps=R))
json.dump(dict(setup=A['setup'],tests=T),open(b+'out/g7.plan.json','w'))
x,z=79+OX,-4+OZ
open(b+'out/g7.srv.txt','w').write(f'''forceload add {x} {z}
@wait 2
setblock {x} 181 {z} minecraft:barrel[facing=east,open=false]
@wait 1
forceload remove {x} {z}
op Dreamer
gamerule advance_time false
weather clear
@until 1500 Dreamer left the game
tick query
save-all flush
@wait 6
'''); print(sum(len(t['steps']) for t in T),'steps')
