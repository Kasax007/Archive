"""North-east island: The End Reach - a dragon coiled around the star tower"""
import math, random, time
import numpy as np
import kit
from kit import *; from land import *; from arch import *; from props import *; from sculpt import *
CX,CZ,GY=212,-150,196
ETOP=Mix(('end_stone',5),('betterend:chorus_nylium',4),('betterend:end_moss',1.5),('betterend:pink_moss',1.5),noise=12,seed=3,jit=.35)
EUND=lambda s,y,d:rock(s,y,d,[Mix(('end_stone',5),('betterend:endstone_dust',1),('end_stone_bricks',.4),noise=6,seed=s),Mix(('end_stone',3),('betterend:violecite',2),noise=9,seed=s+1),Mix(('betterend:violecite',3),('purpur_block',.8),('betterend:umbralith',1),noise=8,seed=s+2),Mix(('betterend:umbralith',2),('obsidian',2),('crying_obsidian',.5),noise=6,seed=s+3)])
DR=Mix(('chisel:tiles_small/black_concrete',3),('betterend:umbralith_tiles',3),('betterend:violecite_tiles',1.1),('chisel:cracked/black_concrete',2),noise=2.2,seed=9,jit=.7)
BELLY=Mix(('betterend:violecite_tiles',3),('purple_concrete',1),('betterend:violecite_brick',2),noise=2,seed=8,jit=.8)
WING=Mix(('chisel:twist/purple_concrete',3),('purple_concrete',2),('magenta_concrete',.35),('purple_wool',1.5),noise=5,seed=7,jit=.5)
WALL=Mix(('end_stone_bricks',4),('betterend:end_stone_brick_weathered',1.2),('chisel:small_bricks/end_stone',1.6),noise=4,seed=2); PUR='purpur_block'
def tower(x,z,y0,h,r=8):
    f=circle(x,z,r+.4)
    for k in range(-6,h): 
        c=circle(x,z,r+.4+(1 if k<2 else 0)); e=c.edge(n=2); c.fill(e,y0+k,y0+k,WALL if k%12 not in(10,11) else PUR); c.fill(c.m&~e,y0+k,y0+k,'air' if k>0 and k%12!=0 else 'purpur_block' if (k%12==0) else WALL)
    for a in range(8):   # ribs
        A=a*math.pi/4; px,pz=x+math.cos(A)*(r+1),z+math.sin(A)*(r+1)
        for k in range(-4,h+3): put1(round(px),y0+k,round(pz),'purpur_pillar[axis=y]')
        for k in(h+3,h+4): put1(round(px),y0+k,round(pz),'end_rod[facing=up]' if k==h+4 else PUR)
    for k in range(4,h-4,12):   # windows
        for a in range(8):
            A=(a+.5)*math.pi/4
            for q in(r,r-1):
                for v in range(5): put1(round(x+math.cos(A)*q),y0+k+v,round(z+math.sin(A)*q),'magenta_stained_glass' if q==r or v not in(0,4) else 'pearlescent_froglight[axis=y]')
    return y0+h
def endtree(x,y,z,h,R):
    """tenanea-like tree with hanging blossoms"""
    top=[(x,y-1,z,1.3),(x+R.uniform(-2,2),y+h*.5,z+R.uniform(-2,2),1.),(x+R.uniform(-3,3),y+h,z+R.uniform(-3,3),.7)]; s=body(top,'betterend:tenanea_bark[axis=y]' if 'betterend:tenanea_bark' in B else 'stripped_warped_hyphae[axis=y]')
    for _ in range(5):
        a=R.uniform(0,6.28); d=R.uniform(1,3.6); cx,cy,cz=s[-1][0]+math.cos(a)*d,s[-1][1]+R.uniform(-1.5,1.5),s[-1][2]+math.sin(a)*d; ball(cx,cy,cz,R.uniform(2,3.1),'betterend:tenanea_leaves[persistent=true]' if 'persistent' in B['betterend:tenanea_leaves']['p'] else 'betterend:tenanea_leaves')
        for _ in range(5):
            px,pz=round(cx+R.uniform(-2,2)),round(cz+R.uniform(-2,2)); yy=round(cy)
            while get(px,yy,pz) and yy>cy-5: yy-=1
            L=R.randint(2,5)
            for q in range(L):
                if get(px,yy-q,pz)==0: put1(px,yy-q,pz,FLW(q,L))
