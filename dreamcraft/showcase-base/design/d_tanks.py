"""The tank hall under the north flank of the factory: the home end of the channel "Fluids", one great tank for every fluid of the pack, and the home end of the channel "Power".
Canvas: after d_hoard (its round hall and passage lead here).  Local coordinates.
How it works.  A tesseract hands whatever comes in straight to the blocks beside it.  In the middle of every bay stands one, round it four tanks that already hold a trace of
their fluid; so every fluid of the pack finds its own tank, in whatever order the channel asks its members (that order changes with every start of the server).
Two bays with five empty tanks each stand in reserve for fluids nobody has seen before: their tesseract listens to a lever, because an empty tank would take any fluid.
A timer in every chunk with tanks keeps the chunk marked as changed: what a tesseract put into a tank is then always written to disk.
Power: storage units of the shared energy store look at tesseracts that send; every unit passes on 8192 E per tick.
The channels are no block data: the mod keeps them in files of the world, read at the start of the server only."""
import math, numpy as np
import kit
from kit import *; from arch import *; from rooms import *; from tech import *
X0,X1=166,208; ZN,ZS=65,72; F0=140; TOP=147            # floor and ceiling; ZN, ZS = planes of the two long walls
BAY=[X0+2+4*k for k in range(10)]; PIL=[X0+4*k for k in range(11)]
TR=lambda s:['techreborn:'+i for i in s.split()]; MA=lambda s:['mysticalagradditions:molten_'+i for i in s.split()]
# (title, colour of the glass, colour of the captions, fluids: above, left, right, below)
SOUTH=[('SPRINGS','light_blue','#7fd4ff',['minecraft:water','energizedpower:dirty_water','energizedpower:liquid_xp','minecraft:lava']),
 ('CRUDE','brown','#d9a066',TR('oil diesel biofuel nitro_diesel')),('FUELS','orange','#ffb347',TR('nitrofuel nitrocoal_fuel nitro_carbon glyceryl')),
 ('HYDROGEN','cyan','#8ff0e4',TR('hydrogen deuterium tritium methane')),('HELIUM','yellow','#ffe97a',TR('helium helium3 heliumplasma compressed_air')),
 ('ACIDS','lime','#b8f56a',TR('nitrogen nitrogen_dioxide nitric_acid sulfuric_acid')),('SALTS','green','#7be08a',TR('chlorite fluorine sodium_sulfide sodium_persulfate')),
 ('ALKALI','pink','#ffb3d1',TR('lithium sodium potassium calcium')),('ELEMENTS','light_gray','#dfe6ee',TR('beryllium silicon mercury wolframium')),('CARBON','gray','#b9c0c8',TR('carbon carbon_fiber calcium_carbonate sulfur'))]
NORTH=[('RARE','purple','#d3a6ff',TR('electrolyzed_water uranium_hexafluoride')+[None]+MA('soulium')),('ESSENCE I','lime','#a7f070',MA('inferium prudentium tertium imperium')),
 ('ESSENCE II','red','#ff8f8f',MA('supremium awakened_supremium insanium prosperity')),('NEXT DISCOVERY','blue','#8fb6ff',None),('NEXT DISCOVERY','blue','#8fb6ff',None)]     # None = five empty tanks
WINDOW=188; POWER=[192,196,200,204]
NAMES={'liquid_xp':'LIQUID XP','heliumplasma':'HELIUM PLASMA','helium3':'HELIUM-3','nitrocoal_fuel':'NITRO-COAL FUEL','nitrofuel':'NITROFUEL','electrolyzed_water':'ELECTROLYZED WATER','uranium_hexafluoride':'URANIUM HEXA-\\nFLUORIDE','sodium_persulfate':'SODIUM\\nPERSULFATE','sodium_sulfide':'SODIUM\\nSULFIDE','calcium_carbonate':'CALCIUM\\nCARBONATE','nitrogen_dioxide':'NITROGEN\\nDIOXIDE','awakened_supremium':'AWAKENED\\nSUPREMIUM'}
TESS='{data:{transferStateITEMS:"RECEIVE",transferStateFLUID:"%s",transferStateENERGY:"%s",redstoneState:"DISABLED",powered:0b}}'
BEAM='rechiseled:dark_prismarine_beams_connecting'; TILE='rechiseled:dark_prismarine_tiles_connecting'; GOLD='rechiseled:gold_block_polished'; FLOOR='rechiseled:blackstone_polished_connecting'
CLEAR='connectedglass:borderless_glass_cyan'; FLUIDS=[]; ENERGY=[]; TANKS={}; CLOCK=[]
glass=lambda c:f'{c}_stained_glass'
def tank(x,y,z,f,fluid=None):
    put1(x,y,z,f'techreborn:quantum_tank_unit[active=false,facing={f}]','{unitType:"QUANTUM",TankStorage:{fluid:{fluid:"%s"},amount:{value:81L}}}'%fluid if fluid else '{unitType:"QUANTUM"}'); TANKS[(x,y,z)]=fluid
