"""ct1.gen.py : asks the test server for every kind of block in the base that might hold something: is it a container, how many slots, which data?  (writes proto/ct1.txt, PRIVATE)"""
import numpy as np, pickle, json, collections, re
b='/tmp/claude-0/s/227496826151/scratchpad/base/'; P=json.load(open(b+'private.json')); ox,oz=P['ox'],P['oz']
z=np.load(b+'d_home.npz',allow_pickle=True); s=[str(q) for q in z['s']]; v=z['v']; BE=set(pickle.load(open(b+'live.pkl','rb'))['BE'])
for m in('d_bounce','d_life','d_home'):
    for x,y,zz,q,nb,old in json.load(open(b+f'out/{m}.diff.json'))['blocks']:
        if nb: BE.add((x,y,zz))
PAT=re.compile(r'chest|barrel|crate|basket|shelf|lectern|portrait|pot$|cabinet|drawer|jar|pedestal|display|case$|dispenser|dropper|smoker|toy_box|bowl|plate$|tray|keg|cooler|fridge|refrigerator|cutting_board|vase|mailbox|bin$|closet|wardrobe|nightstand|desk|cupboard|dresser|brewing_stand|jukebox|backpack|sack|counter|sink|stove|oven|locker|safe|pouch|amphora|urn|stocking|present|fireplace|campfire|hive|composter|bath|cauldron')
NO=re.compile(r'brick|concrete|pressure_plate|stoneworks|trim|controller|cracked|netherrack|lootr:|plates$|rusted|vector_plate|seeds_bag|frame')
C=collections.OrderedDict()
ids=[i for i,q in enumerate(s) if PAT.search(q.split('[')[0]) and not NO.search(q.split('[')[0])]
for y,zz,x in np.argwhere(np.isin(v,ids)):
    p=(int(x)-272,int(y)+32,int(zz)-248); n=s[v[y,zz,x]].split('[')[0]
    if p in BE: continue
    if -92<p[0]<-67 and -52<p[2]<-29: continue        # the owner's own little island
    C.setdefault(n,[]).append(p)
print(len(C),'kinds',sum(len(q) for q in C.values()),'blocks'); L=[]; ch=set()
for n,q in C.items(): x,y,zz=q[len(q)//2]; ch.add(((x+ox)>>4,(zz+oz)>>4))
L+=['gamerule max_command_forks 100000']+[f'forceload add {a*16} {c*16}' for a,c in sorted(ch)]+['@wait 12']
for n,q in C.items():
    x,y,zz=q[len(q)//2]; w=f'{x+ox} {y} {zz+oz}'
    L+=[f'say KIND {n}',f'item replace block {w} container.0 with minecraft:stick 3']+[f'item replace block {w} container.{k} with minecraft:stick 3' for k in(1,2,4,5,8,14,17,26,53)]+[f'data get block {w}','@wait 0.05']
L+=['say ALL KINDS ASKED','@until 60 ALL KINDS ASKED','@wait 2']
open(b+'proto/ct1.txt','w').write('\n'.join(L)+'\n'); json.dump(C,open(b+'out/ct1.kinds.json','w')); print(len(L),'lines',len(ch),'chunks')
