"""North-west: Coral Cove, the lagoon of Beach Craft (sea level 62)"""
import math, random, time, sys
import numpy as np
import kit
from kit import *; from land import *; from arch import *; from props import *; from house import *
from rooms import text
from d_sakura import jroof
CX,CZ,SEA=-165,-165,62
RA='raft:'; THATCH=fam(RA+'palm_thatch'); LEAF=RA+'palm_leaves[persistent=true]'; NUT=RA+'palm_coconut_leaves[persistent=true]'
SAND=Mix((RA+'shell_sand',5),('sand',3),(RA+'shell_sand',1),noise=6,seed=4)
def pol(a,r): a=math.radians(a); return CX+math.cos(a)*r,CZ+math.sin(a)*r
class Cove:
    """height field that is poured onto the sea bed"""
    def __init__(s):
        m=78; s.x=np.arange(max(CX-m,-HX),CX+m+1); s.z=np.arange(max(CZ-m,-HZ),CZ+m+1); X,Z=s.X,s.Z=np.meshgrid(s.x,s.z); dx,dz=X-CX,Z-CZ; r=np.hypot(dx,dz); a=np.arctan2(dz,dx)
        da=np.angle(np.exp(1j*(a-math.radians(42)))); gap=np.exp(-(da/.42)**2); n=n2(X,Z,26,3,51)-.5; n_=n2(X,Z,9,2,52)-.5
        rm=46+n*9; wd=(13.5+n*5)*(1-1.02*gap); d=(r-rm); up=np.where(np.abs(d)<np.maximum(wd,.1),5.2*np.clip(1-(d/np.maximum(wd,.1))**2,0,1)**.8,0)
        inside=SEA+.4-(np.abs(d)-wd)*.42; outside=SEA+.4-(np.abs(d)-wd)*.62; low=np.where(d<0,np.maximum(inside,50.5+n_*2),outside); s.T=np.where(up>0,SEA+.4+up,low)-gap*np.where(np.abs(d)<14,4,0)+n_*.8
        hx,hz=pol(-135,50); q=np.hypot(X-hx,(Z-hz))/27+.5*(n2(X,Z,17,3,61)-.5); hill=np.clip(1-q,0,1); hill=hill*hill*(3-2*hill); rid=n2(X,Z,8,2,63)-.5
        q2=np.hypot(X-hx-15,Z-hz+13)/15+.4*(n2(X,Z,11,3,64)-.5); h2=np.clip(1-q2,0,1); h2=h2*h2*(3-2*h2); e=25*hill+13*h2+9*rid*np.minimum(1,2*hill); e=np.where(e>3,np.floor(e/4)*4+4*smooth(.25,.9,e/4-np.floor(e/4)),e); s.T=s.T+np.maximum(e,0); s.hill=(hill>.10)|(h2>.12); s.hx,s.hz=hx,hz
        s.r,s.a,s.d,s.wd=r,a,d,wd; s.keep=np.zeros(X.shape,bool); s.path=np.zeros(X.shape,bool); s.seed=77
    def i(s,x,z): return int(np.clip(round(z)-s.z[0],0,len(s.z)-1)),int(np.clip(round(x)-s.x[0],0,len(s.x)-1))
    def h(s,x,z): return int(round(s.T[s.i(x,z)]))
    def on(s,x,z): return s.T[s.i(x,z)]>=SEA+.5
    def flat(s,x,z,r,y,blend=6): d=np.hypot(s.X-x,s.Z-z); w=1-smooth(r,r+blend,d); s.T=s.T*(1-w)+y*w
    def pour(s):
        T=np.round(s.T).astype(int); s.T=T; s.land=T>=SEA+1; s.wet=~s.land; g=G(s.x[0],Y0,s.z[0],s.x[-1],110,s.z[-1]); v=g.v; nm=np.array([S[i].split('[')[0] in('minecraft:air','minecraft:water','minecraft:seagrass','minecraft:tall_seagrass','minecraft:kelp','minecraft:kelp_plant','minecraft:sea_pickle') for i in range(len(S))])
        soft=nm[v]; Y=np.arange(Y0,111)[:,None,None]; bed=np.where(~soft,Y,0).max(axis=0); m=(Y<=T[None])&(Y>bed[None]-1)&(T[None]>=bed[None]-0)&(s.r[None]<76); d=T[None]-Y
        ms=np.broadcast_to(s.hill[None],m.shape); P=np.pad(T,1,mode='edge'); sl=np.zeros(T.shape)
        for a,c in((0,1),(2,1),(1,0),(1,2)): sl=np.maximum(sl,T-P[a:a+T.shape[0],c:c+T.shape[1]])
        put(g,m,Mix(('sandstone',4),('stone',1),('raft:coral_stone',1.4),noise=7,seed=5)); put(g,m&(d<=2),SAND); HR=Mix(('stone',4),('andesite',2),('mossy_cobblestone',1.3),('tuff',1),noise=6,seed=9)
        put(g,m&ms&(T[None]>SEA+6),HR); gr=m&ms&(T[None]>SEA+7)&(sl[None]<=2); put(g,gr&(d<=2)&(sl[None]<=1),'dirt'); put(g,gr&(d==0),Mix(('grass_block',5),('moss_block',2),noise=5,seed=6))
        col=(T[None]>=bed[None]); put(g,col&(Y>T[None])&(Y<=SEA)&(s.r[None]<76)&(v==0),'water[level=0]')
        # dig the lagoon where the sea bed was higher
        dig=(s.r[None]<34)&(Y>T[None])&(Y<=SEA)&~soft&(T[None]<bed[None]); put(g,dig,'water[level=0]'); put(g,(s.r[None]<34)&(Y==T[None])&(T[None]<bed[None]),SAND); s.steep=sl>2
