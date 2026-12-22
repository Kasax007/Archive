import terrain, kit, time
from kit import *
terrain.load()
solid=V>0
# floating land: columns with blocks above 100
sky=solid[100-Y0:].any(0); print('columns with floating land',int(sky.sum()))
ys,xs=np.nonzero(sky); print('x',xs.min()-HX,xs.max()-HX,'z',ys.min()-HZ,ys.max()-HZ)
from collections import deque
lab=np.zeros(sky.shape,int); k=0; info=[]
for z,x in zip(ys,xs):
    if lab[z,x]: continue
    k+=1; q=deque([(z,x)]); lab[z,x]=k; pts=[]
    while q:
        a,b=q.popleft(); pts.append((a,b))
        for da,db in((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)):
            c,d=a+da,b+db
            if 0<=c<sky.shape[0] and 0<=d<sky.shape[1] and sky[c,d] and not lab[c,d]: lab[c,d]=k; q.append((c,d))
    P=np.array(pts); sub=solid[100-Y0:,P[:,0],P[:,1]]; yy=np.nonzero(sub.any(1))[0]
    info.append((len(pts),P[:,1].min()-HX,P[:,1].max()-HX,P[:,0].min()-HZ,P[:,0].max()-HZ,yy.min()+100,yy.max()+100))
for i in sorted(info,reverse=True)[:25]: print('land %d columns x %d..%d z %d..%d y %d..%d'%i)
t=time.time()
shot('../pics/t_top.png',cam=(0,310,0),yaw=180,pitch=89.9,ortho=500,size=(1088,992),spp=2,ao=2,sun=(150,50)); print(round(time.time()-t,1),'s')
shot('../pics/t_side.png',cam=(-330,300,330),look=(0,140,0),size=(1400,800),fov=75)
