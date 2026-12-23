"""treewalk.py NPZ : maps of the four tree houses: where a player can stand and get to from the door (local design coordinates)
   o reached, x standable but not reached, # wall or furniture one cannot stand on"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/227496826151/scratchpad/base'); import walk
walk.load(sys.argv[1])
H=dict(ranger=(-166,64,221,8,(-166,71)),herbalist=(-141,53,218,6,(-141,58)),birds=(-144,82,224,7,(-144,76)),nest=(-170,97,215,6,(-170,92)))
for n,(cx,cz,y,r,s) in H.items():
    R=walk.reach((s[0],y,s[1]),(cx-r,y-1,cz-r,cx+r,y+5,cz+r)); got={(X,Z) for X,Z,t in R if y-.1<=t<=y+1.1}
    print(n,'reached',len(got),'jumps',max(R.values()) if R else '-')
    for z in range(cz-r,cz+r+1):
        print('%5d '%z+' '.join('o' if (x,z) in got else 'x' if any(1 for t in walk.floors(x,z,y-.1,y+.6)) else '#' for x in range(cx-r,cx+r+1)))
