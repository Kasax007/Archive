"""ct1b.gen.py : the kinds of furniture that ct1 did not get to, and trials of filling the special ones  (writes proto/ct1b.txt, PRIVATE)"""
import json, re
b='/tmp/claude-0/s/227496826151/scratchpad/base/'; P=json.load(open(b+'private.json')); ox,oz=P['ox'],P['oz']
K=json.load(open(b+'out/ct1.kinds.json')); done=set(re.findall(r'KIND (\S+)',open(b+'out/ct1.log').read())); left=[k for k in K if k not in done]
T=[('raft:serving_plate',(-167,69,-213),'{food:{id:"raft:seafood_chowder",count:1}}'),
 ('cookingforblockheads:white_fridge',(28,167,-24),'{ItemHandler:{Items:[{Slot:0b,id:"minecraft:apple",count:3},{Slot:1b,id:"minecraft:carrot",count:5}]}}'),
 ('cookingforblockheads:fruit_basket',(31,167,-24),'{ItemHandler:{Items:[{Slot:0b,id:"minecraft:apple",count:3},{Slot:1b,id:"croptopia:banana",count:2}]}}'),
 ('cookingforblockheads:white_counter',tuple(K['cookingforblockheads:white_counter'][0]),'{ItemHandler:{Items:[{Slot:0b,id:"minecraft:bread",count:3}]}}'),
 ('cookingforblockheads:white_cabinet',tuple(K['cookingforblockheads:white_cabinet'][0]),'{ItemHandler:{Items:[{Slot:3b,id:"minecraft:bowl",count:3}]}}'),
 ('cookingforblockheads:cutting_board',(-218,171,3),'{x9:1b}'),
 ('farmersdelight:cutting_board',(33,148,148),'{Inventory:{Items:[{Slot:0b,id:"minecraft:bread",count:1}]}}'),
 ('farmersdelight:cooking_pot',(31,148,148),'{Inventory:{Items:[{Slot:6b,id:"farmersdelight:beef_stew",count:6}]},Container:{id:"minecraft:bowl",count:1}}'),
 ('tamacraft:pet_portrait',(-201,197,158),'{species:"tide_dragon",name:"Splash",backpack:0b}'),
 ('minecraft:chiseled_bookshelf',tuple(K['minecraft:chiseled_bookshelf'][0]),'{Items:[{Slot:0b,id:"minecraft:book",count:1},{Slot:2b,id:"minecraft:enchanted_book",count:1,components:{"minecraft:stored_enchantments":{"minecraft:mending":1}}}]}'),
 ('minecraft:decorated_pot',(34,195,-11),'{item:{id:"minecraft:amethyst_shard",count:7}}'),
 ('minecraft:brewing_stand',(84,167,-59),'{Fuel:20b,Items:[{Slot:0b,id:"minecraft:potion",count:1,components:{"minecraft:potion_contents":{potion:"minecraft:healing"}}},{Slot:4b,id:"minecraft:blaze_powder",count:3}]}'),
 ('storagedelight:dark_oak_drawer_with_books',tuple(K['storagedelight:dark_oak_drawer_with_books'][0]),'{Items:[{Slot:0b,id:"minecraft:paper",count:9},{Slot:5b,id:"minecraft:written_book",count:1,components:{"minecraft:written_book_content":{title:"Test",author:"Nobody",pages:["one page","{\\"text\\":\\"two\\"}"]}}}]}'),
 ('minecraft:lectern',(41,204,-5),'{x9:1b}'),
 ('tamacraft:food_bowl',(-193,195,164),'{x9:1b}')]
w=lambda p:f'{p[0]+ox} {p[1]} {p[2]+oz}'; L=['gamerule max_command_forks 100000']
ch={((p[0]+ox)>>4,(p[2]+oz)>>4) for p in [K[k][len(K[k])//2] for k in left]+[p for n,p,d in T]}
L+=[f'forceload add {a*16} {c*16}' for a,c in sorted(ch)]+['@wait 12']
for n in left:
    x=w(K[n][len(K[n])//2]); L+=[f'say KIND {n}']+[f'item replace block {x} container.{k} with minecraft:stick 3' for k in(0,1,2,4,5,8,14,17,26,53)]+[f'data get block {x}','@wait 0.05']
L+=['say TRIALS','@wait 1']
for n,p,d in T:
    x=w(p); L+=[f'say TRY {n}',f'data get block {x}',f'execute if block {x} {n} unless items block {x} container.* * run say BEFORE no items']
    if 'x9' not in d: L+=[f'data merge block {x} {d}',f'data get block {x}',f'execute unless items block {x} container.* * run say AFTER no items',f'execute if items block {x} container.* * run say AFTER has items']
    if 'bookshelf' in n or 'lectern' in n or 'bowl' in n: L+=[f'execute if block {x} {n}[{q}] run say STATE {q}' for q in(('slot_0_occupied=true','slot_1_occupied=true','slot_2_occupied=true') if 'shelf' in n else ('has_book=false','has_book=true') if 'lect' in n else ('fill=0','fill=1','fill=2','fill=3'))]
    L+=['@wait 0.1']
x=w(tuple(K['decocraft:bottom_cabinet_1_white'][0])); L+=['say TRY decocraft guard',f'execute unless items block {x} container.* * run say DECO empty',f'item replace block {x} container.3 with minecraft:bread 4',f'execute if items block {x} container.* * run say DECO filled',f'execute if items block {x} container.3 minecraft:bread run say DECO bread in 3']
L+=['@wait 3']+[f'say LATER {n}' for n in('x',)]+[f'data get block {w((84,167,-59))}',f'data get block {w((31,148,148))}']+['say ALL KINDS ASKED','@until 60 ALL KINDS ASKED','@wait 2']
open(b+'proto/ct1b.txt','w').write('\n'.join(L)+'\n'); print(len(left),'kinds',len(ch),'chunks',len(L),'lines')
