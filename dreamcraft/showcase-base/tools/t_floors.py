"""which floors of the towers can be reached on foot, with how many jumps (t_floors.py NPZ)"""
import sys, math, collections
import walk
def show(nm,start,box,levels,c,r):
    b=walk.reach(start,box); print(nm,'places',len(b),'highest',max((k[2] for k in b),default=None))
    for y in levels:
        q=[(v,k) for k,v in b.items() if abs(k[2]-y)<.3 and math.hypot(k[0]-c[0],k[1]-c[1])<=r]
        print('   level',y,'places',len(q),'fewest jumps',min(q)[0] if q else 'NOT REACHED')
    return b
if __name__=='__main__':
    walk.load(sys.argv[1])
    show('lighthouse',(-118,68,-165),(-128,60,-182,-108,110,-160),(68,101),(-118,-172),7)
    show('wizard',(-48,188,86),(-64,180,66,-32,240,104),(188,196,204,212,220,227),(-48,85),8)
    show('citadel gallery',(60,166,-24),(50,160,-50,100,185,-16),(166,175),(82,-30),14)
