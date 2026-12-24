"""grass and flowers for the little floating rocks whose flat top was bare stone (only blocks of the design itself, only where the sky is above).  Canvas d_dock.  Local coordinates."""
import kit, random
from kit import *
ROCKS=[(-179,-168,-42,-32,170),(-178,-169,-55,-46,153),(-153,-144,-25,-17,162),(32,42,103,111,119),(137,145,102,110,122),(146,154,44,52,162),(124,131,194,200,142),(-60,-53,-184,-178,149),
    (119,125,181,188,120),(77,82,233,239,147),(-149,-144,-191,-186,146),(-54,-50,-185,-180,169),(252,256,171,175,124)]
BARE={'stone','andesite','tuff','deepslate','cobbled_deepslate','cobblestone'}; PL=[('short_grass',46),('fern',10),('oxeye_daisy',5),('cornflower',5),('dandelion',5),('azure_bluet',4),('poppy',3),('firefly_bush',2)]
def build(what='all'):
    n=p=0; R=random.Random(77)
    for x0,x1,z0,z1,y in ROCKS:
        C=[(x,z) for x in range(x0,x1+1) for z in range(z0,z1+1) if name(get(x,y,z)).split(':')[-1] in BARE and not get(x,y+1,z)]; assert len(C)>15,(x0,y,z0,len(C))
        for x,z in C:
            inner=sum((x+a,z+b) in set(C) for a,b in((1,0),(-1,0),(0,1),(0,-1)))==4
            put1(x,y,z,'grass_block[snowy=false]'); n+=1
            if inner and name(get(x,y-1,z)).split(':')[-1] in BARE: put1(x,y-1,z,'dirt')
            if R.random()<(.42 if inner else .16): put1(x,y+1,z,R.choices([q for q,_ in PL],[w for _,w in PL])[0]); p+=1
        a=max(C,key=lambda c:sum(abs(c[0]-q[0])+abs(c[1]-q[1])<=3 for q in C))   # one little bush in the middle
        put1(a[0],y+1,a[1],'sweet_berry_bush[age=3]')
    print('rocks',len(ROCKS),'tops',n,'plants',p)
