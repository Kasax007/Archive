"""lf2.gen.py (output PRIVATE): pictures of the creatures on every isle, server world w12 (after lf1) and one client"""
import json, os
B='/tmp/claude-0/s/227496826151/scratchpad/base/'
S=json.load(open(B+'out/bb1.plan.json'))['setup']
Q={'setup':S,'tests':[{'mod':'life','steps':[{'c':'execute if entity @e[tag=dclife]','expect':'Count: 1[45]\\d','name':'the creatures are there','t':4}]}]}
json.dump(Q,open(B+'out/lf2.plan.json','w'))
P=[('citadel_pond',(88,162,38),(104,157,26)),('library_cat',(84.5,167.8,-28.5),(88.3,166.4,-31)),('librarian',(82,168,-28),(78,167,-30.5)),('stairs_golems',(60,163.5,32),(60,162,21)),('vault_allays',(60,144.5,-19),(60,142,-33)),
('beacon_animals',(140,163.5,-14),(148,160,-30)),('sakura_koi',(-202,171,-26),(-214,165.5,-40)),('sakura_pandas',(-234,174,0),(-247,170,-14)),('teahouse_cat',(-219,171,6.5),(-220.5,169.4,2.5)),('sakura_gardener',(-196,172,-16),(-200,170.8,-20)),
('villa_pets',(-136.5,175.2,-42.5),(-141,173.2,-46)),('villa_pool',(-112,175,-46),(-119,171.5,-54)),('villa_hedgehogs',(-138,175.5,-24),(-138,172.5,-30)),
('bar_teo',(-180,67.8,-112),(-182,66.8,-119)),('lighthouse_fenn',(-122,69,-166),(-126,67.8,-171)),('dock_tamo',(-177.5,66.5,-143.5),(-182,64.8,-139)),('crabs',(-210,68.5,-163),(-219,65,-166)),('otters',(-153,65,-171),(-161,61.5,-178)),('reef_fish',(-160,58.5,-160),(-170,57,-172)),('gulls',(-186,69,-128),(-198,67,-142)),
('village_square',(-104,175.5,-180),(-96,173,-192)),('village_golem',(-90,175,-155),(-98,174,-162)),('reindeer_pen',(88.5,181.2,-155.5),(80.5,177,-163.5)),('reindeer_door',(81.5,178.7,-171.2),(81.5,178.2,-160)),('penguins',(95,178.5,-160),(104,176,-170)),('snowman',(62.5,178.8,-166),(67.3,177.8,-171)),
('end_dragonflies',(200,204.5,-118),(208,202,-128)),('smith_brann',(215,145.8,14),(211,144.8,18)),('crater_striders',(226,187.5,-9),(238,183.2,-3)),('hollow_crows',(-70,176.5,209),(-62,173.8,200)),
('tower_cat',(-45.5,189.8,90),(-48,188.4,85)),('wild_squirrels',(-158,198,62),(-152,195.3,68)),('aviary_inside',(-147,197.5,180.5),(-148,195,167)),('paddock_capybara',(-170,198,136.5),(-170,195,147)),('paddock_zebra',(-171,196.5,194),(-172,193.5,184)),('pet_hall',(-187.5,197.2,165),(-196,195.4,165)),
('harvest_ducks',(43,149.5,180),(34,147,191)),('tavern_marla',(30,149.5,148),(34,147.9,152)),('farm_dog',(79,149,168),(75,147.5,172)),
('copper_golems',(202,154,199),(195,151.5,191)),('reactor_ada',(183.5,153,154.5),(188,152,150)),('substation_volta',(217,152.8,147),(221,151.9,142)),('tech_cat',(204,152.8,159.5),(200,151.4,163)),('airship_cabin',(-19.5,195.2,-145.5),(-23,193.8,-150.5)),('happy_ghast',(-18,210,-108),(-31,208,-119))]
json.dump([[n,list(c),list(t),6 if n not in('sakura_koi','happy_ghast','beacon_animals') else 10,5000] for n,c,t in P],open(B+'out/lf2.pics.json','w')); print(len(P),'pictures')
open(B+'out/lf2.srv.txt','w').write('\n'.join(['op Dreamer','forceload query','gamerule advance_time false','weather clear','tick query','@until 900 Dreamer joined the game','@until 1500 Dreamer left the game','tick query','@wait 2'])+'\n')
