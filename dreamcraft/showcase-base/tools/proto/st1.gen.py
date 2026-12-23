"""st1.gen.py NAME: test of the filled containers with the real client on a fresh copy of the base: opens one of every kind, takes a book out of a shelf, reads a lectern, takes pictures
(writes out/NAME.plan.json and out/NAME.srv.txt, PRIVATE: world coordinates).  The three packs are placed first, all contents are read back at the end (evaluation: be1eval.py out/NAME-s.log)"""
import json, math, re, sys, collections
sys.path.insert(0,'/tmp/claude-0/s/227496826151/scratchpad/base'); NAME=sys.argv[1]; sys.argv=['x']
import numpy as np, tour, walk
from tour import BASE, OX, OZ, look
d=np.load(BASE+'d_home.npz',allow_pickle=True); V=d['v']; S=[str(q) for q in d['s']]; tour.V,tour.S=V,S
tour.AIR=np.array([not q or q.split('[')[0] in('minecraft:air','minecraft:cave_air','minecraft:light') for q in S]); tour.OCC=np.array([bool(q) and bool(tour.B.get(q.split('[')[0],{}).get('occ')) for q in S]); walk.init(V,S)
D={(x,y,z):(q,nb,o) for x,y,z,q,nb,o in json.load(open(BASE+'out/d_home.diff.json'))['blocks'] if nb}; N=dict(north=(0,-1),south=(0,1),west=(-1,0),east=(1,0)); T=[]
def tpf(c,yp,t=12): return {'tp':[round(c[0]+OX,2),round(c[1],2),round(c[2]+OZ,2),*yp],'t':t}
def stand(t,front,aim=(0,0,0),R=(1.5,2,2.5,3,1.2)):
    x,y,z=t; dx,dz=N[front]; tc=(x+.5+dx*.45+aim[0],y+.5+aim[1],z+.5+dz*.45+aim[2])
    for r in R:
        for s in (0,.5,-.5,1,-1,1.5,-1.5):
            cx,cz=x+.5+dx*(r+.5)+s*abs(dz),z+.5+dz*(r+.5)+s*abs(dx); cells={(math.floor(cx+a),math.floor(cz+b)) for a in(-.3,.3) for b in(-.3,.3)}
            for f in sorted({h for c in cells for h,_,_ in walk.floors(*c,y-4,y+1.5)},reverse=True):
                if all(walk.free(c[0],f,c[1]) for c in cells):
                    eye=(cx,f+1.62,cz)
                    if math.dist(eye,tc)<max(4.3,max(R)+1.5) and tour.sight(eye,tc,.6): return (cx,f+.02,cz),look(eye,tc)
def bl(p): return f'{p[0]+OX} {p[1]} {p[2]+OZ}'
def chk(cmd,nm,exp='passed'): return dict(c=cmd,expect=exp,name=nm,t=4)
def ids(nb): return re.findall(r'\{Slot:\d+b,id:"([^"]+)"',nb)
kinds=collections.defaultdict(list)
for p,(q,nb,o) in D.items(): kinds[q.split('[')[0]].append(p)
WANT='''barrel chest cobblefurnies:dark_oak_cabinet cobblefurnies:spruce_nightstand cookingforblockheads:white_fridge cookingforblockheads:white_counter cookingforblockheads:white_cabinet cookingforblockheads:fruit_basket
 decocraft:closet_4_white decocraft:closet_7_white decocraft:closet_6_spruce decocraft:bottom_cabinet_1_white decocraft:mailbox_light_blue decocraft:bathroom_counter_white ecologics:azalea_cabinet farmersdelight:cooking_pot farmersdelight:dark_oak_cabinet
 graveyard:black_urn mcwfurnitures:spruce_wardrobe mcwfurnitures:spruce_drawer_counter mcwfurnitures:dark_oak_bookshelf mcwfurnitures:warped_triple_drawer brewing_stand raft:treasure_chest raft:wooden_crate raft:wicker_basket
 storagedelight:dark_oak_drawer_with_books storagedelight:dark_oak_bookshelf_with_door storagedelight:dark_oak_cabinet_with_glass_doors storagedelight:dark_oak_drawer tamacraft:toy_box tamacraft:treat_dispenser'''.split()
steps=[{'c':'clear @p','t':4},{'c':'gamemode creative @p','t':4}]
for k in WANT:
    k=k if ':' in k else 'minecraft:'+k; ok=0
    for p in kinds[k]:
        q=next((s for f in N for s in [stand(p,f)] if s),None)
        if not q: continue
        I=ids(D[p][1]); steps+=[tpf(*q),{'w':10},{'use':1,'t':16},{'slots':len(I),'has':sorted(set(I))[:4],'name':f'{k} {p}'},{'shot':re.sub(r'\W+','_',k)},{'esc':1,'t':5}]; ok=1; break
    if not ok: print('no place to stand for',k,kinds[k][:3])
T.append(dict(mod='open',steps=steps)); steps=[]
# a book out of a shelf: slot = column + 3*row, seen from the front
def slot(f,s): c=(.1875,.53125,.84375)[s%3]-.5; y=.25 if s<3 else -.25; return dict(south=(c,y,0),north=(-c,y,0),west=(0,y,c),east=(0,y,-c))[f]
n=0
for p in kinds['minecraft:chiseled_bookshelf']:
    q,nb,o=D[p]; f=re.search(r'facing=(\w+)',q)[1]; I=dict((int(a),b) for a,b in re.findall(r'\{Slot:(\d+)b,id:"([^"]+)"',nb)); s=next((i for i,b in I.items() if b==('minecraft:book','minecraft:written_book','minecraft:enchanted_book')[n]),None)
    a=stand(p,f,slot(f,s)) if s is not None else None
    if not a: continue
    steps+=[{'c':'clear @p','t':4},tpf(*a),{'w':10},{'shot':f'shelf_{n}'},{'use':1,'t':10},chk(f'execute if items entity @p container.* {I[s]}',f'a click on slot {s} of the shelf {p} gives {I[s]}'),chk(f'execute unless items block {bl(p)} container.{s} *',f'the slot is empty afterwards {p}'),{'shot':f'shelf_{n}_after'}]; n+=1
    if n==3: break
