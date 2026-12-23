"""g8.gen.py: everything in the base that answers a player: residents, pets, the experience bank, an open closet, cables dressed as other blocks (out/g8.plan.json and out/g8.srv.txt, PRIVATE)"""
import json, math, re, sys, collections, pickle
b='/tmp/claude-0/s/227496826151/scratchpad/base/'; sys.path.insert(0,b); sys.argv=['x']
import numpy as np, tour, walk
P=json.load(open(b+'private.json')); OX,OZ=P['ox'],P['oz']
d=np.load(b+'d_home.npz',allow_pickle=True); V=d['v']; S=[str(q) for q in d['s']]; tour.V,tour.S=V,S
tour.AIR=np.array([not q or q.split('[')[0] in('minecraft:air','minecraft:cave_air','minecraft:light') for q in S]); tour.OCC=np.array([bool(q) and bool(tour.B.get(q.split('[')[0],{}).get('occ')) for q in S]); walk.init(V,S)
def stands(p):
    x,y,z=p; c=(x+.5,y+.5,z+.5); L=[]
    for i in range(-6,7):
        for j in range(-6,7):
            cx,cz=x+.5+i*.5,z+.5+j*.5; r=math.hypot(cx-c[0],cz-c[2])
            if not .8<r<3.1: continue
            cells={(math.floor(cx+a),math.floor(cz+e)) for a in(-.3,.3) for e in(-.3,.3)}
            for f in sorted({h for q in cells for h,_,_ in walk.floors(*q,y-3,y+1.2)},reverse=True):
                if all(walk.free(q[0],f,q[1]) for q in cells):
                    eye=(cx,f+1.62,cz)
                    if math.dist(eye,c)<4.2 and tour.sight(eye,c,.7): L.append((abs(r-1.9),round(cx+OX,2),round(f+.02,2),round(cz+OZ,2))); break
    L.sort(); out=[]
    for q in L:
        if all(math.hypot(q[1]-o[1],q[3]-o[3])>.9 for o in out): out.append(q)
        if len(out)==6: break
    return [list(q[1:]) for q in out]
E=json.load(open(b+'out/d_life.diff.json'))['ents']; T=[]
def at(e): return {'tp':[round(e[1]+OX,2),round(e[2]+.1,2),round(e[3]+OZ,2)],'t':40}
def who(e): m=re.search(r'CustomName:"([^"]*)"|text:"([^"]*)"',e[4]); return m and (m[1] or m[2])
c=lambda cmd,exp,nm: dict(c=cmd,expect=exp,name=nm,t=4)
st=[{'c':'clear @p','t':4},{'c':'gamemode creative @p','t':4},{'rd':6,'t':5}]
for e in E:
    if e[0]=='minecraft:villager': n=who(e); st+=[at(e),{'meet':n,'name':'walk up to '+n},{'use':1,'t':20},{'screen':'Merchant','name':n+' trades'},{'shot':re.sub(r'\W+','_',n)},{'esc':1,'t':5}]
T.append(dict(mod='traders',steps=st)); st=[]
for t,n in(('raft:teo','Teo'),('raft:keeper_fenn','Keeper Fenn'),('raft:old_tamo','Old Tamo')):
    e=next(q for q in E if q[0]==t); st+=[at(e),{'meet':n,'name':'walk up to '+n},{'use':1,'t':25},{'screen':'NpcDialog','name':n+' talks'},{'shot':re.sub(r'\W+','_',n)},{'esc':1,'t':8}]
T.append(dict(mod='tales',steps=st)); st=[]
for e in E:
    if 'Owner' not in e[4]: continue
    n=who(e); sel=f'@e[name="{n}",limit=1,sort=nearest]'
    st+=[at(e),c(f'data modify entity {sel} Owner set from entity @p UUID','Modified',f'{n}: the test player becomes the owner'),{'meet':n,'name':'walk up to '+n},{'use':1,'t':10},c(f'data get entity {sel} Sitting','0b',f'{n} gets up after a click'),{'w':20},{'meet':n,'name':f'walk up to {n} again'},{'use':1,'t':10},c(f'data get entity {sel} Sitting','1b',f'{n} sits down after another click')]
T.append(dict(mod='pets',steps=st)); st=[]
# the experience bank: the drain lies on the giant storage
x,y,z=246,153,171; fl=lambda: {'c':f'data get block {x+OX} {y-1} {z+OZ}','t':4}
st+=[{'c':'gamemode survival @p','t':4},fl(),{'c':'experience set @p 30 levels','t':4},{'tp':[x+.5+OX,y+1.2,z+.5+OZ,0,40],'t':80},c('experience query @p levels',r'has ([0-9]|1[0-9]|2[0-9]) experience levels','the drain takes levels'),fl(),{'shot':'bank'},
     {'tp':[x+.5+OX,y-2+.1,z+4.5+OZ,180,0],'t':20},{'c':'experience set @p 30 levels','t':60},c('experience query @p levels','has 30 experience levels','beside the drain nothing is taken'),{'c':'experience set @p 0 levels','t':4},{'c':'gamemode creative @p','t':4}]
T.append(dict(mod='bank',steps=st))
p=(-138,178,-38); st=[{'aimat':[p[0]+OX,p[1],p[2]+OZ],'stands':stands(p),'name':'stand before the open closet'},{'use':1,'t':16},{'shot':'closet_closed'},{'use':1,'t':16},{'slots':8,'has':['minecraft:leather','minecraft:string'],'name':'the second click opens it with its contents'},{'shot':'closet_open'},{'esc':1,'t':5}]
F=pickle.load(open(b+'live.pkl','rb'))['FRAMED']; K=collections.defaultdict(list)
for q,v in F.items(): K[re.search(r'id:"([^"]+)"',v)[1]].append(q)
k=0
for m,L in sorted(K.items(),key=lambda t:-len(t[1])):
    for q in L[:60]:
        s=stands(q)
        if s: st+=[{'aimat':[q[0]+OX,q[1],q[2]+OZ],'stands':s,'name':f'a cable dressed as {m} {q}'},{'drawn':1},{'w':6},{'shot':'cable_'+re.sub(r'\W+','_',m)}]; k+=1; break
    if k==6: break
T.append(dict(mod='things',steps=st))
json.dump(dict(setup=['time set 5000','weather clear','gamerule advance_time false','gamerule advance_weather false','gamemode creative @p'],tests=T),open(b+'out/g8.plan.json','w'))
open(b+'out/g8.srv.txt','w').write('op Dreamer\n@until 3000 Dreamer left the game\nsave-all flush\n@wait 5\n')
print({t['mod']:len(t['steps']) for t in T},'kinds of dressed cables:',len(K))
