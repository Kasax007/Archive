"""pal.py OUT.png r,g,b [-d dist] [-s maxrough] [-f stairs+slab needed] [-x exclude]: nearest full blocks to a colour as a sheet"""
import json,sys,subprocess,re
C=json.load(open('colors.json')); a=sys.argv; out=a[1]; rgb=[float(v) for v in a[2].split(',')]
def opt(k,d): return a[a.index(k)+1] if k in a else d
dist=float(opt('-d',40)); s=float(opt('-s',99)); x=opt('-x','zzz'); need='-f' in a; n=int(opt('-n',60))
L=[]
for i,o in C.items():
    d=(sum((p-q)**2*w for p,q,w in zip(o['c'],rgb,(.8,1.2,1)))/3)**.5*1.7
    if d<dist and o['s']<=s and not re.search(x,i) and (not need or ('t' in o['f'] and 'l' in o['f'])): L.append((d,i,o))
L.sort(); L=L[:n]
print(' '.join(f"{i.replace('minecraft:','')}({o['f']}{o['s']:.0f})" for d,i,o in L))
subprocess.run([sys.executable,'sheet.py',out,'-r','^('+'|'.join(re.escape(i) for d,i,o in L)+')$','-n',str(n)],stdout=subprocess.DEVNULL)
