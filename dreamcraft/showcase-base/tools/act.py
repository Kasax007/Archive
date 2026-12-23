"""act.py NAME: writes the plan for trying out the base with the real game client: portals, flight, sleeping halls, storage terminals, elevators,
villagers, machines' screens (PRIVATE: world coordinates, only in out/).  Used with duo.sh, on the local server only."""
import json, math, os, pickle, re, sys
from tour import BASE, OX, OZ, V, S, E, BE, free, sight, look
import walk; walk.init(V,S)
name=sys.argv[1]; T=[]
OPP=dict(north='south',south='north',east='west',west='east'); D=dict(north=(0,-1),south=(0,1),west=(-1,0),east=(1,0))
def st(x,y,z): return S[V[y-32,z+248,x+272]]
def bl(x,y,z): return f'{x+OX} {y} {z+OZ}'
def tpf(c,yp,t=12): return {'tp':[round(c[0]+OX,2),round(c[1],2),round(c[2]+OZ,2),*yp],'t':t}              # feet
def stand(t,front,lo=1.4,hi=3.6,aim=(0,0,0)):
    """a place in front of block t (its front side) from where a player on the floor sees it; the floor's real height counts (petals are no floor, a mat is a bit higher)"""
    x,y,z=t; dx,dz=D[front]; tc=(x+.5+dx*.45+aim[0],y+.5+aim[1],z+.5+dz*.45+aim[2])
    for r in (2,2.5,1.5,3,3.5):
        for s in (0,.5,-.5,1,-1):
            cx,cz=x+.5+dx*(r+.5)+s*abs(dz),z+.5+dz*(r+.5)+s*abs(dx)
            cells={(math.floor(cx+a),math.floor(cz+b)) for a in(-.3,.3) for b in(-.3,.3)}
            for f in sorted({h for c in cells for h,_,_ in walk.floors(*c,y-4,y+1.5)},reverse=True):
                if all(walk.free(c[0],f,c[1]) for c in cells):
                    eye=(cx,f+1.62,cz)
                    if math.dist(eye,tc)<4.3 and sight(eye,tc,.6): return (cx,f+.02,cz),look(eye,tc)
    return None
def chk(pos,state,nm,yes=True): return {'c':f'execute if block {bl(*pos)} {state}','expect':'passed','name':nm,'t':4,**({} if yes else {'not':True})}
def add(mod,*steps): T.append(dict(mod=mod,steps=list(steps)))
HOME=(60.5,160,34.5)
def spot(nm,pos,front,want,shot=True,wait=16,extra=(),aim=(0,0,0)):
    q=stand(pos,front,aim=aim)
    if not q: print('no place to stand for',nm,pos,front); return []
    return [tpf(q[0],q[1]),{'w':8},{'use':1,'t':wait},{'screen':want,'name':nm},*extra,*([{'shot':re.sub(r'\W+','_',nm.lower())}] if shot else []),{'esc':1,'t':4}]
def pull(t,front,aim):
    q=stand(t,front,aim=aim)
    if not q: print('cannot reach the lever',t); return []
    return [tpf(q[0],q[1]),{'w':8},{'use':1,'t':10}]
# --- the halls sleep while nobody is there (first, so nobody has been near them)
LAMP='minecraft:redstone_lamp[lit=%s]'
add('halls',tpf(HOME,(0,0)),{'w':80},chk((143,150,173),LAMP%'false','teal hall sleeps while nobody is there'),chk((218,145,17),LAMP%'false','steelworks sleeps while nobody is there'),
    chk((152,152,168),'techreborn:industrial_grinder[active=true]','grinder rests',False),
    tpf((144.5,151,171.5),(180,10)),{'w':60},chk((143,150,173),LAMP%'true','teal hall wakes up'),{'w':200},{'shot':'hall_awake'},
    chk((152,152,168),'techreborn:industrial_grinder[active=true]','grinder runs'),chk((147,152,168),'techreborn:industrial_sawmill[active=true]','sawmill runs'),
    chk((137,154,166),'techreborn:vacuum_freezer[active=true]','vacuum freezer runs'),chk((142,151,168),'techreborn:distillation_tower[active=true]','distillation tower runs'),
    chk((139,152,180),'techreborn:matter_fabricator[active=true]','matter fabricator runs'),
    chk((151,152,180),'techreborn:industrial_electrolyzer[active=true]','electrolyzer waits for its lever',False),chk((145,152,180),'techreborn:industrial_centrifuge[active=true]','centrifuge waits for its lever',False),
    *pull((151,153,179),'north',(0,0,.8)),chk((151,153,180),LAMP%'true','lever switches the lamp on'),{'w':260},chk((151,152,180),'techreborn:industrial_electrolyzer[active=true]','electrolyzer runs with the lever'),{'shot':'electrolyzer_on'},
    *pull((151,153,179),'north',(0,0,.8)),chk((151,153,180),LAMP%'false','lever switches it off again'),
    tpf((208.5,143,18.5),(-90,0)),{'w':60},chk((218,145,17),LAMP%'true','steelworks wakes up'),{'w':200},chk((213,145,18),'techreborn:industrial_blast_furnace[active=true]','blast furnace runs'),{'shot':'steel_awake'},
    chk((143,150,173),LAMP%'false','teal hall sleeps again'))
