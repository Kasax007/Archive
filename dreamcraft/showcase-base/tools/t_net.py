"""t_net.py NPZ: can one walk from the court of worlds to every district?  fewest jumps to each place; places in local coordinates (feet)"""
import sys, time, heapq, math, collections
import walk
from walk import floors, free, FACE
P=dict(beach=(-127,67,-167),home=(-81,171,2),tiny=(-80,137,-31),sakura=(-211,170,-15),tea=(-222,170,0),wizard=(-48,188,72),wild=(-185,195,178),hallow=(-50,174,179),farm=(56,147,128),works=(62,135,46),winter=(69,177,-149),
       end=(187,201,-131),nether=(189,143,19),tech=(151,151,146),village=(-98,173,-186),villa=(-140,173,-40),vault=(60,141,-12),deep=(60,119,14),beacon=(133,161,-44),citadel=(60,166,-20),lime=(221,151,156),orange=(190,151,200),teal=(150,151,173),
       reactor=(209,151,138),pipes=(229,151,181),garden=(208,151,199),airship=(-30,197,-150),galleon=(-107,66,-131),raft=(-148,64,-151),lighthouse=(-114,101,-172),wizardtop=(-47,227,83),library=(80,175,-36),waystone=(55,167,-33))
def run(start,cap=2500000):
    q=[(0,start[0],start[2],f) for f,_,_ in floors(start[0],start[2],start[1]-1.1,start[1]+1.1)]; best={(x,z,f):0 for _,x,z,f in q}; t=time.time()
    while q and len(best)<cap:
        j,x,z,f=heapq.heappop(q)
        if best[(x,z,f)]<j: continue
        if walk.at(x,int(math.ceil(f))-1,z) in walk.LIFT:       # elevators carry to every other one above and below
            for y in range(34,316):
                if walk.at(x,y,z) in walk.LIFT and free(x,y+1,z) and j<best.get((x,z,y+1),99): best[(x,z,y+1)]=j; heapq.heappush(q,(j,x,z,y+1))
        if walk.LAD[walk.at(x,int(f),z)] or walk.LAD[walk.at(x,int(math.ceil(f))-1,z)]:
            for h in(f+1,f-1):
                y=int(h)
                if (walk.LAD[walk.at(x,y,z)] or (h>f and walk.LAD[walk.at(x,y-1,z)])) and free(x,h,z) and j<best.get((x,z,h),99): best[(x,z,h)]=j; heapq.heappush(q,(j,x,z,h))
        for dx,dz in((1,0),(-1,0),(0,1),(0,-1)):
            X,Z=x+dx,z+dz
            if not(-270<=X<=269 and -246<=Z<=245): continue
            for h,st,v in floors(X,Z,max(34,f-3.1),min(316,f+1.26)):
                up=h-f; c=0
                if up>.61: c=0 if st and up<=1.01 and FACE[st]!=(-dx,-dz) else 1
                if c and not free(x,max(f,h),z): continue
                if j+c<best.get((X,Z,h),99): best[(X,Z,h)]=j+c; heapq.heappush(q,(j+c,X,Z,h))
    print('places',len(best),'seconds',round(time.time()-t)); return best
def gap(A,B,r=9):
    """closest pair of places of two separate nets"""
    g=collections.defaultdict(list)
    for x,z,f in A: g[(x//8,z//8)].append((x,z,f))
    m=(99,)
    for x,z,f in B:
        for a in(-1,0,1):
            for c in(-1,0,1):
                for X,Z,h in g.get((x//8+a,z//8+c),()):
                    q=math.hypot(X-x,Z-z)+abs(h-f)*(1.6 if h<f else 1.1)
                    if q<m[0]: m=(round(q,1),(X,round(h,1),Z),(x,round(f,1),z))
    return m
if __name__=='__main__':
    walk.load(sys.argv[1]); walk.SWIM='swim' in sys.argv; b=run((60,160,34)); done=[]
    for n,(x,y,z) in P.items():
        r=[(j,k) for k,j in ((k,b[k]) for k in ((X,Z,h) for X in range(x-3,x+4) for Z in range(z-3,z+4) for h,_,_ in floors(X,Z,y-2.1,y+2.1)) if k in b)]
        if r: print(f'{n:11s}',min(r)[0],'jumps'); continue
        c=next((c for m,c in done if any((x+a,z+e,h) in c for a in range(-3,4) for e in range(-3,4) for h,_,_ in floors(x+a,z+e,y-2.1,y+2.1))),None)
        if c is None:
            s=next(((x+a,h,z+e) for a in(0,1,-1,2,-2,3,-3) for e in(0,1,-1,2,-2,3,-3) for h,_,_ in floors(x+a,z+e,y-2.1,y+2.1)),None)
            if s is None: print(f'{n:11s} nobody can stand there'); continue
            c=run(s); done.append((n,c)); print(f'{n:11s} SEPARATE ({len(c)} places); smallest gap to the main net:',gap(b,c),*(f'to {m}: {gap(e,c)}' for m,e in done[:-1] if gap(e,c)[0]<9))
        else: print(f'{n:11s} belongs to the net of',next(m for m,e in done if e is c))
