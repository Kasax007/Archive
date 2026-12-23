"""empty.py FILE [MIN]: which rooms can be walked into and have hardly anything in them?  A room = connected places under a roof.  Prints area, furniture and the box of the emptiest ones."""
import collections, math, sys
import numpy as np
sys.path[:0]=['/tmp/claude-0/s/227496826151/scratchpad/base','/tmp/claude-0/s/227496826151/scratchpad/base/design']
import walk, t_net
def main(f,least=24):
    walk.load(f); best=t_net.run((60,160,34)); V,S=walk.V,walk.S; n=np.array([str(q).split('[')[0].split(':')[-1] for q in S],object); air=np.array([(not str(q)) or k in('air','cave_air','void_air','light') for q,k in zip(S,n)])
    thin=np.array([bool(k.endswith(('_carpet','_pane','_leaves','vine','_vines','torch','lantern','_chain','banner','_sign','button')) or k in('chain','snow','short_grass','grass','fern','ladder')) for k in n])
    H=V.shape[0]; P=collections.defaultdict(list)
    for x,z,fl in best: P[(x,z)].append(fl)
    roof={}
    for (x,z),L in P.items():
        c=V[:,z+248,x+272]
        for fl in L:
            y=int(math.ceil(fl-.01))+2-32; up=next((k for k in range(y,min(y+11,H)) if c[k] and not air[c[k]] and not thin[c[k]] and n[c[k]] not in('barrier',)),None); roof[(x,z,fl)]=up is not None
    left={q for q,r in roof.items() if r}; by=collections.defaultdict(list)
    for q in left: by[(q[0],q[1])].append(q[2])
    seen=set(); R=[]
    for q in left:
        if q in seen: continue
        seen.add(q); comp=[q]; i=0
        while i<len(comp):
            x,z,fl=comp[i]; i+=1
            for dx,dz in((1,0),(-1,0),(0,1),(0,-1)):
                for g in by.get((x+dx,z+dz),()):
                    w=(x+dx,z+dz,g)
                    if abs(g-fl)<=.6 and w not in seen: seen.add(w); comp.append(w)
        if len(comp)<least: continue
        C={(x,z) for x,z,_ in comp}; F=collections.Counter(); cells=set()
        for x,z,fl in comp:
            y=int(math.ceil(fl-.01))
            for dx,dz in((0,0),(1,0),(-1,0),(0,1),(0,-1)):
                for v in(0,1):
                    k=(x+dx,y+v,z+dz)
                    if k in cells or not 32<=k[1]<H+32-4: continue
                    cells.add(k); a=V[k[1]-32,k[2]+248,k[0]+272]
                    if not a or air[a]: continue
                    up=V[k[1]-32+(2-v),k[2]+248,k[0]+272]      # something that ends below the ceiling is furniture, the rest is wall
                    if not up or air[up] or thin[up] or ':' in str(S[a]) and str(S[a]).split(':')[0] not in('minecraft',): F[n[a]]+=1
        a=np.array(comp); R.append((sum(F.values())/len(comp),len(comp),sum(F.values()),a.min(0).round(1).tolist(),a.max(0).round(1).tolist(),F.most_common(4)))
    R.sort(key=lambda q:q[0]); print('rooms',len(R))
    for q in R[:60]: print(f'{q[0]:.2f} area {q[1]:4d} things {q[2]:3d}  {q[3]} .. {q[4]}  {q[5]}')
if __name__=='__main__': main(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 24)
