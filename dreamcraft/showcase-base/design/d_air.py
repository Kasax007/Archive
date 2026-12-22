"""In the sky: the airship 'Dreamcraft', the balloon station above the lagoon and the waypoint islet"""
import math, random, time
import numpy as np
import kit
from kit import *; from land import *; from arch import *; from props import *; from house import *
from d_beach import RA
def balloon(x,y,z,r=6,cols=('red_wool','white_wool'),seed=0,n=12,swirl=0.,basket=True):
    """hot-air balloon; y = floor of the basket"""
    y0=y+7; H=r*2.25; g=G(x-r-1,y0,z-r-1,x+r+1,y0+H+1,z+r+1); v=(g.y-y0)/H; prof=np.where(v>.55,np.sqrt(np.clip(1-((v-.55)/.47)**2,0,1)),.26+.74*np.clip(np.sin(np.clip(v/.55,0,1)*math.pi/2),0,1)**1.25)*r
    d=np.hypot(g.x-x,g.z-z); m=(d<=prof+.3)&(v<=1.02); inn=(d<=prof-.8)&(v<.95); a=np.arctan2(g.z-z,g.x-x)/(2*math.pi)+.5+swirl*v; k=(np.floor(a*n).astype(int))%len(cols); sh=m&~inn
    for i,c in enumerate(cols): put(g,sh&(np.broadcast_to(k,m.shape)==i),c)
    put(g,inn&(g.y<=y0+1),'air'); 
    if basket:
        fill(x-1,y,z-1,x+1,y,z+1,'spruce_planks')
        for dx in range(-1,2):
            for dz in range(-1,2):
                if max(abs(dx),abs(dz))==1: put1(x+dx,y+1,z+dz,'barrel[facing=up]' if (dx,dz) in((1,1),) else 'dawnoftimebuilder:thatch_wheat' if 0 else 'spruce_trapdoor[half=bottom,open=true,facing='+('west' if dx==1 else 'east' if dx==-1 else 'north' if dz==1 else 'south')+']')
        for sx in(-1,1):
            for sz in(-1,1):
                for yy in range(y+1,y0+1): 
                    if get(x+sx,yy,z+sz)==0 or yy==y+1: put1(x+sx,yy,z+sz,'dark_oak_fence' if yy<=y+2 else 'iron_chain[axis=y]')
        put1(x,y0-1,z,'lantern[hanging=true]'); put1(x,y0,z,'iron_chain[axis=y]'); put1(x,y0+1,z,'dark_oak_planks')
    import d_night; d_night.balloon(x,y,z,r,n,swirl)
