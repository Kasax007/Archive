"""South-east island: the Reactor Works - fusion dome, cooling towers, machine halls, solar field, launch pad"""
import math, random, time
import numpy as np
import kit
from kit import *; from land import *; from arch import *; from props import *; from sculpt import *; from house import Fr
CX,CZ,GY=186,165,150
W1=Mix(('white_concrete',5),('rechiseled:iron_block_sheets',2),('chisel:tiles_small/white_concrete' if 'chisel:tiles_small/white_concrete' in B else 'white_concrete',1),noise=5,seed=3)
PANEL='rechiseled:iron_block_plated'; FRAME='rechiseled:iron_block_reinforced'; GRID='factory_blocks:sturdy'; HAZ='factory_blocks:hazard'; GREY='light_gray_concrete'; DARK='gray_concrete'; CY='sea_lantern'; TEAL='cyan_concrete'; COP='rechiseled:copper_block_lines' ; GL='connectedglass:clear_glass_light_blue' if 'connectedglass:clear_glass_light_blue' in B else 'light_blue_stained_glass'; CG='connectedglass:clear_glass_cyan' if 'connectedglass:clear_glass_cyan' in B else 'cyan_stained_glass'
FLOOR=Mix(('light_gray_concrete',3),('polished_andesite',.0001),('smooth_stone',3),noise=4,seed=8)
def gdome(x,y,z,r,ribs=12,glass=GL,rib='white_concrete',ring=4,base=5,sq=.92):
    """glass dome with meridians and rings, standing on a wall ring"""
    g=G(x-r-1,y,z-r-1,x+r+1,y+base+int(r*sq)+2,z+r+1); X,Z=g.x-x,g.z-z; Y=g.y-y-base; d=np.hypot(X,Z); D=np.where(Y>0,np.sqrt(d**2+(Y/sq)**2),d); sh=(D<=r+.35)&(D>r-.75); a=np.arctan2(Z,X); per=2*math.pi/ribs; da=np.abs((a/per+.5)%1-.5)*per*d
    rb=(da<.62)|((np.round(Y)%ring==0)&(Y>0))|(d<1.6); put(g,(D<=r-.75)&(g.y>y),'air'); put(g,sh&~rb,glass); put(g,sh&rb,rib)
    b=sh&(Y<=0); put(g,b,W1); put(g,b&(Y==0),HAZ if 0 else TEAL); put(g,b&(np.round(Y)==-2)&(da>2.0),CG)
    f=circle(x,z,r+1); o=f.m&~circle_mask(f,x,z,r); f.fill(o,y,y+1,DARK); return
def circle_mask(f,x,z,r): return np.hypot(f.X-x,f.Z-z)<=r+.35
def streaks(x,z,h,seed=17):
    """bare concrete in the weather: fine ribs, grey streaks of rain below the crown and of damp above the ground"""
    def f(px,pz,k):
        b=int((math.atan2(pz-z,px-x)/(2*math.pi)+.5)*56)%56; t,u=rnd(b,1,0,seed),rnd(b,2,0,seed)
        if u<.42 and k>=h-9-h*(.1+.45*t*t) or u>.72 and k<5+h*(.08+.28*t): return 'light_gray_concrete'
        return 'calcite' if b%4==0 else 'white_concrete'
    return f
def cooling(x,y,z,r0,r1,r2,h,stripe=True):
    """hyperbolic cooling tower with a red-white crown and steam"""
    wall=streaks(x,z,h)
    for k in range(h+1):
        t=k/h; tm=.72; q=((t-tm)/tm)**2 if t<tm else ((t-tm)/(1-tm))**2*.35; r=r1+(r0-r1)*q if t<tm else r1+(r2-r1)*((t-tm)/(1-tm))**1.6
        c=circle(x,z,r); e=c.edge()|(c.edge(n=2)&(k<3)); col=None
        if k in(h-2,h-3,h-4) : col='red_concrete'
        if k in(h-5,h-6): col='white_concrete'
        if k in(h-7,h-8): col='red_concrete'
        if k==h: col=DARK
        if k<5: 
            for a,b in zip(*np.nonzero(e)):
                px,pz=int(c.x[b]),int(c.z[a]); an=math.atan2(pz-z,px-x); 
                if abs((an/(math.pi/10)+.5)%1-.5)<.27 or k==4: put1(px,y+k,pz,DARK if k<4 else 'white_concrete')
        elif col: c.fill(e,y+k,y+k,col)
        else:
            for a,b in zip(*np.nonzero(e)): px,pz=int(c.x[b]),int(c.z[a]); put1(px,y+k,pz,wall(px,pz,k))
        c.fill(c.m&~e,y+k,y+k,'water[level=0]' if k==0 else 'air')
    c=circle(x,z,r1-1.2); yy=y+h-9; c.fill(c.m,yy-1,yy-1,'hay_block[axis=y]'); g=circle(x,z,r1-1.2); g.fill(g.m&((g.X+g.Z)%2==0),yy,yy,'campfire[lit=true,signal_fire=true]'); g.fill(g.m&((g.X+g.Z)%2!=0),yy,yy,'white_concrete')