def stream(I,P,w=1.1,n=30,y1=SEA):
    """a brook that runs down the slope in a channel, with falls at the steps"""
    C=smoothline(P,n); cells={}; last=999
    for (x,z) in C:
        yy=min(last,I.h(x,z)); last=yy
        for dx in range(-2,3):
            for dz in range(-2,3):
                if math.hypot(dx,dz)<=w: k=(round(x)+dx,round(z)+dz); cells[k]=min(cells.get(k,999),yy)
    for (x,z),y in cells.items():
        for v in range(y+1,y+12): put1(x,v,z,'air') if v>y and get(x,v,z) and v>SEA else None
        put1(x,y-1,z,'mossy_cobblestone' if rnd(x,y,z,3)<.5 else 'stone'); put1(x,y,z,'water[level=0]')
        hi=max([cells[q] for q in((x+1,z),(x-1,z),(x,z+1),(x,z-1)) if q in cells]+[y])
        for v in range(y+1,hi): put1(x,v,z,'water[level=8]')
        for q in((x+1,z),(x-1,z),(x,z+1),(x,z-1)):
            if q not in cells and get(q[0],y,q[1])==0: put1(q[0],y,q[1],'mossy_cobblestone'); 
            if q not in cells and get(q[0],y-1,q[1])==0: put1(q[0],y-1,q[1],'stone')
    I.brook=set(cells); return cells
def palm(x,y,z,h=9,R=None,lean=3.,wood=RA+'palm_wood',leaf=LEAF):
    a=R.uniform(0,6.28); lx,lz=math.cos(a)*lean,math.sin(a)*lean; P=bez([(x,y,z),(x+lx*.15,y+h*.55,z+lz*.15),(x+lx,y+h,z+lz)],int(h*2))
    for (px,py,pz) in P: put1(round(px),round(py),round(pz),wood)
    tx,ty,tz=[round(q) for q in P[-1]]; n=9; put1(tx,ty+1,tz,leaf)
    for k in range(n):
        an=k*2*math.pi/n+R.uniform(-.2,.2); l=R.uniform(4,5.6)
        for j in range(1,int(l*2)+1):
            t=j/2/l; px,pz=tx+math.cos(an)*j/2,tz+math.sin(an)*j/2; py=ty+1+1.3*math.sin(t*2.2)-3.4*t*t
            if get(round(px),round(py),round(pz))==0: put1(round(px),round(py),round(pz),leaf)
            if t<.45 and get(round(px),round(py)+1,round(pz))==0 and j%2: put1(round(px),round(py)+1,round(pz),leaf)
    for k in range(3): an=k*2.1+a; put1(tx+round(math.cos(an)),ty,tz+round(math.sin(an)),NUT)
def pier(P,w=1,y=SEA+1,deck=Mix((RA+'teak_planks',.001),(RA+'driftwood_planks',4),(RA+'weathered_planks',3),seed=4),rail=RA+'rope_railing',post=RA+'driftwood_log[axis=y]',lamp=RA+'ship_lantern',every=5,railing=True):
    """wooden walkway above the water; P: corner points (axis aligned)"""
    cells=set()
    for (x0,z0),(x1,z1) in zip(P,P[1:]):
        for x in range(min(x0,x1)-w,max(x0,x1)+w+1):
            for z in range(min(z0,z1)-w,max(z0,z1)+w+1): cells.add((x,z))
    for (x,z) in cells:
        if get(x,y,z)==0 or 'water' in name(get(x,y,z)): put1(x,y,z,pick(deck,x,y,z))
    n=0
    for (x,z) in sorted(cells):
        out=[d for d,(dx,dz) in D4.items() if (x+dx,z+dz) not in cells]
        if not out: continue
        s=surf(x,z,Y0,y-1); over=name(get(x,y-1,z))=='minecraft:water' or get(x,y-1,z)==0
        if over and railing and get(x,y+1,z)==0 : put1(x,y+1,z,rail)
        if len(out)>=2 or (x+z)%every==0:
            if over:
                for yy in range(y-1,Y0,-1):
                    if get(x,yy,z)==0 or name(get(x,yy,z))=='minecraft:water' : put1(x,yy,z,post)
                    else: break
                n+=1
                if n%3==0: put1(x,y+1,z,post); put1(x,y+2,z,lamp)
    return cells