def label(x,y,z,f,t,c,s=.26): text(x+.5,y,(z+1.03) if f=='south' else (z-.03),f,t,c,s,bg=1610612736)
def bay(xc,side,title,col,cap,L,power=False):
    z,s,f=(ZN,-1,'south') if side=='N' else (ZS,1,'north'); y=F0+3
    q=TESS%(('RECEIVE','SEND') if power else ('BOTH','RECEIVE'))
    if not L and not power: q=q.replace('DISABLED','HIGH')                      # reserve: only with the lever on
    put1(xc,y,z,'tesseract:tesseract',q); (ENERGY if power else FLUIDS).append((xc,y,z))
    for dx in(-1,1):
        for dy in(-1,1): put1(xc+dx,y+dy,z,glass(col)); put1(xc+dx,y+dy,z+s,'pearlescent_froglight[axis=y]' if not power else 'shroomlight')
    spots=[(xc,y+1,z,'down'),(xc-1,y,z,'east'),(xc+1,y,z,'west'),(xc,y-1,z,'up')]
    for i,(a,b,c,g) in enumerate(spots):
        if power: su(a,b,c,g)
        else:
            q=L[i] if L else None
            if L and not q: put1(a,b,c,TILE); continue
            tank(a,b,c,f,q)
            if q: n=q.split(':')[1].replace('molten_',''); label(a,b+.04,c,f,NAMES.get(n,n.replace('_',' ').upper()),cap)
    if power: su(xc,y,z+s,'south' if s<0 else 'north')
    elif not L:
        tank(xc,y,z+s,f); put1(xc,y-1,z-s,'lever[face=wall,facing=%s,powered=false]'%f)
        text(xc+.5,F0+1.42,(z+1.05) if f=='south' else (z-.05),f,'A NEW FLUID?\\nLEVER ON',cap,.2,bg=1610612736)
    else: put1(xc,y,z+s,TILE)
    for dx in(-1,0,1): put1(xc+dx,F0+1,z,GOLD if dx==0 else BEAM); put1(xc+dx,F0+5,z,BEAM); put1(xc+dx,F0+6,z,TILE)
    put1(xc,F0+5,z,'sea_lantern' if not power else 'shroomlight'); label(xc,F0+6.2,z,f,title,cap,.42)
def shell():
    """floor, ceiling and ribs"""
    fill(X0,F0+1,ZN+1,X1,TOP-1,ZS-1,'air')
    for x in range(X0,X1+1):
        rib=x in PIL
        for z in range(ZN+1,ZS):
            mid=z in(68,69); put1(x,F0,z,GOLD if rib and not mid else CLEAR if mid else FLOOR if z in(67,70) else TILE)
            if mid: put1(x,F0-1,z,'water'); put1(x,F0-2,z,'sea_lantern' if (x+z)%2==0 else 'prismarine_bricks')
            if z in(ZN+1,ZS-1): put1(x,TOP-1,z,GOLD if rib else 'rechiseled:dark_prismarine_tiles_stairs_connecting[facing=%s,half=top,shape=straight]'%('north' if z==ZN+1 else 'south')); put1(x,TOP,z,TILE)
            elif rib: put1(x,TOP,z,BEAM); put1(x,TOP+1,z,'prismarine_bricks')
            else: put1(x,TOP,z,CLEAR); put1(x,TOP+1,z,'sea_lantern' if (x*3+z)%4==0 else 'water')
    for x in(X0-1,X1+1): fill(x,F0-1,ZN,x,TOP+1,ZS,'polished_deepslate')
    for x in range(X0-1,X1+2):
        for z in(67,70): 
            if get(x,F0-1,z) and x<=X1: put1(x,F0-1,z,'prismarine_bricks')
    for x in PIL:
        for z,s in((ZN,-1),(ZS,1)):
            for y in range(F0+1,TOP): put1(x,y,z,GOLD if y in(F0+1,TOP-1) else BEAM)
            put1(x,TOP-2,z-s,'rechiseled:dark_prismarine_beams_stairs_connecting[facing=%s,half=top,shape=straight]'%('north' if s<0 else 'south'))
