"""sprof3.py FILE CLASSPART METHOD [min%]: merged call tree below a method"""
import sys,collections
F,CL,ME=sys.argv[1:4]; MN=float(sys.argv[4]) if len(sys.argv)>4 else 2.
src=open('/tmp/claude-0/s/227496826151/scratchpad/base/sprof.py').read().replace('\nmain()\n','\n'); exec(src)
for T in threads(F):
    if 'Server thread' not in T['name']: continue
    N=T['nodes']; st=[]
    def find(i):
        q=N[i]
        if CL in q['c'] and q['m']==ME: st.append(i); return
        for j in q['r']: find(j)
    for i in T['r']: find(i)
    tot=sum(N[i]['t'] for i in st); print(CL,ME,round(tot/800,3),'ms/tick')
    def show(L,d):
        g=collections.defaultdict(list)
        for i in L:
            for j in N[i]['r']: g[N[j]['c'].split('.')[-1]+'.'+N[j]['m']].append(j)
        for k,v in sorted(g.items(),key=lambda a:-sum(N[j]['t'] for j in a[1])):
            t=sum(N[j]['t'] for j in v)
            if 100*t/tot<MN or d>13: continue
            print('  '*d+f'{100*t/tot:5.1f}% {k}'); show(v,d+1)
    show(st,1)
