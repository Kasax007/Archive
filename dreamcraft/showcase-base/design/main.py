"""The whole base: natural terrain, all districts, bridges between them"""
import time, sys, math, importlib
import numpy as np
import kit, terrain
from kit import *; from land import *; from arch import *; from props import *
Q=dict(deck=Mix(('smooth_quartz',4),('calcite',1.5),('polished_diorite',1),noise=3,seed=3),edge='purpur_block',under=Mix(('smooth_quartz',4),('calcite',2),noise=4,seed=4),rail='dawnoftimebuilder:marble_wall',slab='smooth_quartz_slab',eslab='purpur_slab')
NETH=dict(deck=Mix(('polished_blackstone_bricks',4),('cracked_polished_blackstone_bricks',1),seed=3),edge='red_nether_bricks',under=Mix(('polished_blackstone_bricks',3),('blackstone',2),seed=4),rail='red_nether_brick_wall',slab='polished_blackstone_brick_slab',eslab='red_nether_brick_slab')
SNOW=dict(deck=Mix(('spruce_planks',4),('stripped_spruce_wood[axis=x]',1),seed=3),edge='stripped_dark_oak_wood[axis=y]',under=Mix(('stone_bricks',3),('andesite',1),('snow_block',1),seed=4),rail='spruce_fence',slab='spruce_slab',eslab='dark_oak_slab')
TECH=dict(deck=Mix(('light_gray_concrete',3),('polished_andesite',2),seed=3),edge='waxed_copper_block',under=Mix(('gray_concrete',3),('polished_deepslate',1),seed=4),rail='iron_bars',slab='polished_andesite_slab',eslab='waxed_cut_copper_slab')
FARM=dict(deck=Mix(('oak_planks',4),('spruce_planks',1),seed=3),edge='stripped_oak_wood[axis=y]',under=Mix(('cobblestone',3),('mossy_cobblestone',2),('stone_bricks',1),seed=4),rail='oak_fence',slab='oak_slab',eslab='spruce_slab')
ENDS=dict(deck=Mix(('end_stone_bricks',4),('purpur_block',1),seed=3),edge='purpur_pillar[axis=y]',under=Mix(('end_stone_bricks',3),('end_stone',2),seed=4),rail='end_stone_brick_wall',slab='end_stone_brick_slab',eslab='purpur_slab')
SAK=dict(deck=Mix(('dawnoftimebuilder:red_painted_oak_planks',1),seed=3),edge='dawnoftimebuilder:red_painted_oak_planks',under='dawnoftimebuilder:red_painted_oak_planks',rail='dawnoftimebuilder:red_painted_railing',slab='dawnoftimebuilder:red_painted_oak_planks_slab')
DARKB=dict(deck=Mix(('deepslate_tiles',3),('cracked_deepslate_tiles',1),seed=3),edge='polished_deepslate',under=Mix(('deepslate_bricks',3),('cobbled_deepslate',2),seed=4),rail='deepslate_brick_wall',slab='deepslate_tile_slab',eslab='polished_deepslate_slab')
STONE=dict(deck=Mix(('stone_bricks',4),('mossy_stone_bricks',1),('cracked_stone_bricks',1),seed=3),edge='polished_andesite',under=Mix(('stone_bricks',3),('andesite',2),('mossy_stone_bricks',1),seed=4),rail='stone_brick_wall',slab='stone_brick_slab',eslab='polished_andesite_slab')
MOD=dict(deck=Mix(('smooth_stone',4),('stoneworks:andesite_plates',1),noise=2,seed=3),edge='white_concrete',under='white_concrete',rail='connectedglass:borderless_glass_pane',slab='smooth_stone_slab',eslab='smooth_quartz_slab')
def top(x,z,lo,hi):
    """height of the real ground (full block) between lo and hi"""
    for y in range(hi,lo-1,-1):
        i=get(x,y,z)
        if i and B.get(name(i),{}).get('full') and not any(q in name(i) for q in('leaves','log','wood','hedge')): return y
    return None
def steepest(h,L,rise,ease):
    """steepest place of a bridge that climbs h blocks over the length L"""
    t=np.linspace(0,1,201); return float(np.abs(np.diff(h*(ease*t*t*(3-2*t)+(1-ease)*t)+rise*4*t*(1-t))).max()*200/L)