# --- portals
steps=[tpf(HOME,(0,0)),{'w':300}]       # first from the court, so that the isles behind the portals are really asleep
for k,v in sorted(BE.items(),key=lambda q:(not(40<=q[0][0]<=80 and 25<=q[0][2]<=60),q[0])):
    if 'matter_transmitter' not in st(*k): continue
    m=re.search(r'pos:\[I;<<(-?\d+),(-?\d+),(-?\d+)>>\]',str(v)); a=tuple(int(q) for q in m.groups()); nm=re.search(r'name:"Portal: ([^"]*)"',str(v))[1]
    steps+=[tpf((k[0]+.5,k[1]+1,k[2]+.5),(0,0),4),{'w':45},{'dist':[a[0]+OX+.5,a[2]+OZ+.5,0,2.2],'y':[a[1]+.4,a[1]+2.2],'name':f'portal {k} to {nm} {a}'}]
add('portals',*steps)
# --- flight and the like near every environmental controller
steps=[{'c':'gamemode survival @p','t':5}]; far=(0.5,300,-60.5)
FLY=[tuple(int(t) for t in q.split(',')) for q in os.environ.get('FLY','').split()]     # only these controllers
for k in sorted(k for k in BE if 'environmental_controller' in st(*k) and (not FLY or k in FLY)):
    q=next(((k[0]+.5+dx,y,k[2]+.5+dz) for r in range(1,9) for dx in range(-r,r+1) for dz in range(-r,r+1) for y in range(k[1]+2,k[1]-3,-1) if max(abs(dx),abs(dz))==r and free(k[0]+.5+dx,y,k[2]+.5+dz) and free(k[0]+.5+dx,y+1,k[2]+.5+dz) and not free(k[0]+.5+dx,y-1,k[2]+.5+dz)),None)
    if not q: print('no place near controller',k); continue
    steps+=[tpf(q,(0,0)),{'w':230},{'c':'data get entity @p abilities.mayfly','expect':'1b','name':f'flight at {k}','t':5}]
steps+=[{'c':'effect clear @p','t':3},{'c':'gamemode creative @p','t':5}]
add('flight',*steps)
# --- elevators: up with jump, down with sneak
cols={}
for i,s in enumerate(S):
    if s.startswith('elevatorid:'):
        import numpy as np
        for a,b,c in np.argwhere(V==i): cols.setdefault((int(c)-272,int(b)-248,s.split('[')[0]),[]).append(int(a)+32)
steps=[]
for (x,z,s),ys in sorted(cols.items()):
    ys=sorted(ys)
    if len(ys)<2: print('single elevator',s,x,ys,z); continue
    steps.append(tpf((x+.5,ys[0]+1,z+.5),(0,0)))
    for y in ys[1:]: steps+=[{'w':6},{'holdjump':3,'t':14},{'dist':[x+OX+.5,z+OZ+.5,0,1.2],'y':[y+.9,y+2.4],'name':f'{s[11:]} {x},{z} up to {y}'}]
    steps+=[{'w':10},{'sneak':4},{'w':10},{'dist':[x+OX+.5,z+OZ+.5,0,1.2],'y':[ys[-2]+.9,ys[-2]+2.4],'name':f'{s[11:]} {x},{z} down to {ys[-2]}'}]
