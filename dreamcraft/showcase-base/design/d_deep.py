"""Everything new under the factory in one go: the treasury with its round hall, the tank hall, the frost mill with the matter forge, and a smaller lava tank."""
import kit
from kit import *
import d_hoard, d_tanks, d_frost
def lava():
    """the line for lava cells melts obsidian into a tank.  With a quantum tank it never stopped: the tank had room for two million buckets, and all spare matter of the factory went into it.
    A basic tank unit is full after a few buckets, then the melter waits until a cell is filled"""
    x,y,z=222,152,86; s=get(x,y,z); assert name(s)=='techreborn:quantum_tank_unit',name(s)
    b=open(kit.__file__.replace('kit.py','d_forge.py')).read(); import d_forge as FO
    put1(x,y,z,st('techreborn:basic_tank_unit',facing=kit.S[s].split('facing=')[1].split(']')[0].split(',')[0]),'{unitType:"BASIC",TankStorage:{fluid:{fluid:"minecraft:lava"},amount:{value:%dL}},%s,%s,Items:{Items:[{Slot:0b,id:"techreborn:cell",count:16}]}}'%(8*81000,FO.cfg(2,{0:'up'},{1:('east',)}),FO.fl('down')))
def build():
    for m in(d_hoard,d_tanks,d_frost): m.build()
    lava()
