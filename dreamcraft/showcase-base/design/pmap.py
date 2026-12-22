"""floor plan as text: python3 pmap.py NPZ y x0,z0,x1,z1 [n=layers above to merge]"""
import sys, numpy as np
sys.path.insert(0,'.'); d=np.load(sys.argv[1],allow_pickle=True); v=d['v']; s=[str(q) for q in d['s']]; y=int(sys.argv[2]); x0,z0,x1,z1=map(int,sys.argv[3].split(',')); n=int(sys.argv[4]) if len(sys.argv)>4 else 1
A=[v[y+k-32,z0+248:z1+249,x0+272:x1+273] for k in range(n)]; key={}; ch='#abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789*+%&$@!?=~<>^'
print('      '+''.join(str(abs(x)//10%10) for x in range(x0,x1+1))); print('      '+''.join(str(abs(x)%10) for x in range(x0,x1+1)))
for i in range(z1-z0+1):
    r=''
    for j in range(x1-x0+1):
        q=0
        for a in A:
            if a[i,j]: q=a[i,j]; break
        nme=s[q].split('[')[0].split(':')[-1] if q else ''
        if nme in('','air','light'): r+='.'; continue
        if nme not in key: key[nme]=ch[min(len(key),len(ch)-1)]
        r+=key[nme]
    print('%5d '%(z0+i)+r)
print('  '.join(f'{b}={a}' for a,b in key.items()))
