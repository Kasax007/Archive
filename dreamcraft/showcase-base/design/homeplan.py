"""homeplan.py : the seven houses of the Winter Market in their own frame (u right, w into the house)"""
import math, sys, numpy as np
sys.path.insert(0,'/tmp/claude-0/s/227496826151/scratchpad/base'); import walk
walk.load('/tmp/claude-0/s/227496826151/scratchpad/base/live.npz'); V,S=walk.V,walk.S
D4={'south':(0,1),'north':(0,-1),'east':(1,0),'west':(-1,0)}; RIGHT={'south':(1,0),'north':(-1,0),'east':(0,-1),'west':(0,1)}
CX,CZ,GY=75,-185,176; SY=iter('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@$%&*+=?!'); L={}
def houses():
    n=7
    for k in range(n):
        a=math.pi*.5+(k+1)*2*math.pi/(n+1); x,z=CX+math.cos(a)*27,CZ+math.sin(a)*27; f=max(D4,key=lambda d:-(D4[d][0]*math.cos(a)+D4[d][1]*math.sin(a))); w,d=[(11,9),(9,11),(13,9),(9,9),(11,11),(11,9),(9,11)][k]
        yield k,round(x),round(z),f,w,d,2+(k%3==2)
if __name__=='__main__':
    only=[int(q) for q in sys.argv[1].split(',')] if len(sys.argv)>1 else range(7)
    for k,x,z,f,w,d,fl in houses():
        if k not in only: continue
        hw=w//2; r=RIGHT[f]; o=D4[f]; g=lambda u,v,q:S[V[GY+v-32,z+r[1]*u-o[1]*q+248,x+r[0]*u-o[0]*q+272]]
        print(f'== house {k}: door {x},{z} looks {f}, {w}x{d}, {fl} floors; plan: rows = w (0 front), columns = u {-hw-1}..{hw+1}')
        for n in range(fl):
            v0=1+5*n; rows=[f'{q:3d} ' for q in range(-1,d+1)]; hd='    '
            for v in range(v0-1,v0+4):
                hd+=f'v {v}'.ljust(w+4)
                for i,q in enumerate(range(-1,d+1)):
                    for u in range(-hw-1,hw+2):
                        s=g(u,v,q); b=s.split('[')[0]
                        if not s or b in('minecraft:air','minecraft:cave_air'): c='.'
                        else:
                            key=s.replace(',waterlogged=false','')
                            if key not in L: L[key]=next(SY,'~')
                            c=L[key]
                        rows[i]+=c
                    rows[i]+='  '
            print(hd); print('\n'.join(rows))
    print(' | '.join(f'{c} {s.replace("minecraft:","")}' for s,c in L.items()))
