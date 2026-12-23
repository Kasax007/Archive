"""addpack.py NAME OUTDIR: turns out/NAME.diff.json (design/addon.py) into a data pack that builds the addition: function NAME:go (functions only).
PRIVATE: contains world coordinates, never commit OUTDIR.  The chunks are kept loaded while it builds; chunks that were forced before stay forced.
Progress: `data get storage NAME:v say`.  GUARD=1: a cell is only changed while the block of the plan (`old`) still stands there, so that nothing somebody has built meanwhile gets lost."""
import sys, os, json, re, shutil, collections
name,out=sys.argv[1:3]; BASE=os.path.dirname(os.path.abspath(__file__)); P=json.load(open(BASE+'/private.json')); ox,oz=P['ox'],P['oz']; D=json.load(open(f'{BASE}/out/{name}.diff.json')); NS=name.replace('d_','')
W=lambda x,y,z:f'{x+ox} {y} {z+oz}'
def world(nb):
    """@X(n) and @Z(n) in the data of a creature become world coordinates, @OWNER@ the owner of the claim"""
    nb=re.sub(r'@([XZ])\(([-0-9.]+)\)',lambda m:f'{(float(m[2]) if "." in m[2] else int(m[2]))+(ox if m[1]=="X" else oz):g}' if '.' in m[2] else str(int(m[2])+(ox if m[1]=='X' else oz)),nb)
    if '@OWNER@' in nb:
        h=P['owner'].replace('-',''); v=[int(h[i:i+8],16) for i in range(0,32,8)]; nb=nb.replace('@OWNER@','[I;%s]'%','.join(str(q-2**32 if q>=2**31 else q) for q in v))
    return nb
B={(x,y,z):(q,nb) for x,y,z,q,nb,o in D['blocks']}; OLD={(x,y,z):o for x,y,z,q,nb,o in D['blocks']}; plain={k:q for k,(q,nb) in B.items() if not nb}
def boxes(cells):
    """same blocks side by side become one command (rows along x, then z, then y)"""
    left=dict(cells); L=[]
    for k in sorted(cells,key=lambda k:(k[1],k[2],k[0])):
        if k not in left: continue
        q=left[k]; x,y,z=k; x1=x
        while left.get((x1+1,y,z))==q: x1+=1
        z1=z
        while all(left.get((a,y,z1+1))==q for a in range(x,x1+1)): z1+=1
        y1=y
        while all(left.get((a,y1+1,c))==q for a in range(x,x1+1) for c in range(z,z1+1)): y1+=1
        for a in range(x,x1+1):
            for b in range(y,y1+1):
                for c in range(z,z1+1): del left[(a,b,c)]
        L.append(((q in('minecraft:air',)),f'setblock {W(x,y,z)} {q} strict' if (x,y,z)==(x1,y1,z1) else f'fill {W(x,y,z)} {W(x1,y1,z1)} {q} strict'))
    return L
GUARD=bool(os.environ.get('GUARD')); AIR=('air','cave_air','void_air')
def was(o): o=o.split('[')[0]; return '#minecraft:air' if o.split(':')[-1] in AIR else o
def ask(x,y,z): return f'execute if block {W(x,y,z)} {was(OLD[(x,y,z)])} run '
L=boxes(plain) if not GUARD else [((q=='minecraft:air'),ask(*k)+f'setblock {W(*k)} {q} strict') for k,q in sorted(plain.items(),key=lambda i:(i[0][1],i[0][2],i[0][0]))]
first=[q for a,q in L if a]; rest=[q for a,q in L if not a]     # plants and the like go first, so that nothing drops
for (x,y,z),(q,nb) in B.items():
    if not nb: continue
    assert '<<' not in nb
    if not GUARD: rest+=[f'setblock {W(x,y,z)} air strict',f'setblock {W(x,y,z)} {q}{nb} strict']
    else: rest+=([] if was(OLD[(x,y,z)])[0]=='#' else [ask(x,y,z)+f'setblock {W(x,y,z)} air strict'])+[f'execute if block {W(x,y,z)} #minecraft:air run setblock {W(x,y,z)} {q}{nb} strict']