def link(a,b,lo,hi,w,style,rise,lamp=None,step=7,thin=1.):
    """bridge from ground to ground; its arch is only as high as somebody can walk over it without jumping (half a block per block)"""
    P=[]
    for (x,z),(l,h) in zip((a,b),(lo,hi)): y=top(x,z,l,h); P.append((x,(y if y is not None else (l+h)//2)+1,z)); 
    L=math.hypot(P[0][0]-P[1][0],P[0][2]-P[1][2]); h=P[1][1]-P[0][1]; r,e=max(((next((r for r in np.arange(rise,-.1,-.25) if steepest(h,L,r,e)<=.5),-1)),e) for e in(0,.25,.5,.75,1))
    if r<0: r,e=0,0; print('steep bridge',a,b,'climbs',h,'over',round(L))
    bridge(P[0],P[1],w,style,rise=r,lamp=lamp,step=step,thin=thin,ease=e); return P
def feet(x,z,lo,hi):
    """height at which somebody stands on the ground there"""
    y=top(x,z,lo,hi); return None if y is None else y+1
def firm(x,z,lo,hi,r=6):
    """nearest column with ground around it: (x, height of the feet, z)"""
    C=sorted((math.hypot(a,b),x+a,z+b) for a in range(-r,r+1) for b in range(-r,r+1)); ok=lambda a,b:feet(a,b,lo,hi) is not None
    q=next(((a,b) for _,a,b in C if ok(a,b) and sum(ok(a+i,b+j) for i,j in((1,0),(-1,0),(0,1),(0,-1)))>=3),None); assert q,('no ground near',x,z,lo,hi); return q[0],feet(*q,lo,hi),q[1]
def ropes(p,q,sag,w=1):
    """hanging bridge from ground to ground (heights given as numbers or as ranges to look in), with a gap in the railings where it arrives"""
    import d_wild as W
    p,q=(e if not isinstance(e[1],tuple) else firm(e[0],e[2],*e[1]) for e in(p,q)); L=math.hypot(q[0]-p[0],q[2]-p[2])
    while sag>.3 and abs(q[1]-p[1])/L+4*sag/L>.5: sag-=.25
    if abs(q[1]-p[1])/L+4*sag/L>.52: print('steep hanging bridge',p,q)
    W.ropebridge(p,q,sag,w)
    for e,o in((p,q),(q,p)):
        for t in np.arange(-3,3,.4):
            for v in(-1,-.5,0,.5,1):
                x=round(e[0]+(o[0]-e[0])/L*t-(o[2]-e[2])/L*v); z=round(e[2]+(o[2]-e[2])/L*t+(o[0]-e[0])/L*v)
                for k in(0,1,2):
                    i=get(x,int(e[1])+k,z)
                    if i and any(n in name(i) for n in('fence','_wall','railing','leaves','snow','lantern')) and (x,int(e[1])+k,z) not in kit.BE: put1(x,int(e[1])+k,z,'air')
def disc(x,z,r): return [(a,b) for a in range(x-int(r)-1,x+int(r)+2) for b in range(z-int(r)-1,z+int(r)+2) if math.hypot(a-x,b-z)<=r]
def stairrail(x,z,R,steps,fence,keep=lambda a,y,b:False):
    """railing along the outer edge of a winding stair"""
    for H,a,y,b in steps:
        if math.hypot(a-x,b-z)<R-1.1: continue
        for dx,dz in((1,0),(-1,0),(0,1),(0,-1)):
            c,d=a+dx,b+dz; v=int(math.floor(H))
            if math.hypot(c-x,d-z)>R+.35 and get(c,v,d)==0 and not keep(c,v,d): put1(c,v,d,fence)
def skystair(x,z,dlo,dhi,plo,phi,planks,core,fence,lamp='lantern',R=4,width=3,trunk=False,mast=3):
    """winding stair that hangs in the air between two isles of different height.  dlo/dhi = sides on which it is entered below and left above,
    plo/phi = (x,z,lowest,highest): the ground there; hanging bridges lead over"""
    plo,phi=(firm(*e) if len(e)==4 else (e[0],e[2],e[1]) for e in(plo,phi)); g,h=plo[1],phi[1]; f=fam_(planks); T=lambda d:(-d[1],d[0]); A=[math.atan2(d[1],d[0]) for d in(dlo,dhi)]
    n=((A[1]-A[0])/(2*math.pi))%1 or 1.; n+=max(0,math.ceil((h-g)/(2.05*R+1)-n)); E=R+3; lands=[]
    if trunk:
        for y in range(g-9,h+9):
            r=1.75 if y>=g-1 else 1.75-(g-1-y)*.17
            for a,b in disc(x,z,r): put1(a,y,b,core)
    else: fill(x,g-3,z,x,h+mast,z,core); put1(x,g-4,z,lamp+'[hanging=true]'); put1(x,h+mast+1,z,lamp+'[hanging=false]')
    steps=helix(x,z,R,g,h,f,n,a0=A[0],width=width,core=None)
    for d,y,o in((dlo,g-1,(-2,-1,0)),(dhi,h-1,(0,1,2))):      # platforms: beside the steps, then straight out
        t=T(d)
        for s in range(2 if not trunk else 3,E+1):
            for k in(o if s<=R else (-2,-1,0,1,2) if s==R+1 else (-1,0,1)):
                a,b=x+d[0]*s+t[0]*k,z+d[1]*s+t[1]*k
                if get(a,y,b)==0 and not any(p[1]==a and p[3]==b and y-3<p[2]<=y for p in steps): put1(a,y,b,f[0]); lands.append((a,y,b))
        for k in(-2,2):
            a,b=x+d[0]*(R+1)+t[0]*k,z+d[1]*(R+1)+t[1]*k
            if get(a,y+1,b)==0: put1(a,y+1,b,fence); put1(a,y+2,b,lamp+'[hanging=false]')
        for s in range(R+2,E+1):
            for k in(-2,2):
                a,b=x+d[0]*s+t[0]*k,z+d[1]*s+t[1]*k
                if get(a,y,b)==0: put1(a,y,b,f[0]); put1(a,y+1,b,fence)
    L=set((a,b) for a,_,b in lands); stairrail(x,z,R,steps,fence,lambda a,y,b:(a,b) in L and any(abs(y-v)<3 for p,v,q in lands if (p,q)==(a,b)))
    last=g+3
    for H,a,y,b in sorted(steps):
        if H>=last+4 and math.hypot(a-x,b-z)>R-.7 and all(get(a,y-v,b)==0 for v in(1,2,3)): put1(a,y-1,b,lamp+'[hanging=true]'); last=H
    for d,p,y in((dlo,plo,g),(dhi,phi,h)):
        a=(x+d[0]*E,y,z+d[1]*E); b=p
        ropes(a,b,min(2.5,math.hypot(a[0]-b[0],a[2]-b[2])/11))
    print('hanging stair',(x,z),'from',g,'to',h,'turns',round(n,2),'steps',len(steps)); return steps
INNER=('d_inside','d_vault','d_works','d_mine')
OUTER=('d_harvest','d_ember','d_void','d_crypt','d_tidal','d_cook','d_lab','d_volt','d_rft','d_sky','d_extra','d_show','d_grid','d_cabin','d_ward','d_guide','d_finale')   # everything that works on the islands
def build(quick=()):
    terrain.load(); T=time.time(); out={}; kit.TER=kit.V.copy()     # the ground as it was before
    for m in('d_beach','d_wild'):
        if m not in quick: out[m]=importlib.import_module(m).build(load=False)
    for m in('d_citadel','d_winter','d_end','d_nether','d_tech','d_farm','d_sakura','d_magic','d_grave','d_air','d_village','d_villa'):
        if m not in quick: out[m]=importlib.import_module(m).build(); print(m,round(time.time()-T,1),flush=True)
        if m=='d_citadel' and 'inner' not in quick:
            for q in INNER: out[q]=importlib.import_module(q).build(); print(q,round(time.time()-T,1),len(kit.BE),'BE',flush=True)
    bridges()
    for q in OUTER:
        if q not in quick: n=len(kit.BE); out[q]=importlib.import_module(q).build(); print(q,round(time.time()-T,1),len(kit.BE)-n,'BE',flush=True)
    import d_trunk; out['trunk']=d_trunk.build(); print('trunk',round(time.time()-T,1),flush=True)
    return out
def bridges():
    soul=lambda x,y,z:(put1(x,y+1,z,'soul_lantern'))
    link((68,-90),(70,-137),(150,172),(165,185),7,[Q,Q,SNOW],7,LAMP_Q); link((139,2),(181,4),(150,172),(130,152),7,[Q,NETH],6,LAMP_Q); link((117,51),(140,131),(150,172),(140,160),7,[Q,Q,TECH],8,LAMP_Q); link((52,70),(47,122),(150,172),(136,156),7,[Q,FARM],7,LAMP_Q); link((-17,-34),(-67,-6),(150,172),(160,180),7,[Q,STONE],6,LAMP_Q)
    link((-92,-6),(-184,-18),(160,180),(158,178),6,[STONE,SAK,SAK],10,None,8,.7); link((-76,11),(-51,65),(160,180),(176,196),5,[STONE,DARKB],5,None); link((-58,119),(-72,163),(176,198),(162,184),5,[DARKB],5,soul); link((117,-176),(174,-116),(168,188),(186,206),6,[SNOW,ENDS,ENDS],7,None)
    link((-88,-10),(-116,-36),(168,176),(166,180),5,[STONE,MOD],4,None)
    # hanging bridges to the wild island, the balloons and the ship; where the isles differ too much in height, a winding stair hangs between them
    ropes((-101,171,-157),(-145,169,-132),4); ropes((-61,171,-197),(33,175,-192),7); ropes((-83,188,90),(-131,192,72),4); ropes((-200,(160,172),-58),(-157,169,-122),5)
    skystair(-30,187,(1,0),(-1,0),(-20,187,140,152),(-41,188,165,178),'dark_oak_planks','stripped_dark_oak_log[axis=y]','dark_oak_fence','soul_lantern')
    jungle(skystair(-119,181,(1,0),(-1,0),(-103,187,165,176),(-135,179,188,198),'jungle_planks','jungle_wood[axis=y]','jungle_fence',R=5,width=3.2,trunk=True),-119,181)
    skystair(27,-187,(1,0),(0,1),(35,-187,170,178),(-10,-149,200),'spruce_planks','stripped_spruce_log[axis=y]','spruce_fence',mast=9)
    homestair()
def jungle(steps,x,z):
    """the stair to the wild isle winds round a giant tree: crown, lianas and glowing berries"""
    h=max(s[0] for s in steps); g=min(s[0] for s in steps); taken={(a,b) for H,a,y,b in steps}
    for i,(a,b,c,r) in enumerate(((0,9,0,5.2),(4,7.5,2,3.4),(-3,8,3.5,3.4),(1,7.5,-4.5,3.2),(-4.5,7.8,-2.5,3),(0,12,0,3.6))):
        cx,cy,cz=x+a,h+b,z+c
        for u in range(int(cx-r-1),int(cx+r+2)):
            for w in range(int(cz-r-1),int(cz+r+2)):
                for v in range(int(cy-r),int(cy+r+1)):
                    q=math.hypot(u-cx,w-cz,(v-cy)*1.5)+rnd(u,v,w,91+i)*.9-.45
                    if q<=r and v>=h+4 and get(u,v,w)==0: put1(u,v,w,'flowering_azalea_leaves[persistent=true]' if rnd(u,v,w,5)<.07 else 'jungle_leaves[persistent=true]')
    for u in range(x-9,x+10):
        for w in range(z-9,z+10):
            if math.hypot(u-x,w-z)<6.4 or rnd(u,1,w,92)>.3: continue
            y=next((v for v in range(int(h)+3,int(h)+14) if get(u,v+1,w) and 'leaves' in name(get(u,v+1,w))),None)
            if y is None: continue
            n=2+int(rnd(u,2,w,93)*7)
            for k in range(n):
                if get(u,y-k,w): break
                put1(u,y-k,w,('cave_vines' if k==n-1 or get(u,y-k-1,w) else 'cave_vines_plant')+'[berries=%s]'%('true' if rnd(u,k,w,94)<.45 else 'false'))
    for a,b in disc(x,z,4.2):       # moss and roots round the foot of the trunk
        q=math.hypot(a-x,b-z); y=int(g)-3-int(q*.9)
        if get(a,y,b)==0 and q>1: put1(a,y,b,'moss_block'); (put1(a,y-1,b,'rooted_dirt') if q<3 and get(a,y-1,b)==0 else None); (put1(a,y-2,b,'hanging_roots') if q<3 and get(a,y-2,b)==0 and rnd(a,3,b,95)<.5 else None)
def homestair():
    """winding stair from the waypoint islet down to the player's own first little island; it finds the nearest edge of the real ground there and touches nothing on it"""
    x,z,R=-80,-23,4; T=lambda a,b,c: int(kit.TER[b-32,c+248,a+272]); air=lambda a,b,c: T(a,b,c)==0 or name(T(a,b,c)) in('air','cave_air','short_grass','tall_grass','fern','dandelion','poppy','azure_bluet','oxeye_daisy','cornflower')
    best=None
    for c in range(z-R-1,z-R-14,-1):
        for a in range(x-5,x+6):
            g=next((b for b in range(156,124,-1) if T(a,b,c) and B.get(name(T(a,b,c)),{}).get('full') and not any(q in name(T(a,b,c)) for q in('leaves','log','wood'))),None)
            if g is None or not all(air(a,g+k,c) for k in(1,2,3)): continue
            cost=(z-R-c)+abs(a-x)*1.5+abs(g-137)*.2
            if best is None or cost<best[0]: best=(cost,a,g,c)
    if best is None: best=(0,x,151,z-R-1)
    _,a,g,c=best; print('stair to the little island: arrives at',(a,g,c),flush=True)
    steps=helix(x,z,R,g+1,171,fam_('spruce_planks'),round((170-g)/9.5-.5)+.5,a0=-math.pi/2,width=3,core='stripped_dark_oak_log[axis=y]')
    for dx in(-1,0,1):       # landing above: from the stair to the islet
        for dz in range(2,9):
            if get(x+dx,170,z+dz)==0: put1(x+dx,170,z+dz,'spruce_planks')
    for q in range(c+1,z-1):     # and below: a short bridge to the edge of the island; the stair begins on its east side
        near=q>=z-R; w=x-1 if near else a
        for dx in(-1,0,1):
            if get(w+dx,g,q)==0: put1(w+dx,g,q,'spruce_planks')
            if not near:
                for k in(1,2,3): put1(w+dx,g+k,q,'air')
        for dx in(-2,2):
            if near and dx>0: continue
            if get(w+dx,g,q)==0 and get(w+dx,g+1,q)==0: put1(w+dx,g,q,'stripped_dark_oak_log[axis=z]'); put1(w+dx,g+1,q,'spruce_fence'); (put1(w+dx,g+2,q,'lantern[hanging=false]') if q==z-R-1 else None)
    stairrail(x,z,R,steps,'spruce_fence',lambda a_,y,b_:(abs(a_-x)<=1 and b_>z and y>=168) or (x-2<=a_<=x and b_<z and y<=g+3))
    n=0; last=g+3                # lanterns under the steps
    for H,px,y,pz in sorted(steps):
        if H>=last+4 and math.hypot(px-x,pz-z)>R-.7 and all(get(px,y-v,pz)==0 for v in(1,2,3)): put1(px,y-1,pz,'lantern[hanging=true]'); n+=1; last=H
    print('steps',len(steps),'lanterns under them',n)
def fam_(n): return tri(n)
if __name__=='__main__':
    t=time.time(); build(); print('built',round(time.time()-t,1),kit.UNKNOWN,flush=True); import d_soil; print('plants moved to good ground, removed, snowy',d_soil.fix(),flush=True); import tech, d_vault, d_works, d_settle; X_=(set(tech.WIRES)|set(tech.EPW))&d_vault.CABLES; assert not X_,('power and storage lines in one cell',sorted(X_)[:20])
    tech.lay_wires(); d_vault.lay_cables(); d_works.lsu(); connect(); import d_feet; d_feet.build(); print('hanging things',d_soil.hang()); d_settle.build(); import d_glow; d_glow.build(); import d_lamp; d_lamp.build(kit.TER); import d_signs; d_signs.build(); import d_clime; clime=d_clime.build(); print('connected',round(time.time()-t,1),kit.UNKNOWN,flush=True)
    import os, json
    if os.environ.get('BASE_TERRAIN')=='live':      # what players have built in the claim stays, whatever the design wants there
        K=json.load(open('../terrain/keep.json')); C=[]
        for x,y,z,new,old in K:
            if new.split('[')[0].split(':')[-1] in('air','cave_air','void_air') or kit.S[get(x,y,z)]==new: continue
            C.append((x,y,z,new.split('[')[0],kit.S[get(x,y,z)].split('[')[0])); kit.BE.pop((x,y,z),None); put1(x,y,z,new); kit.BE.pop((x,y,z),None)
        print('built by players',len(K),'kept against the design',len(C),C[:40],flush=True)
    import pickle; pickle.dump(dict(BE=kit.BE,ENT=kit.ENT,CABLES=d_vault.CABLES,FRAMED=d_vault.FRAMED,WIRES=tech.WIRES,EPW=tech.EPW,CLIME=clime),open('../'+os.environ.get('BASE_OUT','full')+'.pkl','wb'))
    np.savez_compressed('../'+os.environ.get('BASE_OUT','full')+'.npz',v=kit.V,s=np.array(kit.S)); np.savez_compressed('../'+os.environ.get('BASE_OUT','full')+'.clime.npz',C=clime); print('saved',round(time.time()-t,1),flush=True)
