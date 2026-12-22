"""East island: the Ember Forge - volcano, lava falls and the furnace hall"""
import math, random, time
import numpy as np
import kit
from kit import *; from land import *; from arch import *; from props import *; from sculpt import *; from house import Fr
CX,CZ,GY=222,10,142
NTOP=Mix(('crimson_nylium',4),('netherrack',2),('betternether:nether_mycelium' if 'betternether:nether_mycelium' in B else 'netherrack',1),('blackstone',1.4),('warped_nylium',1.3),noise=11,seed=3,jit=.35)
def NUND(s,y,d): return rock(s,y,d,[Mix(('netherrack',5),('blackstone',1.5),('magma_block',.35),noise=6,seed=s),Mix(('netherrack',3),('blackstone',3),('nether_quartz_ore',.4),noise=7,seed=s+1),Mix(('blackstone',4),('basalt[axis=y]',2),('nether_gold_ore',.4),('magma_block',.4),noise=7,seed=s+2),Mix(('blackstone',3),('smooth_basalt',2),('magma_block',1.6),noise=6,seed=s+3)])
VOL=Mix(('blackstone',4),('basalt[axis=y]',2),('smooth_basalt',2),('polished_blackstone_bricks',.0001),('magma_block',.5),noise=4,seed=5,jit=.5)
BW=Mix(('polished_blackstone_bricks',5),('cracked_polished_blackstone_bricks',1),('chiseled_polished_blackstone',.2),noise=4,seed=8); RW=Mix(('red_nether_bricks',4),('nether_bricks',1.5),noise=4,seed=9); GOLD='rechiseled:gold_block_polished'
RT=fam_=tri('betternether:roof_tile_nether_bricks') if 0 else None
def nroof():
    for n in('betternether:roof_tile_nether_bricks','betternether:wart_roof'):
        if n in B and n+'_stairs' in B: return (n,n+'_stairs',n+'_slab')
    return ('nether_bricks','nether_brick_stairs','nether_brick_slab')
def volcano(I,x,z,R,H,rc,seed=1):
    """cone with a crater lake of lava, vents and lava streams"""
    y0=GY-3; g=G(x-R-6,y0,z-R-6,x+R+6,GY+H+6,z+R+6); X,Z=g.x-x,g.z-z; a=np.arctan2(Z,X); d=np.hypot(X,Z)+(fbm(g.x+0*g.z,0*g.x+0*g.z,g.z+0*g.x,9,seed)-.5)*7+np.sin(a*5+seed)*1.2
    t=np.clip((d-rc)/(R-rc),0,1); h=GY+H*(1-t)**1.45*(1-.0*t)+np.where(d<rc,-6.,0); top=np.broadcast_to(h,(1,)+h.shape[1:]); m=(g.y<=top); land=np.zeros(g.v.shape[1:],bool)
    zi=(g.z.reshape(-1)-I.z[0]).astype(int); xi=(g.x.reshape(-1)-I.x[0]).astype(int); ok=(zi>=0)&(zi<I.land.shape[0]); okx=(xi>=0)&(xi<I.land.shape[1]); land[np.ix_(ok,okx)]=I.land[np.ix_(zi[ok],xi[okx])]
    put(g,m&land[None],VOL); lake=(d<rc-.6)&(g.y<=GY+H-3.2)&(g.y>top-0); put(g,np.broadcast_to(lake,g.v.shape)&(g.y>GY+H-7.2),'lava[level=0]')
    return lambda px,pz:None
def stream(x,z,a,r0,r1,y0,H,R,rc,w=1.4,seed=0):
    """a lava stream down the flank: a cut channel that is filled with lava"""
    n=int((r1-r0)*2)
    for k in range(n+1):
        r=r0+(r1-r0)*k/n; b=a+math.sin(r*.35+seed)*.12; px,pz=x+math.cos(b)*r,z+math.sin(b)*r
        for dx in range(-2,3):
            for dz in range(-2,3):
                q=math.hypot(dx,dz)
                if q>w+.9: continue
                X,Z=round(px+dx),round(pz+dz); s=surf(X,Z)
                if s is None or s<GY-1: continue
                if q<=w: put1(X,s,Z,'lava[level=0]'); put1(X,s-1,Z,'magma_block')
                elif name(get(X,s,Z))!='minecraft:lava' and rnd(X,s,Z,seed)<.5: put1(X,s,Z,'magma_block')