def FLW(q,L):
    p=B['betterend:tenanea_flowers']['p']; v=p.get('shape'); return 'betterend:tenanea_flowers'+(f"[shape={'top' if q==0 else 'bottom' if q==L-1 else 'middle'}]" if v else '')
def island():
    I=Isle(CX,CZ,48,GY,54,13,amp=5,wob=.3,edge=.05); I.flat(CX+4,CZ-4,17,GY,12); I.add(174,-116,8,.4); I.paint(top=ETOP,sub='end_stone',under=EUND(13,GY,54)); return I
def build():
    I=island(); R=random.Random(12); tx,tz=CX+4,CZ-4
    PATH=Mix(('end_stone_bricks',3),('purpur_block',2),('chisel:small_bricks/end_stone' ,2),noise=3,seed=4,jit=.7)
    plaza(I,tx,tz,16,('end_stone_bricks','purpur_block','magenta_glazed_terracotta' if 0 else 'purple_glazed_terracotta' if 0 else 'betterend:violecite_tiles'))
    path(I,[(tx-12,tz+12),(190,-130),(174,-116)],2.4,PATH,'purpur_block',lamps=lambda x,y,z:(put1(x,y+1,z,'purpur_pillar[axis=y]'),put1(x,y+2,z,'end_stone_brick_wall'),put1(x,y+3,z,'end_stone_brick_wall'),put1(x,y+4,z,'end_rod[facing=up]')),every=8)
    h=46; top=tower(tx,tz,GY,h,7)
    for k in range(3): cc=circle(tx,tz,8.4+k); cc.fill(cc.m,top+k,top+k,PUR if k<2 else 'end_stone_bricks')
    c=circle(tx,tz,10.4); e=c.edge(); c.fill(e,top+3,top+3,'end_stone_brick_wall')
    for a in range(12):
        A=a*math.pi/6; px,pz=round(tx+math.cos(A)*10),round(tz+math.sin(A)*10); put1(px,top+3,pz,PUR); put1(px,top+4,pz,'end_rod[facing=up]')
    # the dragon: tail round the tower, body on the crown, looking over to the castle
    f=(-.7071,.7071); q=lambda u,y,r,s_=0:(tx+f[0]*u+f[1]*s_,top+y,tz+f[1]*u-f[0]*s_,r); P=[]; N=15; a1=math.atan2(-f[1],-f[0])
    for i in range(N):
        t=i/(N-1); a=a1-(1-t)*2*math.pi*1.55; rr=11.8+1.6*math.sin(t*math.pi); P.append((tx+math.cos(a)*rr,GY+5+t*(h-6),tz+math.sin(a)*rr,.9+2.9*t**.8))
    P+=[q(-11,4,4.3),q(-6,9,5.4),q(1,11.5,5.8),q(7.5,15,5.7),q(11,21,4.3),q(10,27.5,3.4),q(11.5,33,3.0),q(15,36.5,2.8)]
    yaw=math.degrees(math.atan2(f[1],f[0])); n=len(P)-1
    dragon(P,1.3,DR,BELLY,WING,DR,head=(yaw,-14),wings=(((n-4.2)/n,1),((n-4.2)/n,-1)),span=43,up=.8)
    for sd in(-1,1):   # legs that grip the crown
        for (hip,knee,foot) in((q(-6,8,3.1,sd*3.5),q(-9,8.5,2.3,sd*10),q(-5,3,1.7,sd*9.5)),(q(6,13,2.6,sd*4),q(5,10,2.0,sd*9.5),q(8.5,3.2,1.6,sd*7))):
            body([hip,knee,foot],DR)
            for w in(-1.4,0,1.4):
                p0=(foot[0]+f[1]*w,foot[1]-.4,foot[2]-f[0]*w); body([(*p0,.8),(p0[0]+f[0]*2.6,p0[1]-.3,p0[2]+f[1]*2.6,.6),(p0[0]+f[0]*3.6,p0[1]-2,p0[2]+f[1]*3.6,.35)],'bone_block[axis=y]')
    # crystals and trees
    for k in range(16):
        a=R.uniform(0,6.28); d=R.uniform(24,42); x,z=CX+math.cos(a)*d,CZ+math.sin(a)*d
        if not I.on(x,z) or I.path[I.i(x,z)]: continue
        y=I.h(x,z); pal=Mix(('amethyst_block',9),('betterend:aurora_crystal',1),seed=k) if k%3 else Mix(('betterend:smaragdant_crystal',9),('betterend:emerald_ice',1),seed=k)
        for q in range(R.randint(2,4)): crystal(x+R.uniform(-2,2),y,z+R.uniform(-2,2),R.uniform(4,11),R.uniform(1,2.1),pal,lean=(R.uniform(-.3,.3),R.uniform(-.3,.3)))
    sp=[]
    for _ in range(400):
        a=R.uniform(0,6.28); d=46*math.sqrt(R.random()); x,z=CX+math.cos(a)*d,CZ+math.sin(a)*d
        if not I.on(x,z) or math.hypot(x-tx,z-tz)<21 or I.f[I.i(x,z)]<.05: continue
        i,j=I.i(x,z)
        if I.path[max(0,i-3):i+4,max(0,j-3):j+4].any() or any(math.hypot(x-p,z-q)<8 for p,q in sp): continue
        sp.append((x,z)); y=I.h(x,z)+1
        if len(sp)%3: endtree(x,y,z,R.uniform(8,13),R)
        else: 
            for q in range(1): chorus(round(x),y,round(z),R)
        if len(sp)>15: break
    scatter(I,[('betterend:chorus_grass',5),('betterend:shadow_plant',2),('betterend:pink_moss' if 0 else 'betterend:chorus_grass',2),('betterend:creeping_moss',2)],.3,sc=9,seed=4,ok=('betterend:chorus_nylium','betterend:end_moss','betterend:pink_moss','minecraft:end_stone') if 'ok' in scatter.__code__.co_varnames else None)
    I.rocks(12,pal=EUND(13,GY,54),top=ETOP); return I