E=[f'kill @e[tag=dc{NS}]']+[f'summon {t} {x+ox:g} {y:g} {z+oz:g} '+world(nb).replace('Tags:["dcbase"]',f'Tags:["dcbase","dc{NS}"]',1) for t,x,y,z,nb in D['ents']]
C=sorted({((x+ox)>>4,(z+oz)>>4) for x,y,z in B}|{(int((x+ox)//16),int((z+oz)//16)) for t,x,y,z,nb in D['ents']}); d=f'{out}/data/{NS}/function'; shutil.rmtree(out,ignore_errors=True); os.makedirs(d); open(out+'/pack.mcmeta','w').write('{"pack":{"description":"%s","min_format":[107,1],"max_format":999}}'%NS)
def w(n,lines): open(f'{d}/{n}.mcfunction','w').write('\n'.join(lines)+'\n')
say=lambda t:f'data modify storage {NS}:v say set value "{t}"'
w('go',[f'scoreboard objectives add {NS}.v dummy',f'data modify storage {NS}:v bad set value []',say('loading')]+[f'execute store result score #{i} {NS}.v run forceload query {cx*16} {cz*16}' for i,(cx,cz) in enumerate(C)]+[f'forceload add {cx*16} {cz*16}' for cx,cz in C]+[f'schedule function {NS}:wait 10t'])
w('wait',[f'execute unless loaded {cx*16+8} 64 {cz*16+8} run return run schedule function {NS}:wait 10t' for cx,cz in C]+[say('building'),f'schedule function {NS}:p0 1t'])
PER=350; parts=[first+rest[:max(0,PER-len(first))]]; r=rest[max(0,PER-len(first)):]; parts+=[r[i:i+PER] for i in range(0,len(r),PER)]
for i,q in enumerate(parts): w(f'p{i}',q+[f'schedule function {NS}:'+(f'p{i+1}' if i+1<len(parts) else 'ents')+' 2t'])
U=boxes({k:o for k,o in OLD.items() if o!=B[k][0]}); w('undo',[f'kill @e[tag=dc{NS}]',f'data modify storage {NS}:v say set value "undoing"']+[f'forceload add {cx*16} {cz*16}' for cx,cz in C]+[f'schedule function {NS}:undo1 20t'])      # the way back; chunks that were forced by others have to be forced again afterwards
w('undo1',[q for a,q in U if not a]+[q for a,q in U if a]+[f'forceload remove {cx*16} {cz*16}' for cx,cz in C]+[f'data modify storage {NS}:v say set value "UNDONE"']+([f'say UNDONE {NS}'] if os.environ.get('BASE_SAY') else []))
K=list(B.items()); n=0; chk=[]
for i,((x,y,z),(q,nb)) in enumerate(K): chk.append(f'execute unless block {W(x,y,z)} {q.split("[")[0]} run data modify storage {NS}:v bad append value {i}')
w('ents',E+[say('looking'),f'schedule function {NS}:check 40t'])
w('check',chk+[f'execute store result storage {NS}:v n int 1 run data get storage {NS}:v bad',f'execute store result score #e {NS}.v if entity @e[tag=dc{NS}]',f'execute store result storage {NS}:v e int 1 run scoreboard players get #e {NS}.v']+[f'execute if score #{i} {NS}.v matches 0 run forceload remove {cx*16} {cz*16}' for i,(cx,cz) in enumerate(C)]+[f'function {NS}:rep with storage {NS}:v',f'scoreboard objectives remove {NS}.v'])
w('rep',[f'$data modify storage {NS}:v say set value "DONE, {len(K)} blocks, wrong $(n), entities $(e) of {len(D["ents"])}"',f'$say DONE {NS}: {len(K)} blocks, wrong $(n), entities $(e) of {len(D["ents"])}'] if os.environ.get('BASE_SAY') else [f'$data modify storage {NS}:v say set value "DONE, {len(K)} blocks, wrong $(n), entities $(e) of {len(D["ents"])}"'])
json.dump([[*k,q] for k,(q,nb) in K],open(f'{BASE}/out/{name}.look.json','w')); print('chunks',len(C),'commands',len(first)+len(rest)+len(E),'parts',len(parts),'cells',len(K),'entities',len(D['ents']),'longest line',max(len(q) for q in rest))
