"""The living part of the base: animals on every isle, pets, and people in the big rooms. Nearly only entities; one small reindeer pen.
No playful pandas: they roll over the edge of the isle.
Every creature keeps to its own neighbourhood (home_pos/home_radius) and never despawns. @X() @Z() become world coordinates in addpack.py."""
import math, random, collections
import numpy as np
import kit
from kit import *; from rooms import text
from d_village import offers, T_
R=random.Random(23); LOG=collections.OrderedDict()
def _cls():
    n=len(kit.S); air=np.zeros(n,bool); full=np.zeros(n,bool); wat=np.zeros(n,bool)
    for i,s in enumerate(kit.S):
        b=B.get(s.split('[')[0]) or {}; nm=s.split('[')[0]
        air[i]=nm in('minecraft:air','minecraft:light','minecraft:cave_air') or (not b.get('solid') and not b.get('occ') and b.get('col')==31744 and not b.get('full'))
        full[i]=bool(b.get('full')) or nm in('minecraft:dirt_path','minecraft:farmland','minecraft:soul_sand','minecraft:mud'); wat[i]=nm=='minecraft:water' and 'level=0' in s
    return air,full,wat
def cells(cx,cz,r,y0,y1,floors=None,high=2):
    """standing places in a disc, grouped so that one can walk between them; the biggest group"""
    air,full,wat=_cls(); C={}
    for x in range(int(cx-r),int(cx+r)+1):
        for z in range(int(cz-r),int(cz+r)+1):
            if math.hypot(x-cx,z-cz)>r or not(0<=x+HX<SX and 0<=z+HZ<SZ): continue
            col=kit.V[:,z+HZ,x+HX]
            for y in range(y0,y1+1):
                i=y-Y0
                if full[col[i]] and all(air[col[i+k]] for k in range(1,high+1)) and (floors is None or any(f in kit.S[col[i]] for f in floors)): C[(x,z)]=y+1
    seen=set(); best=[]
    for k in C:
        if k in seen: continue
        q=[k]; seen.add(k); g=[]
        while q:
            a=q.pop(); g.append(a)
            for dx,dz in((1,0),(-1,0),(0,1),(0,-1)):
                b=(a[0]+dx,a[1]+dz)
                if b in C and b not in seen and abs(C[b]-C[a])<=1: seen.add(b); q.append(b)
        if len(g)>len(best): best=g
    return [(x,C[(x,z)],z) for x,z in sorted(best)]
def spread(L,n,gap):
    L=list(L); R.shuffle(L); out=[]
    for g in(gap,gap*.6,1.2,0):
        for p in L:
            if len(out)<n and p not in out and all(math.dist(p,q)>=g for q in out): out.append(p)
    return out[:n]
def put_(t,x,y,z,hr,nb='',yaw=None,home=None):
    hx,hy,hz=home or (math.floor(x),round(y),math.floor(z)); t=t if ':' in t else 'minecraft:'+t
    e='{Tags:["dcbase"],PersistenceRequired:1b,Rotation:[%df,0f]'%(R.randrange(360) if yaw is None else yaw)+(',home_radius:%d,home_pos:[I;@X(%d),%d,@Z(%d)]'%(hr,hx,hy,hz) if hr else '')+(',Invulnerable:1b' if 'Owner:' not in nb else '')+(','+nb if nb else '')+'}'; ent(t,x,y,z,e)      # the wild ones cannot be hurt: two butterflies, a bird and two otters were lost in the endurance test
def herd(place,t,cx,cz,r,n,y0,y1,hr=8,nb='',floors=None,gap=3,up=0,high=2):
    """n animals on the ground (up>0: flying that high above it); nb may be a list, one entry each"""
    L=cells(cx,cz,r,y0,y1,floors,high+int(up)); P=spread(L,n,gap)
    if len(P)<n: print('!! too few places',place,t,len(L))
    for k,(x,y,z) in enumerate(P): put_(t,x+.5,y+up,z+.5,hr,nb[k%len(nb)] if isinstance(nb,(list,tuple)) else nb); LOG.setdefault(place,[]).append((t,x,y+up,z,len(L)))
