"""The guide to the base: a written book on a lectern where people arrive (portal court) and at the stair to the first little base"""
from kit import *
from rooms import text
import json
W=dict({c:6 for c in map(chr,range(33,127))},**{' ':4,'i':2,'l':3,'t':4,'f':5,'k':5,'I':4,'.':2,',':2,"'":2,':':2,';':2,'!':2,'|':2,'"':4,'(':4,')':4,'*':4,'<':5,'>':5,'@':7,'~':7,'[':4,']':4,'{':4,'}':4})
PAGES=[
 ("Welcome, dreamer","dark_purple","Twelve districts, one vault and one power grid.\n\nThis is what a home in Dreamcraft can look like when the quests are done: the machines work, the farms grow, and all of it ends up in one place."),
 ('Getting around','dark_aqua','Twelve arches stand in the court of the citadel. Walk into one and wait a moment. Every district has an arch that leads back.\n\nColoured lift blocks: jump to go up, sneak to go down.\n\nYou can fly here.'),
 ('The Citadel','light_purple','Throne, library, kitchen and four towers full of rooms.\n\nThe Walk of Chapters, four covered walks round the crossing, shows the whole quest book. The jewel room on top of the north-east tower keeps the trinkets.'),
 ('The Vault','dark_aqua','It lies below the citadel, behind the balcony of the Great Works. Farms and machines fill it.\n\nThe terminals around its core list every item. So do those in the tea house and on Beacon Hill.'),
 ('Vault to go','dark_aqua','Take an Advanced Wireless Terminal to Beacon Hill, sneak and right-click the terminal there once.\n\nFrom then on it opens the vault from anywhere in this world.'),
 ('Power','dark_aqua','The fusion reactor in the glass dome runs day and night. It fills one shared store. The black Interdimensional SUs bring it to every machine.\n\nThe tall tower in the Great Works is the reserve.'),
 ('Sleeping halls','dark_aqua','The teal hall and the steelworks wake up when somebody walks in, and rest again afterwards. The refinery waits for its levers.\n\nA machine stops when its stock is full. Take some out and it goes on.'),
 ('Great Works','gold','Below the citadel. Stone Works and Iron Works run along the hall, the control room lies under the balcony.\n\nTake the grey lift down to The Deep: quarries, ores and the portal to the mining dimension.'),
 ('Tech Isle','blue','Dome: the reactor.\nTeal hall: Tech Reborn.\nOrange hall: Energized Power and generators.\nGreen lab: RFTools, with screens and a hologram.\n\nOutside: a rocket and the solar field.'),
 ('Open-air plants','blue','Behind the dome stands a nuclear plant that starts when you walk in, with its substation.\n\nPipe Works: lava, water, belts and carts.\nPower garden: wind, water and lightning.\nRubber grove: sap.'),
 ('Harvest Isle','dark_green','Lamps, greenhouses and robots keep the fields going day and night. Barn animals live in small farm blocks.\n\nEverything flows into the vault.\n\nThe Golden Pumpkin is the inn: take a seat!'),
 ('Ember Forge','dark_red','A volcano, a fortress and a steelworks: iron and coal go in, steel comes out.\n\nNether farms line the hall, nether wart grows in the glasshouse. South of it: the altar of a golem.'),
 ('End Spire','dark_purple','Shulkers, chorus and dragon lore on five floors.\n\nThe flight deck on top is a good place to spread your wings.'),
 ('Hollow Hill','dark_gray','Graves, crooked trees and a crypt below them. The monster farms down there bring bones, string, gunpowder and pearls.'),
 ('Coral Cove','dark_aqua','Beach Craft: huts, a raft, a lighthouse, a galleon and the lagoon with its fishing station. The driftwood portal leads to the Endless Sea.\n\nSouth of the beach club: Bounce Bay with slime boots and slingshots.'),
 ('Magic and calm','light_purple','Crooked Tower: spells, runes, jewelry and enchanting.\n\nSakura Garden: tea house and a kitchen that cooks from the vault.\n\nWinter Market: stalls, lights, seven open houses. Look up!'),
 ('People','dark_green','More than thirty traders wait in the market village.\n\nThe villa shows furniture from every mod that has some. Beacon Hill, the balloons and the Wild Island are for the view.'),
 ('Pets and friends','light_purple','Inkwell the cat keeps the library, Mochi the tea house and Midnight the tower.\n\nTeo, Fenn and Old Tamo came over from the Endless Sea.\n\nThe reindeer on the market are shy. Sneak!'),
 ('Seasons','gold','It is always spring at the citadel and in the Sakura Garden, always autumn on Harvest Isle, and snow falls on the Winter Market.\n\nSky, fog and music change from isle to isle.'),
 ('Quiet nights','dark_aqua','Wards hidden in the rock keep monsters away from every isle and from the balloons.\n\nThey are Environmental Controllers from RFTools, like the ones that let you fly here.'),
 ('It is yours','dark_purple','Move it, change it, tear it down and build it better.\n\nThe quest book knows the way to every single thing you see here.\n\nSweet dreams!')]
def lines(s,bold=False):
    """how many lines the game needs for this text (114 pixels wide)"""
    n=0
    for p in s.split('\n'):
        w=0; n+=1
        for word in p.split(' '):
            l=sum(W[c]+bold for c in word)
            if w and w+W[' ']+l>114: n+=1; w=l
            else: w+=l+(W[' '] if w else 0)
    return n
def q(s): return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')+'"'
def book():
    P=[]
    for h,c,b in PAGES:
        n=lines(h,True)+1+lines(b); assert n<=14,(h,n)
        P.append('{text:"",extra:[{text:%s,bold:1b,color:"%s"},{text:%s}]}'%(q(h+'\n\n'),c,q(b)))
    return '{Book:{id:"minecraft:written_book",count:1,components:{"minecraft:written_book_content":{title:"Dreamkeeper\'s Guide",author:"Dreamcraft",pages:[%s]}}},Page:0}'%','.join(P)
def guide(x,y,z,f,up=1.35):
    put1(x,y,z,f'lectern[facing={f},has_book=true]',book()); dx,dz=D4[f]
    text(x+.5+dx*.1,y+up,z+.5+dz*.1,f,'GUIDE','#ffd76a',.55)
def build():
    guide(60,160,24,'south'); guide(-83,171,4,'north',.95+.4)
    for x in(57,63): put1(x,160,24,'quartz_pillar[axis=y]'); put1(x,161,24,'potted_flowering_azalea_bush')      # two pillars frame the book at the foot of the grand stair
    for z in(16,20):                                                                                         # lights let into two of its steps
        for x in(56,60,64):
            y=next(v for v in range(168,157,-1) if get(x,v,z)); put1(x,y,z,'pearlescent_froglight[axis=y]')
    for x in(52,68):                                                                                         # and lanterns stand on its banisters
        for z,y in((12,168),(16,166),(20,164),(23,162)): put1(x,y,z,'additionallanterns:purple_amethyst_lantern[hanging=false,on=true]')
    return len(PAGES)
if __name__=='__main__':
    for h,c,b in PAGES: print(lines(h,True)+1+lines(b),h)
