"""sec.py X|Z POS a0,y0,a1,y1 [npz]: vertical cut as letters (local coordinates)"""
import sys, numpy as np, kit
from kit import *
def load(f): d=np.load(f,allow_pickle=True); return d['v'],[str(q) for q in d['s']]
ax,pos,b=sys.argv[1],int(sys.argv[2]),[int(q) for q in sys.argv[3].split(',')]; v,s=load(sys.argv[4] if len(sys.argv)>4 else '../full.npz')
a0,y0,a1,y1=b; g=v[y0-Y0:y1-Y0+1,(slice(a0+HZ,a1+HZ+1) if ax=='X' else pos+HZ),(pos+HX if ax=='X' else slice(a0+HX,a1+HX+1))]
u,c=np.unique(g,return_counts=True); L={}; ch='#@%&ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789$*+=?!'; k=0
for i in u[np.argsort(-c)]:
    n=s[i].split('[')[0].replace('minecraft:',''); 
    if n in('air','cave_air') or i==0: L[i]=' '; continue
    if n in('water',): L[i]='~'; continue
    L[i]=ch[k%len(ch)]; k+=1
print('     '+''.join(str(abs(q)//10%10) if q%10==0 else ' ' for q in range(a0,a1+1)))
for y in range(y1,y0-1,-1): print(f'{y:4d} '+''.join(L[i] for i in g[y-y0]))
print(' '.join(f'{L[i]}={s[i].split("[")[0].replace("minecraft:","")}' for i in u[np.argsort(-c)] if L[i] not in' ~')[:1500])