def bungalow(x,z,f,hw=4,d=8,seed=0):
    """hut on stilts, deck at SEA+1; x/z = middle of the front wall"""
    y=SEA+1; F=Fr(x,y,z,f); W=Mix((RA+'palm_planks',3),('stripped_bamboo_block[axis=y]',1),seed=3); L='stripped_palm_log'; L=RA+L
    F.fill(-hw-1,0,-3,hw+1,0,d,Mix((RA+'teak_planks',4),(RA+'palm_planks',.6),seed=1))
    for u in(-hw-1,0,hw+1):
        for w in(-3,1,d):
            for v in range(-1,-14,-1):
                q=F.get(u,v,w)
                if q==0 or S[q].startswith('minecraft:water'): F.set(u,v,w,RA+'palm_log[axis=y]')
                else: break
    F.fill(-hw-1,1,-3,hw+1,6,d,'air')
    for v in range(1,5):
        for u in range(-hw,hw+1):
            for w in range(0,d):
                if u in(-hw,hw) or w in(0,d-1):
                    c=u in(-hw,hw) and w in(0,d-1); q=L+'[axis=y]' if c or (w in(0,d-1) and abs(u)==2) or (u in(-hw,hw) and w==d//2) else W
                    if v in(2,3) and not c and q is W: q=RA+'aqua_sea_glass' if (u+w)%2 else RA+'aqua_sea_glass_pane'
                    if w==0 and abs(u)<=1 and v<=3: q='air'
                    if v==4: q=L+('[axis={a}]' if w in(0,d-1) else '[axis={n}]')
                    F.set(u,v,w,q)
    for u in(-hw-1,hw+1):
        for v in(1,2,3): F.set(u,v,-3,RA+'palm_fence')
        F.set(u,4,-3,RA+'palm_planks')
        for w in range(-2,d+1): F.set(u,1,w,RA+'rope_railing')
    for u in range(-hw,hw+1): F.set(u,1,-3,RA+'rope_railing') if abs(u)>1 else None; F.set(u,1,d,RA+'rope_railing')
    x0,z0,x1,z1=F.box(-hw,0,hw,d-1); jroof(x0,z0,x1,z1,y+5,7,2,0.,R=THATCH,pw=1.05); F.fill(-hw+1,1,1,hw-1,4,d-2,'air')
    x0,z0,x1,z1=F.box(-hw-1,-3,hw+1,-1)
    for u in range(-hw-2,hw+3): F.set(u,5,-3,st(RA+'palm_thatch_stairs',facing='{b}',half='bottom')); F.set(u,5,-2,RA+'palm_thatch'); F.set(u,5,-1,RA+'palm_thatch') if F.get(u,5,-1)==0 else None
    b=['red_bed','cyan_bed','lime_bed'][seed%3]; F.set(-hw+2,1,d-2,b+'[facing={b},part=head]'); F.set(-hw+2,1,d-3,b+'[facing={b},part=foot]'); F.set(-hw+1,1,d-2,RA+'driftwood_lamp'); F.set(hw-1,1,d-2,RA+'palm_shelf[facing={f}]'); F.set(hw-1,1,d-3,RA+'rattan_armchair[facing={l}]'); F.set(hw-1,1,2,RA+'wicker_basket[facing={l}]'); F.set(-hw+1,1,2,RA+'potted_monstera')
    F.set(0,4,d//2,RA+'jelly_lamp[hanging=true]'); F.fill(-1,1,2,1,1,d-3,RA+'woven_rug'); F.set(-3,1,-2,RA+'sun_lounger[facing={f}]'); F.set(3,1,-2,RA+'deck_chair[facing={f}]'); F.set(0,4,-3,RA+'wind_chime') if 0 else None
def lighthouse(x,z,y,h=34):
    lathe(x,z,y-6,[(0,8),(6,7.4),(8,6.4)],Mix((RA+'coral_stone_bricks',3),('stone_bricks',3),('andesite',1),noise=3,seed=3))
    # shaft: red and white bands, each a little slimmer than the one below, with a stone course on every step
    RR=[5.7,5.4,5.1,4.7,4.5,4.5]; inn=lambda a,b,r:a*a+b*b<=r*r; rim=lambda a,b,r:inn(a,b,r) and not all(inn(a+i,b+j,r) for i,j in((1,0),(-1,0),(0,1),(0,-1)))
    W1_=Mix(('white_concrete',4),('calcite',1.3),seed=2); R1_=Mix(('red_concrete',4),('red_terracotta',1.),seed=2)
    for v in range(2,h):
        k=min((v-2)//6,5); r=RR[k]
        for a in range(-6,7):
            for b in range(-6,7):
                if rim(a,b,r): fill(x+a,y+v,z+b,x+a,y+v,z+b,'smooth_quartz' if k and (v-2)%6==0 else (R1_ if k%2 else W1_))
                elif inn(a,b,r): put1(x+a,y+v,z+b,'air')
                elif k and (v-2)%6==0 and rim(a,b,RR[k-1]): put1(x+a,y+v,z+b,'smooth_quartz_slab[type=bottom]')
    for k in range(1,5):
        q=int(RR[k])
        for d,(dx,dz) in D4.items():
            if (d in('north','south'))==(k%2==0):
                for e in(2,3): put1(x+dx*q,y+2+6*k+e,z+dz*q,'glass_pane')
                put1(x+dx*(q+1),y+2+6*k+4,z+dz*(q+1),'red_nether_brick_slab[type=bottom]'); put1(x+dx*(q+1),y+2+6*k+1,z+dz*(q+1),'smooth_quartz_slab[type=top]')
    for a in range(-6,7):
        for b in range(-6,7):
            if inn(a,b,5.6) and not inn(a,b,4.5): put1(x+a,y+h-1,z+b,'smooth_quartz_slab[type=top]')
    F=Fr(x,y,z+5,'south'); F.fill(0,2,0,0,4,1,'air'); F.set(0,2,0,'spruce_door[facing={b},half=lower]'); F.set(0,3,0,'spruce_door[facing={b},half=upper]')
    for k in range(3): F.fill(-1,2-k-1,-1-k,1,2-k-1,-1-k,'stone_brick_stairs[facing={b}]'); F.fill(-1,2-k,-1-k,1,5,-1-k,'air')
    f=circle(x,z,6.2); f.fill(f.m,y+h,y+h,'polished_andesite'); f.fill(f.edge(),y+h,y+h,'red_concrete'); f.fill(f.edge(),y+h+1,y+h+1,RA+'steel_railing'); g=circle(x,z,6); g.fill(g.edge()&~np.zeros(g.m.shape,bool),y+h-1,y+h-1,'smooth_quartz_slab[type=top]') if 0 else None
    c=circle(x,z,3.3); c.fill(c.m,y+h+1,y+h+4,'air'); c.fill(c.edge(),y+h+1,y+h+4,'glass_pane'); [fill(x+a*s,y+h+1,z+b*t,x+a*s,y+h+4,z+b*t,'smooth_quartz') for a,b in((3,2),(2,3)) for s in(-1,1) for t in(-1,1)]; put1(x,y+h+1,z,RA+'lighthouse_lens'); put1(x,y+h+2,z,RA+'lighthouse_lens'); put1(x,y+h+3,z,RA+'lighthouse_lens')
    for dz in(-3,3): put1(x,y+h+1,z+dz,'air'); put1(x,y+h+2,z+dz,'air')
    cone(x,z,3.4,y+h+5,6,fam('red_nether_bricks') if 0 else ('red_concrete','crimson_stairs' if 0 else 'red_nether_brick_stairs','red_nether_brick_slab'),over=1.4,flare=.4,tip=('gold_block','lightning_rod[facing=up]'))
    # winding stair along the wall, from the door up into the lantern room
    room=lambda a,b,v:a*a+b*b<=8 if v>=h else inn(a,b,RR[min(max((v-2)//6,0),5)]) and not rim(a,b,RR[min(max((v-2)//6,0),5)])
    helix(x,z,5.4,y+2,y+h+1,fam('spruce_planks'),5.5,a0=math.pi/2,core='spruce_log[axis=y]',keep=lambda a,v,b:not room(a-x,b-z,v-y))
def windwatch(x,z,y,h=34):
    """two wind turbines on the gallery of the lighthouse, above the trees and the clouds of the volcano: each fills a battery below it and the compressor beside it"""
    for s,f in((-1,'west'),(1,'east')):
        a=x+7*s; put1(a,y+h-1,z,'red_nether_brick_wall'); put1(a,y+h,z,RA+'makeshift_battery'); put1(a,y+h+1,z,RA+f'wind_turbine[facing={f}]'); put1(x+6*s,y+h+1,z,RA+'air_compressor[facing=%s]'%OPP[f])
        text(x+.5+5.4*s,y+h+2.6,z+.5,OPP[f],'Wind watch','#8fe8ff',.6); text(x+.5+5.4*s,y+h+2.35,z+.5,OPP[f],'wind turbines need height: above 90 and free air in front','#ffffff',.32)
def ship(x,z,f='north',L=38,B=11,y=SEA):
    """three-masted ship; f = where the bow points; x/z = middle"""
    F=Fr(x,y,z,f); K=Mix((RA+'teak_planks',4),('dark_oak_planks',2),seed=5); T='stripped_dark_oak_log'; H2=L//2
    def wid(t): return (B/2)*(1-max(0,(t-.52)/.48)**2.1)*(1-.35*max(0,(.2-t)/.2)**2)     # t: 0 stern .. 1 bow
    def sheer(t): return 3.2+3.4*max(0,(t-.6)/.4)**1.6+(3.0 if t<.2 else 0)+1.*max(0,(.45-t)/.45)
    for i in range(L+1):
        t=i/L; w=-(i-H2); hw=wid(t); top=round(sheer(t))
        for v in range(-5,top+2):
            k=np.clip((v+5.4)/6.0,0,1)**.55; q=hw*k*(1 if v<=1 else 1+.03*(v-1)); 
            if t>.86: q=max(0,q-(1-k)*4*(t-.86)/.14)
            n=int(round(q))
            if v<-3 and t>.93: continue
            for u in range(-n,n+1):
                side=abs(u)>=n or v==-5 or (v<=-4 and abs(u)>=n-1) or i in(0,)
                if v==top+1: 
                    if abs(u)==n: F.set(u,v,w,'dark_oak_fence' if (i%4) else T+'[axis=y]')
                    continue
                if side: F.set(u,v,w,T+'[axis={n}]' if v in(1,top) else ('polished_blackstone_bricks' if v<=-3 else K))
                elif v==top: F.set(u,v,w,'spruce_planks')
                else: F.set(u,v,w,'spruce_planks' if v==-3 else 'air')
    for i in range(0,3): F.set(0,-5+i,-(L-H2)+i+1,T+'[axis=y]')
    for k in range(9): F.set(0,round(sheer(1))+1+k//2,-(L-H2)-k,T+'[axis={n}]')     # bowsprit
    F.set(0,round(sheer(1))-1,-(L-H2)-1,RA+'figurehead[facing={f}]')
    CAN=Mix((RA+'sail_canvas',6),('white_wool',1),seed=2)
    for m,(t,hm,sw) in enumerate(((.24,22,4),(.50,28,6),(.76,22,5))):
        i=round(t*L); w=-(i-H2); b=round(sheer(t))
        for v in range(-3,b+hm): F.set(0,v,w,T+'[axis=y]')
        for (v0,v1,s) in((b+5,b+13,sw),(b+15,b+21,sw-1)) if hm>24 else ((b+5,b+11,sw),(b+13,b+18,sw-1)):
            F.fill(-s-1,v1+1,w-1,s+1,v1+1,w-1,T+'[axis={a}]')
            for v in range(v0,v1+1):
                h=(v-v0)/(v1-v0); bulge=round(2.6*math.sin(math.pi*min(1,.15+.75*(1-h))))
                for u in range(-s,s+1): F.set(u,v,w-1-bulge+(1 if abs(u)==s else 0),RA+'sail_canvas_red_striped' if m==1 and v in(v0+3,v0+4) and hm>24 else pick(CAN,u,v,w))
        F.fill(-1,b+hm-3,w-1,1,b+hm-3,w+1,'dark_oak_slab[type=top]'); F.set(0,b+hm,w,'dark_oak_fence')
        for q in(1,2,3): F.set(0,b+hm,w+q,'black_wool' if m==1 else 'red_wool'); F.set(0,b+hm+1,w+q,'black_wool' if m==1 else 'red_wool')
        F.set(0,b+hm+1,w,'dark_oak_fence')
        for s in(-1,1):   # shrouds
            for v in range(b+1,b+hm-4): 
                u=round((wid(t))*(1-(v-b)/(hm-3)))
                if F.get(s*u,v,w+1)==0 and u>0: F.set(s*u,v,w+1,'iron_chain[axis=y]')
    # stern castle: windows, lanterns, helm
    n=int(round(wid(0)))
    for u in range(-n+1,n): 
        for v in(2,3): F.set(u,v,H2,RA+'porthole' if u%2==0 else K) if 0 else F.set(u,v,H2,'yellow_stained_glass' if u%2==0 else T+'[axis=y]')
    for u in(-n,0,n): F.set(u,round(sheer(0))+2,H2,RA+'ship_lantern')
    F.set(0,round(sheer(.1))+1,round(H2-L*.12),RA+'ship_wheel[facing={b}]'); F.set(0,round(sheer(.1))+1,round(H2-L*.12)-1,T+'[axis=y]'); F.set(0,round(sheer(.1))+2,round(H2-L*.12)-1,RA+'ship_lantern[hanging=false]'); F.set(1,round(sheer(.1))+1,round(H2-L*.12)+1,RA+'chart_table[facing={f}]')
    b=round(sheer(.4))
    for i in(12,16,24,28):
        for s in(-1,1): 
            t=i/L; q=int(round(wid(t)))-1; F.set(s*q,round(sheer(t))+1,-(i-H2),RA+'ship_cannon[facing={'+('r' if s>0 else 'l')+'}]'); F.set(s*(q+1),round(sheer(t))+1,-(i-H2),'air')
    for (u,i,q) in((-2,14,RA+'wooden_crate[facing={f}]'),(-2,15,RA+'powder_keg'),(2,14,RA+'treasure_chest[facing={l},open=true]'),(2,15,RA+'gold_coin_pile[layers=4]'),(1,14,RA+'gold_coin_pile[layers=2]'),(-3,14,'barrel[facing=up]'),(2,22,RA+'rope_coil'),(-2,22,RA+'rum_bottles[facing={f}]')): F.set(u,round(sheer(i/L))+1,-(i-H2),q)
    F.set(int(round(wid(.88)))+0,round(sheer(.88))-1,-(round(.88*L)-H2),RA+'ship_anchor[facing={r}]')
def dome2(x,z,y,r,h,glass,rib,floor):
    f=circle(x,z,r+1); f.fill(f.m,y-3,y,floor); f.fill(f.edge(),y,y+1,rib); dome(x,z,r,y+1,h,glass,ribs=rib,nrib=8); g=G(x-r,y+1,z-r,x+r,y+h,z+r); q=((g.x-x)/(r-.6))**2+((g.z-z)/(r-.6))**2+((g.y-y-1)/(h-.6))**2; put(g,(q<=1),'air')
def rcable(C,M=(),kind='copper_cable'):
    """cables of the raft mod over the cells C; M = machines they reach"""
    S_=dict(down=(0,-1,0),up=(0,1,0),north=(0,0,-1),south=(0,0,1),west=(-1,0,0),east=(1,0,0)); A=set(C)|set(M)
    for a,b,c in C: put1(a,b,c,RA+kind+'[covered=false,%s,waterlogged=false]'%','.join('%s=%s'%(d,'true' if (a+i,b+j,c+k) in A else 'false') for d,(i,j,k) in S_.items()))
def solarfloat(x,y,z):
    """a float of its own beside the raft: nine makeshift panels in the open sun on both sides of a copper line; x/z = middle of the raft"""
    for px in range(x-15,x-10):
        for pz in range(z-8,z-1): e=px in(x-15,x-11) or pz in(z-8,z-2); put1(px,y,pz,RA+('reinforced_foundation' if e else 'raft_foundation')); [put1(px,y+k,pz,'air') for k in range(1,5)]
    for px in(x-10,x-9): put1(px,y,z-5,RA+'raft_foundation')
    P=[(x+a,y+1,z+b) for a in(-14,-12) for b in range(-7,-2) if (a,b)!=(-12,-5)]; C=[(x-13,y+1,z+b) for b in range(-7,-2)]+[(x+a,y+1,z-5) for a in range(-12,-5)]
    for p in P: put1(*p,RA+'makeshift_solar_panel')
    rcable(C,P+[(x-5,y+1,z-5)])
    for a,b in((-15,-8),(-15,-2),(-11,-8),(-11,-2)): put1(x+a,y+1,z+b,RA+'driftwood_log[axis=y]'); put1(x+a,y+2,z+b,RA+'hurricane_lantern[hanging=false,lit=true]')
    text(x-12.5,y+2.5,z-1.4,'south','Solar float','#ffd76a',.7); text(x-12.5,y+2.2,z-1.4,'south','nine panels, 90 E per tick while the sun shines','#ffffff',.4)
def raft(x,z,hx=8,hz=6):
    y=SEA
    for px in range(x-hx,x+hx+1):
        for pz in range(z-hz,z+hz+1): put1(px,y,pz,RA+'reinforced_foundation' if abs(px-x)==hx or abs(pz-z)==hz else RA+'raft_foundation'); [put1(px,y+k,pz,'air') for k in range(1,14)]
    for px in range(x-hx,x+hx+1,1):
        for pz in(z-hz-1,z+hz+1): 
            if (px-x)%2==0: put1(px,y,pz,RA+'item_catcher[has_net=true]')
    for pz in range(z-hz+1,z+hz,2): put1(x+hx+1,y,pz,RA+'item_catcher[has_net=true]')
    # cabin
    F=Fr(x-4,y,z-hz+1,'south'); 
    F=Fr(x-3,y,z+1,'south')
    for v in range(1,5):
        for u in range(-3,4):
            for w in range(0,6):
                e=u in(-3,3) or w in(0,5)
                if e: F.set(u,v,w,RA+'palm_log[axis=y]' if u in(-3,3) and w in(0,5) else 'air' if (w==0 and abs(u)<=0 and v<3) else (RA+'aqua_sea_glass_pane' if v in(2,3) and (u%2==0 or w%2) else RA+'palm_planks'))
    X=F.box(-3,0,3,5); jroof(X[0],X[1],X[2],X[3],y+5,4,1,0,R=THATCH,pw=1.05); F.fill(-2,1,1,2,4,4,'air')
    for (u,v,w,q) in((-2,1,4,RA+'research_terminal[facing={f}]'),(-1,1,4,RA+'expedition_radio[facing={f}]'),(1,1,4,'crafting_table'),(2,1,4,RA+'wooden_crate[facing={f}]'),(2,1,1,RA+'driftwood_shelf[facing={l}]'),(0,4,2,RA+'hurricane_lantern[hanging=true,lit=true]'),(-2,1,1,RA+'hammock[facing={f},part=head]' if 0 else RA+'cushion_blue')): F.set(u,v,w,q)
    # mast and sail
    mx,mz=x+3,z
    for v in range(1,13): put1(mx,y+v,mz,RA+'palm_log[axis=y]')
    for v in range(5,12):
        for u in range(-3,4): put1(mx+1+(1 if 6<=v<=9 and abs(u)<3 else 0),y+v,mz+u,RA+('sail_canvas_red_striped' if (u%2==0) else 'sail_canvas'))
    for u in range(-4,5): put1(mx+1,y+12,mz+u,RA+'stripped_palm_log[axis=z]')
    put1(mx,y+13,mz,RA+'raft_flag[facing=east]')
    A=[(-5,-5,RA+'makeshift_battery'),(-3,-5,RA+'air_compressor[facing=north]'),(0,-5,RA+'water_purifier[facing=south]'),(1,-5,RA+'simple_grill[facing=south]'),(2,-5,RA+'brick_furnace[facing=south]'),(3,-5,RA+'titanium_furnace[facing=south]'),(4,-5,RA+'cooking_pot[facing=south]'),(6,-5,RA+'crop_plot'),(7,-5,RA+'crop_plot'),(6,-4,RA+'crop_plot'),(7,-4,RA+'crop_plot'),(7,3,RA+'raft_motor[facing=west]'),(5,4,RA+'helm[facing=east]' if 0 else RA+'ship_wheel[facing=west]'),(6,4,RA+'driftwood_log[axis=y]'),(6,5,RA+'fish_trap[facing=south]'),(4,5,RA+'deck_chair[facing=south]'),(3,5,RA+'scarecrow[half=lower]' if 0 else RA+'deck_chair[facing=south]'),(7,-1,RA+'life_ring[facing=west]' if 0 else RA+'rope_coil'),(7,0,RA+'wicker_basket[facing=west]')]
    for (dx,dz,q) in A: put1(x+dx,y+1,z+dz,q)
    solarfloat(x,y,z); rcable([(x-4,y+1,z-5)],[(x-5,y+1,z-5),(x-3,y+1,z-5)])
    for dx,dz,c in((6,-5,'pineapple_crop[age=3]'),(7,-5,'chili_crop[age=3]'),(6,-4,'sea_grapes_crop[age=3]'),(7,-4,'sweet_potatoes[age=3]')): put1(x+dx,y+2,z+dz,RA+c if RA+c.split('[')[0] in B else 'air')
def build(load=True):
    if load: import terrain; terrain.load()
    I=Cove(); R=random.Random(4); lx,lz=pol(-8,47); lx,lz=round(lx),round(lz); I.flat(lx,lz,9,SEA+4,7); bx,bz=pol(112,45); bx,bz=round(bx),round(bz); I.flat(bx,bz,12,SEA+3,7); px,pz=pol(-72,46); px,pz=round(px),round(pz); I.flat(px,pz,6,SEA+4,6); I.pour()
    lighthouse(lx,lz,SEA+4); windwatch(lx,lz,SEA+4); 
    # domes on the lagoon's floor
    fl=52; TB=Mix((RA+'tidestone_bricks',5),(RA+'mossy_tidestone_bricks',1.5),(RA+'cracked_tidestone_bricks',1),noise=3,seed=6)
    dome2(CX-2,CZ-2,fl,9,8,RA+'sanctum_glass',RA+'tidestone_pillar[axis=y]',TB); 
    rx,rz=pol(38,22); rx,rz=round(rx),round(rz); lbx,lbz=rx-5,rz+4
    dome2(lbx,lbz,fl,6,6,RA+'aqua_sea_glass',RA+'riveted_hull',RA+'titanium_block')
    # glass tunnel between the domes
    for (x,z) in line3((CX-2,0,CZ-2),(lbx,0,lbz),.4) and [(p[0],p[2]) for p in line3((CX-2,0,CZ-2),(lbx,0,lbz),.4)]:
        if math.hypot(x-CX+2,z-CZ+2)<8.5 or math.hypot(x-lbx,z-lbz)<5.5: continue
        for u in range(-3,4):
            for v in range(0,6):
                for w in range(-3,4):
                    q=math.hypot(u,w); qx,qz=round(x+u),round(z+w); k=get(qx,fl+v,qz)
                    d=max(q,0)
                    if v==0 and d<=2.4: put1(qx,fl,qz,RA+'polished_coral_stone')
                    elif d<=1.6 and v<=3: put1(qx,fl+v,qz,'air')
                    elif d<=2.6 and v<=4 and S[k].startswith('minecraft:water'): put1(qx,fl+v,qz,RA+'aqua_sea_glass')
    put1(CX-2,fl+1,CZ-2,RA+'leviathan_altar[facing=south]')
    for d,(dx,dz) in D4.items(): put1(CX-2+dx*4,fl+1,CZ-2+dz*4,RA+'sigil_pedestal')
    for (dx,dz) in((5,5),(5,-5),(-5,5),(-5,-5)):
        for v in(1,2): put1(CX-2+dx,fl+v,CZ-2+dz,RA+'tidestone_pillar[axis=y]')
        put1(CX-2+dx,fl+3,CZ-2+dz,RA+'glowing_tidestone')
    put1(CX-9,fl+1,CZ-2,RA+'heart_of_the_tide'); put1(CX-2,fl+1,CZ-9,RA+'leviathan_trophy[facing=south]'); put1(CX-2,fl+1,CZ+5,RA+'tidewarden_altar[facing=north]') if 0 else None
    F=Fr(lbx,fl,lbz+5,'north')
    for u,q in((-3,RA+'server_rack[facing={f}]'),(-2,RA+'control_panel[facing={f}]'),(-1,RA+'research_terminal[facing={f}]'),(0,RA+'server_rack[facing={f}]'),(1,RA+'control_panel[facing={f}]'),(2,RA+'aquarium')): F.set(u,1,1,q)
    F.set(-3,1,2,RA+'air_compressor[facing={r}]'); 
    raft(rx,rz)
    for v in range(fl+1,SEA+1): put1(rx-5,v,rz+4,'air'); put1(rx-5,v,rz+3,RA+'riveted_hull') if v>fl+5 else None; [put1(rx-5+dx,v,rz+4+dz,RA+'riveted_hull') if v>fl+5 and v<SEA else None for dx,dz in((1,0),(-1,0),(0,1))]; put1(rx-5,v,rz+4,'ladder[facing=south]') if v>fl+5 else put1(rx-5,v,rz+4,'ladder[facing=south]') if get(rx-5,v,rz+3) else None
    # bungalows and piers
    H=[]
    for k,(a,f) in enumerate(((150,'east'),(186,'east'),(222,'east'))): x,z=pol(a,24); x,z=round(x),round(z); H.append((x,z)); 
    sx=H[1][0]+7; pier([(sx,H[2][1]-3),(sx,H[0][1]+4),(bx+3,H[0][1]+4),(bx+3,bz-6)]); 
    for k,(x,z) in enumerate(H): bungalow(x,z,'east',seed=k); pier([(x+4,z),(sx,z)],railing=False)
    pier([(bx+3,H[0][1]+4),(rx-9,H[0][1]+4) if 0 else (bx+3,H[0][1]+4)]); pier([(bx+4,bz-9),(rx,bz-9),(rx,rz+8)])
    ship(CX+58,CZ+34,'north')
    # beach club: bar, umbrellas, fire pit
    y=SEA+3; F=Fr(bx,y,bz+4,'north')
    f=rect(bx-9,bz-2,bx+9,bz+9); f.fill(f.m,y,y,Mix((RA+'teak_planks',5),(RA+'palm_planks',1),seed=1)); f.fill(f.m,y+1,y+9,'air')
    for u in(-6,-2,2,6):
        for w in(-3,3):
            for v in(1,2,3,4): F.set(u,v,w,RA+'palm_log[axis=y]')
    X=F.box(-6,-3,6,3); jroof(X[0],X[1],X[2],X[3],y+5,6,2,0,R=THATCH,pw=1.05); F.fill(-6,5,-3,6,5,-3,RA+'stripped_palm_log[axis={a}]'); F.fill(-6,5,3,6,5,3,RA+'stripped_palm_log[axis={a}]')
    for u in range(-5,6): F.set(u,1,-1,RA+'palm_planks'); F.set(u,1,-2,RA+'bar_stool') if u%2 else None; F.set(u,1,3,[RA+'teak_shelf[facing={f}]',RA+'palm_shelf[facing={f}]',RA+'simple_grill[facing={f}]',RA+'cooking_pot[facing={f}]',RA+'wicker_basket[facing={f}]'][u%5]); F.set(u,3,3,RA+'driftwood_shelf[facing={f}]') if u%2 else None; F.set(u,4,-3,RA+'stripped_palm_log[axis={a}]') if u not in(-2,2) else None; F.set(u,4,-4,RA+'string_lights_colorful[facing={f}]') if F.get(u,4,-4)==0 else None; [F.set(u,v,4,RA+('bamboo_blinds' if 0 else 'driftwood_planks')) for v in(1,2,3) if F.get(u,v,4)==0]
    for u,q in((-4,RA+'rum_bottles[bottles=3,facing={f}]'),(-1,RA+'serving_plate'),(2,RA+'coconut_planter'),(4,RA+'coral_vase')): F.set(u,2,-1,q)
    for k,(dx,dz) in enumerate(((-12,-6),(-7,-8),(-1,-9),(9,-7),(14,-3),(-15,0))):
        x,z=bx+dx,bz+dz
        if not I.on(x,z): continue
        yy=surf(x,z,SEA-2,SEA+9); c=('red','blue','yellow')[k%3]; 
        if get(x,yy+1,z)==0: put1(x,yy+1,z,RA+f'beach_umbrella_{c}[half=lower]'); put1(x,yy+2,z,RA+f'beach_umbrella_{c}[half=upper]')
        for q in(1,-1): s=surf(x+q,z,SEA-2,SEA+9); put1(x+q,s+1,z,RA+'sun_lounger[facing=north]') if s and s<=yy+1 and get(x+q,s+1,z)==0 else None
    # portal to the raft world
    y=SEA+4; F=Fr(px,y,pz,'south')
    for u in range(-2,3):
        for v in range(1,6): F.set(u,v,0,RA+'driftwood_portal_frame' if u in(-2,2) or v in(1,5) else RA+'raft_portal[axis={a}]')
    f=circle(px,pz,4); f.fill(f.m&(np.abs(f.Z-pz)>=0),y,y,Mix((RA+'coral_stone_bricks',3),(RA+'polished_coral_stone',2),noise=3,seed=1))
    for q in((-3,2),(3,2),(-3,-2),(3,-2)): put1(px+q[0],y+1,pz+q[1],RA+'tiki_torch[half=lower]'); put1(px+q[0],y+2,pz+q[1],RA+'tiki_torch[half=upper,lit=true]')
    ax,az=I.hx,I.hz; stream(I,[(ax-1,az),(ax+7,az+4),(ax+11,az+12),(ax+18,az+16),(ax+24,az+22)],1.2)
    # palms, tropical plants, corals
    P=[]; tr=0
    while len(P)<46 and tr<3000:
        tr+=1; a=R.uniform(0,360); r=R.uniform(33,64); x,z=pol(a,r); x,z=round(x),round(z)
        if not I.on(x,z) or I.T[I.i(x,z)]<SEA+2 or math.hypot(x-lx,z-lz)<11 or (abs(x-bx)<13 and abs(z-bz)<12) or math.hypot(x-px,z-pz)<7 or any(math.hypot(x-p,z-q)<5 for p,q in P) or any((x+i,z+j) in I.brook for i in(-2,0,2) for j in(-2,0,2)): continue
        y=surf(x,z,SEA-2,110)
        if name(get(x,y,z)).split(':')[1] not in('sand','shell_sand','grass_block','moss_block'): continue
        P.append((x,z)); palm(x,y,z,R.uniform(7,13),R,R.uniform(1.5,4.5))
    SC=[(RA+'beach_grass',8),(RA+'sea_oats[half=lower]',2,RA+'sea_oats[half=upper]'),(RA+'tropical_fern',3),(RA+'hibiscus',2),(RA+'plumeria',1.5),(RA+'beach_morning_glory',2),(RA+'tropical_orchid',1.5),(RA+'spider_lily',1.2),(RA+'bird_of_paradise[half=lower]',1.2,RA+'bird_of_paradise[half=upper]'),(RA+'heliconia[half=lower]',1.2,RA+'heliconia[half=upper]'),(RA+'aloe_vera',1),(RA+'pineapple_bush[age=2]' if '2' in B[RA+'pineapple_bush']['p']['age'] else RA+'pineapple_bush',.6)]
    I.steep=I.steep; scatter(I,SC,.30,seed=5,where=lambda X,Z:I.T>=SEA+2,ok=('raft:shell_sand','shell_sand','sand','grass_block','moss_block'))
    scatter(I,[(RA+'seashells[shells=2]' if '2' in B[RA+'seashells']['p']['shells'] else RA+'seashells',3),(RA+'sea_glass_scatter',2),(RA+'starfish_orange[face=floor]',1),(RA+'starfish_red[face=floor]',1),(RA+'starfish_purple[face=floor]',1)],.07,seed=9,where=lambda X,Z:(I.T>=SEA+1)&(I.T<=SEA+2),ok=('raft:shell_sand','shell_sand','sand'))
    C=['tube','brain','bubble','fire','horn']; wet=np.argwhere((I.T<SEA-3)&(I.r<66)&(I.r>4)&(I.T>44))
    for k in range(300):   # coral heads
        a,b=wet[R.randrange(len(wet))]; x,z=int(I.x[b]),int(I.z[a]); y=surf(x,z,Y0,SEA)
        yy=int(I.T[a,b]); 
        if not S[get(x,yy+1,z)].startswith('minecraft:water') : continue
        c=R.choice(C); h=R.randint(1,3 if I.r[a,b]<34 else 4); r=R.uniform(.8,2.2)
        if k%2: ball(x,yy+h*.6,z,r,Mix((c+'_coral_block',4),(R.choice(C)+'_coral_block',1),seed=k),ry=h*.8,mask=lambda g:np.isin(g.v,[sid('water[level=0]')]))
        for _ in range(7):
            qx,qz=x+R.randint(-3,3),z+R.randint(-3,3)
            for v in range(yy+h+2,yy-3,-1):
                if get(qx,v,qz) and not S[get(qx,v,qz)].startswith('minecraft:water') and S[get(qx,v+1,qz)].startswith('minecraft:water') and v+1<SEA-1 and B.get(name(get(qx,v,qz)),{}).get('full'):
                    put1(qx,v+1,qz,R.choice([R.choice(C)+'_coral[waterlogged=true]',R.choice(C)+'_coral_fan[waterlogged=true]',f'sea_pickle[pickles={R.randint(1,4)},waterlogged=true]',RA+R.choice(['sea_anemone_red','sea_anemone_purple','sea_anemone_glow','tube_worms','giant_clam[open=true,pearl=true]' ,'sea_urchin','starfish_orange[face=floor,waterlogged=true]' if 'waterlogged' in B[RA+'starfish_orange']['p'] else 'sea_urchin']),'seagrass','seagrass'])); break
    return I
if __name__=='__main__':
    t=time.time(); build(); bx=(-248,32,-248,-80,130,-80); connect(bx); print(round(time.time()-t,1),kit.UNKNOWN)
    shot('../pics/b_a.png',cam=(CX+88,118,CZ+78),look=(CX+2,64,CZ+2),box=bx,size=(1300,1000),fov=66)
    shot('../pics/b_b.png',cam=(CX+30,76,CZ+80),look=(CX+56,74,CZ+30),box=bx,size=(1100,800),fov=80)
    shot('../pics/b_c.png',cam=(CX-26,57,CZ+16),look=(CX+4,55,CZ+2),box=(CX-34,40,CZ-34,CX+40,61,CZ+34),size=(1100,700),fov=80)
    shot('../pics/b_d.png',cam=(CX+2,75,CZ+10),look=(CX-34,66,CZ+20),box=bx,size=(1100,700),fov=80)
    print(round(time.time()-t,1))
