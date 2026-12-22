"""sprof5.py FILE [min_ms]: the server thread's time per tick as a tree of the methods that matter (thin wrappers are skipped)"""
import sys,collections
F=sys.argv[1]; MN=float(sys.argv[2]) if len(sys.argv)>2 else .15
src=open('/tmp/claude-0/s/227496826151/scratchpad/base/sprof.py').read().replace('\nmain()\n','\n'); exec(src)
for T in threads(F):
    if 'Server thread' not in T['name']: continue
    N=T['nodes']; ticks=T['t']/50
    def show(I,d):
        G=collections.defaultdict(list)
        for i in I: G[(N[i]['c'],N[i]['m'])].append(i)
        for (c,m),L in sorted(G.items(),key=lambda q:-sum(N[i]['t'] for i in q[1])):
            t=sum(N[i]['t'] for i in L)/ticks
            if t<MN: continue
            kids=[j for i in L for j in N[i]['r']]; best=collections.Counter()
            for j in kids: best[(N[j]['c'],N[j]['m'])]+=N[j]['t']/ticks
            thin=best and best.most_common(1)[0][1]>.93*t          # only passes on
            if not thin: print(f"{'  '*d}{t:6.2f} {c.split('.')[-1][:44]}.{m.split('$')[-1][:40]}")
            if d<9: show(kids,d+(not thin))
    show(T['r'],0)