def chorus(x,y,z,R,start=None,dep=0):
    """grows by the rules of the game: a stem, then arms that start beside its top with nothing below or around them"""
    CP='chorus_plant'; alone=lambda a,b,c,skip=None: all(get(a+dx,b,c+dz)==0 for d,(dx,dz) in D4.items() if d!=skip)
    if start is None: start=(x,z); put1(x,y,z,CP)
    h=R.randint(1,4)+(dep==0)
    for k in range(h):
        if not alone(x,y+k+1,z): return
        put1(x,y+k+1,z,CP)
    grown=False
    if dep<4:
        for _ in range(R.randint(0,3)+(dep==0)):
            d=R.choice(list(D4)); a,c=x+D4[d][0],z+D4[d][1]
            if max(abs(a-start[0]),abs(c-start[1]))<8 and get(a,y+h,c)==0 and get(a,y+h-1,c)==0 and alone(a,y+h,c,OPP[d]): grown=True; put1(a,y+h,c,CP); chorus(a,y+h,c,R,start,dep+1)
    if not grown: put1(x,y+h,z,'chorus_flower[age=5]')
if __name__=='__main__':
    t=time.time(); build(); connect((CX-75,GY-60,-248,CX+60,319,CZ+75)); print(round(time.time()-t,1),kit.UNKNOWN)
    bx=(CX-75,GY-60,-248,271,319,CZ+75)
    shot('../pics/e_a.png',cam=(CX-95,262,CZ+70),look=(CX,232,CZ),box=bx,size=(1200,1100),fov=66)
    shot('../pics/e_b.png',cam=(CX+30,215,CZ+62),look=(CX,250,CZ),box=bx,size=(1200,900),fov=80)
    print(round(time.time()-t,1))
