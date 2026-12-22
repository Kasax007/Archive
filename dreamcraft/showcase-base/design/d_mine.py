"""The Deep: a mining hub in the root of the citadel isle. Working portal to the Mining Dimension, library of all ores,
quarry on display, mine railway, crystal grotto"""
import math, random, re, time
import numpy as np
import kit
from kit import *; from land import *; from arch import *; from props import *; from rooms import *
from tech import *
import stock
import d_works as W
CX,CZ,FY,TOP=60,9,118,130; R=17
LAMP='magic_vibe_decorations:ender_amethyst_crystal_lamp'; SEA='sea_lantern'
DS=Mix(('deepslate',6),('cobbled_deepslate',2),('tuff',1.5),('chisel:tiles_small/deepslate',.8),noise=6,seed=71,jit=.6)
VEIN=Mix(('deepslate',30),('deepslate_diamond_ore',1),('deepslate_gold_ore',1.2),('deepslate_redstone_ore[lit=true]',1.4),('deepslate_lapis_ore',1.1),('deepslate_emerald_ore',.8),('deepslate_iron_ore',1.5),('deepslate_copper_ore',1.5),('budding_amethyst',.6),('amethyst_block',1.4),(LAMP,1.1),('pearlescent_froglight[axis=y]',.8),seed=72,noise=2.2,jit=.35)
def cave():
    g=G(CX-R-5,FY-4,CZ-R-5,CX+R+5,TOP+1,CZ+R+5); r=np.hypot(g.x-CX,g.z-CZ); n=noise3(g.x*1.,g.y*1.,g.z*1.,6,73); f=(g.y-FY)/(TOP-FY); lim=R-1.2+2.2*n-6*np.clip(f-.55,0,1)**1.4*2
    put(g,(r<=lim+3.5)&(g.v!=0),VEIN); put(g,(r<=lim)&(g.y>FY)&(g.y<=TOP-.8+n*.8),'air'); put(g,(r<=R+3)&(g.y<=FY)&(g.v!=0),DS)
    # floor: paved ring and centre, gravel in between, amethyst light below glass
    c=circle(CX,CZ,R); d=np.hypot(c.X-CX,c.Z-CZ); c.fill(d<=R+.3,FY,FY,Mix(('cobbled_deepslate',4),('gravel',1.2),('tuff',2),('deepslate',2),noise=4,seed=74)); c.fill((d>10.2)&(d<=13.2),FY,FY,Mix(('deepslate_tiles',4),('polished_deepslate',2),('cracked_deepslate_tiles',1),seed=75)); a=np.arctan2(c.Z-CZ,c.X-CX); k=np.round(a*20/math.pi)%5==0
    c.fill(np.abs(d-10)<.5,FY,FY,'chiseled_deepslate'); c.fill(np.abs(d-13.4)<.5,FY,FY,'chiseled_deepslate'); c.fill((np.abs(d-10)<.5)&k,FY,FY,LAMP); c.fill((np.abs(d-13.4)<.5)&k,FY,FY,'pearlescent_froglight[axis=y]'); c.fill((d<3.2)&(d>2.1),FY,FY,'pearlescent_froglight[axis=y]')
def library():
    """every ore of the pack in lit niches along the wall"""
    O=[i for i in B if B[i].get('full') and re.search(r'(^|_)ore(_|$)',i.split(':')[1]) and not re.search('storage|redstone_ore_lit|_block$',i)]; O.sort(key=lambda i:(['minecraft','techreborn','energizedpower','mythicupgrades','betternether','betterend','raft','croptopia'].index(i.split(':')[0]) if i.split(':')[0] in('minecraft','techreborn','energizedpower','mythicupgrades','betternether','betterend','raft','croptopia') else 9,i))
    O=list(dict.fromkeys(O)); cells=[c for c in ringcells(CX,CZ,R) ]
    k=0; use=[(a,x,z,f) for a,x,z,f in cells if not (abs(x-CX)<=5 and z<CZ) and not (abs(z-CZ)<=2 and x<CX) and not (abs(x-CX)<=3 and z>CZ)]
    for a,x,z,f in use:
        dx,dz=D4[f]; bx,bz=x-dx,z-dz
        put1(bx,FY+1,bz,LAMP if (x+z)%2 else 'polished_deepslate'); put1(bx,FY+5,bz,LAMP if (x+z)%2 else 'chiseled_deepslate'); put1(x,FY+1,z,'air')
        for v in(2,3,4):
            if k<len(O): put1(bx,FY+v,bz,st(O[k],lit='true') if 'lit' in B[O[k]]['p'] else O[k]); k+=1
            else: put1(bx,FY+v,bz,'amethyst_block')
        put1(bx-dx,FY+3,bz-dz,'deepslate') if get(bx-dx,FY+3,bz-dz)==0 else None
        if (x+z)%3==0: put1(x,FY+5,z,'additionallanterns:amethyst_lantern[hanging=true]' if get(x,FY+6,z) else 'air')
    print('ores shown',k,'of',len(O))
