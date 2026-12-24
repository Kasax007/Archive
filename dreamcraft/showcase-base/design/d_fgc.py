"""test of the factory as delivered, with a small storage of its own for the imported goods"""
import os
os.environ.update(FORGE='full',FORGE_Y='150')
import d_forge as D; from kit import *; import fixkit
def build():
    r=D.build([(x,154,81) for x in range(220,232)])
    I=[D.I_(i) for i in D.IMPORT]; y,z=154,81; P=[(233,y,z),(232,y+1,z),(232,y-1,z),(232,y,z+1)]
    fixkit.wake(232,y,z,'toms_storage:inventory_connector')
    for k,p in enumerate(P):
        L=I[4*k:4*k+4]; put1(*p,'storagedrawers:oak_full_drawers_4[facing=south]','{Drawers:[%s],Upgrades:[{Slot:0b,id:"storagedrawers:emerald_storage_upgrade",count:1}],Lock:3b}'%','.join(['{Item:{id:"%s",count:1},Count:%d}'%(i,30000) for i in L]+['{}']*(4-len(L))))
    D.expo('../out/forge_full.json'); return r