add('elevators',*steps)
# --- the outdoor plants of the tech isle
def val_(p,path): return {'c':f'data get block {bl(*p)} {path}','t':4}
cnt=[((234,151,173),'Drawers[0].Count'),((236,151,173),'Drawers[0].Count'),((219,155,173),'Drawers[0].Count'),((221,153,173),'fluid'),((232,153,173),'fluid'),((220,151,178),'Drawers[0].Count'),((217,151,181),'Drawers[0].Count'),((220,151,184),'Drawers[0].Count'),((226,151,181),'inventory'),((244,151,178),'energy'),((165,151,197) if 0 else (166,151,197),'Drawers[0].Count')]
q=stand((209,153,131),'south',aim=(0,0,-.5))
add('plants',tpf((209.5,151,136.2),(180,-8)),{'w':90},chk((209,153,130),'techreborn:nuclear_reactor[active=true]','reactor starts when somebody walks in'),val_((209,153,130),'Heat'),val_((209,153,130),'EuPerTick'),{'shot':'reactor'},
    *([tpf((209.5,151,136.2),(180,-8)),{'w':8},{'use':1,'t':16},{'screen':'reborncore|techreborn','name':'reactor opens through the gap'},{'shot':'reactor_screen'},{'esc':1,'t':4}] if q else [{'c':'say no place to stand for the reactor','t':1}]),
    tpf((221.5,151,143.5),(-90,0)),{'w':60},chk((235,152,141),'techreborn:lamp_incandescent[active=true]','lamp behind the Tech Reborn transformers'),chk((235,152,145),'energizedpower:powered_lamp[level=15]','lamp behind the Energized Power transformers'),{'shot':'substation'},
    tpf((227.5,154,186.5),(180,25)),{'w':20},*[val_(*c) for c in cnt],{'w':300},{'shot':'belts'},*[val_(*c) for c in cnt],
    tpf((221.5,151,133.5),(0,0)),{'w':10},{'holdjump':3,'t':16},{'dist':[221.5+OX,133.5+OZ,0,1.2],'y':[168.9,170.6],'name':'mast lift up'},{'w':10},{'sneak':4},{'w':14},{'dist':[221.5+OX,133.5+OZ,0,1.2],'y':[150.9,152.6],'name':'mast lift down'},
    tpf((214.5,151,195.5),(180,-20)),{'w':20},*[{'c':f'data get entity @e[type=armor_stand,limit=1,x={214+OX},y=150,z={190+OZ},dx=1,dy=90,dz=1] Pos[1]','t':22} for _ in range(8)],{'shot':'launch_pad'})
# --- every storage terminal shows the whole storage
HAS=['minecraft:cobblestone','minecraft:iron_ingot','techreborn:steel_ingot','minecraft:nether_wart','minecraft:wheat','minecraft:cod','minecraft:chorus_fruit','minecraft:bone','techreborn:deuterium_cell' if 0 else 'minecraft:gunpowder']
steps=[]; n=0
for i,s in enumerate(S):
    m=re.match(r'toms_storage:(storage|crafting)_terminal\[facing=(\w+)',s)
    if not m: continue
    import numpy as np
    for a,b,c in np.argwhere(V==i):
        p=(int(c)-272,int(a)+32,int(b)-248); n+=1
        steps+=spot(f'{m[1]} terminal {p}',p,OPP[m[2]],'com.tom.storagemod',n in(1,3,9,14),30,[{'terminal':60,'has':HAS,'name':f'{m[1]} terminal {p} shows the storage'}])
add('storage',*steps)
# --- the wireless terminal, linked at Beacon Hill, used on the beach
q=stand((133,161,-46),'south')
if q: add('wireless',{'c':'clear @p','t':3},{'c':'give @p toms_storage:adv_wireless_terminal','t':8},tpf(q[0],(q[1][0],20)),{'w':10},{'sneakuse':1,'t':10},tpf((-126.5,67,-165.5),(0,-30)),{'w':20},{'use':1,'t':30},{'screen':'com.tom.storagemod','name':'wireless terminal opens on the beach'},
        {'terminal':60,'has':HAS,'name':'wireless terminal shows the storage'},{'shot':'wireless'},{'esc':1,'t':5},
        {'c':'execute in raft:raftdim run tp @p 0.5 150 0.5','t':120},{'c':'data get entity @p Dimension','expect':'raft:raftdim','name':'now in the Endless Sea'},{'use':1,'t':30},{'screen':'com.tom.storagemod','name':'wireless terminal opens in another dimension'},
        {'terminal':60,'has':HAS,'name':'wireless terminal shows the storage there as well'},{'shot':'wireless_far'},{'esc':1,'t':5},{'c':'execute in minecraft:overworld run tp @p '+' '.join(str(q) for q in (HOME[0]+OX,HOME[1],HOME[2]+OZ)),'t':60},{'c':'clear @p','t':3})
