"""inblock.py NPZ DIFF.json | NPZ --saved FOLDER/entities : which creatures of an addition stand inside a block, in the air or in the wrong element?
(walking model of walk.py; design coordinates only; --saved looks at the places where the creatures really were when a test world was saved)"""
import sys, json, math, re
b='/tmp/claude-0/s/227496826151/scratchpad/base/'; sys.path.insert(0,b); A=sys.argv[1:]; sys.argv=['x']
import numpy as np, walk
d=np.load(A[0],allow_pickle=True); V=d['v']; S=[str(q) for q in d['s']]; walk.init(V,S)
name=lambda x,y,z: S[V[y-32,z+248,x+272]] if 32<=y<320 else ''
FLY=re.compile(r'butterfly|dragonfly|moth|allay|bird|parrot|ghast|bee|crow|seagull|finch|canary|cardinal|robin|jay|silk|item_display|block_display|text_display|interaction|marker')
SWIM=re.compile(r'koi|fish|otter|duck|salmon|cod|bass|catfish|strider|tetra|goldfish|clown')
bad=0
def saved(folder):
    import lifeeval as L; P=json.load(open(b+'private.json')); v=L.val; out=[]
    def go(e):
        e=v(e)
        if 'dclife' in [v(t) for t in v(e.get('Tags',[]))]:
            q=[v(p) for p in v(e['Pos'])]; n=v(e['CustomName']) if 'CustomName' in e else ''; n=n if isinstance(n,str) else str(v(n.get('text','?')))
            out.append([v(e['id']),round(q[0]-P['ox'],2),round(q[1],2),round(q[2]-P['oz'],2),f'CustomName:"{n}"' if n else ''])
        for r in v(e.get('Passengers',[])): go(r)
    for k,q,c in L.chunks(folder):
        for e in v(L.load(q,c)['Entities']): go(e)
    print('creatures saved',len(out)); return out
for e in (saved(A[2]) if A[1]=='--saved' else json.load(open(A[1]))['ents']):
    x,y,z=e[1:4]; X,Z=math.floor(x),math.floor(z); t=e[0]
    if re.search('display|interaction|marker|item_frame|painting|glow_item',t): continue
    fl=[h for h,_,_ in walk.floors(X,Z,int(y)-3,int(y)+3)]; near=[h for h in fl if -.35<=y-h<=.6]; cell=name(X,math.floor(y+.02),Z).split('[')[0]
    who=re.search(r'CustomName:"([^"]*)"|text:"([^"]*)"',e[4]); who=who and (who[1] or who[2]) or ''
    ok=bool(near) or bool(FLY.search(t)) or (bool(SWIM.search(t)) and re.search('water|lava|seagrass|kelp|air',cell or 'air'))
    if not ok: bad+=1; print(f'{t:34s} {who:22s} at {x},{y},{z}  cell {cell or "air"}  below {name(X,math.floor(y+.02)-1,Z).split("[")[0]}  floors {[round(h,2) for h in fl]}')
print('to look at:',bad)
