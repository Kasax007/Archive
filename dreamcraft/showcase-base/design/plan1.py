"""first look at the layout: islands only"""
import terrain,time
from kit import *; from land import *
import kit
t=time.time(); terrain.load()
P=dict(C=(60,-10,80,160,62,11),N=(75,-185,46,176,40,12),End=(212,-150,46,196,52,13),Neth=(222,10,44,142,46,14),Tech=(186,165,62,150,46,15),Farm=(40,178,60,146,44,16),Sak=(-222,-20,36,168,36,17))
for k,(x,z,R,y,d,s) in P.items():
    I=Isle(x,z,R,y,d,s); I.paint(); I.rocks(7)
b=Isle(-165,-165,66,66,22,18,amp=3,edge=6); 
print(round(time.time()-t,1),'s'); 
shot('../pics/p1_a.png',cam=(-250,300,300),look=(30,130,-10),size=(1500,850),fov=80)
shot('../pics/p1_b.png',cam=(0,310,0),yaw=180,pitch=89.9,ortho=500,size=(816,744),spp=2,ao=2)
print(round(time.time()-t,1),'s',kit.UNKNOWN)