# --- villagers trade
steps=[]
for x,z,yaw in((-111.5,-206.5,180),(-91.5,-200.5,180)):
    steps+=[tpf((x,173,z),(yaw,10)),{'w':20},{'c':'execute as @p at @s rotated ~ 0 run tp @e[type=minecraft:villager,sort=nearest,limit=1] ^ ^ ^2','t':3},{'use':1,'t':20},{'screen':'MerchantScreen','name':f'villager near {x},{z} trades'},{'shot':'trade_%d'%abs(int(x))},{'esc':1,'t':5}]
steps+=[tpf((-93.5,173,-164.5),(-90,10)),{'w':20},{'c':'execute as @p at @s rotated ~ 0 run tp @e[type=minecraft:villager,limit=1,sort=nearest,nbt={VillagerData:{profession:"energizedpower:electrician"}}] ^ ^ ^2','t':20},{'shot':'electrician'},{'use':1,'t':20},{'screen':'MerchantScreen','name':'electrician trades'},{'shot':'trade_electrician'},{'esc':1,'t':5}]
add('villagers',*steps)
# --- screens of the working blocks
G=[]
for nm,pos,front,want,*aim in(('fusion reactor',(186,156,165),'south','reborncore|techreborn',(0,.5,-.45)),('lapotronic storage',(60,136,30),'south','reborncore|techreborn'),('industrial grinder',(152,152,168),'south','reborncore|techreborn'),('blast furnace',(213,145,18),'west','reborncore|techreborn'),
        ('deuterium centrifuge',(145,152,180),'north','reborncore|techreborn'),('energized sawmill',(183,153,199),'east','jddev0'),('crafter',(230,153,152),'south','rftools'),('drawer controller',(37,143,-30),'east','null|storagedrawers'),
        ('market',(-98,173,-196),'north','farmingforblockheads'),('cooking table',(35,166,-24),'north','cookingforblockheads'),('waystone',(55,167,-35),'south','waystones'),('research table',(-152,53,-141),'north','raft'),('beacon',(133,164,-52),'south','Beacon')):
    q=spot(nm,pos,front,want,True,20,aim=aim[0] if aim else (0,0,0))
    if nm=='waystone' and q: q[2:2]=[{'use':1,'t':30},{'esc':1,'t':6}]      # the first click only discovers it
    G+=q
add('screens',*G)
# --- night: do monsters appear in the districts?  Counted by the helper mod of the local server
SITES=[('court',(60.5,160,34.5)),('works',(62.5,135,30.5)),('deep',(60.5,119,14.5)),('forge',(189.5,143,10.5)),('tech',(168.5,151,180.5)),('grid',(226.5,151,150.5)),('farm',(60.5,147,150.5)),('village',(-98.5,173,-186.5)),('villa',(-140.5,173,-40.5)),('sakura',(-205.5,170,-10.5)),('beach',(-126.5,67,-160.5)),('end',(195.5,201,-131.5)),('winter',(60.5,177,-160.5)),('wizard',(-46.5,188,76.5)),('hallow',(-46.5,174,184.5)),('wild',(-180.5,195,170.5))]
q=[{'c':'gamemode creative @p','t':2},{'c':'gamerule spawn_monsters','t':2},{'c':'time set 18000','t':4},{'c':'difficulty hard','t':2}]
for nm,c in SITES: q+=[tpf(c,(0,0)),{'w':420},{'c':f'dcbase mobs {OX} {OZ}','t':6}]
add('night',*q,{'c':'time set 5000','t':4},{'c':'difficulty normal','t':2})
# --- the portals to other worlds
add('worlds',{'c':'gamemode creative @p','t':4},{'hud':True},tpf((-150.5,68,-208.5),(0,0),4),{'w':160},{'c':'data get entity @p Dimension','expect':'raft:raftdim','name':'raft portal leads to the Endless Sea'},{'shot':'endless_sea'},
    {'c':'execute in minecraft:overworld run tp @p '+' '.join(str(q) for q in (HOME[0]+OX,HOME[1],HOME[2]+OZ)),'t':60},tpf((60.5,120,-4.5),(0,0),4),{'w':200},{'c':'data get entity @p Dimension','expect':'mining_world','name':'mining portal leads to the mining dimension'},{'shot':'mining_world'},
    {'c':'execute in minecraft:overworld run tp @p '+' '.join(str(q) for q in (HOME[0]+OX,HOME[1],HOME[2]+OZ)),'t':60})
