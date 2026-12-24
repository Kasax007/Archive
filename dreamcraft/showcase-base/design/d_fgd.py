import os
os.environ.update(FORGE='feed',FORGE_Y='225')
import d_forge as D
def build():
    r=D.build(); D.expo('../out/forge_'+D.VAR+'.json'); return r
