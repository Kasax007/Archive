"""oldcells.py WORLD MODULE : cells of an addition that are back to the old block (local coordinates)"""
import sys,json
from diffstate import at,base,B
import diffstate
n=0
for x,y,z,q,nb,o in json.load(open(f'{B}out/{sys.argv[2]}.diff.json'))['blocks']:
    h=at(x,y,z)
    if h is not None and base(h)!=base(q): n+=1; print((x,y,z),'now',h[:60],'| planned',q[:60],'| before',o[:40])
    if n>30: break