# --- the newest pieces: every page of the guide book, the altar with its shadow chest
def places(rx):
    import numpy as np
    return [((int(c)-272,int(a)+32,int(b)-248),s) for i,s in enumerate(S) if re.match(rx,s) for a,b,c in np.argwhere(V==i)]
G=spot('guide book',(60,160,24),'south','Lectern|Book',False,20,[q for k in range(20) for q in({'w':3},{'shot':'guide_%02d'%k},{'key':267,'t':5})])
G+=spot('guide book at the waypoint',(-83,171,4),'north','Lectern|Book',True,20)
for p,s in places('adventurez:shadow_chest'): G+=spot('shadow chest',p,'west','Container|Chest',True,20)+[chk(p,'adventurez:shadow_chest','shadow chest stays while something is in it')]
for p,s in places('adventurez:chiseled_polished_blackstone_holder'): G+=[chk(p,'adventurez:chiseled_polished_blackstone_holder{Items:[{id:"adventurez:gilded_blackstone_shard"}]}',f'holder {p} keeps its shard')]
G+=[{'c':'execute if entity @e[type=adventurez:blackstone_golem]','expect':'passed','name':'no golem wakes in the overworld','not':True,'t':4}]
for p,s in places('lootr:trophy'): G+=[chk(p,'lootr:trophy','trophy stands')]
for p,s in places('chalk:white_glow'): G+=[chk(p,'chalk:white_glow_chalk_mark','chalk arrow')]
add('extras',*G)
# --- the furnished rooms of the ships, the pagoda and the mill (rooms.json: name, camera, target)
R=[{'hud':False},{'c':'gamemode spectator @p','t':5},{'rd':6,'t':5}]
for n,c,t in json.load(open(BASE+os.environ.get('ROOMS','rooms.json'))):
    yaw,pit=look(c,t); R+=[{'c':'time set 18000' if n.startswith('n_') else 'time set 5000','t':3},{'tp':[round(c[0]+OX,2),round(c[1]-1.62,2),round(c[2]+OZ,2),yaw,pit],'t':12},{'w':16},{'drawn':1},{'w':4},{'shot':'room_'+n}]
add('rooms',*R,{'c':'time set 5000','t':3},{'hud':True},{'c':'gamemode creative @p','t':4},{'rd':8,'t':5})
if __name__=='__main__':
    import os
    if os.environ.get('ONLY'): T=[q for q in T if q['mod'] in os.environ['ONLY'].split(',')]
    last=None       # after a long jump the client first has to receive and draw the surroundings
    for t in T:
        if t['mod'] in('worlds','night','halls','flight','elevators'): last=None; continue
        n=[]
        for i,q in enumerate(t['steps']):
            n.append(q)
            if 'tp' in q:
                far=last is None or math.dist(q['tp'][:3],last)>40; last=q['tp'][:3]
                if far and not any('drawn' in r for r in t['steps'][i+1:i+3]): n+=[{'w':12},{'drawn':1},{'w':6}]
        t['steps']=n
    P=dict(setup=['time set 5000','weather clear','gamerule advance_time false','gamerule advance_weather false','gamemode creative @p'],tests=T)
    if len(sys.argv)>2: tour=json.load(open(BASE+f'out/{sys.argv[2]}.plan.json')); P['tests']=tour['tests']+[dict(mod='between',steps=[{'c':'gamemode creative @p','t':4},{'hud':True},{'rd':8,'t':10}])]+T
    json.dump(P,open(BASE+f'out/{name}.plan.json','w'))
    open(BASE+f'out/{name}.srv.txt','w').write('op Dreamer\n@until 1500 Dreamer joined the game\n@until 3400 Dreamer left the game\ntick query\nsave-all flush\n@wait 6\n')
    ticks=sum(q.get('t',10)+q.get('w',0) for t in T for q in t['steps']); print('tests',len(T),'steps',sum(len(t['steps']) for t in T),'about',ticks//20,'s of game time')
