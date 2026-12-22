"""A climate of its own for every isle: spring on the citadel, summer on the tech isle (and on the natural islands), autumn on the harvest isle, snowfall on the
winter isle, and a mood for each of the far corners.  A biome is set in cells of 4x4x4 blocks; it changes the colour of grass, leaves and water, the sky, the
weather and which animals and monsters may appear, no block.  The market village lies in mushroom fields: no zombie siege ever comes there.
standalone: python3 d_clime.py NPZ  (prints the size of every zone)"""
import numpy as np
import kit
from kit import *
# number: (biome, (x0,z0,x1,z1) in which its ground is looked for, lowest layer, highest layer, margin in cells of four blocks)
ZONE={1:('minecraft:mushroom_fields',(-160,-248,-37,-140),132,319,4),      # market village
      2:('minecraft:snowy_beach',(20,-248,150,-122),128,319,3),            # winter market
      3:('terralith:warped_mesa',(152,-224,271,-92),128,319,3),            # end spire
      4:('terralith:volcanic_crater',(157,-60,271,66),100,319,2),          # ember forge
      5:('terralith:skylands_summer',(112,84,271,239),96,319,3),           # tech isle
      6:('terralith:skylands_autumn',(-26,102,111,239),96,319,3),          # harvest isle
      7:('minecraft:pale_garden',(-120,152,-27,239),128,319,3),            # hollow hill
      8:('terralith:moonlight_grove',(-100,44,-13,122),136,319,3),         # crooked tower
      9:('terralith:skylands_spring',(-272,-76,-165,40),132,319,3),        # sakura garden
      10:('terralith:skylands_spring',(-44,-108,156,101),92,319,3),        # citadel
      11:('terralith:skylands_summer',(-164,-90,-106,-12),136,319,2),      # villa
      12:('minecraft:warm_ocean',(-272,-248,-88,-88),32,131,5)}            # lagoon
# what the previewer paints: grass, leaves, water
TINT={1:('55c93f','2bbb0f','3f76e4'),2:('83b593','64a278','3d57d6'),3:('beafdd','448be4','9883d5'),4:('c0bbac','c2c0a9','3f76e4'),5:('89dd4e','b4ec4e','43d5ee'),6:('dfd43d','f5a821','3f76e4'),
      7:('778272','878d76','76889d'),8:('9eb2e1','7cc895','92b2e1'),9:('9be6c0','ffabcc','43d5ee'),10:('9be6c0','ffabcc','43d5ee'),11:('89dd4e','b4ec4e','43d5ee'),12:('8eb971','71a74d','43d5ee')}
