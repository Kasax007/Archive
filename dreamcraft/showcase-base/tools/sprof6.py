"""sprof6.py FILE [N]: server thread, own+child time per tick of every method whose class belongs to a mod or a block entity, only the topmost hit of each class below the ticker (what is behind the generic tickers)"""
import sys,collections
F=sys.argv[1]; NN=int(sys.argv[2]) if len(sys.argv)>2 else 50
src=open('/tmp/claude-0/s/227496826151/scratchpad/base/sprof.py').read().replace('\nmain()\n','\n'); exec(src)
GEN=('reborncore.common.blockentity.MachineBase','reborncore.common.powerSystem.PowerAcceptor','reborncore.common.recipes','reborncore.common.blockentity.BaseBlockEntityProvider','reborncore.api','reborncore.common.')
for T in threads(F):
    if 'Server thread' not in T['name']: continue
    N=T['nodes']; ticks=T['t']/50; C=collections.Counter()
    def concrete(i):
        q=N[i]
        if q['c'].startswith('techreborn.') : C[q['c'].split('.')[-1]+'.'+q['m']]+=q['t']; return
        s=0
        for j in q['r']: concrete(j); s+=N[j]['t']
        if q['c'].startswith('reborncore') and q['t']-s>0: C['(reborncore itself) '+q['c'].split('.')[-1]+'.'+q['m']]+=q['t']-s
    def find(i):
        if 'BaseBlockEntityProvider' in N[i]['c']: concrete(i); return
        for j in N[i]['r']: find(j)
    for i in T['r']: find(i)
    print('ticks',round(ticks)); [print(f'{t/ticks:7.3f} ms {k}') for k,t in C.most_common(NN)]
