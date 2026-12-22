"""bb.py STATE...: bounding box (in 1/16, x0 y0 z0 - x1 y1 z1) of a block state; F in the state is replaced by the four directions"""
import sys, models as m, itertools
m.load_blocks()
def bb(s):
    P=[]
    for e in m.resolve(s):
        rx,ry,rz=e['m']
        for c in itertools.product((0,1),repeat=3):
            p=[(e['f'],e['t'])[c[i]][i]-8 for i in range(3)]
            for _ in range((rx//90)%4): p=[p[0],p[2],-p[1]]
            for _ in range((ry//90)%4): p=[-p[2],p[1],p[0]]
            P.append([q+8 for q in p])
    if not P: return None
    return tuple(round(min(p[i] for p in P),1) for i in range(3))+tuple(round(max(p[i] for p in P),1) for i in range(3))
if __name__=='__main__':
    for s in sys.argv[1:]:
        print(s); 
        for f in(('north','east','south','west') if 'F' in s else('',)): print('   ',f,bb(s.replace('F',f)))