def swim(place,t,cx,cz,r,n,y0,y1,hr=8,nb='',gap=2,free=False):
    air,full,wat=_cls(); L=[]
    for x in range(int(cx-r),int(cx+r)+1):
        for z in range(int(cz-r),int(cz+r)+1):
            if math.hypot(x-cx,z-cz)>r: continue
            for y in range(y0,y1+1):
                w=lambda a,b,c:wat[get(a,b,c)]
                if w(x,y,z) and w(x+1,y,z) and w(x-1,y,z) and w(x,y,z+1) and w(x,y,z-1) and (not free or all(wat[c] or air[c] for c in(get(x,q,z) for q in range(y,y+7)))): L.append((x,y,z))
    P=spread(L,n,gap)
    if len(P)<n: print('!! too few waters',place,t,len(L))
    for k,(x,y,z) in enumerate(P): put_(t,x+.5,y+.2,z+.5,hr,nb[k%len(nb)] if isinstance(nb,(list,tuple)) else nb); LOG.setdefault(place,[]).append((t,x,y,z,len(L)))
def stand(place,t,x,y,z,hr=0,nb='',yaw=0,rad=3,floors=None):
    """one creature as close as possible to a wanted place inside a room"""
    air,full,wat=_cls(); best=None
    for dy in(0,-1,1,-2,2,3,-3):
        for a in range(-rad,rad+1):
            for c in range(-rad,rad+1):
                q=(x+a,y+dy,z+c)
                if air[get(*q)] and air[get(q[0],q[1]+1,q[2])] and full[get(q[0],q[1]-1,q[2])]:
                    d=math.hypot(a,c)+abs(dy)*1.5
                    if best is None or d<best[0]: best=(d,q)
    if best is None: print('!! no place',place,t,(x,y,z)); return
    q=best[1]; put_(t,q[0]+.5,q[1],q[2]+.5,hr,nb,yaw); LOG.setdefault(place,[]).append((t,*q,round(best[0],1))); return q
nm_=lambda s:'CustomName:"%s"'%s
OWN='Owner:@OWNER@,Sitting:1b'
def person(place,key,x,y,z,name,hr,yaw=0,kind='plains',rad=3):
    pr,ws,cap,of=T_[key]; pr=pr if ':' in pr else 'minecraft:'+pr
    return stand(place,'villager',x,y,z,hr,'Xp:250,VillagerData:{profession:"%s",level:5,type:"minecraft:%s"},Offers:%s,%s'%(pr,kind,offers(of),nm_(name)),yaw,rad)
KOI=['Variant:%d'%(a|b<<8|c<<16|d<<24) for a,b,c,d in((1,5,0,1),(1,3,0,14),(1,5,1,0),(1,4,15,1),(1,3,4,0),(1,5,0,14),(1,2,0,1))]
REEF=['Variant:%d'%(a|b<<8|c<<16|d<<24) for a,b,c,d in((1,1,7,4),(0,0,1,0),(0,5,11,4),(1,3,10,4),(0,2,2,3),(1,5,0,4),(0,1,9,10),(0,3,6,2))]
NOEGG='EggLayTime:2000000000'
VAR=dict(butterfly='blue_morpho monarch swallowtail clouded_yellow red_admiral purple_emperor jade_green_swallowtail'.split(),bird='blue_jay northern_cardinal american_robin red_winged_blackbird carolina_chickadee stellers_jay tufted_titmouse white_throated_sparrow'.split(),hedgehog=['brown','white'])
NEXT=collections.Counter()
def var(kind,n):
    """the next n colours of a Naturalist animal (a summoned animal would always get the first one)"""
    L=VAR[kind]; o=['Variant:"naturalist:%s"'%L[(NEXT[kind]+k)%len(L)] for k in range(n)]; NEXT[kind]+=n; return o
