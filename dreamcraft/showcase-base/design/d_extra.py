"""Small things that belong to several islands: tower lift of the wizard, iron giant with the golem farm"""
import math
import numpy as np
import kit, d_vault as VA
from kit import *; from rooms import *; from tech import *; from farms import *
from d_harvest import SPD, ok
def lift():
    """one lift block on every floor of the crooked tower"""
    for y in(187,195,203,211,219,226): put1(-47,y,84,'elevatorid:elevator_purple')
def giant(x,y,z,s=1):
    """iron golem statue looking north (s=1) or south (s=-1), a poppy in its hand; x/z centre, y ground block"""
    I_=Mix(('iron_block',5),('white_concrete',1.2),('light_gray_concrete',.9),noise=3,seed=8); V_='moss_block'
    def box(x0,y0,z0,x1,y1,z1,q=I_): a,b=sorted((z0*s,z1*s)); fill(x+x0,y+y0,z+a,x+x1,y+y1,z+b,q)
    def dot(a,b,c,q): put1(x+a,y+b,z+c*s,q)
    for a in(-3,1): box(a,1,0,a+1,5,1)
    box(-2,6,0,1,7,1); box(-4,8,-1,3,12,2); box(-3,13,-1,2,13,2)      # hips, chest, shoulders
    box(-6,3,0,-5,12,1); box(4,7,0,5,12,1); box(4,7,-4,5,8,-1)         # left arm hangs, right arm offers
    box(-2,13,-2,1,16,1); box(-1,12,-3,0,14,-3,'white_terracotta')      # head and nose
    for u in(-2,1): dot(u,15,-2,'red_concrete')
    for u in(-1,0): dot(u,15,-2,'brown_terracotta')
    for q in((-4,10,-1),(-4,9,-1),(-3,9,-1),(2,12,-1),(2,11,-1),(1,11,-1),(-2,4,0),(-3,5,0),(3,8,-1),(-6,9,0),(-6,8,0),(-5,8,0),(3,9,2),(2,9,2),(2,10,2),(-3,11,2),(-3,12,2)): dot(*q,V_)
    # the poppy
    for v in range(9,13): dot(4,v,-4,'green_concrete')
    for dx,dz in((0,0),(1,0),(-1,0),(0,1),(0,-1)): dot(4+dx,13,-4+dz,'red_concrete')
    for dx,dz in((1,1),(1,-1),(-1,1),(-1,-1),(2,0),(-2,0),(0,2),(0,-2)): dot(4+dx,14,-4+dz,'red_concrete')
    dot(4,14,-4,'black_concrete'); dot(5,10,-4,'azalea_leaves[persistent=true]')
def golems(x,z,y=150):
    """open foundry with three golem farms, front to the north; x/z = middle of the row"""
    fill(x-6,y-1,z-5,x+6,y-1,z+2,'polished_deepslate'); fill(x-6,y,z-5,x+6,y,z+2,Mix(('light_gray_concrete',3),('polished_andesite',2),seed=3)); fill(x-6,y+1,z-5,x+6,y+8,z+2,'air')
    for u in range(-6,7):
        for w in(-5,2): put1(x+u,y,z+w,'waxed_copper_block')
    for w in range(-5,3):
        for u in(-6,6): put1(x+u,y,z+w,'waxed_copper_block')
    fill(x-5,y+1,z+1,x+5,y+4,z+1,'light_gray_concrete'); L=[('iron_golem_farm','iron_golem',['iron_ingot','poppy'],SPD+('luck_enhancement',))]*3
    c=farmrow(x+3,y,z,'north','west',L,wood='pale_oak' if 'storagedrawers:pale_oak_full_drawers_4' in B else 'birch',lamp='sea_lantern',top='waxed_cut_copper',post='waxed_copper_block',col='#ffffff')
    for u in(-6,6):
        for w in(-5,2): fill(x+u,y+1,z+w,x+u,y+5,z+w,'polished_deepslate'); put1(x+u,y+3,z+w,'waxed_copper_bulb[lit=true,powered=false]')
    fill(x-7,y+6,z-6,x+7,y+6,z+3,'smooth_quartz_slab[type=bottom]'); fill(x-6,y+6,z-5,x+6,y+6,z+2,'white_concrete')
    for u in range(-6,7): put1(x+u,y+6,z-5,'waxed_cut_copper'); put1(x+u,y+6,z+2,'waxed_cut_copper')
    for u in(-3,0,3): put1(x+u,y+5,z-2,'sea_lantern'); put1(x+u,y+7,z-1,'light_blue_stained_glass'); put1(x+u,y+6,z-1,'light_blue_stained_glass')
    text(x+.5,y+6.15,z-6.05,'north','IRON GOLEM WORKS','#ffffff',1.1); VA.cable((c[0],c[1]-1,c[2]),(c[0],y-3,c[2]),(c[0]-3,y-3,c[2])); return c
def build():
    lift(); golems(210,212); giant(212,150,116,-1)
if __name__=='__main__':
    import sys, time, d_trunk as T
    t=time.time(); T.load(); print('loaded'); from d_trunk import nodes
    print([(q,[get(210+a,q,212+b)!=0 for a in(-7,0,7) for b in(-6,0,3)]) for q in range(147,156)]); build(); lay_cables=VA.lay_cables(); connect((195,140,195,235,175,225)); print(kit.UNKNOWN,round(time.time()-t,1)); np.savez_compressed('/dev/shm/extra.npz',v=kit.V,s=np.array(kit.S))