def hall(x,y,z,f,hw,d,wall=6,accent=TEAL,name_=None,doorw=3,rib=5):
    """barrel-vaulted machine hall: glass vault between white ribs"""
    F=Fr(x,y,z,f); F.fill(-hw-1,-3,-1,hw+1,0,d,DARK); F.fill(-hw,0,0,hw,0,d-1,FLOOR); F.fill(-hw-1,1,-2,hw+1,wall+hw+2,d,'air')
    for w in range(d):
        rb=w%rib==0 or w==d-1
        for sd in(-1,1):
            for v in range(1,wall+1): F.set(sd*hw,v,w,FRAME if rb else (CG if v in(3,4) and 1 else W1) if v>1 else accent)
            if rb:
                for v in range(1,wall+2): F.set(sd*(hw+1),v,w,'white_concrete' if v<=wall else dirs(st('smooth_quartz_stairs',facing='{l}' if sd>0 else '{r}',half='bottom'),f))
        for u in range(-hw,hw+1):
            for v in range(0,hw+2):
                D=math.hypot(u,v*1.18)
                if hw-.55<D<=hw+.5 and v>=0:
                    F.set(u,wall+1+v,w,'white_concrete' if rb else accent if u==0 and 0 else GL)
                    if rb and False: pass
    for w in(0,d-1):   # end walls
        for u in range(-hw,hw+1):
            for v in range(1,wall+hw+2):
                q=v-wall-1
                if (q<0 and abs(u)<hw) or (q>=0 and math.hypot(u,q*1.18)<=hw-.55): F.set(u,v,w,W1 if v<=wall else (CG if (u%3 and v%4) else FRAME))
    for v in range(1,doorw+3):   # gate
        for u in range(-doorw-1,doorw+2):
            if abs(u)==doorw+1 or v==doorw+2: F.set(u,v,0,HAZ); 
            else: F.set(u,v,0,'air')
    for u in range(-doorw-1,doorw+2): F.set(u,doorw+3,-1,accent)
    F.set(0,doorw+4,0,CY); F.set(-1,doorw+4,0,CY); F.set(1,doorw+4,0,CY)
    for w in range(3,d-2,5):
        for sd in(-1,1): F.set(sd*(hw-1),wall,w,CY)
    return F
def rocket(x,y,z,h=30,r=4.2):
    f=circle(x,z,9); f.fill(f.m,y,y,'gray_concrete'); f.fill(f.edge(),y,y,HAZ); c=circle(x,z,5); c.fill(c.edge(),y,y,'red_concrete')
    for k in range(h+1):
        t=k/h; R=r*(.72+.28*min(1,t/.18)) if t<.18 else r if t<.62 else r*max(0,1-((t-.62)/.38)**1.75); c=circle(x,z,R) if R>.4 else None
        if c is None: put1(x,y+6+k,z,'red_concrete'); continue
        col='red_concrete' if t>.72 or .16<t<.22 else 'light_gray_concrete' if t<.05 else 'white_concrete'; c.fill(c.m,y+6+k,y+6+k,col)
    for k in range(4): c=circle(x,z,1.4+k*.35); c.fill(c.m,y+5-k,y+5-k,'orange_stained_glass' if k else 'gray_concrete') if k<2 else None
    for (dx,dz) in D4.values():   # fins and window
        for k in range(12):
            q=int(max(0,5.5-k*.5))
            for j in range(1,q+1): put1(x+dx*(3+j),y+2+k,z+dz*(3+j),'red_concrete')
    for k in(18,19,20):
        for q in(-1,0,1):
            if abs(q)+abs(k-19)<2: put1(x+q,y+6+k-1,z+4,'light_blue_stained_glass'); put1(x-4,y+6+k-1,z+q,'light_blue_stained_glass')
    put1(x,y+7+h,z,'iron_block'); put1(x,y+8+h,z,'end_rod[facing=up]')
    # gantry
    gx=x+8
    for k in range(1,27):
        for (dx,dz) in((0,-1),(0,1),(2,-1),(2,1)): put1(gx+dx,y+k,z+dz,'factory_blocks:rusty_scaffold' if k%4==0 else 'iron_bars')
        if k%8==0:
            for dx in range(-4,3): put1(gx+dx,y+k,z,'factory_blocks:grate')
