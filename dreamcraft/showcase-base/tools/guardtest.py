"""guardtest.py set|back : for the rehearsal on the test server - changes two cells of the furniture plan as a player might have done (one that is free, one with a block the plan replaces), later puts the old blocks back"""
import sys, json; what=sys.argv[1]; sys.argv=['x','--local']; sys.path.insert(0,'.')
import deploy
P=json.load(open('private.json')); D=json.load(open('out/d_home.diff.json'))['blocks']; S=deploy.Local(); AIR=('minecraft:air','minecraft:cave_air')
a=next(b for b in D if b[3].split('[')[0]=='minecraft:target'); c=next(b for b in D if b[5].split('[')[0]=='minecraft:crafting_table')
for (x,y,z,q,nb,o),mine in((a,'minecraft:diamond_block'),(c,'minecraft:chest{Items:[{Slot:0b,id:"minecraft:diamond",count:3}]}')):
    w=f'{x+P["ox"]} {y} {z+P["oz"]}'; f=f'{x+P["ox"]} {z+P["oz"]}'
    if what=='set': S.cmd(f'forceload add {f}'); S.cmd(f'setblock {w} {mine}')
    else: S.cmd(f'forceload add {f}'); S.cmd(f'execute if block {w} {mine.split("{")[0]} run say KEPT {mine.split("{")[0]}'); S.cmd(f'setblock {w} {o} strict'); S.cmd(f'forceload remove {f}')
    print(what,(x,y,z),'planned',q[:40],'old',o[:40],'somebody put',mine[:24])
