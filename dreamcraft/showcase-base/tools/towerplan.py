"""towerplan.py : the storeys of the Crooked Tower as seen from above, three layers over each floor (local coordinates)"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/227496826151/scratchpad/base'); import walk
walk.load('/tmp/claude-0/s/227496826151/scratchpad/base/live.npz'); S=walk.S
q=lambda x,y,z: S[walk.at(x,y,z)]
nm=lambda x,y,z: q(x,y,z).split('[')[0].replace('minecraft:','')
E=[(x,y,z) for y in range(180,240) for z in range(70,100) for x in range(-60,-35) if nm(x,y,z)=='elevatorid:elevator_purple']; print('elevators',E)
def ch(x,y,z,L):
    n=nm(x,y,z)
    if n.split(':')[-1] in('air','cave_air'): return '.'
    for a,b in(('cobble','#'),('stone_brick','#'),('deepslate','#'),('andesite','#'),('dark_oak_planks','%'),('dark_oak_slab','_'),('dark_oak_stairs','/'),('dark_oak','|'),('bookshelf','B'),('glass','g'),('copper','c')):
        if a in n: return b
    return L.setdefault(q(x,y,z).replace('minecraft:','').replace('waterlogged=false',''),'abdefhijklmnopqrstuvwxyzACDEFGH'[len(L)%31])
for (ex,ey,ez) in E:
    L={}; y0=ey+1; print(f'== floor {ey}  elevator {ex},{ez}   layers {y0}..{y0+4}; columns x {-58}..{-38}')
    for z in range(76,96): print('%4d '%z+'   '.join(''.join('E' if (x,z)==(ex,ez) and y==ey else ch(x,y,z,L) for x in range(-58,-37)) for y in range(ey,y0+5)))
    print('   ',' | '.join(f'{b} {a}' for a,b in L.items())[:900])