def airship(x,y,z,f='west',L=40,seed=0):
    """a big ship under a striped envelope; f = where the bow points; y = deck"""
    F=Fr(x,y,z,f); H2=L//2; K=Mix((RA+'teak_planks',3),('dark_oak_planks',3),seed=5); T='stripped_dark_oak_log'
    wid=lambda t:5.2*(1-max(0,(t-.55)/.45)**2.0)*(1-.25*max(0,(.18-t)/.18)); keel=lambda t:-6.2+4.8*max(0,(t-.62)/.38)**2+1.6*max(0,(.15-t)/.15); sheer=lambda t:0+3*max(0,(t-.66)/.34)**1.5+(3 if t<.24 else 0)
    for i in range(L+1):
        t=i/L; w=-(i-H2); hw=wid(t); top=round(sheer(t)); lo=round(keel(t))
        for v in range(lo,top+2):
            q=np.clip((v-keel(t)+.5)/max(1,(0-keel(t))),0,1)**.5*hw; n=int(round(q))
            for u in range(-n,n+1):
                if v==top+1:
                    if abs(u)==n: F.set(u,v,w,'dark_oak_fence' if i%5 else T+'[axis=y]'); 
                    elif i in(0,): F.set(u,v,w,'dark_oak_fence')
                    continue
                n2_=int(round(np.clip((v-1-keel(t)+.5)/max(1,(0-keel(t))),0,1)**.5*hw)); side=abs(u)>=n or abs(u)>n2_ or v==lo or i in(0,L)
                F.set(u,v,w,('gold_block' if v==top and i%5==0 and abs(u)==n else T+'[axis={n}]' if v in(top,-3) and abs(u)==n else K) if side else ('spruce_planks' if v in(top,-4) else 'air'))
        if i%5==2 and .15<t<.8:
            for s in(-1,1): u=int(round(hw*np.clip((-1-keel(t)+.5)/max(1,-keel(t)),0,1)**.5)); F.set(s*u,-1,w,'yellow_stained_glass'); F.set(s*u,-2,w,'yellow_stained_glass')
    for k in range(10): F.set(0,round(sheer(1))+1+k//3,-(L-H2)-k,T+'[axis={n}]')
    F.set(0,round(sheer(1))+5,-(L-H2)-10,'end_rod[facing={f}]')
    # stern cabin and helm
    for u in range(-3,4):
        for v in range(1,3): F.set(u,v,H2,'yellow_stained_glass' if u%2 else T+'[axis=y]')
    F.set(0,4,H2-3,RA+'ship_wheel[facing={b}]'); F.set(0,4,H2-4,T+'[axis=y]'); F.set(0,5,H2-4,RA+'ship_lantern[hanging=false]'); F.set(2,4,H2-3,RA+'chart_table[facing={f}]'); F.set(-2,4,H2-2,'cartography_table')
    for (u,i,q) in((-2,16,'barrel[facing=up]'),(-3,17,'barrel[facing=up]'),(3,20,RA+'wooden_crate[facing={f}]'),(3,21,RA+'wooden_crate[facing={f}]'),(-2,26,RA+'rope_coil'),(2,27,'cratedelight:apple_crate' if 'cratedelight:apple_crate' in B else 'hay_block'),(0,30,RA+'ship_bell[facing={b}]')): F.set(u,round(sheer(i/L))+1,-(i-H2),q)
    # stairs to the rear deck
    for s in(-3,3):
        for k in range(3): F.set(s,1+k,H2-10+k-0,'spruce_stairs[facing={b}]'); [F.set(s,1+j,H2-10+k,'spruce_planks') for j in range(k)]
    # envelope
    ey=26; La,Rr=33,11.5; X=F.p(0,ey,0); ax=2 if f in('north','south') else 0; g=G(X[0]-(La if ax==0 else Rr)-2,X[1]-Rr-2,X[2]-(La if ax==2 else Rr)-2,X[0]+(La if ax==0 else Rr)+2,X[1]+Rr+2,X[2]+(La if ax==2 else Rr)+2)
    A=(g.x-X[0]) if ax==0 else (g.z-X[2]); C=(g.z-X[2]) if ax==0 else (g.x-X[0]); Yv=g.y-X[1]; sg=D4[f][0] if ax==0 else D4[f][1]; A=A*sg; ta=A/La; pr=np.sqrt(np.clip(1-np.abs(ta)**2.3,0,1))*np.where(A<0,1-.22*np.clip(-ta,0,1)**2,1); q=np.sqrt(C**2+Yv**2)/np.maximum(pr*Rr,.01); m=(q<=1)&(pr>.02); q2=np.sqrt(C**2+Yv**2)/np.maximum(np.sqrt(np.clip(1-np.abs(A/(La-1.2))**2.3,0,1))*np.where(A<0,1-.22*np.clip(-ta,0,1)**2,1)*Rr-1.2,.01); sh=m&(q2>1); an=np.arctan2(Yv,C)/(2*math.pi)+.5; k=np.floor(an*20).astype(int)%2; one=np.ones(m.shape,bool)
    put(g,sh&one&(k==0),'purple_wool'); put(g,sh&one&(k==1),'magenta_wool' if 0 else 'white_wool'); put(g,sh&((np.abs(A-14)<.8)|(np.abs(A+14)<.8)|(np.abs(A)<.8)),'yellow_wool'); put(g,sh&(ta>.86),'gold_block'); put(g,sh&(ta<-.92),'gold_block')
    # star emblem on both flanks
    st5=lambda a,b:min(abs(a)+.0,99)
    for s in(-1,1):
        for da in range(-6,7):
            for dv in range(-6,7):
                rr=math.hypot(da,dv); th=math.atan2(dv,da); w5=2.5+3.6*abs(math.cos(2*th))**6 if 0 else 1.6+4.4*max(0,math.cos(2*(th))**8)
                if rr<=w5:
                    for c in range(13,3,-1):
                        P=(X[0]+(7+da)*sg if ax==0 else X[0]+s*c, X[1]+dv+1, X[2]+s*c if ax==0 else X[2]+(7+da)*sg)
                        if get(*P) and 'wool' in name(get(*P)): put1(*P,'gold_block' if rr>w5-1.2 else 'sea_lantern'); break
    # fins and propellers
    for (ua,va) in((0,1),(0,-1),(1,0),(-1,0)):
        for i in range(0,13):
            for h in range(3,3+int(9*(1-i/16))): 
                a=-La+i+1; rr=float(np.sqrt(max(0,1-abs(a/La)**2.3)))*Rr*.8
                if h>=rr-1: F.set(ua*h,ey+va*h,-a if 0 else -a,'purple_wool' if h<11-i*.6 else 'yellow_wool') if h<=12-i*.5 else None
    for s in(-1,1):
        for k in range(5,9): F.set(s*k,-1,8,T+'[axis={a}]')
        for (du,dv) in((0,0),(0,1),(0,-1),(0,2),(0,-2),(1,0),(-1,0),(2,0),(-2,0),(1,1),(-1,-1)): F.set(s*8+du,-1+dv,9,'waxed_copper_block' if (du,dv)==(0,0) else 'waxed_cut_copper')
        F.set(s*8,-1,10,'lightning_rod[facing={b}]')
    # ropes
    for i in range(4,L-3,4):
        t=i/L; hw=int(round(wid(t))); w=-(i-H2); y1=round(sheer(t))+1
        for s in(-1,1):
            for v in range(y1+1,ey+3):
                c=s*(hw+(1 if v>y1+8 else 0)); 
                if F.get(c,v,w)==0: F.set(c,v,w,'iron_chain[axis=y]')
                else: break
    for i in(8,16,24,32): F.set(0,round(sheer(i/L))+4,-(i-H2),'air')
    import d_night; d_night.airship(F,ey,La,Rr,wid,sheer,L,H2)
def station():
    """platform with balloons high above the lagoon; the elevator in the middle leads down to the beach"""
    x,z,y=-150,-128,168; f=circle(x,z,9); f.fill(f.m,y,y,Mix(('spruce_planks',5),('stripped_spruce_wood[axis=x]',1),seed=2)); f.fill(f.edge(),y,y,'stripped_dark_oak_wood[axis=y]'); f.fill(f.edge(),y+1,y+1,'dark_oak_fence'); f.fill(f.m,y-1,y-1,'dark_oak_planks'); lathe(x,z,y-15,[(0,.3),(6,2),(12,6),(14,8.4)],Mix(('stone',3),('andesite',2),('mossy_cobblestone',1),noise=4,seed=3))
    c=circle(x,z,2); c.fill(c.m,y,y,'smooth_quartz'); put1(x,y,z,'elevatorid:elevator_light_blue'); gazebo(x,y,z,3,h=5) if 0 else None
    for a in range(4): px,pz=round(x+math.cos(a*math.pi/2+.785)*3),round(z+math.sin(a*math.pi/2+.785)*3); [put1(px,y+v,pz,'dark_oak_fence') for v in(1,2,3)]; put1(px,y+4,pz,'lantern')
    for k,(dx,dz,r,cols,sw) in enumerate(((-17,5,7,('red_wool','orange_wool','yellow_wool','lime_wool','light_blue_wool','purple_wool'),.35),(4,-18,6,('light_blue_wool','white_wool'),0.),(-9,-15,6,('pink_wool','white_wool','magenta_wool'),-.25))):
        bx,bz=x+dx,z+dz; balloon(bx,y+2+k,bz,r,cols,seed=k,swirl=sw,n=12)
        for p in line3((bx,y+1,bz),(x+dx*.5,y,z+dz*.5),.4):   # gangway
            for o in(0,1): 
                q=(round(p[0])+(o if abs(dz)>abs(dx) else 0),y,round(p[2])+(o if abs(dx)>=abs(dz) else 0))
                if math.hypot(q[0]-x,q[2]-z)>8.6 and max(abs(q[0]-bx),abs(q[2]-bz))>1: put1(*q,'spruce_slab[type=top]')
    return x,z,y
def waypoint():
    """'Where it all began': islet between the bridges with a view of the first little base below"""
    I=Isle(-80,-2,16,170,20,91,wob=.25,amp=1.5,rim=3); I.flat(-80,-2,9,170,4); I.paint(); I.rocks(4,2); plaza(I,-80,-2,7,pal=('polished_andesite','smooth_quartz','purpur_block'),y=170); 
    put1(-80,171,-2,'waystones:waystone[half=lower,facing=north]' if 'waystones:waystone' in B else 'smooth_quartz')
    for a in range(6): px,pz=round(-80+math.cos(a*1.047+.5)*9),round(-2+math.sin(a*1.047+.5)*9); (LAMP_Q(px,surf(px,pz),pz) if I.on(px,pz) else None)
    scatter(I,FLOW,.5,seed=2); return I
def build(load=True):
    airship(-30,196,-148,'west'); 
    for (x,y,z,r,c,s) in((-60,214,-200,6,('orange_wool','yellow_wool'),.3),(-215,196,-85,6,('cyan_wool','white_wool','blue_wool'),.0),(20,206,-215,5,('lime_wool','white_wool'),.25),(-118,205,-60,5,('red_wool','white_wool'),0.),(-250,214,-190,6,('purple_wool','pink_wool'),.4),(135,214,235,6,('light_blue_wool','yellow_wool'),.3)): balloon(x,y,z,r,c,swirl=s)
    station(); return waypoint()
if __name__=='__main__':
    t=time.time(); build(); bx=(-272,130,-247,60,300,30); connect(bx); print(round(time.time()-t,1),kit.UNKNOWN)
    shot('../pics/a_a.png',cam=(-66,205,-96),look=(-30,207,-148),box=bx,size=(1300,900),fov=80)
    shot('../pics/a_b.png',cam=(-122,186,-98),look=(-153,176,-131),box=bx,size=(1200,900),fov=80)
    print(round(time.time()-t,1))
