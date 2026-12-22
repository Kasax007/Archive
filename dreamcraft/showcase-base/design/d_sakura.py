"""West island: Hanami, the Japanese garden with pagoda, tea house, koi pond and hot spring"""
import math, random, time, sys
import numpy as np
import kit
from kit import *; from land import *; from arch import *; from props import *; from house import *
from d_citadel import sakura
CX,CZ,GY=-222,-20,168
D='dawnoftimebuilder:'
GT=fam(D+'gray_roof_tiles'); CB=fam(D+'charred_spruce_boards'); CP=fam(D+'charred_spruce_planks')
BASE_=Mix(('stone_bricks',4),('andesite',2),('cobblestone',1),('mossy_stone_bricks',.7),noise=4,seed=9)
def island():
    I=Isle(CX,CZ,44,GY,38,17,amp=3,wob=.24); I.add(CX+38,CZ+2,11,.4); I.add(CX+20,CZ+22,13,.4); I.flat(CX-13,CZ-3,15,GY+2,9); I.flat(CX+2,CZ+20,13,GY,7); I.flat(CX+21,CZ+17,11,GY,6)
    I.pond(CX+12,CZ-17,11,GY-1,3,seed=4,ex=1.4); I.pond(CX-19,CZ+25,5,GY,2,seed=9); return I
def jroof(x0,z0,x1,z1,y,h,over=3,up=1.5,R=GT,hole=None,pw=1.6,soffit=None):
    """curved hip roof over the walls x0..x1/z0..z1 with raised corners; hole=(x0,z0,x1,z1): walls of the next storey"""
    X0,Z0,X1,Z1=x0-over,z0-over,x1+over,z1+over; f=rect(X0,Z0,X1,Z1); X,Z=f.X,f.Z; dx=np.minimum(X-X0,X1-X); dz=np.minimum(Z-Z0,Z1-Z); d=np.minimum(dx,dz)
    w=min(X1-X0,Z1-Z0)/2 if hole is None else min(hole[0]-X0,hole[2]*0+hole[1]-Z0); t=np.clip(d/max(w,1),0,1); k=np.clip(1-np.maximum(dx,dz)/(over+3.),0,1)
    H=y+h*(.4*t+.6*t**pw)+up*k**1.6*(1-t); roof(f,H,*R); return f,H
def bays(F,u0,u1,v0,v1,w,fn):
    for u in range(u0,u1+1):
        for v in range(v0,v1+1):
            q=fn(u,v)
            if q: F.set(u,v,w,q)
