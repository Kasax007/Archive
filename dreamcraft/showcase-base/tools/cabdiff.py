"""cable cells whose connections in the built world differ from the design; and for every network without energy the devices next to it with the cable state"""
import re,collections,numpy as np,sys
import works,cmp,exp
W,ws,E=cmp.world('chk/%s??.gz'%(sys.argv[1] if len(sys.argv)>1 else 'b')); v,s,b,p,tb,_,_=exp.load()
C=re.compile(r'^techreborn:\w+_cable\[')
ci=np.array([bool(C.match(q)) for q in s])[v]; n=0
def st(x,y,z): q=W[y-32,z+248,x+272]; return ws[q] if q>=0 else '-'
D={'east':(1,0,0),'west':(-1,0,0),'up':(0,1,0),'down':(0,-1,0),'south':(0,0,1),'north':(0,0,-1)}
def pr(q): return dict(a.split('=') for a in q[q.index('[')+1:-1].split(',')) if '[' in q else {}
for y,z,x in np.argwhere(ci):
    a=s[v[y,z,x]]; k=(int(x)-272,int(y)+32,int(z)-248); w=st(*k)
    if a!=w:
        A,B=pr(a),pr(w); d=[q for q in D if A.get(q)!=B.get(q)]
        print(k,a.split('[')[0].split(':')[1],[(q,A.get(q),'->',B.get(q),st(k[0]+D[q][0],k[1]+D[q][1],k[2]+D[q][2])[:70]) for q in d],'chunk edge' if (k[0]%16 in(0,15) or k[2]%16 in(0,15)) else ''); n+=1
print(n)