def reindeer_pen():
    """a small stable at the Winter Market"""
    air,full,wat=_cls(); best=None; ok=np.zeros((SZ,SX),int)
    for x in range(56,112):
        for z in range(-168,-140):
            col=kit.V[:,z+HZ,x+HX]
            for y in range(173,180):
                if full[col[y-Y0]] and all(air[col[y-Y0+k]] or kit.S[col[y-Y0+k]].startswith('minecraft:snow[') for k in range(1,6)): ok[z+HZ,x+HX]=y; break
    for W,D in((11,8),(10,7),(9,7),(9,6),(8,6)):
        for x in range(57,111-W):
            for z in range(-167,-141-D):
                a=ok[z+HZ:z+HZ+D,x+HX:x+HX+W]
                if a.min()>0 and a.max()==a.min():
                    e=(ok[z+HZ-1:z+HZ+D+1,x+HX-1:x+HX+W+1]>0).mean(); s_=20*e-.15*abs(x+W/2-88)-(6 if x<78 else 0)
                    if best is None or s_>best[0]: best=(s_,x,z,int(a.min()),W,D)
        if best: break
    if best is None: print('!! no room for the pen'); return None
    W,D=best[4:]; best=best[:4]
    _,x0,z0,y=best; x1,z1=x0+W-1,z0+D-1; print('reindeer pen',x0,z0,x1,z1,'floor',y); FE='mcwfences:spruce_picket_fence' if 'mcwfences:spruce_picket_fence' in B else 'spruce_fence'
    fill(x0,y+1,z0,x1,y+3,z1,'air'); F2='spruce_fence'      # deer step up two blocks: the fence is two high, the door has a beam above it
    for x in range(x0,x1+1):
        for z in(z0,z1): put1(x,y+1,z,FE); put1(x,y+2,z,F2)
    for z in range(z0,z1+1):
        for x in(x0,x1): put1(x,y+1,z,FE); put1(x,y+2,z,F2)
    for x,z in((x0,z0),(x1,z0),(x0,z1),(x1,z1)): put1(x,y+1,z,'stripped_spruce_log[axis=y]'); put1(x,y+2,z,'stripped_spruce_log[axis=y]'); put1(x,y+3,z,'lantern[hanging=false]')
    gx=(x0+x1)//2; gz=z1 if abs(z1+185)<abs(z0+185) else z0; f='south' if gz==z1 else 'north'; s=1 if gz==z1 else -1
    for h in(1,2,3): put1(gx-1,y+h,gz,'stripped_spruce_log[axis=y]'); put1(gx+1,y+h,gz,'stripped_spruce_log[axis=y]')
    put1(gx,y+3,gz,'stripped_spruce_log[axis=x]')
    for h,q in((1,'lower'),(2,'upper')): put1(gx,y+h,gz,f'spruce_door[facing={"north" if s>0 else "south"},half={q},hinge=left,open=false]')
    for x in(gx-1,gx+1): put1(x,y+4,gz,'lantern[hanging=false]')
    bz=z0+1 if gz==z1 else z1-1      # hay and water at the back
    for x in(x0+1,x0+2,x0+3): put1(x,y+1,bz,'hay_block[axis=x]')
    put1(x0+1,y+2,bz,'hay_block[axis=x]'); put1(x1-1,y+1,bz,'water_cauldron[level=3]'); put1(x1-2,y+1,bz,'composter[level=5]')
    connect((x0-1,y,z0-1,x1+1,y+4,z1+1))
    text(gx+.5,y+3.42,gz+.5+.56*s,f,'The Reindeer','#ffe9b0',.62,True); text(gx+.5,y+3.12,gz+.5+.56*s,f,'shy: sneak to come closer','#ffffff',.32,True)
    return (x0+x1)/2,(z0+z1)/2,y+1,min(W,D)/2
def coffee():
    """a raised bed with coffee beside the porch of the tavern"""
    air,full,wat=_cls(); x0,x1,z0,z1=27,30,160,164; soft=lambda i:air[i] or not full[i]
    def ground(x,z): return next(v for v in range(150,140,-1) if full[get(x,v,z)])
    G={(x,z):ground(x,z) for x in range(x0,x1+1) for z in range(z0,z1+1)}; y=max(G.values())+1
    for (x,z),g in G.items():
        for h in range(g+1,y): put1(x,h,z,'dirt')
        rim=x in(x0,x1) or z in(z0,z1); put1(x,y,z,('stripped_oak_log[axis=%s]'%('z' if x in(x0,x1) else 'x')) if rim else 'farmland[moisture=7]')
        for h in(1,2,3): put1(x,y+h,z,'air')
    put1(28,y,162,'water[level=0]'); put1(28,y+1,162,'lily_pad')
    for (x,z),a in {(28,161):5,(29,161):4,(29,162):5,(29,163):5,(28,163):3}.items(): put1(x,y+1,z,f'rusticdelight:coffee[age={a}]')
    put1(x0,y+1,z1,'rusticdelight:coffee_beans_bag'); put1(x1,y+1,z1,'lantern[hanging=false]')
    text(29,y+.42,z1+1.06,'south','Coffee','#ffe9b0',.5,True); print('coffee bed at',x0,z0,'level',y,'ground',min(G.values()),max(G.values()))