def pagoda(cx,cz,y,hs=(6,5,5,4,4)):
    f=rect(cx-10,cz-10,cx+10,cz+10); f.fill(f.m,y-4,y,BASE_); f=rect(cx-9,cz-9,cx+9,cz+9); f.fill(f.m,y+1,y+1,'polished_andesite'); f.fill(f.edge(),y+1,y+1,'stone_bricks'); 
    for fc in D4:   # stairs on all four sides
        F=Fr(cx,y,cz,fc)
        for u in range(-2,3): F.set(u,1,-10,'stone_brick_stairs[facing={b}]'); F.set(u,0,-11,'stone_brick_stairs[facing={b}]')
        for u in(-3,3): F.set(u,1,-10,'stone_bricks'); F.set(u,2,-10,D+'stone_lantern[facing=up]')
    e=f.edge(); 
    for a,b in zip(*np.nonzero(e)):
        x,z=int(f.x[b]),int(f.z[a])
        if min(abs(x-cx),abs(z-cz))>3: put1(x,y+2,z,D+'red_painted_railing')
    yy=y+1; n=len(hs); W='white_wattle_and_daub'
    for k,h in enumerate(hs):
        hh=5 if k==0 else 3   # wall height without the beam
        g=rect(cx-h,cz-h,cx+h,cz+h); g.fill(g.m,yy,yy,D+'spruce_boards[axis=x]' if k else 'polished_andesite'); g.fill(g.m,yy+1,yy+hh+1,'air'); p=max(1,round(h/3))
        for fc in D4:
            F=Fr(cx+D4[fc][0]*h,yy,cz+D4[fc][1]*h,fc)
            def wall(u,v):
                if abs(u) in(h,p+1): return D+'red_painted_log[axis=y]'
                if v==hh+1: return D+'red_painted_log[axis={a}]'
                if abs(u)<=p:
                    if k==0: return 'air' if v<=4 else D+'red_painted_timber_frame'
                    return D+'green_painted_straight_window' if v>1 else D+'red_painted_timber_frame'
                if v==1: return D+'red_painted_timber_frame'
                if v==hh: return D+'white_wattle_and_daub'
                return D+'white_wattle_and_daub' if k%2==0 or abs(u)!=(h+p+1)//2 else D+'green_painted_window'
            bays(F,-h,h,1,hh+1,0,wall)
            if k==0:
                for u in(-p,p):
                    for v in(1,2,3,4): F.set(u,v,1,D+'paper_wall_grid')
            for u in range(-h,h+1): F.set(u,hh+1,-1,D+'red_painted_support_beam[axis={n},subaxis=false]' if u%2 else D+'red_painted_log[axis={n}]') if abs(u) in(h,p+1) else None
        top=yy+hh+1
        if k<n-1: q=hs[k+1]; hole=(cx-q,cz-q,cx+q,cz+q); rh=3; ov=4; f,H=jroof(cx-h,cz-h,cx+h,cz+h,top,rh+.2,ov,1.8,hole=hole)
        else: rh=5; jroof(cx-h,cz-h,cx+h,cz+h,top,rh+1,4,1.9,pw=1.9)
        c=h+4   # bells and lanterns under the corners
        for sx in(-1,1):
            for sz in(-1,1): put1(cx+sx*(c-1),top,cz+sz*(c-1),D+'red_paper_lantern') if get(cx+sx*(c-1),top+1,cz+sz*(c-1)) else None
        if k<n-1:
            yy=top+rh; b=rect(cx-hs[k+1]-1,cz-hs[k+1]-1,cx+hs[k+1]+1,cz+hs[k+1]+1); b.fill(b.edge(),yy,yy,D+'charred_spruce_planks'); b.fill(b.edge(),yy+1,yy+1,D+'red_painted_railing')
            g=rect(cx-h+1,cz-h+1,cx+h-1,cz+h-1); g.fill(g.m,yy,yy,D+'spruce_boards[axis=x]')
            put1(cx,yy-1,cz,D+'red_round_paper_lantern')
    t=top+rh+1
    for i,q in enumerate(('gold_block','gold_block','lightning_rod[facing=up]')): pass
    put1(cx,t,cz,'gold_block'); 
    for i in range(1,11): put1(cx,t+i,cz,'cut_copper' if i%2 and i<9 else 'gold_block' if i<9 else 'lightning_rod[facing=up]')
    for i in(1,3,5,7):
        for d,(dx,dz) in D4.items(): put1(cx+dx,t+i,cz+dz,'waxed_cut_copper_slab[type=bottom]' if 0 else 'yellow_stained_glass' if 0 else D+'gray_roof_tiles_slab[type=bottom]' if 0 else 'waxed_lightning_rod' if 0 else 'gold_block' if i==1 else st('waxed_cut_copper_stairs',facing=OPP[d],half='top'))
    return t+10
def torii(x,y,z,f,w=4,h=8,big=True):
    """gate facing f; w = half distance of the posts"""
    F=Fr(x,y,z,f); L=D+'red_painted_log'
    for u in(-w,w):
        F.set(u,1,0,D+'charred_spruce_log_stripped[axis=y]')
        for v in range(2,h): F.set(u,v,0,L+'[axis=y]')
    for u in range(-w-1,w+2): F.set(u,h-2,0,L+'[axis={a}]')
    F.set(0,h-1,0,'gold_block' if big else L+'[axis=y]')
    for u in range(-w-1,w+2): F.set(u,h,0,L+'[axis={a}]')
    for s in(-1,1): F.set(s*(w+2),h,0,D+'red_painted_oak_planks_stairs[facing={'+('r' if s>0 else 'l')+'},half=top]')
    for u in range(-w-1,w+2): F.set(u,h+1,0,D+'gray_roof_tiles_slab[type=bottom]')
    for s in(-1,1): F.set(s*(w+2),h+1,0,D+'gray_roof_tiles'); F.set(s*(w+3),h+1,0,D+'gray_roof_tiles_stairs[facing={'+('r' if s>0 else 'l')+'},half=top]'); F.set(s*(w+3),h+2,0,D+'gray_roof_tiles_slab[type=bottom]')