def portal():
    """ten frame blocks around a 2x3 opening, lit; it leads to the Mining Dimension"""
    z=CZ-R+3; x=CX-1; F_='minionade_mining_dimension:portal_frame'; y=FY+2
    fill(x-4,FY+1,z-1,x+5,FY+1,z+2,'polished_deepslate'); fill(x-3,FY+1,z+3,x+4,FY+1,z+3,'polished_deepslate_stairs[facing=north,half=bottom]')
    for q in range(2): put1(x+q,FY+1,z,F_); put1(x+q,y+3,z,F_)
    for v in range(3): put1(x-1,y+v,z,F_); put1(x+2,y+v,z,F_)
    P='minionade_mining_dimension:mining_portal'; ax=[k for k in B[P]['p'] if k in('axis','horizontal_axis')]
    for q in range(2):
        for v in range(3): put1(x+q,y+v,z,f'{P}[{ax[0]}=x]' if ax else P)
    for dx,h in((-2,6),(3,6),(-3,4),(4,4),(-4,2),(5,2)): fill(x+dx,FY+2,z,x+dx,FY+1+h,z,'amethyst_block' if h!=4 else 'chiseled_deepslate'); put1(x+dx,FY+2+h,z,'amethyst_cluster[facing=up]')
    for dx in(-1,0,1,2): put1(x+dx,y+4,z,'amethyst_block'); put1(x+dx,y+5,z,'amethyst_cluster[facing=up]') if dx in(0,1) else None
    text(CX+.0,y+4.25,z+1.06,'south','THE MINING WORLD','#c9a2ff',1.3); text(CX+.0,FY+1.12,z+4.06,'south','walk in - the way back stands on the other side','#e8dcff',.6,False)
    for dx in(-3,4): put1(x+dx,FY+2,z+2,'soul_campfire[facing=south,lit=true]')
