"""homewalk.py NPZ [NAME ...] : can a player walk from the front door to every corner of the furnished houses?  Prints per storey how many places can be reached,
the jumps needed on the way and the places nobody reaches (local design coordinates)."""
import sys, collections; sys.path.insert(0,'/tmp/claude-0/s/227496826151/scratchpad/base'); import walk
walk.load(sys.argv[1]); only=set(sys.argv[2:])
RIGHT=dict(north=(-1,0),south=(1,0),west=(0,1),east=(0,-1)); OUT=dict(north=(0,-1),south=(0,1),west=(-1,0),east=(1,0))
# name: corner frame x,y,z,facade; half width, depth, heights of the floors (feet)
H=dict(tavern=(34,146,157,'south',None,None,(147,152)),bakery=(56,176,-166,'north',5,9,(177,182)),knits=(48,176,-185,'east',4,11,(177,182)),frost=(56,176,-204,'east',6,9,(177,182,187)),candles=(75,176,-212,'south',4,9,(177,182)),
       lodge=(94,176,-204,'south',5,11,(177,182)),toys=(102,177,-185,'west',5,9,(178,183,188)),fisher=(94,176,-166,'west',4,11,(177,182)),tower=(-48,187,92,'south',None,None,(188,196,204,212,220,227)),
       ranger=(-166,220,71,'south',None,None,(221,)),herbalist=(-141,217,58,'south',None,None,(218,)),birds=(-144,223,76,'north',None,None,(224,)),nest=(-170,214,92,'north',None,None,(215,)))
BOX=dict(tavern=(26,147,144,42,155,163),tower=(-60,187,74,-36,233,97),ranger=(-173,220,57,-159,226,71),herbalist=(-146,217,48,-136,223,58),birds=(-150,223,76,-138,229,88),nest=(-175,214,92,-165,220,102)); START=dict(tavern=(34,147,160),tower=(-48,188,93),ranger=(-166,221,71),herbalist=(-141,218,58),birds=(-144,224,76),nest=(-170,215,92))
for n,(x,y,z,f,hw,d,fl) in H.items():
    if only and n not in only: continue
    r,o=RIGHT[f],OUT[f]; p=lambda u,w:(x+r[0]*u-o[0]*w,z+r[1]*u-o[1]*w)
    if hw: a,b=p(-hw,-3),p(hw,d); box=(min(a[0],b[0]),fl[0]-1,min(a[1],b[1]),max(a[0],b[0]),fl[-1]+4,max(a[1],b[1])); s=p(0,-2); s=(s[0],fl[0],s[1]); q0,q1=p(-hw+1,0),p(hw-1,d-1)
    else: box=BOX[n]; s=START[n]; q0,q1=(box[0],box[2]),(box[3],box[5])
    st=[(a[0],q,a[1]) for q in fl[:1] for a in(p(0,-w) for w in(1,2,3,4))] if hw else [s]
    R={}
    for s in st:
        for y in(s[1],s[1]-1,s[1]+1):
            if walk.floors(s[0],s[2],y-.6,y+.6): R=walk.reach((s[0],y,s[2]),box); break
        if R: break
    if not R: print(n,'!! nobody can stand at the start',st); continue
    inside=lambda X,Z:min(q0[0],q1[0])<=X<=max(q0[0],q1[0]) and min(q0[1],q1[1])<=Z<=max(q0[1],q1[1])
    for k,y in enumerate(fl):
        std={(X,Z,round(t,2)) for X in range(box[0],box[3]+1) for Z in range(box[2],box[5]+1) if inside(X,Z) for t,_,_ in walk.floors(X,Z,y-.1,y+.6)}
        got={(X,Z,round(t,2)):j for (X,Z,t),j in R.items() if y-.1<=t<=y+.6 and inside(X,Z)}; miss=sorted(q for q in std if q not in got)
        print(f'{n:8s} floor {y}: {len(got)} of {len(std)} places, fewest jumps {min(got.values()) if got else "-"}, most {max(got.values()) if got else "-"}',('not reached: '+' '.join(f'{a},{c}' for a,c,_ in miss[:14])+(' ...' if len(miss)>14 else '')) if miss else '')
