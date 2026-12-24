import os
os.environ.update(FORGE='low',FORGE_Y='190')
import d_forge as D
def build():
    r=D.build(); D.expo('../out/forge_'+D.VAR+'.json'); return r