def mine():
    """timber frames, rails with ore carts, crates and tools"""
    W_='dark_oak_log[axis=y]'
    # rail ring between the two paved lines
    P=[(CX-12,CZ-6),(CX+12,CZ-6),(CX+12,CZ+10),(CX-12,CZ+10)]
    def r(x,z,s): put1(x,FY+1,z,s) if get(x,FY+1,z)==0 else None
    x0,x1,z0,z1=CX-10,CX+10,CZ-5,CZ+9
    for x in range(x0+1,x1): r(x,z0,'rail[shape=east_west]'); r(x,z1,'rail[shape=east_west]')
    for z in range(z0+1,z1): r(x0,z,'rail[shape=north_south]'); r(x1,z,'rail[shape=north_south]')
    r(x0,z0,'rail[shape=south_east]'); r(x1,z0,'rail[shape=south_west]'); r(x1,z1,'rail[shape=north_west]'); r(x0,z1,'rail[shape=north_east]')
    for (x,z),q in zip(((x0+4,z0),(x1,z0+5),(x1-6,z1)),('minecraft:chest_minecart','minecraft:minecart','minecraft:chest_minecart')): ent(q,x+.5,FY+1.1,z+.5,'{Tags:["dcbase"]}')
    for x in(CX-6,CX+6):
        for z in(CZ-1,CZ+5):
            fill(x,FY+1,z,x,FY+8,z,W_)
    for z in(CZ-1,CZ+5): fill(CX-7,FY+9,z,CX+7,FY+9,z,'dark_oak_log[axis=x]'); [put1(CX+q,FY+8,z,'lantern[hanging=true]') for q in(-3,0,3)]; [put1(x+a,FY+6,z+b,'mcwlights:wall_lantern[facing=%s]'%f if False else 'wall_torch[facing=%s]'%f) for x in(CX-6,CX+6) for f,(a,b) in D4.items() if get(x+a,FY+6,z+b)==0]
    for x in(CX-6,CX+6): fill(x,FY+10,CZ-2,x,FY+10,CZ+6,'dark_oak_log[axis=z]')
    # quarry on display in the middle, with its frame
    Q='quarryplus:adv_quarry'; put1(CX,FY+1,CZ+2,'polished_deepslate'); exhibit(CX,FY+2,CZ+2,Q+'[facing=north,working=false]')
    for a in range(-3,4):
        for b in range(-2,3):
            e=(abs(a)==3)+(abs(b)==2); 
            if e: put1(CX+a,FY+4,CZ+2+b,'quarryplus:frame' if 'quarryplus:frame' in B and not B['quarryplus:frame']['p'] else 'iron_bars')
            if e==2: fill(CX+a,FY+1,CZ+2+b,CX+a,FY+3,CZ+2+b,'quarryplus:frame' if 'quarryplus:frame' in B and not B['quarryplus:frame']['p'] else 'iron_bars')
    text(CX+.5,FY+3.4,CZ+1.4,'north','QUARRY PLUS','#ffd76a',.8)
    R_=random.Random(3)
    for a in range(26):
        t=R_.random()*2*math.pi; q=R_.uniform(14.2,16); x,z=round(CX+math.cos(t)*q),round(CZ+math.sin(t)*q)
        if get(x,FY+1,z)==0 and get(x,FY,z) and not(abs(x-CX)<5 and z<CZ): put1(x,FY+1,z,R_.choice(['raw_iron_block','raw_gold_block','raw_copper_block','barrel[facing=up,open=false]','amethyst_block','medium_amethyst_bud[facing=up]','amethyst_cluster[facing=up]','amethyst_cluster[facing=up]']))
    for a in range(60):
        t=R_.random()*2*math.pi; q=R_.uniform(3,15); x,z=round(CX+math.cos(t)*q),round(CZ+math.sin(t)*q)
        for y in range(FY+6,TOP+1):
            if get(x,y,z)==0 and get(x,y+1,z): put1(x,y,z,R_.choice(['pointed_dripstone[thickness=tip,vertical_direction=down]','amethyst_cluster[facing=down]','glow_lichen[up=true]','additionallanterns:amethyst_lantern[hanging=true]'])); break
def lift():
    """elevator from the control room of the hall and a spiral stair beside it"""
    x,z=47,7; 
    for y in range(FY+1,W.FY):
        for a in range(-2,3):
            for b in range(-2,3):
                e=abs(a)==2 or abs(b)==2; put1(x+a,y,z+b,('polished_deepslate' if (a+b)%4 else 'deepslate_tiles') if e else 'air')
        if (y-FY)%4==0: put1(x+2,y,z,'magic_vibe_decorations:ender_amethyst_crystal_lamp')
    for a in(-1,0,1):
        for b in(-1,0,1): put1(x+a,FY,z+b,'polished_deepslate'); 
    for y in(1,2,3):
        for a in range(2,6): put1(x+a,FY+y,z,'air'); put1(x+a,FY+y,z+1,'air'); put1(x+a,FY+y,z-1,'air')
    elevator(x,z,(FY,W.FY),'gray'); text(x+.5,W.FY+2.6,z+.5,'south','THE DEEP: MINING WORLD AND ORES','#c9a2ff',.8)
def build(): cave(); library(); portal(); mine(); lift()
if __name__=='__main__':
    t=time.time(); d=np.load('/dev/shm/works.npz',allow_pickle=True); m=np.array([sid(str(s)) for s in d['s']],np.uint16); kit.V[:]=m[d['v']]
    build(); connect((30,110,-20,90,136,40)); print('built',round(time.time()-t,1),kit.UNKNOWN,len(kit.BE),'BE'); np.savez_compressed('/dev/shm/mine.npz',v=kit.V,s=np.array(kit.S))