def window(xc):
    """a look through the rock to the north"""
    for x in range(xc-1,xc+2):
        for y in range(F0+2,F0+6): put1(x,y,ZN,'air'); put1(x,y,ZN-1,CLEAR)
        put1(x,F0+1,ZN,BEAM); put1(x,F0+6,ZN,TILE); put1(x,F0+1,ZN-1,BEAM); put1(x,F0+6,ZN-1,GOLD)
    for z in range(ZN-9,ZN-1):
        k=(ZN-1-z)*.45
        for x in range(round(xc-1-k),round(xc+1+k)+1):
            for y in range(round(F0+2-k),round(F0+5+k)+1):
                if y<TOP-1 and name(get(x,y,z)).split(':')[1] in('stone','deepslate','tuff','andesite','cobbled_deepslate','dirt','coarse_dirt','blackstone','netherrack'): put1(x,y,z,'air')
def reef():
    """the east end: a reef behind glass"""
    x=X1+1; C=['tube','brain','bubble','fire','horn']
    for z in range(ZN+1,ZS):
        for y in range(F0+1,TOP):
            edge=z in(ZN+1,ZS-1) or y in(F0+1,TOP-1); put1(x,y,z,BEAM if edge else CLEAR)
            for d in(1,2): put1(x+d,y,z,'polished_deepslate' if edge else 'water')
            put1(x+3,y,z,'polished_deepslate' if edge else 'sea_lantern' if (y+z)%3==0 else 'prismarine')
    for i,(z,d) in enumerate((z,d) for z in range(ZN+2,ZS-1) for d in(1,2)):
        c=C[(i*3)%5]; put1(x+d,F0+2,z,f'{c}_coral_block')
        if (i*7)%3!=0: put1(x+d,F0+3,z,f'{C[(i*2+1)%5]}_coral_fan[waterlogged=true]' if i%2 else 'sea_pickle[pickles=4,waterlogged=true]')
        if (i*5)%4==1: put1(x+d,F0+3,z,f'{C[(i+2)%5]}_coral_block'); put1(x+d,F0+4,z,f'{C[(i+4)%5]}_coral[waterlogged=true]')
    for y in(F0+1,TOP-1): put1(x,y,68,GOLD); put1(x,y,69,GOLD)
    for i,v in enumerate((65536,459008,917504,117441025)): ent('minecraft:tropical_fish',x+1.5,F0+4.4,67.6+i*.8,'{Tags:["dcbase"],PersistenceRequired:1b,FromBucket:1b,Variant:%d}'%v)
def door():
    x=X0-1
    for z in(66,70): fill(x,F0+1,z,x,F0+5,z,GOLD)
    fill(x,F0+1,67,x,F0+4,69,'air'); put1(x,F0,67,GOLD); put1(x,F0,68,GOLD); put1(x,F0,69,GOLD); fill(x,F0+5,66,x,F0+5,70,GOLD); put1(x,F0+5,68,'sea_lantern')
    text(x+1.04,F0+6.15,68.5,'east','TANK HALL','#7fd4ff',.62)
def clocks():
    """one timer in every chunk that holds tanks (its counter changes every tick, so the chunk is written at every save)"""
    for x,z in((170,ZS+1),(186,ZS+1),(202,ZS+1),(186,ZN-1)):
        put1(x,F0+5,z,'rftoolsutility:timer[logic_facing=down_tonorth]','{"fabric:attachments":{"rftoolsutility:timer_data":{delay:1200,pauses:0b}},rs:0b,prevIn:0b,timer:%d}'%(100+x)); CLOCK.append((x,F0+5,z))
        for dx in(-1,1):
            if get(x+dx,F0+5,z)==0: put1(x+dx,F0+5,z,'polished_deepslate')
def build():
    shell()
    for xc,b in zip(BAY,SOUTH): bay(xc,'S',*b)
    for xc,b in zip(BAY,NORTH): bay(xc,'N',*b)
    window(WINDOW)
    for xc in POWER: bay(xc,'N','POWER','red','#ff9d7a',None,power=True)
    reef(); door(); clocks()
    text(BAY[3]+2.5,F0+6.62,ZN+1.2,'south','',scale=.3) if 0 else None
    text(WINDOW+.5,F0+1.35,ZN+1.04,'south','All fluids of the channel "Fluids" end in this hall,\\none tank for each: 2,147,483 buckets.\\nA new fluid needs a new home: switch a reserve bay on.','#cfeeff',.2)
    text(BAY[7]+2.5+.5,F0+1.3,ZN+1.04,'south','','#ffd0b8',.2) if 0 else None
    print('tanks',len(TANKS),'with a fluid',sum(1 for v in TANKS.values() if v),'fluid tesseracts',len(FLUIDS),'power tesseracts',len(ENERGY),'timers',len(CLOCK))
