"""The tesseract dock in the storage vault: the home end of the owner's private channels.  Canvas d_feed.  Local coordinates.
Why here: the heart of the storage lies in chunks that are always loaded, so goods from a far quarry arrive even when nobody is at home.
Storage + power: a tesseract on an interface of the big storage, fed by two interdimensional storage units.  Fluids: a second one with tanks and an endless spring (a tank beside the first would swallow items into its bucket slots).
The channels themselves are no block data: Tesseract keeps them in files of the world (tessfiles.py), read at the start of the server only."""
import kit, fixkit
from kit import *; from tech import *; from rooms import text
G0,Z=141,-36; DOCK=(51,G0,Z); FLUID=(53,G0,Z); IFACE=(51,G0-1,Z)
T='{data:{transferStateITEMS:"%s",transferStateFLUID:"%s",transferStateENERGY:"%s",redstoneState:"DISABLED",powered:0b}}'   # the core library keeps a block's settings under "data"
GOLD='gold_block_polished' if 'gold_block_polished' in B else next(k for k in B if k.endswith('gold_block_polished')); PIL='purpur_pillar[axis=y]'; QU='smooth_quartz'
# what the vault's walls hold goes there first, whatever way it comes in: behind other links lie farm drawers that throw away what does not fit (they are "high" like every drawer)
WALLS=((60,143,-53),(60,151,-53),(37,143,-30),(83,143,-30),(54,143,-7),(66,143,-7))
FIRST='{"fabric:attachments":{"toms_storage:block_filter":{pos:@POS@,connected:[@POS@],skip:0b,side:"down",filter:{},priority:"highest",keep_last:0b}}}'
def free(): return [(x,y,z) for x in range(49,56) for y in range(G0,G0+5) for z in range(Z-2,Z+2) if (z<=Z or y<G0+4) and get(x,y,z) and not name(get(x,y,z)).endswith('air')]
def build(what='all'):
    assert not free(),[(c,name(get(*c))) for c in free()]
    # the booth: back wall with a lit window, four posts, a beam in front and a flat roof
    for x in(49,55):
        for z in(Z-2,Z): [put1(x,y,z,PIL) for y in range(G0,G0+4)]
        for y in(G0,G0+1): put1(x,y,Z-1,QU if y==G0 else 'purple_stained_glass')
    for x in range(50,55):
        put1(x,G0,Z-2,QU); [put1(x,y,Z-2,'purple_stained_glass' if x!=52 else GOLD) for y in(G0+1,G0+2)]; put1(x,G0+3,Z-2,GOLD); put1(x,G0+3,Z,GOLD)
    for x in range(49,56):
        for z in range(Z-2,Z+1): put1(x,G0+4,z,'smooth_quartz_slab[type=bottom]')
    for x in(50,54): put1(x,G0+3,Z-1,'pearlescent_froglight')
    # storage and power
    put1(*DOCK,'tesseract:tesseract',T%('BOTH','RECEIVE','SEND')); su(50,G0,Z,'east'); su(51,G0,Z-1,'south'); assert get(*IFACE) and get(51,G0-2,-30); fixkit.wake(*IFACE,'toms_storage:inventory_interface')
    line=[(51,G0-2,z) for z in range(-31,Z-1,-1)]; assert name(get(51,G0-2,-30))=='toms_storage:inventory_cable'; fixkit.tom(line)
    # fluids: endless water behind, two tanks for whatever else comes
    put1(*FLUID,'tesseract:tesseract',T%('RECEIVE','BOTH','RECEIVE')); put1(53,G0,Z-1,'cookingforblockheads:sink[facing=south,flipped=false]'); put1(54,G0,Z,'techreborn:quantum_tank_unit[active=false,facing=south]'); put1(53,G0+1,Z,'techreborn:quantum_tank_unit[active=false,facing=south]')
    for x,z,b in((50,Z-1,QU),(52,Z-1,QU),(54,Z-1,QU),(52,Z,QU)): put1(x,G0,z,b)
    put1(52,G0+1,Z,'ender_amethyst_crystal_lamp' if 'ender_amethyst_crystal_lamp' in B else next(k for k in B if k.endswith('ender_amethyst_crystal_lamp')))
    f=Z+1.06; text(52.5,G0+3.3,f,'south','TESSERACT DOCK','#ffd76a',.62); text(51.0,G0+1.35,f,'south','STORAGE + POWER','#8ff0e4',.3); text(54.9,G0+1.35,f,'south','FLUIDS','#8ff0e4',.3)
    text(52.5,G0+2.45,Z+.55,'south','Take a tesseract out of the storage, put it next to\\na machine or a quarry anywhere in the world and\\nchoose your channels: Storage, Power, Fluids.','#ffe9a8',.24)
    for c in WALLS:
        q=kit.S[get(*c)]; assert q.startswith('toms_storage:inventory_cable_connector['),(c,q); f=VEC[q.split('facing=')[1].split(',')[0].rstrip(']')]; assert name(get(*(i+j for i,j in zip(c,f))))=='storagedrawers:controller',c; fixkit.merge(*c,FIRST)
    print('dock at',DOCK,'fluids',FLUID)
