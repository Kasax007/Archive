import sys, numpy as np, kit
from kit import *
from house import Fr
A=Fr(-30,196,-148,'west'); G=Fr(-107,62,-131,'north')
for n,F,L in(('air',A,((0,-3,14),(0,-3,8),(0,-3,-4),(0,-3,-11),(0,1,6))),('ship',G,((0,5,15),(0,-2,14),(0,-2,8),(0,-2,-9),(0,5,2)))):
    print(n,[F.p(*q) for q in L])
