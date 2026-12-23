"""be1eval.py [LOG [WANT.json]]: compares what be1 asked for with what the server answered"""
import json, re, sys, collections
b='/tmp/claude-0/s/227496826151/scratchpad/base/'; W=json.load(open(sys.argv[2] if len(sys.argv)>2 else b+'out/be1.want.json')); cur=None; A={}
for l in open(sys.argv[1] if len(sys.argv)>1 else b+'out/be1.log',errors='replace'):
    m=re.search(r'\[Server\] BE (-?\d+,-?\d+,-?\d+)\s*$',l)
    if m: cur=m[1]; continue
    if cur and 'has the following block data:' in l: A[cur]=l.split('has the following block data:',1)[1]; cur=None
    elif cur and 'is not a block entity' in l: A[cur]='NOT A BLOCK ENTITY'; cur=None
import numpy as np
z=np.load(b+'d_home.npz',allow_pickle=True); s=[str(q) for q in z['s']]; v=z['v']; bad=collections.defaultdict(list); ok=0
for k,nb in W.items():
    x,y,zz=map(int,k.split(',')); n=s[v[y-32,zz+248,x+272]].split('[')[0]; a=A.get(k)
    if a is None: bad[(n,'no answer')].append(k); continue
    want=collections.Counter(re.findall(r'id:"([a-z_]+:[a-z_0-9/]+)"',nb)); got=collections.Counter(re.findall(r'id: "([a-z_]+:[a-z_0-9/]+)"',a)); got.update(re.findall(r'"([a-z_]+:[a-z_0-9/]+)"',a))
    miss=[i for i in want if i not in got]
    if miss: bad[(n,'missing '+' '.join(miss[:3]))].append(k)
    else: ok+=1
print('asked',len(W),'answered',len(A),'ok',ok); C=collections.defaultdict(list)
for (n,w),q in bad.items(): C[n].append((w,q))
for n,q in sorted(C.items(),key=lambda i:-sum(len(a[1]) for a in i[1])): print(n,sum(len(a[1]) for a in q),q[0][0][:90],q[0][1][:3])
