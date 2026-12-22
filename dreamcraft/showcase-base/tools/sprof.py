"""sprof.py FILE.sparkprofile [depth]: reads spark's own file format (protobuf) and shows where the server thread spends its time"""
import gzip, struct, sys, collections
def varint(b,i):
    r=s=0
    while True:
        c=b[i]; i+=1; r|=(c&127)<<s; s+=7
        if c<128: return r,i
def fields(b):
    i=0; n=len(b)
    while i<n:
        k,i=varint(b,i); f,w=k>>3,k&7
        if w==0: v,i=varint(b,i)
        elif w==1: v=b[i:i+8]; i+=8
        elif w==5: v=b[i:i+4]; i+=4
        elif w==2: l,i=varint(b,i); v=b[i:i+l]; i+=l
        else: raise ValueError(w)
        yield f,w,v
def dbl(v): return sum(struct.unpack('<%dd'%(len(v)//8),v))
def refs(v):
    o=[]; i=0
    while i<len(v): q,i=varint(v,i); o.append(q)
    return o
def node(b):
    N=dict(t=0.,c='',m='',r=[])
    for f,w,v in fields(b):
        if f==8: N['t']+=dbl(v)
        elif f==3: N['c']=v.decode()
        elif f==4: N['m']=v.decode()
        elif f==9: N['r']+=refs(v) if w==2 else [v]
    return N
def threads(p):
    b=open(p,'rb').read()
    if b[:2]==b'\x1f\x8b': b=gzip.decompress(b)
    for f,w,v in fields(b):
        if f!=2: continue
        T=dict(name='',t=0.,nodes=[],r=[])
        for g,x,u in fields(v):
            if g==1: T['name']=u.decode()
            elif g==4: T['t']+=dbl(u)
            elif g==3: T['nodes'].append(node(u))
            elif g==5: T['r']+=refs(u) if x==2 else [u]
        yield T
def main():
    dep=int(sys.argv[2]) if len(sys.argv)>2 else 14
    for T in threads(sys.argv[1]):
        if 'Server thread' not in T['name']: continue
        N=T['nodes']; tot=T['t'] or 1; print(T['name'],round(tot),'ms sampled',len(N),'nodes')
        def show(i,d):
            q=N[i]
            if q['t']<tot*.012 or d>dep: return
            print('  '*d+f"{100*q['t']/tot:5.1f}% {q['c'].split('.')[-1]}.{q['m']}"); [show(j,d+1) for j in sorted(q['r'],key=lambda j:-N[j]['t'])]
        if '-tree' in sys.argv: [show(i,0) for i in T['r']]
        # block entities: the first class below the ticker that is not the game's own wrapper
        be=collections.Counter(); top=collections.Counter()
        def down(i,inb):
            q=N[i]; c=q['c']
            if inb and not c.startswith(('net.minecraft.world.level.chunk.','net.minecraft.world.level.Level','net.fabricmc','java.')) and '$$Lambda' not in c: be[c]+=q['t']; return
            for j in q['r']: down(j,inb or 'BoundTickingBlockEntity' in c)
        for i in T['r']: down(i,False)
        print('block entities',round(100*sum(be.values())/tot,1),'%'); [print(f'  {100*t/tot:5.2f}% {c}') for c,t in be.most_common(32)]
        self_=collections.Counter()
        for q in N: self_[q['c']+'.'+q['m']]+=q['t']-sum(N[j]['t'] for j in q['r'])
        print('own time'); [print(f'  {100*t/tot:5.2f}% {c}') for c,t in self_.most_common(22)]
main()
