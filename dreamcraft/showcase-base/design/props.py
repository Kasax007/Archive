"""Garden and street furniture"""
import math, random
import numpy as np
from kit import *; from land import *; from arch import *
FLOW=[('short_grass',10),('fern',3),('pink_tulip',1.2),('allium',1.5),('azure_bluet',1.3),('lily_of_the_valley',1.2),('oxeye_daisy',1),('cornflower',1),('lilac[half=lower]',.6,'lilac[half=upper]'),('peony[half=lower]',.6,'peony[half=upper]')]
MEADOW=[('short_grass',14),('tall_grass[half=lower]',2,'tall_grass[half=upper]'),('fern',2),('dandelion',1),('poppy',.8),('oxeye_daisy',1),('cornflower',.8),('azure_bluet',.8)]
def lamp(post,light,h=3,foot=None,arm=None):
    """returns a function that sets a lamp post on the ground (y = ground block)"""
    def f(x,y,z):
        if foot: put1(x,y+1,z,foot)
        for i in range(1 if not foot else 2,h+1): put1(x,y+i,z,post)
        put1(x,y+h+1,z,light)
    return f
LAMP_Q=lamp('quartz_pillar[axis=y]','additionallanterns:purple_amethyst_lantern',3,'dawnoftimebuilder:marble_wall')
def LAMP_Q(x,y,z):
    put1(x,y+1,z,'smooth_quartz'); put1(x,y+2,z,'dawnoftimebuilder:marble_wall'); put1(x,y+3,z,'dawnoftimebuilder:marble_wall'); put1(x,y+4,z,'additionallanterns:amethyst_lantern')
def bench(x,y,z,f,st_='smooth_quartz_stairs',n=3,side='smooth_quartz_slab'):
    """a seat facing f"""
    rx,rz=RIGHT[f]
    for i in range(n): u=i-n//2; put1(x+rx*u,y,z+rz*u,st(st_,facing=OPP[f],half='bottom'))
def fountain(x,y,z,r=6,stone=('smooth_quartz','smooth_quartz_stairs','smooth_quartz_slab'),tiers=3,floor='chisel:mosaic/prismarine' ,top='end_rod[facing=up]',rim='dawnoftimebuilder:marble_wall'):
    """round fountain; y = ground block level"""
    f=circle(x,z,r); f.fill(f.m,y-1,y-1,'smooth_quartz'); f.fill(f.m,y,y,'light_blue_glazed_terracotta' if 0 else 'prismarine'); e=f.edge(); f.fill(f.m,y+1,y+1,'water[level=0]'); f.fill(e,y,y+1,stone[0])
    P=np.pad(f.m,1); o=f.grow()&~f.m
    for a,b in zip(*np.nonzero(o)):
        px,pz=int(f.x[b]),int(f.z[a])
        for d,(dx,dz) in D4.items():
            if P[a+1+dz,b+1+dx]: put1(px,y+1,pz,st(stone[1],facing=d,half='bottom')); break
    yy=y+1; R=r
    for t in range(tiers):
        R=max(1,round(r*(.5-.17*t))); h=3+(t==0)
        for k in range(h): put1(x,yy+k,z,'quartz_pillar[axis=y]')
        if t==0:
            for (dx,dz) in D4.values(): put1(x+dx,yy,z+dz,stone[0]); put1(x+dx,yy+1,z+dz,'dawnoftimebuilder:marble_wall')
        yy+=h; c=circle(x,z,R); c.fill(c.m,yy-1,yy-1,'smooth_quartz_slab[type=top]'); ce=c.edge(); c.fill(ce,yy,yy,stone[0] if R>1 else 'smooth_quartz_slab'); c.fill(c.m&~ce,yy,yy,'water[level=0]'); put1(x,yy,z,'quartz_pillar[axis=y]')
        if R>1:
            for (dx,dz) in((1,1),(-1,-1),(1,-1),(-1,1)):
                qx,qz=x+round(dx*(R*.72)),z+round(dz*(R*.72)); put1(qx,yy,qz,'water[level=1]') 
                for k in range(yy-1,y+1,-1):
                    if get(qx+dx*0,k,qz)==0: pass
    put1(x,yy+1,z,'gold_block'); put1(x,yy+2,z,'questsicons:dream_star_pedestal' if 0 else 'magic_vibe_decorations:rubellite_star_ball'); return yy