def forge(x,z,y,f):
    """great hall with stepped gable, two chimneys and an open furnace mouth"""
    F=Fr(x,y,z,f); hw,d,h=13,27,13; rf=nroof(); axu='x' if f in('north','south') else 'z'
    F.fill(-hw-1,-6,-1,hw+1,0,d,BW); F.fill(-hw,0,0,hw,0,d-1,'polished_blackstone'); F.fill(-hw-1,1,-2,hw+1,h+14,d,'air')
    for w in range(d):
        for u in(-hw,hw):
            for v in range(1,h+1): F.set(u,v,w,GOLD if v==h-3 and 0 else BW if v<4 or v>h-2 else RW)
    for u in range(-hw,hw+1):
        for w in(0,d-1):
            for v in range(1,h+1): F.set(u,v,w,BW if v<4 or v>h-2 else RW)
    # buttresses and windows on the long sides
    for w in range(2,d-1,6):
        for sd in(-1,1):
            for v in range(1,h-1): F.set(sd*(hw+1),v,w,'polished_blackstone_bricks' if v<h-3 else 'polished_blackstone_brick_wall')
            F.set(sd*(hw+1),h-1,w,'betternether:cincinnasite_lantern' if 'betternether:cincinnasite_lantern' in B else 'shroomlight')
            if w+3<d-1:
                for q in(2,3,4):
                    for v in range(4,h-3+(q==3)): F.set(sd*hw,v,w+q,'orange_stained_glass')
                    F.set(sd*(hw+1),3,w+q,dirs(st('polished_blackstone_brick_stairs',facing='{l}' if sd>0 else '{r}',half='top'),f))
    x0,z0,x1,z1=F.box(-hw,0,hw,d-1); ax='x' if axu=='z' else 'z'
    pk=gable(x0,z0,x1,z1,y+h+1,ax,rf,steep=1.0,over=1,trim=('polished_blackstone_bricks','polished_blackstone_brick_stairs','polished_blackstone_brick_slab')); gable_wall(x0,z0,x1,z1,y+h+1,ax,RW,steep=1.,over=1)
    # great door: pointed arch
    for v in range(1,11):
        hu=4 if v<7 else 4-(v-6); 
        for u in range(-hu-1,hu+2):
            if abs(u)==hu+1: F.set(u,v,0,GOLD if v%3==0 else 'chiseled_polished_blackstone'); F.set(u,v,-1,'polished_blackstone_bricks')
            else: F.set(u,v,0,'air')
    F.set(0,11,0,GOLD); F.set(0,11,-1,GOLD); F.set(0,12,-1,'shroomlight')
    for v in range(14,20):
        for u in range(-2,3):
            if abs(u)<=2-(abs(v-16.5)>2): F.set(u,v,0,'orange_stained_glass' if abs(u)+abs(v-16.5)<2.6 else GOLD)
    # chimneys
    for (u,w) in((-hw+3,d-5),(hw-3,d-5)):
        X=F.p(u,0,w); top=y+38
        for k in range(h-2,38):
            r=3.1 if k<20 else 2.4 if k<33 else 3.; c=circle(X[0],X[2],r); e=c.edge(); c.fill(e,y+k,y+k,Mix(('nether_bricks',3),('red_nether_bricks',2),('blackstone',1),seed=5) if k%7 else GOLD if k%14==0 else 'chiseled_nether_bricks'); c.fill(c.m&~e,y+k,y+k,'air' if k>h else BW)
        c=circle(X[0],X[2],2.); c.fill(c.m,y+33,y+33,'campfire[lit=true,signal_fire=true]'); c.fill(c.m,y+32,y+32,'hay_block')
    return F,h,d,hw,pk