def teahouse(x,y,z,f,hw=6,d=9):
    F=Fr(x,y,z,f); K=D+'charred_spruce_log_stripped'; 
    F.fill(-hw-2,-3,-2,hw+2,-1,d+1,BASE_)
    F.fill(-hw-2,0,-2,hw+2,0,d+1,'gravel')
    for u in range(-hw-2,hw+3):
        for w in range(-2,d+2):
            edge=u in(-hw-2,hw+2) or w in(-2,d+1); F.set(u,1,w,D+'charred_spruce_boards_slab[type=top]' if (u<-hw or u>hw or w<0 or w>d-1) else D+'tatami_floor[facing={f}]' if 0 else D+'small_tatami_floor[axis={a}]')
    for u in(-hw-2,-3,3,hw+2):   # posts of the veranda
        for v in range(2,6): F.set(u,v,-2,K+'[axis=y]')
    for w in(2,6,d+1):
        for s in(-1,1):
            for v in range(2,6): F.set(s*(hw+2),v,w,K+'[axis=y]')
    def panel(u,v,n):
        if u in(-n,n) or u%4==0: return K+'[axis=y]'
        if v==5: return D+'white_wattle_and_daub'
        return None
    for (w,side) in((0,'f'),(d-1,'b')):
        for u in range(-hw,hw+1):
            for v in range(2,6):
                q=K+'[axis=y]' if u in(-hw,hw,-3,3) else D+'white_wattle_and_daub' if v==5 else (None if side=='f' and abs(u)<=1 else (D+'paper_wall_squared' if v>2 else D+'paper_wall_flat') if side=='f' else D+'charred_spruce_timber_frame' if v==2 else D+'white_wattle_and_daub' if u%2 else D+'charred_spruce_window')
                F.set(u,v,w,q) if q else F.set(u,v,w,'air')
    for s in(-hw,hw):
        for w in range(1,d-1):
            for v in range(2,6): F.set(s,v,w,K+'[axis=y]' if w==d//2 else D+'white_wattle_and_daub' if v==5 else D+'charred_spruce_timber_frame' if v==2 else D+'paper_wall_grid')
    F.fill(-hw-2,6,-2,hw+2,6,-2,K+'[axis={a}]'); F.fill(-hw-2,6,d+1,hw+2,6,d+1,K+'[axis={a}]'); F.fill(-hw-2,6,-2,-hw-2,6,d+1,K+'[axis={n}]'); F.fill(hw+2,6,-2,hw+2,6,d+1,K+'[axis={n}]'); F.fill(-hw,6,0,hw,6,d-1,D+'spruce_boards[axis=x]')
    x0,z0,x1,z1=F.box(-hw-2,-2,hw+2,d+1); jroof(x0,z0,x1,z1,y+7,6,2,1.6,pw=1.5)
    # inside
    F.fill(-hw+1,2,1,hw-1,5,d-2,'air'); F.set(0,1,d//2,D+'irori_fireplace[lit=true]'); F.set(0,5,d//2,D+'red_round_paper_lantern'); 
    F.set(-3,2,d//2,D+'spruce_low_table[axis=z]'); F.set(-3,2,d//2-1,D+'white_cushion[facing={f}]'); F.set(-3,2,d//2+1,D+'white_cushion[facing={b}]'); F.set(-4,2,d//2,D+'spruce_legless_chair[facing={r}]')
    F.set(3,2,d-2,D+'ikebana_flower_pot[facing={f}]'); F.set(4,2,d-2,D+'light_gray_futon[facing={f}]' if 0 else 'bookshelf'); F.set(hw-1,2,2,D+'paper_lamp'); F.set(-hw+1,2,d-2,D+'paper_lamp'); F.set(-hw+1,2,1,'barrel[facing=up]'); F.set(-hw+1,3,1,D+'cast_iron_teapot_gray')
    for u in(-hw-1,hw+1): F.set(u,5,-1,D+'red_paper_lantern')
    for u in(-1,0,1): F.set(u,0,-3,'stone_brick_stairs[facing={b}]' if 0 else D+'charred_spruce_boards_slab[type=bottom]')
    return F
def zen(I,x,z,rx=6,rz=4):
    y=I.h(x,z); 
    for px in range(x-rx-1,x+rx+2):
        for pz in range(z-rz-1,z+rz+2):
            e=abs(px-x)>rx or abs(pz-z)>rz; fill(px,y+1,pz,px,y+5,pz,'air'); put1(px,y-1,pz,'stone'); put1(px,y,pz,D+'charred_spruce_planks' if e else D+'straight_raked_gravel[axis=x]')
            if e: I.path=getattr(I,'path',np.zeros(I.X.shape,bool)); I.path[I.i(px,pz)]=True
    for (cx,cz,r) in((x-3,z+1,1.6),(x+3,z-1,1.2),(x+1,z+2,.8)):
        ball(cx,y+.6,cz,r,Mix(('mossy_cobblestone',2),('andesite',2),('stone',1),seed=3),ry=r*.95)
        for dx,dz,fc in((-1,-1,'north'),(1,-1,'east'),(1,1,'south'),(-1,1,'west')):
            q=round(r)+1; 
            if abs(cx+dx*q-x)<=rx and abs(cz+dz*q-z)<=rz: put1(cx+dx*q,y,cz+dz*q,D+f'curved_raked_gravel[facing={fc}]')
def bamboo(I,x,z,r,n,R):
    for _ in range(n):
        a=R.uniform(0,6.28); d=r*math.sqrt(R.random()); px,pz=round(x+math.cos(a)*d),round(z+math.sin(a)*d)
        if not I.on(px,pz) or I.path[I.i(px,pz)] or I.wet[I.i(px,pz)]: continue
        y=I.h(px,pz); 
        if get(px,y+1,pz) and 'grass' not in name(get(px,y+1,pz)) and 'fern' not in name(get(px,y+1,pz)): continue
        h=R.randint(8,15); put1(px,y,pz,'podzol')
        for i in range(1,h+1): put1(px,y+i,pz,f"bamboo[age=1,leaves={'large' if i>h-3 else 'small' if i>h-5 else 'none'},stage=1]")
def build():
    I=island(); I.paint(top=Mix(('grass_block',8),('moss_block',3),noise=8,seed=61,jit=.2),bed=Mix(('sand',2),('gravel',3),('clay',1),noise=4,seed=3)); R=random.Random(8); I.path=np.zeros(I.X.shape,bool)
    ST=Mix((D+'stepping_stones',3),('gravel',2),('andesite',1.2),('mossy_cobblestone',.6),noise=2,seed=8)
    PV=Mix(('stone_bricks',3),('andesite',2),('gravel',1.4),('mossy_stone_bricks',.8),noise=3,seed=5)
    px,pz=CX-13,CZ-3
    path(I,[(CX+40,CZ+2),(CX+26,CZ+3),(CX+10,CZ+4),(CX-1,CZ-1)],2.3,PV,None,n=14)
    path(I,[(CX+8,CZ+4),(CX+4,CZ+8),(CX+2,CZ+13)],1.4,ST,n=10); path(I,[(CX-6,CZ+8),(CX-10,CZ+14),(CX-14,CZ+20)],1.2,ST,n=10); path(I,[(CX+12,CZ+4),(CX+16,CZ+9),(CX+20,CZ+13)],1.2,ST,n=10); path(I,[(CX+12,CZ+3),(CX+12,CZ-5)],1.3,ST,n=10); path(I,[(CX+12,CZ-30),(CX+4,CZ-32),(CX-8,CZ-24),(CX-10,CZ-16)],1.2,ST,n=12); path(I,[(CX+2,CZ+12),(CX-6,CZ+8),(CX-13,CZ+8)],1.2,ST,n=10)
    pagoda(px,pz,GY+2)
    for k,x in enumerate((CX+34,CX+28,CX+22,CX+16)): torii(x,I.h(x,CZ+3),CZ+3 if k else CZ+2,'east',4,8 if k else 9,big=k==0)
    teahouse(CX+2,I.h(CX+2,CZ+19),CZ+16,'north'); zen(I,CX+21,CZ+17)
    # arched bridge over the pond
    y=GY; bridge((CX+12,y+1,CZ-30),(CX+12,y+1,CZ-5),3,dict(deck=D+'red_painted_oak_planks',edge=D+'red_painted_oak_planks',under=D+'red_painted_oak_planks',slab=D+'red_painted_oak_planks_slab',rail=D+'red_painted_railing'),rise=4,step=5,thin=.55)
    for k in range(34):   # lotus and lily pads
        a,b=np.nonzero(I.wet); i=R.randrange(len(a)); x,z=int(I.x[b[i]]),int(I.z[a[i]]); w=int(I.water[a[i],b[i]])
        if get(x,w+1,z)==0 and x>CX-8: put1(x,w+1,z,'lily_pad' if R.random()<.55 else 'additionaladditions:lotus_lily')
    # hot spring: rocks, bamboo fence, steam
    hx,hz=CX-19,CZ+25
    for k in range(13):
        a=k*.4833; r=R.uniform(1,1.9); x,z=hx+math.cos(a)*6.4,hz+math.sin(a)*6.2
        if I.on(x,z) and not(-.9<math.atan2(math.sin(a+.9),math.cos(a+.9))<.2): ball(x,GY+.6,z,r,Mix(('andesite',3),('mossy_cobblestone',2),('stone',2),('tuff',1),seed=k),ry=r*1.1)
    for q in((-3,-5),(4,3),(-5,3)): 
        x,z=hx+q[0],hz+q[1]; yy=surf(x,z,GY-3,GY+4); put1(x,yy+1 if yy else GY+1,z,'campfire[lit=true]')
    bamboo(I,CX-31,CZ+12,8,60,R); bamboo(I,CX-31,CZ-20,8,56,R); bamboo(I,CX-22,CZ+34,6,26,R)
    # trees
    T=[]; tries=0
    while len(T)<34 and tries<900:
        tries+=1; a=R.uniform(0,6.28); d=47*math.sqrt(R.uniform(.12,1)); x,z=CX+math.cos(a)*d,CZ+math.sin(a)*d
        if not I.on(x,z): continue
        i,j=I.i(x,z)
        if I.f[i,j]<.05 or I.wet[max(0,i-2):i+3,max(0,j-2):j+3].any() or I.path[max(0,i-3):i+4,max(0,j-3):j+4].any() or math.hypot(x-px,z-pz)<15.5 or (abs(x-CX-2)<13 and CZ+9<z<CZ+32) or (abs(x-CX-21)<11 and abs(z-CZ-17)<9) or (abs(z-CZ-3)<8 and x>CX+8) or any(math.hypot(x-p,z-q)<6.4 for p,q in T): continue
        y=I.h(x,z)
        if any(get(x+dx,y+3,z+dz) for dx in(-2,0,2) for dz in(-2,0,2)): continue
        T.append((x,z)); n=len(T)
        if n%3!=0: sakura(round(x),y,round(z),R,n)
        else:
            lf=R.choice(['promenade:vermilion_maple_leaves','promenade:mikado_maple_leaves','promenade:vermilion_maple_leaves','ecologics:red_maple_leaves']); tree(round(x),y,round(z),h=R.uniform(6,9),crown=R.uniform(3.2,4.4),wood='promenade:maple_wood',leaf=lf+('[persistent=true]' if 'persistent' in B[lf]['p'] else ''),seed=n,trunk=.8,branches=5)
    # lanterns along the paths
    for (x,z) in((CX+36,CZ+7),(CX+30,CZ-2),(CX+23,CZ+8),(CX+15,CZ-1),(CX+5,CZ+10),(CX-1,CZ+11),(CX-9,CZ+12),(CX+9,CZ-4),(CX+15,CZ-31),(CX+9,CZ-31),(CX-4,CZ-27),(CX-12,CZ+16)):
        if I.on(x,z) and not I.wet[I.i(x,z)]:
            y=surf(x,z,GY-8,GY+6); 
            if y and name(get(x,y,z)).split(':')[1] in('grass_block','moss_block','gravel','short_grass','fern'): put1(x,y+1,z,'polished_andesite'); put1(x,y+2,z,'polished_andesite_slab' if 0 else D+'gray_roof_tiles_wall'); put1(x,y+3,z,D+'stone_lantern[facing=up]' if 0 else D+'paper_lamp'); put1(x,y+4,z,D+'gray_roof_tiles_slab[type=bottom]')
    scatter(I,[('short_grass',8),('fern',4),('pink_petals[flower_amount=4]',5),('pink_petals[flower_amount=2]',3),('azalea',.7),('flowering_azalea',.7),('lily_of_the_valley',.6),('blue_orchid',.6)],.42,seed=3,where=lambda X,Z:~I.path)
    I.rocks(6); return I
if __name__=='__main__':
    t=time.time(); build(); connect((CX-50,120,CZ-60,CX+60,260,CZ+60)); print(round(time.time()-t,1),kit.UNKNOWN)
    bx=(-272,110,CZ-60,CX+60,250,CZ+60)
    import threading
    A=dict(out='../pics/s_a.png',cam=(CX+58,204,CZ+48),look=(CX-2,186,CZ-2),box=bx,size=(1300,1000),fov=70); shot(**A)
    shot('../pics/s_b.png',cam=(CX+27,175,CZ-22),look=(CX-6,180,CZ-2),box=bx,size=(1300,800),fov=85)
    print(round(time.time()-t,1))
