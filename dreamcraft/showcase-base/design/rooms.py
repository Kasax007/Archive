"""Helpers for interiors: furniture, chandeliers, book walls, armour stands, ribs, galleries, round rooms"""
import math, random
import numpy as np
from kit import *; from land import *; from arch import *; from props import *
import kit
def F(b,f,**k): return st(b,facing=f,**k)
def air(x,y,z): return get(x,y,z)==0
def soft(x,y,z,s,be=None):
    """only into air"""
    if get(x,y,z)==0: put1(x,y,z,s,be); return True
def chandelier(x,y,z,r,ytop,ring='rechiseled:gold_block_polished',light='additionallanterns:amethyst_lantern[hanging=true]',candle='candle[candles=3,lit=true]',n=8):
    """a wheel of candles on a chain"""
    for yy in range(y+1,ytop+1): soft(x,yy,z,'iron_chain[axis=y]')
    put1(x,y,z,'gold_block'); put1(x,y-1,z,light)
    for q in range(1,r):
        for dx,dz in D4.values(): put1(x+dx*q,y,z+dz*q,'iron_chain[axis=x]' if dx else 'iron_chain[axis=z]')
    for k in range(64):
        a=k*math.pi/32; px,pz=round(x+math.cos(a)*r),round(z+math.sin(a)*r)
        if get(px,y,pz)==0 or 'chain' in name(get(px,y,pz)): put1(px,y,pz,ring)
    for k in range(n):
        a=k*2*math.pi/n; px,pz=round(x+math.cos(a)*r),round(z+math.sin(a)*r); put1(px,y+1,pz,candle); put1(px,y-1,pz,light if k%2==0 else 'end_rod[facing=down]')
def rib(p0,p1,y0,rise,pal,power=1.5,depth=1,cap=None):
    """pointed arch between two points (x,z) springing at y0"""
    (x0,z0),(x1,z1)=p0,p1; L=max(abs(x1-x0),abs(z1-z0)); last=None
    for i in range(L+1):
        t=i/L; u=abs(2*t-1); y=y0+rise*(1-u**power); x=round(x0+(x1-x0)*t); z=round(z0+(z1-z0)*t); a=int(round(y)); lo=a if last is None else min(a,last); hi=a if last is None else max(a,last)
        for yy in range(lo,hi+1): put1(x,yy,z,pick(pal,x,yy,z))
        last=a
    if cap: put1(round((x0+x1)/2),int(round(y0+rise))-1,round((z0+z1)/2),cap)
def stand(x,y,z,look,armor=None,main=None,off=None,small=False,pose=None):
    """armour stand; look = direction it faces"""
    yaw={'south':0,'west':90,'north':180,'east':-90}[look]; eq=[]
    if armor:
        if isinstance(armor,str):
            q=armor; suf=('_head','_chest','_legs','_feet') if q.endswith(('_armor','_robe')) else ('_helmet','_chestplate','_leggings','_boots'); armor=[q+k for k in suf]
        eq+=[f'{s}:{{id:"{i}",count:1}}' for s,i in zip(('head','chest','legs','feet'),armor) if i]
    if main: eq.append(f'mainhand:{{id:"{main}",count:1}}')
    if off: eq.append(f'offhand:{{id:"{off}",count:1}}')
    ent('minecraft:armor_stand',x+.5,y,z+.5,'{Tags:["dcbase"],ShowArms:1b,NoBasePlate:1b,Invulnerable:1b,NoGravity:1b,Rotation:[%df,0f],equipment:{%s}%s}'%(yaw,','.join(eq),',Small:1b' if small else ''))