def solar(x,y,z,n=3,m=4,step=5,panel='techreborn:quantum_solar_panel'):
    for i in range(n):
        for j in range(m):
            px,pz=x+i*step,z+j*step
            if surf(px,pz) is None: continue
            gy=surf(px,pz)
            for k in range(1,3): put1(px,gy+k,pz,'iron_bars' if k<2 else FRAME)
            for dx in(-1,0,1):
                for dz in(-1,0,1): put1(px+dx,gy+3,pz+dz,panel)
def mast(x,y,z,h=44):
    for k in range(h):
        w=2 if k<h*.35 else 1 if k<h*.75 else 0
        if w:
            for (dx,dz) in((-w,-w),(w,-w),(-w,w),(w,w)): put1(x+dx,y+1+k,z+dz,'iron_bars' if k%2 else 'white_concrete' if (k//6)%2 else 'red_concrete')
            if k%3==0:
                for q in range(-w,w+1):
                    for (a,b) in((q,-w),(q,w),(-w,q),(w,q)): put1(x+a,y+1+k,z+b,'red_concrete' if (k//6)%2==0 else 'white_concrete')
        else: put1(x,y+1+k,z,'red_concrete' if (k//3)%2 else 'white_concrete')
    put1(x,y+1+h,z,'redstone_lamp[lit=true]' if 0 else 'red_stained_glass'); put1(x,y+2+h,z,'end_rod[facing=up]')
    for (k,dx,dz) in((24,3,0),(29,0,3),(33,-3,0)):   # dishes
        c=(x+dx,y+k,z+dz)
        for a in range(-2,3):
            for b in range(-2,3):
                if a*a+b*b<=5: put1(c[0]+(dx//3)*(1+(a*a+b*b)//3) if dx else c[0]+a,c[1]+b,c[2]+(dz//3)*(1+(a*a+b*b)//3) if dz else c[2]+a,'white_concrete')
def island():
    I=Isle(CX,CZ,64,GY,46,15,amp=3,wob=.24,edge=.05); I.flat(CX,CZ,44,GY,12); I.add(140,132,10,.4); return I
def build():
    I=island(); I.paint(top=Mix(('grass_block',6),('coarse_dirt',.4),('light_gray_concrete_powder',.0001),noise=8,seed=4)); P=Mix(('light_gray_concrete',3),('smooth_stone',3),('polished_andesite',2),noise=4,seed=9,jit=.5); ED='white_concrete'
    L=lambda x,y,z:(put1(x,y+1,z,DARK),put1(x,y+2,z,'iron_bars'),put1(x,y+3,z,'iron_bars'),put1(x,y+4,z,'iron_bars'),put1(x,y+5,z,CY))
    ring=[(CX+math.cos(a)*27,CZ+math.sin(a)*27) for a in np.linspace(0,2*math.pi,25)]
    path(I,ring,2.6,P,ED,n=6,lamps=L,every=14)
    for p in((140,132),(CX-46,CZ+8),(CX+10,CZ+50),(CX+48,CZ-4),(CX+6,CZ-50)): d=(p[0]-CX,p[1]-CZ); q=math.hypot(*d); path(I,[(CX+d[0]/q*27,CZ+d[1]/q*27),(CX+d[0]/q*(q+27)/2+2,CZ+d[1]/q*(q+27)/2),p],2.4,P,ED,lamps=L,every=12)
    # fusion dome
    r=19; f=circle(CX,CZ,r+4); f.fill(f.m,GY-6,GY,DARK); f.fill(f.m,GY,GY,P); f.fill(f.edge(),GY,GY,HAZ); gdome(CX,GY,CZ,r,16)
    c=circle(CX,CZ,r-1); c.fill(c.m,GY,GY,'white_concrete'); c.fill(c.m&(np.hypot(c.X-CX,c.Z-CZ)>12)&(np.hypot(c.X-CX,c.Z-CZ)<13.3),GY,GY,HAZ); 
    g=G(CX-12,GY+1,CZ-12,CX+12,GY+12,CZ+12); d=np.hypot(np.hypot(g.x-CX,g.z-CZ)-8,g.y-(GY+6)); a=np.arctan2(g.z-CZ,g.x-CX); seg=np.abs(((a/(math.pi/6))+.5)%1-.5)<.2; put(g,(d<=3.2),FRAME); put(g,(d<=3.2)&seg,'techreborn:fusion_coil'); put(g,(d<=1.6),'magenta_stained_glass' if 0 else 'light_blue_stained_glass'); put(g,d<=.8,CY)
    for k in range(6): A=k*math.pi/3+.26; line3((CX+math.cos(A)*8,GY+1,CZ+math.sin(A)*8),(CX+math.cos(A)*8,GY+3,CZ+math.sin(A)*8),DARK,1)
    c=circle(CX,CZ,2.4); c.fill(c.m,GY+1,GY+2,DARK); line3((CX,GY+2,CZ),(CX,GY+20,CZ),CY,1.2,.8)
    # doors of the dome
    for f_ in D4:
        dx,dz=D4[f_]; rx,rz=RIGHT[f_]
        for q in(r-1,r,r+1):
            for u in range(-2,3):
                for v in range(1,5): put1(CX+dx*q+rx*u,GY+v,CZ+dz*q+rz*u,'air' if abs(u)<2 and v<4 else HAZ)
    hall(CX-34,GY,CZ-9,'east' if 0 else 'south',10,30) if 0 else None
    hall(CX-29,GY,CZ+8,'east',9,28,accent=TEAL); hall(CX+4,GY,CZ+30,'north',9,28,accent='orange_concrete'); hall(CX+30,GY,CZ-6,'west',9,26,accent='lime_concrete')
    cooling(CX-24,GY,CZ-38,11,7,8.5,34); cooling(CX+2,GY,CZ-46,9,5.6,7,27)
    rocket(CX+38,GY,CZ+30); mast(CX+40,GY,CZ-34); solar(CX-46,GY,CZ+22,3,5)
    # pipes from the towers to the dome
    for (x0,z0) in((CX-24,CZ-28),(CX+2,CZ-37)):
        d=(CX-x0,CZ-z0); q=math.hypot(*d); e=(x0+d[0]*(1-20/q),z0+d[1]*(1-20/q)); body([(x0,GY+4,z0,1.5),((x0+e[0])/2,GY+7,(z0+e[1])/2,1.5),(e[0],GY+4,e[1],1.5)],Mix(('rechiseled:copper_block_smooth',5),('factory_blocks:rgrate',.5),seed=3))
    R=random.Random(3); sp=[]
    for _ in range(500):
        a=R.uniform(0,6.28); q=64*math.sqrt(R.random()); x,z=CX+math.cos(a)*q,CZ+math.sin(a)*q
        if not I.on(x,z) or I.f[I.i(x,z)]<.05: continue
        i,j=I.i(x,z); y=I.h(x,z)
        if I.path[max(0,i-4):i+5,max(0,j-4):j+5].any() or any(math.hypot(x-p,z-w)<8 for p,w in sp) or any(get(x+dx,y+k,z+dz) for dx in(-4,-2,0,2,4) for dz in(-4,-2,0,2,4) for k in(1,3,6)): continue
        sp.append((x,z)); tree(round(x),y+1,round(z),h=R.uniform(7,10),crown=R.uniform(3,4),wood='birch_wood',leaf=Mix(('birch_leaves[persistent=true]',3),('azalea_leaves[persistent=true]',1),seed=len(sp)),seed=len(sp),trunk=.7,branches=4)
        if len(sp)>16: break
    scatter(I,MEADOW,.3,sc=9,seed=6); I.rocks(8); return I
if __name__=='__main__':
    t=time.time(); build(); connect((CX-70,GY-10,CZ-68,271,230,CZ+72)); print(round(time.time()-t,1),kit.UNKNOWN)
    bx=(CX-75,GY-50,CZ-72,271,240,247)
    shot('../pics/t_a.png',cam=(CX-88,228,CZ-62),look=(CX,156,CZ),box=bx,size=(1350,1000),fov=66)
    shot('../pics/t_b.png',cam=(CX-36,160,CZ-14),look=(CX,165,CZ+4),box=bx,size=(1250,850),fov=85)
    print(round(time.time()-t,1))