print('shelves',n); T.append(dict(mod='shelf',steps=steps)); steps=[]
for p in [(82,195,-49),(-68,176,187),(50,136,6)]:
    a=next((s for f in N for s in [stand(p,f,(0,.3,0))] if s),None)
    if a: steps+=[tpf(*a),{'w':10},{'use':1,'t':20},{'screen':'Lectern|Book','name':f'the lectern {p} opens its book'},{'shot':'lectern_%d'%p[0]},{'esc':1,'t':5}]
    else: print('no place at lectern',p)
steps+=[chk('execute if entity @e[tag=dclife]','creatures',r'Count: 15\d'),chk('execute if entity @e[tag=dchome]','furniture entities',r'Count: 64'),chk('execute if entity @e[tag=dcbounce]','bay entities',r'Count: 69')]
T.append(dict(mod='read',steps=steps)); json.dump(dict(setup=['time set 5000','weather clear','gamerule advance_time false','gamerule advance_weather false','gamemode creative @p'],tests=T),open(BASE+f'out/{NAME}.plan.json','w'))
# what it looks like: the HUD is off, so these show no coordinates
steps=[{'hud':False},{'c':'gamemode spectator @p','t':5},{'rd':6,'t':5}]
for nm,p,f,aim in [('bar',(-182,66,-116),'north',(0,.8,0)),('hut',(-189,64,-184),'east',(0,0,0)),('surf',(-166,68,-216),'south',(0,.6,0)),('pets_1',(-201,197,160),'east',(0,-.6,1)),('pets_2',(-201,197,168),'east',(0,-.6,1)),('kitchen',(31,167,-24),'north',(0,0,0)),('tavern',(32,148,148),'south',(0,.2,0)),
  ('sakura',(-225,171,2),'north',(0,0,0)),('sakura2',(-225,171,2),'west',(0,0,0)),('control',(60,136,6),'north',(0,0,0)),('control2',(60,136,6),'south',(0,0,0)),('alchemy',(84,167,-59),'south',(0,0,0)),('tree',(-161,222,61),'west',(0,0,0)),('float',(-149,63,-151),'west',(0,0,0)),('plate',(-181,67,-120),'south',(0,0,0)),('plate2',(-181,67,-120),'north',(0,0,0)),('cove_board',(-107,61,-128),'north',(0,0,0)),('candles',(76,178,-219),'south',(0,.6,0))]:
    a=stand(p,f,aim,(3,3.5,2.5,2,1.5)) or next((q for g in N for q in [stand(p,g,(0,.2,0),(3,2.5,2,1.5,1.2))] if q),None)
    if a: steps+=[tpf(*a),{'w':25},{'drawn':1},{'w':8},{'shot':'view_'+nm}]
    else: print('no place to look at',nm)
steps+=[{'hud':True},{'c':'gamemode creative @p','t':4}]; T.insert(2,dict(mod='view',steps=steps)); json.dump(dict(setup=['time set 5000','weather clear','gamerule advance_time false','gamerule advance_weather false','gamemode creative @p'],tests=T),open(BASE+f'out/{NAME}.plan.json','w'))
# --- the server's part
import pickle
Q={p:nb for p,(q,nb,o) in D.items() if re.search(r'id:"[a-z_]+:[a-z_0-9/]+"|species|food',nb) and not q.startswith('decocraft:')}; DC={p:nb for p,(q,nb,o) in D.items() if q.startswith('decocraft:')}
L=['op Dreamer','gamerule advance_time false','weather clear']
for n,t in(('bounce',700),('life',400),('home',700)): L+=[f'function {n}:go','@wait 1',f'tick sprint {t}','@until 60 Sprint completed']
L+=['data get storage bounce:v say','data get storage life:v say','data get storage home:v say','data get storage home:v bad','data get storage home:v empty','tick query']
L+=['@until 3000 Dreamer left the game']+['gamerule max_command_forks 100000']+[f'forceload add {a*16} {c*16}' for a,c in sorted({((x+OX)>>4,(z+OZ)>>4) for x,y,z in D})]+['@wait 12']
for i,((x,y,z),nb) in enumerate(Q.items()): L+=[f'say BE {x},{y},{z}',f'data get block {x+OX} {y} {z+OZ}']+(['@wait 0.05'] if i%12==11 else [])
n=0
for p,nb in DC.items():
    for s,i in re.findall(r'\{Slot:(\d+)b,id:"([^"]+)"',nb): n+=1; L+=[f'execute unless items block {bl(p)} container.{s} {i} run say DECO MISSING {p} {s} {i}']+(['@wait 0.05'] if n%20==19 else [])
L+=[f'say DECO asked {n}','say ALL ASKED','@until 60 ALL ASKED','save-all flush','@wait 8']; open(BASE+f'out/{NAME}.srv.txt','w').write('\n'.join(L)+'\n'); json.dump({f'{x},{y},{z}':v for (x,y,z),v in Q.items()},open(BASE+f'out/{NAME}.want.json','w'))
print(len(Q),'blocks to read back,',len(DC),'DecoCraft pieces with',n,'stacks; client steps',sum(len(t['steps']) for t in T))