NAMES={}
def itemname(item,color='#ffd76a'):
    """the item's own name as a custom name: whoever looks at a frame then reads what it shows, in the language of the game (names from mklang.py)"""
    if not NAMES: import os,json; NAMES.update(json.load(open(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/lang.json')))
    n,_,q=(item if ':' in item else 'minecraft:'+item).partition(':'); k=next((a for a in(f'item.{n}.{q}',f'block.{n}.{q}') if a in NAMES),None)
    return ',components:{"minecraft:custom_name":{translate:"%s",fallback:"%s",color:"%s",italic:0b}}'%(k,NAMES[k].replace('"',''),color) if k else ''
def frame(x,y,z,f,item,glow=True,extra='',rot=0,invis=True):
    """item frame in the air block x/y/z on the wall behind it, looking to f. The pack's Fast Item Frames mod keeps frames as blocks (summoned frame entities vanish), so it is placed as one"""
    extra=extra or itemname(item)
    put1(x,y,z,'fastitemframes:%sitem_frame[facing=%s,rotation=%d,invisible=%s]'%('glow_' if glow else '',f,rot,'true' if invis else 'false'),'{Items:[{Slot:0b,id:"%s",count:1%s}]}'%(item,extra))
def painting(x,y,z,f,var): 
    ent('minecraft:painting',x+.5,y+.5,z+.5,'{Tags:["dcbase"],facing:%db,variant:"%s"}'%({'south':0,'west':1,'north':2,'east':3}[f],var))
BOOKS=['bookshelf','bookshelf','bookshelf','promenade:','betterend:pythadendron_bookshelf','betterend:dragon_tree_bookshelf','magic_vibe_decorations:aesthetic_dark_oak_bookshelf','chiseled']
def book(f,R):
    q=R.random()
    if q<.50: return 'bookshelf'
    if q<.70: return 'chiseled_bookshelf[facing=%s,%s]'%(f,','.join(f'slot_{i}_occupied={"true" if R.random()<.7 else "false"}' for i in range(6)))
    if q<.84: return st('magic_vibe_decorations:aesthetic_dark_oak_bookshelf',facing=f)
    if q<.93: return st('storagedelight:dark_oak_drawer_with_books',facing=f)
    return st('storagedelight:dark_oak_bookshelf_with_door',facing=f)
def bookcase(x,y,z,f,w,h,seed=0,frame_='dark_oak_log[axis=y]',top='dark_oak_slab[type=bottom]',depth=1):
    """a bookcase w wide and h high with its front at the cell x/z (centre), looking to f"""
    rx,rz=RIGHT[f]; ox,oz=D4[f]; R=random.Random(seed*7+x*3+z)
    for i in range(w):
        u=i-w//2; px,pz=x+rx*u,z+rz*u
        for v in range(h):
            edge=i in(0,w-1) and w>=4
            put1(px,y+v,pz,frame_ if edge else book(f,R))
            for d in range(1,depth): put1(px-ox*d,y+v,pz-oz*d,'dark_oak_planks')
        if top: put1(px,y+h,pz,top)
def rail(mask_foot,m,y,s='dawnoftimebuilder:marble_wall'):
    mask_foot.fill(m,y,y,s,only_air=True)
def ringcells(cx,cz,r,w=1.0):
    """cells inside a round room along its wall, ordered by angle: (angle,x,z,front)"""
    L=[]
    for x in range(int(cx-r)-1,int(cx+r)+2):
        for z in range(int(cz-r)-1,int(cz+r)+2):
            d=math.hypot(x-cx,z-cz)
            if d<=r+.35 and not all(math.hypot(x+a-cx,z+b-cz)<=r+.35 for a,b in((1,0),(-1,0),(0,1),(0,-1))):
                a=math.atan2(z-cz,x-cx); f=max(D4,key=lambda q:-(D4[q][0]*math.cos(a)+D4[q][1]*math.sin(a))); L.append((a%(2*math.pi),x,z,f))
    return sorted(L)
def roundroom(cx,cz,r,y,items,skip=(),start=0.,floor=None,carpet=None):
    """furnishes a round room: items = list of columns [(state or callable), ...] placed one after another along the wall; {f} = into the room; None = leave free.
    skip = directions (N/E/S/W) that stay free (doors, windows) with a half width in cells"""
    cells=ringcells(cx,cz,r); n=len(cells); k=min(range(n),key=lambda i:abs((cells[i][0]-start+math.pi)%(2*math.pi)-math.pi)); cells=cells[k:]+cells[:k]; it=iter(items); used=[]
    for a,x,z,f in cells:
        if any((D4[d][0]*(x-cx)+D4[d][1]*(z-cz))>0 and abs(D4[d][1]*(x-cx)+D4[d][0]*(z-cz))<=w for d,w in skip): continue
        col=next(it,None)
        if col is None: continue
        for v,s in enumerate(col if isinstance(col,(list,tuple)) else [col]):
            if s is None: continue
            be=None
            if isinstance(s,tuple): s,be=s
            s=s.replace('{f}',f).replace('{b}',OPP[f])
            if get(x,y+v,z)==0: put1(x,y+v,z,s,be)
        used.append((x,z,f))
    if floor:
        g=circle(cx,cz,r); g.fill(g.m,y-1,y-1,floor)
    if carpet:
        for rr,s in carpet: g=circle(cx,cz,rr); g.fill(g.m,y,y,s,only_air=True)
    return used
def elevator(x,z,ys,color,cam=None):
    """same-colour elevator blocks in one column; ys = floor block heights"""
    for y in ys:
        put1(x,y,z,f'elevatorid:elevator_{color}')
        for v in(1,2,3): put1(x,y+v,z,'air') if get(x,y+v,z) and 'carpet' not in name(get(x,y+v,z)) else None
def ball(cx,cy,cz,r,pal):
    g=G(cx-r-1,cy-r-1,cz-r-1,cx+r+1,cy+r+1,cz+r+1); put(g,(g.x-cx)**2+(g.y-cy)**2+(g.z-cz)**2<=(r+.2)**2,pal)
def tiltring(cx,cy,cz,r,tilt,az,pal,n=160):
    P=[]
    for k in range(n):
        a=k*2*math.pi/n; x,y,z=math.cos(a)*r,0,math.sin(a)*r; y,z=z*math.sin(tilt),z*math.cos(tilt); x,z=x*math.cos(az)-z*math.sin(az),x*math.sin(az)+z*math.cos(az)
        q=(round(cx+x),round(cy+y),round(cz+z))
        if get(*q)==0: put1(*q,pal)
        P.append((cx+x,cy+y,cz+z))
    return P
def table(x0,z0,x1,z1,y,wood='dark_oak'):
    fill(x0,y,z0,x1,y,z1,f'cobblefurnies:{wood}_table')
def items(*L):
    """Items list for a container: (slot,id,count)"""
    return '{Items:[%s]}'%','.join(f'{{Slot:{s}b,id:"{i}",count:{c}}}' for s,i,c in L)
def text(x,y,z,f,t,color='#ffd76a',scale=1.6,bold=True,bg=0,width=400):
    """floating caption, readable from the side f"""
    yaw={'south':0,'west':90,'north':180,'east':-90}[f]; t=t.replace('\\"','"').replace('"','\\"')
    ent('minecraft:text_display',x,y,z,'{Tags:["dcbase"],billboard:"fixed",background:%d,line_width:%d,shadow:1b,brightness:{sky:15,block:15},Rotation:[%df,0f],transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[%.2ff,%.2ff,%.2ff]},text:{text:"%s",color:"%s"%s}}'%(bg,width,yaw,scale,scale,scale,t,color,',bold:1b' if bold else ''))
def itemshow(x,y,z,item,scale=1.2,yaw=0,extra=''):
    """a floating item (no gravity, no pick up)"""
    ent('minecraft:item_display',x,y,z,'{Tags:["dcbase"],item:{id:"%s",count:1%s},billboard:"vertical",brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[%.2ff,%.2ff,%.2ff]}}'%(item,extra,scale,scale,scale))
def sweep(cx,cz,r0,r1,a0,a1,y0,y1,full,slab,edge,rail=None,under=None):
    """curved stairs in half steps from the floor block y0 to the floor block y1, angles in radians"""
    f=Foot(cx-r1-1,cz-r1-1,cx+r1+1,cz+r1+1,lambda X,Z:0*X>1); d=np.hypot(f.X-cx,f.Z-cz); a=np.arctan2(f.Z-cz,f.X-cx); s=1 if a1>a0 else -1; w=((a-a0)*s)%(2*math.pi); W=abs(a1-a0); m=(d>=r0-.35)&(d<=r1+.35)&(w<=W); n=(y1-y0)*2; ring=(d>=r0-.35)&(d<=r1+.35); e=f.edge(ring)
    for i,j in zip(*np.nonzero(m)):
        x,z=int(f.x[j]),int(f.z[i]); k=min(n,int(w[i,j]/W*n)+1); y=y0+(k+1)//2
        for v in range(1,4): put1(x,y+v,z,'air')
        if e[i,j]:
            put1(x,y,z,edge); put1(x,y-1,z,edge if under is None else under)
            if rail: put1(x,y+1,z,rail)
        elif k%2: put1(x,y,z,st(slab,type='bottom')); put1(x,y-1,z,full if under is None else under)
        else: put1(x,y,z,full)
    return f,m
def drawers(wood,n,items_,count,up=('diamond_storage_upgrade',),f='north',rnd_=None,void=False,lock=True):
    """a full drawer block with n compartments and its contents -> (state, nbt)"""
    q=[]
    for i in range(n):
        it=items_[i] if i<len(items_) else None
        q.append('{Item:{id:"%s",count:1},Count:%d}'%(it,count(it) if callable(count) else count) if it else '{}')
    U=list(up)+(['void_upgrade'] if void else [])
    return f'storagedrawers:{wood}_full_drawers_{n}[facing={f}]','{Drawers:[%s],Upgrades:[%s]%s}'%(','.join(q),','.join(f'{{Slot:{i}b,id:"storagedrawers:{u}",count:1}}' for i,u in enumerate(U)),',Lock:1b' if lock else '')

def deco_(x,y,z,f,name,free=True):
    """a DecoCraft piece with its front to f; the cells it reaches into get the mod's own filler blocks"""
    import deco
    name,_,more=name.partition('['); more=','+more.rstrip(']') if more else ''
    put1(x,y,z,f'decocraft:{name}[facing={f}{more}]' if 'facing' in (B.get('decocraft:'+name,{}).get('p') or {}) else 'decocraft:'+name)
    for a,b,c in deco.cells(name,f):
        if get(x+a,y+b,z+c)==0: put1(x+a,y+b,z+c,f'decocraft:filler[dx={4-a},dy={4-b},dz={4-c},waterlogged=false]')

def exhibit(x,y,z,state,solid=True):
    """a block shown as a display entity: for machines that would cost time every tick although they only stand there"""
    m=re.match(r'([a-z0-9_:/]+)(?:\[(.*)\])?$',state); i=m.group(1); i=i if ':' in i else 'minecraft:'+i; assert i in B,i
    pr=','.join('%s:"%s"'%tuple(q.split('=')) for q in (m.group(2) or '').split(',') if q)
    ent('minecraft:block_display',x,y,z,'{Tags:["dcbase"],block_state:{id:"%s"%s}}'%(i,',properties:{%s}'%pr if pr else '')); put1(x,y,z,'barrier' if solid else 'light[level=0]')