def build():
    # ------------------------------------------------ Citadel
    swim('citadel','tropical_fish',100,28,10,6,154,159,9,KOI); herd('citadel','naturalist:duck',100,28,15,2,157,161,9,NOEGG,('grass','moss','stone','gravel')); herd('citadel','naturalist:butterfly',118,24,16,3,156,161,12,var('butterfly',3),up=1.5)
    stand('citadel','cat',88,166,-31,0,OWN+',variant:"minecraft:ragdoll",CollarColor:11b,'+nm_('Inkwell'),90); person('citadel','librarian',78,166,-31,'Archivist Elowen',7,90)
    for k,x in enumerate((53,67)): 
        q=stand('citadel','friendsandfoes:tuff_golem',x,161,23,0,'Color:"%s",%s'%(('purple','light_blue')[k],nm_(('Pebble','Boulder')[k])),0)
        t,X,Y,Z,nb=kit.ENT[-1]; kit.ENT[-1]=(t,X,Y,Z,nb[:-1]+',x:@X(%g)d,y:%gd,z:@Z(%g)d,yaw:0f}'%(X,Y,Z))
    herd('vault','allay',60,-30,9,2,140,142,8,up=1)
    # ------------------------------------------------ Beacon Hill: foxes under the cherry trees, two llamas
    herd('beacon','fox',128,-20,16,2,157,161,10,['Type:"red"','Type:"snow"'],('grass','moss')); herd('beacon','llama',140,-30,14,2,157,161,9,['Variant:0,equipment:{body:{id:"minecraft:purple_carpet",count:1}}','Variant:1,equipment:{body:{id:"minecraft:light_blue_carpet",count:1}}'],('grass','moss'),5)
    # ------------------------------------------------ Sakura Garden
    swim('sakura','tropical_fish',-210,-37,15,8,164,167,11,KOI); swim('sakura','tropical_fish',-241,5,6,3,164,168,6,KOI); herd('sakura','panda',-253,-8,12,2,164,170,9,['MainGene:"brown",HiddenGene:"brown"','MainGene:"lazy",HiddenGene:"lazy"'],('grass','moss'),4)
    put_('cat',-219.5,170.07,-.4,0,OWN+',variant:"minecraft:calico",CollarColor:14b,'+nm_('Mochi'),180); LOG.setdefault('sakura',[]).append(('cat',-220,170,-1,0));   # by the fire, on top of the tatami floor (its cell is y 169, its top 170.06)
    herd('sakura','naturalist:butterfly',-225,18,14,3,164,170,12,var('butterfly',3),up=1.5); person('sakura','florist',-200,168,-20,'Gardener Hana',10,0,'jungle',5)
    # ------------------------------------------------ Villa
    stand('villa','cat',-141,173,-46,0,OWN+',variant:"minecraft:siamese",CollarColor:3b,'+nm_('Pancake'),45); stand('villa','wolf',-139,173,-40,0,OWN+',variant:"minecraft:pale",CollarColor:10b,'+nm_('Waffles'),0)
    herd('villa','naturalist:duck',-122,-56,8,2,170,174,7,NOEGG); herd('villa','naturalist:hedgehog',-133,-29,11,2,169,173,8,var('hedgehog',2),('grass','moss','path')); herd('villa','naturalist:butterfly',-140,-74,9,2,169,173,9,var('butterfly',2),('grass','moss'),up=1.5)
    # ------------------------------------------------ Coral Cove with three people of the Endless Sea
    for x,z,f in((-160,-181,'east'),(-142,-154,'north')):      # the gulls leave the gardens on the rafts alone
        for h,q in((63,'lower'),(64,'upper')): put1(x,h,z,f'raft:scarecrow[facing={f},half={q}]')
    stand('cove','raft:teo',-182,66,-118,0,'',180,1); stand('cove','raft:keeper_fenn',-126,67,-171,0,'',90,4); stand('cove','raft:old_tamo',-181,64,-139,0,'',90,4)
    herd('cove','raft:crab',-214,-172,14,3,62,68,9,'',('sand',)); herd('cove','raft:crab',-190,-118,14,2,62,68,9,'',('sand',)); herd('cove','raft:seagull',-196,-135,14,3,63,68,14,'',('sand','grass')); swim('cove','raft:sea_otter',-150,-178,12,2,61,62,12,free=True); swim('cove','tropical_fish',-166,-167,17,9,55,60,12,REEF,3)
    # ------------------------------------------------ Marketstead
    herd('village','cat',-98,-190,22,2,171,174,12,['variant:"minecraft:tabby"','variant:"minecraft:british_shorthair"']); herd('village','iron_golem',-98,-163,9,1,171,174,9,'PlayerCreated:1b',high=3); herd('village','llama',-72,-215,12,1,169,174,7,'Variant:3,equipment:{body:{id:"minecraft:red_carpet",count:1}}',('grass','moss'))
    # ------------------------------------------------ Winter Market
    pen=reindeer_pen()
    if pen: herd('winter','naturalist:deer',pen[0],pen[1],pen[3]-1.2,3,pen[2]-1,pen[2]-1,6,['%s'%nm_(n) for n in('Dasher','Comet','Vixen')],gap=2)
    herd('winter','raft:penguin',102,-170,13,3,172,177,8,'',('ice','snow')); stand('winter','snow_golem',68,177,-172,3,nm_('Snowball'),0,3); stand('winter','snow_golem',84,177,-198,3,nm_('Frosty'),180,3); herd('winter','tamacraft:frost_penguin',98,-166,12,1,172,177,8,'',('ice','snow'))
    # ------------------------------------------------ End Spire
    herd('end','betterend:dragonfly',205,-125,14,3,194,201,12,up=2); herd('end','betterend:silk_moth',225,-120,14,3,194,201,12,up=2)
    # ------------------------------------------------ Ember Forge
    lv=lambda x,y,z:name(get(x,y,z))=='minecraft:lava'
    for (x0,x1,z0,z1,y0,y1,n,hr) in((205,222,-34,-10,140,145,1,4),(228,252,-14,14,180,184,2,8)):
        L=[(x,y,z) for x in range(x0,x1) for z in range(z0,z1) for y in range(y0,y1) if lv(x,y,z) and get(x,y+1,z)==0 and get(x,y+2,z)==0 and lv(x+1,y,z) and lv(x-1,y,z) and lv(x,y,z+1) and lv(x,y,z-1)]
        for (x,y,z) in spread(L,n,4): put_('strider',x+.5,y+1,z+.5,hr,'equipment:{saddle:{id:"minecraft:saddle",count:1}}'); LOG.setdefault('ember',[]).append(('strider',x,y+1,z,len(L)))
    person('ember','armorer',211,143,18,'Smithmaster Brann',8,90,'savanna',4); herd('ember','tamacraft:ember_pup',208,18,10,1,140,146,8)
    # ------------------------------------------------ Hollow Hill
    herd('hollow','graveyard:crow',-62,208,16,4,168,176,12,'',('grass','dirt','podzol','moss','mycel'),5); herd('hollow','cat',-80,204,12,2,168,176,10,'variant:"minecraft:all_black"',('grass','dirt','podzol','moss','gravel')); herd('hollow','skeleton_horse',-55,200,13,1,168,176,8,'',('grass','dirt','podzol','moss'))
    # ------------------------------------------------ Crooked Tower
    stand('tower','cat',-48,187,84,0,OWN+',variant:"minecraft:all_black",CollarColor:10b,'+nm_('Midnight'),0,5); person('tower','wizard',-48,187,88,'Archmage Zephyrine',6,0,'swamp',5); herd('tower','allay',-60,104,14,2,183,188,10,up=1); herd('tower','lovely_snails:snail',-30,100,14,2,183,188,9,'',('grass','moss','mycel')); herd('tower','tamacraft:hex_toad',-60,95,14,1,183,188,8,'',('grass','moss','mycel'))
    # ------------------------------------------------ Wild Island: forest, aviary, two paddocks, the pet hall
    herd('wild','ecologics:squirrel',-160,75,20,3,190,200,12,['Variant:"red"','Variant:"gray"','Variant:"brown"'],('grass','moss')); herd('wild','naturalist:bird',-160,80,20,3,190,200,14,var('bird',3),up=2); herd('wild','naturalist:butterfly',-172,125,12,2,188,197,12,var('butterfly',2),up=1.5)
    herd('aviary','parrot',-147,170,9,4,193,194,10,['Variant:%d'%k for k in(0,1,3,4)],up=2); herd('aviary','naturalist:bird',-147,170,9,3,193,194,10,var('bird',3),up=2); herd('aviary','naturalist:butterfly',-147,170,9,4,193,194,10,var('butterfly',4),up=1)
    herd('paddock','naturalist:capybara',-170,146,6,3,193,195,6); herd('paddock','naturalist:zebra',-171,184,6,2,191,193,6,gap=4)
    import stuff; NAME=dict(stuff.PORT.values())     # the names under the portraits on the wall
    for k,p in enumerate(('desert_dragon','jungle_dragon','tide_dragon','void_kitten','pebble_golem','sculk_wisp','mimic','ember_pup')): herd('sanctuary','tamacraft:'+p,-194+0*k,165,8,1,194,195,9,nm_(NAME[p]),gap=0)
    # winged pets take off for a short flight now and then and do not mind their home circle: the tide dragon ended up in the sea (lf3). So the three dragons sit in their beds.
    for p,z,yaw in(('tide_dragon',158,270),('desert_dragon',166,262),('jungle_dragon',170,278)):
        i=[k for k,e in enumerate(kit.ENT) if e[0]=='tamacraft:'+p and e[1]<-150]; assert len(i)==1; kit.ENT.pop(i[0]); put_('tamacraft:'+p,-200.5,195.4,z+.5,0,'Sitting:1b,'+nm_(NAME[p]),yaw=yaw)
    # ------------------------------------------------ Harvest Isle
    coffee()
    herd('harvest','naturalist:duck',27,186,12,3,144,147,8,NOEGG,('grass','moss','path')); herd('harvest','cat',60,150,10,1,145,148,9,'variant:"minecraft:red"'); stand('harvest','wolf',75,147,172,0,OWN+',variant:"minecraft:chestnut",CollarColor:4b,'+nm_('Biscuit'),0); person('harvest','cook',33,147,149,'Innkeeper Marla',4,0,'plains',1)
    # ------------------------------------------------ Tech Isle
    herd('tech','copper_golem',196,190,10,2,149,151,9,'next_weather_age:-2L'); person('tech','engineer',188,151,150,'Chief Engineer Ada',7,0,'snow',5); person('tech','electrician',221,151,142,'Electrician Volta',7,-90,'desert',4); stand('tech','cat',200,151,163,0,OWN+',variant:"minecraft:british_shorthair",CollarColor:3b,'+nm_('Widget'),90,4)
    # ------------------------------------------------ the airship: navigator, parrot and a happy ghast that carries guests
    person('airship','cartographer',-22,193,-148,'Navigator Quill',4,90,'taiga',4); stand('airship','parrot',-24,193,-150,0,OWN+',Variant:0,'+nm_('Captain Crackers'),90,4)
    put_('happy_ghast',-30.5,206,-118.5,0,'equipment:{body:{id:"minecraft:purple_harness",count:1}},'+nm_('Cloudberry'),90); LOG.setdefault('airship',[]).append(('happy_ghast',-31,206,-119,0))
    print('creatures',sum(len(v) for v in LOG.values())); 
    for k,v in LOG.items(): print(' ',k,len(v),' '.join(f"{t.split(':')[-1]}({x},{y:g},{z}|{n})" for t,x,y,z,n in v))
