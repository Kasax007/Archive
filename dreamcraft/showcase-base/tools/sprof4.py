"""sprof4.py FILE: server thread, time per tick below the block entity ticker and beside it, by the first class that does the work"""
import sys,collections
F=sys.argv[1]
src=open('/tmp/claude-0/s/227496826151/scratchpad/base/sprof.py').read().replace('\nmain()\n','\n'); exec(src)
SKIP=('com.bawnorton.neruina','net.minecraft.world.level.chunk.LevelChunk','net.minecraft.world.level.Level','com.llamalad7','native','java.','jdk.','net.minecraft.world.level.block.entity.BlockEntityTicker')
for T in threads(F):
    if 'Server thread' not in T['name']: continue
    N=T['nodes']; tot=T['t']; ticks=tot/50
    C=collections.Counter(); O=collections.Counter()
    def work(i):
        q=N[i]
        if not q['c'].startswith(SKIP) and '0x0' not in q['c'] and not (q['r'] and any(k in q['c'] for k in('BaseEntityBlock','.MachineBaseBlockEntity','BlockMachineBase','GenericTileEntity','TickingTileEntity','mcjty.lib.','PowerAcceptor')) and q['m'] in('tick','lambda$getTicker$0','tickServer')): C[q['c'].split('.')[-1].split('$$Lambda')[0]+'.'+q['m'].split('$')[-1]]+=q['t']; return
        s=0
        for j in q['r']: work(j); s+=N[j]['t']
        if q['t']-s>0: C['(ticker itself)']+=q['t']-s
    def find(i,path):
        q=N[i]
        if q['m'].startswith('tickBlockEntities'): work_all(i); return True
        s=0
        for j in q['r']: find(j,path+[q])
    done=[]
    def work_all(i): done.append(i); [work(j) for j in N[i]['r']]
    for i in T['r']: find(i,[])
    s=sum(N[i]['t'] for i in done); print(f'block entities {s/ticks:.2f} ms per tick, of {ticks:.0f} ticks'); [print(f'  {t/ticks:6.3f} ms {k}') for k,t in C.most_common(34)]