def gazebo(x,y,z,r=4,R=None,h=5,floor='chisel:layer/quartz',post='quartz_pillar[axis=y]',rail='dawnoftimebuilder:marble_wall',base='smooth_quartz',roofh=6,light='additionallanterns:amethyst_lantern[hanging=true]'):
    f=circle(x,z,r+.6); f.fill(f.m,y,y,floor); e=f.edge(); f.fill(e,y,y,base); f.fill(f.m,y+1,y+h,'air')
    for k in range(8):
        a=(k+.5)*math.pi/4; px,pz=round(x+math.cos(a)*r),round(z+math.sin(a)*r)
        for i in range(1,h+1): put1(px,y+i,pz,post)
    for a,b in zip(*np.nonzero(e)):
        px,pz=int(f.x[b]),int(f.z[a])
        if get(px,y+1,pz)==0 and not(abs(px-x)<=1 or abs(pz-z)<=1): put1(px,y+1,pz,rail)
    f.fill(e,y+h+1,y+h+1,base); cone(x,z,r,y+h+2,roofh,R,over=1.3,flare=.6,tip=('gold_block','end_rod[facing=up]')); put1(x,y+h+1,z,base)
    for (dx,dz) in D4.values():
        for i in range(1,r): put1(x+dx*i,y+h+1,z+dz*i,base) if get(x+dx*i,y+h+1,z+dz*i)==0 else None
    put1(x,y+h,z,light)
def plaza(isle,x,z,r,pal=('polished_andesite','smooth_quartz','purpur_block'),y=None,spokes=8):
    """round paved place with rings and rays"""
    I=isle; d=np.hypot(I.X-x,I.Z-z); a=np.arctan2(I.Z-z,I.X-x); k=np.abs(((a/(2*math.pi)*spokes+.5)%1)-.5)*2*math.pi/spokes*d
    m=(d<=r+.3)&I.land
    for i,j in zip(*np.nonzero(m)):
        px,pz=int(I.x[j]),int(I.z[i]); q=d[i,j]; yy=int(I.T[i,j]) if y is None else y
        s=pal[1] if q>r-1 or (k[i,j]<.8 and q>2) else pal[2] if abs(q-r*.62)<.55 else pal[0]
        put1(px,yy,pz,pick(s,px,yy,pz)); I.path=getattr(I,'path',np.zeros(I.X.shape,bool)); I.path[i,j]=True
def bed(isle,x,z,r,flowers,edge='smooth_quartz_slab',ex=1,ez=1,soil='grass_block',seed=0):
    """round flower bed"""
    I=isle; d=np.hypot((I.X-x)/ex,(I.Z-z)/ez)
    for i,j in zip(*np.nonzero((d<=r+.3)&I.land)):
        px,pz=int(I.x[j]),int(I.z[i]); y=int(I.T[i,j]); e=d[i,j]>r-.9
        if e: put1(px,y+1,pz,edge)
        else: put1(px,y,pz,soil); fl=flowers[int(rnd(px,1,pz,seed)*len(flowers))]; 
        if not e:
            if isinstance(fl,tuple): put1(px,y+1,pz,fl[0]); put1(px,y+2,pz,fl[1])
            else: put1(px,y+1,pz,fl)
def hedge(isle,P,leaf='mcwfences:azalea_hedge',n=20,h=1,full='azalea_leaves[persistent=true]'):
    for (x,z) in smoothline(P,n):
        x,z=round(x),round(z)
        if isle.on(x,z):
            y=isle.T[isle.i(x,z)]
            for k in range(h): put1(x,y+1+k,z,full)
def star(cx,cy,cz,r,pal,core=None,arms=4,thick=.18):
    """a star with long rays along the axes and short diagonal ones"""
    g=G(cx-r,cy-r,cz-r,cx+r,cy+r,cz+r); X,Y,Z=np.abs(g.x-cx),np.abs(g.y-cy),np.abs(g.z-cz)
    m=np.zeros(g.v.shape,bool)
    for a,b,c in((X,Y,Z),(Y,X,Z),(Z,X,Y)): t=np.clip(1-a/(r+.01),0,1); w=thick*r*t**1.6; m|=(np.hypot(b+0*a,c+0*a)<=w+.15*(t>0))&(a<=r)
    q=r*.55; s=(np.abs(X-Y)<.6)&(Z<.6)&(X<=q*.62); m|=np.broadcast_to(s,m.shape); m|=(X+Y+Z)<=r*.42
    put(g,m,pal)
    if core: put(g,np.broadcast_to((X+Y+Z)<=r*.25,m.shape),core)