def shroomtree(x,y,z,h,R,kind='crimson'):
    s=body([(x,y-1,z,1.2),(x+R.uniform(-1,1),y+h*.6,z+R.uniform(-1,1),.95),(x+R.uniform(-2,2),y+h,z+R.uniform(-2,2),.8)],f'{kind}_hyphae[axis=y]'); X,Y,Z=s[-1][:3]; cap='nether_wart_block' if kind=='crimson' else 'warped_wart_block'
    rr=R.uniform(3,4.6); g=G(int(X-rr-2),int(Y-3),int(Z-rr-2),int(X+rr+2),int(Y+5),int(Z+rr+2)); d=np.hypot(g.x-X,g.z-Z); m=((d/rr)**2+((g.y-Y)/2.9)**2<=1.05)&(g.y>=Y-1.6); r_=rnd(g.x+0*g.y+0*g.z,g.y+0*g.x,g.z+0*g.x,7); put(g,m&(g.v==0),cap); put(g,m&(r_<.07),'shroomlight')
    if kind=='crimson':
        for _ in range(9):
            a=R.uniform(0,6.28); q=rr*.8; px,pz=round(X+math.cos(a)*q),round(Z+math.sin(a)*q); yy=round(Y)
            while get(px,yy,pz) and yy>Y-4: yy-=1
            L=R.randint(2,6)
            for k in range(L):
                if get(px,yy-k,pz)==0 and get(px,yy-k+1,pz): put1(px,yy-k,pz,'weeping_vines[age=25]' if k==L-1 else 'weeping_vines_plant')
def island():
    I=Isle(CX,CZ,48,GY,46,14,amp=5,wob=.3,edge=.05); I.flat(CX-14,CZ+4,20,GY,10); I.add(181,4,9,.4); return I
def build():
    I=island(); I.paint(top=NTOP,sub=Mix(('netherrack',4),('blackstone',1),seed=2),under=NUND(14,GY,46)); R=random.Random(8); vx,vz=CX+17,CZ-14
    volcano(I,vx,vz,29,44,7.5,3)
    for k,(a,r1) in enumerate(((2.4,36),(.9,30),(-2.5,33))): stream(vx,vz,a,7,r1,GY,44,29,7.5,1.3+.3*(k==0),k)
    F,h,d,hw,pk=forge(CX-28,CZ+8,GY,'west')
    BP=Mix(('polished_blackstone_bricks',3),('cracked_polished_blackstone_bricks',1),('gilded_blackstone',.25),('polished_blackstone',2),noise=3,seed=6,jit=.6); L=lambda x,y,z:(put1(x,y+1,z,'polished_blackstone'),put1(x,y+2,z,'polished_blackstone_brick_wall'),put1(x,y+3,z,'polished_blackstone_brick_wall'),put1(x,y+4,z,'shroomlight'))
    path(I,[(181,4),(187,12),(CX-30,CZ+8)],3,BP,'polished_blackstone',lamps=L,every=9); path(I,[(CX-32,CZ+10),(CX-26,CZ+32),(CX-2,CZ+37)],2,BP,None,lamps=L,every=10)
    sp=[]
    for _ in range(600):
        a=R.uniform(0,6.28); q=47*math.sqrt(R.random()); x,z=CX+math.cos(a)*q,CZ+math.sin(a)*q
        if not I.on(x,z) or I.f[I.i(x,z)]<.05 or math.hypot(x-vx,z-vz)<27: continue
        i,j=I.i(x,z); y=I.h(x,z)
        if I.path[max(0,i-3):i+4,max(0,j-3):j+4].any() or any(math.hypot(x-p,z-w)<7 for p,w in sp) or any(get(x+dx,y+3,z+dz) for dx in(-5,0,5) for dz in(-5,0,5)): continue
        sp.append((x,z)); shroomtree(x,y+1,z,R.uniform(8,15),R,'crimson' if R.random()<.62 else 'warped')
        if len(sp)>17: break
    scatter(I,[('crimson_roots',5),('warped_roots',1.6),('crimson_fungus',1),('nether_sprouts',2),('betternether:nether_grass',3)],.34,sc=8,seed=5,ok=('minecraft:crimson_nylium','minecraft:warped_nylium') if 'ok' in scatter.__code__.co_varnames else None)
    I.rocks(12,pal=NUND(14,GY,46),top=NTOP); return I
if __name__=='__main__':
    t=time.time(); build(); connect((CX-60,GY-50,CZ-65,271,250,CZ+65)); print(round(time.time()-t,1),kit.UNKNOWN)
    bx=(CX-62,GY-58,CZ-68,271,260,CZ+68)
    shot('../pics/n_a.png',cam=(CX-92,205,CZ+48),look=(CX,160,CZ),box=bx,size=(1250,950),fov=66)
    shot('../pics/n_b.png',cam=(CX-52,152,CZ+22),look=(CX-10,168,CZ),box=bx,size=(1250,850),fov=80)
    print(round(time.time()-t,1))