GROUND='grass_block mycelium podzol moss_block coarse_dirt dirt rooted_dirt snow_block packed_ice powder_snow end_stone netherrack blackstone basalt magma_block crimson_nylium stone andesite calcite tuff deepslate cobblestone mossy_cobblestone diorite granite sand gravel red_sand sandstone'.split()
CELLS=None
def quart(m): return m.reshape(m.shape[0]//4,4,m.shape[1]//4,4).sum((1,3))
def grow(L,n):
    """every free cell next to a zone joins it, n times; between two zones the nearer one wins"""
    for _ in range(n):
        P=np.pad(L,1); A=np.zeros_like(L)
        for dz,dx in((0,1),(0,-1),(1,0),(-1,0),(1,1),(1,-1),(-1,1),(-1,-1)):
            q=P[1+dz:P.shape[0]-1+dz,1+dx:P.shape[1]-1+dx]; A=np.where(A==0,q,A)
        L=np.where(L==0,A,L)
    return L
def build():
    global CELLS
    g=np.array([s.split('[')[0].replace('minecraft:','') in GROUND for s in kit.S]); C=np.zeros((72,124,136),np.uint8)
    # the isles in the sky: columns with enough ground of their own
    U=np.zeros((124,136),np.uint8); M={}
    for n,(b,(x0,z0,x1,z1),lo,hi,m) in ZONE.items():
        if hi<=131: continue
        q=np.zeros((496,544),np.int32); q[z0+248:z1+249,x0+272:x1+273]=g[kit.V[max(lo,100)-32:,z0+248:z1+249,x0+272:x1+273]].sum(0); c=quart(q)>=24; U[c&(U==0)]=n
    for k in range(1,1+max(z[4] for z in ZONE.values())):          # all grow at the same time, each as far as it may
        for n,z in ZONE.items():
            if z[3]>131 and k<=z[4]:
                h=grow(np.where(U==n,n,0).astype(np.uint8),1); U=np.where((U==0)&(h>0),n,U)
    # nothing changes where the player's own island lies
    U[(-60+248)//4:(-14+248)//4,(-104+272)//4:(-57+272)//4]=0
    for n,(b,_,lo,hi,m) in ZONE.items():
        if hi>131: C[(lo-32)//4:(hi+1-32)//4]=np.where((U==n)[None],n,C[(lo-32)//4:(hi+1-32)//4])
    # the lagoon: where the design has changed sea or sea floor
    n=12; (x0,z0,x1,z1),lo,hi,m=ZONE[n][1:]; q=np.zeros((496,544),np.int32); a=slice(40-32,72-32); q[z0+248:z1+249,x0+272:x1+273]=(kit.V[a]!=kit.TER[a])[:,z0+248:z1+249,x0+272:x1+273].sum(0) if hasattr(kit,'TER') else 0
    L=grow(np.where(quart(q)>=16,n,0).astype(np.uint8),m)
    for _ in range(3):       # holes and bays close, the outline becomes round
        P=np.pad(L>0,1).astype(int); s=sum(P[1+i:P.shape[0]-1+i,1+j:P.shape[1]-1+j] for i in(-1,0,1) for j in(-1,0,1)); L=np.where(s>=5,n,0).astype(np.uint8)
    t=C[(lo-32)//4:(hi+1-32)//4]; C[(lo-32)//4:(hi+1-32)//4]=np.where((t==0)&(L>0)[None],n,t); CELLS=C
    print('climate',{ZONE[k][0].split(':')[1]+f'#{k}':int((C==k).any(0).sum())*16 for k in ZONE},flush=True); return C
def boxes(C):
    """boxes of at most 8x8x8 cells (32 blocks) with one biome each: (number, x0,y0,z0,x1,y1,z1) in local block coordinates"""
    R=[]; D=C.copy(); Y,Z,X=D.shape
    for y in range(Y):
        for z in range(Z):
            for x in np.flatnonzero(D[y,z]):
                n=D[y,z,x]
                if n==0: continue
                a=x
                while a+1<X and a+1-x<8 and D[y,z,a+1]==n: a+=1
                b=z
                while b+1<Z and b+1-z<8 and (D[y,b+1,x:a+1]==n).all(): b+=1
                c=y
                while c+1<Y and c+1-y<8 and (D[c+1,z:b+1,x:a+1]==n).all(): c+=1
                D[y:c+1,z:b+1,x:a+1]=0; R.append((int(n),int(x)*4-272,y*4+32,z*4-248,int(a)*4-272+3,c*4+32+3,b*4-248+3))
    return R
def hexa(h): return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
def paint(C=None):
    """tells the previewer the colours"""
    import models; models.CLIME=(CELLS if C is None else C,{n:tuple(hexa(h) for h in t) for n,t in TINT.items()})
if __name__=='__main__':
    import sys, terrain, time
    d=np.load(sys.argv[1],allow_pickle=True); terrain.load(); kit.TER=kit.V.copy(); m=np.array([sid(str(q)) for q in d['s']],np.uint16); kit.V[:]=m[d['v']]; t=time.time(); C=build(); B_=boxes(C); print('boxes',len(B_),round(time.time()-t,1),'s')
    for l,y in(('upper',200),('lower',60)):
        print(l)
        for z in range(0,124,3): print(f'{z*4-248:5d} '+''.join('.123456789abc'[C[(y-32)//4,z,x]] for x in range(0,136,2)))
    np.savez_compressed('../clime.npz',C=C)
