"""sprof2.py FILE PREFIX…: time below the first frame whose class starts with PREFIX, split by the block entity classes (…BlockEntity / …Entity / …BE)"""
import sys,collections
F=sys.argv[1]; W=sys.argv[2:]
src=open('/tmp/claude-0/s/227496826151/scratchpad/base/sprof.py').read().replace('\nmain()\n','\n'); exec(src)
for T in threads(F):
    if 'Server thread' not in T['name']: continue
    N=T['nodes']; tot=T['t']
    for w in W:
        st=[]
        def find(i):
            q=N[i]
            if q['c'].startswith(w): st.append(i); return
            for j in q['r']: find(j)
        for i in T['r']: find(i)
        c1=collections.Counter(); c2=collections.Counter()
        def cls(i,t):
            q=N[i]; n=q['c'].split('.')[-1]
            if any(k in n for k in('BlockEntity','BE','Tile','Entity')) and 'Lambda' not in n and 'Provider' not in n and 'Base' not in n and 'PowerAcceptor' not in n and 'Machine' not in n[:7]: c1[n+'.'+q['m']]+=q['t']; return
            s=0
            for j in q['r']: cls(j,t); s+=N[j]['t']
            if q['t']-s>0: c1['(self) '+n+'.'+q['m']]+=q['t']-s
        for i in st: cls(i,0)
        s=sum(N[i]['t'] for i in st); print(f'== {w}: {100*s/tot:.2f}% = {s/800:.2f} ms/tick'); [print(f'   {t/800:6.3f} ms {k}') for k,t in c1.most_common(26)]
