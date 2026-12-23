#!/bin/bash
# shotsheet.sh OUT.jpg FIRST LAST : waits until picture LAST+1 of the running client exists (at most 100 s), then puts the newest file of every number FIRST..LAST on one sheet
SP=/tmp/claude-0/s/227496826151/scratchpad; S=$SP/rft/dctest/build/run/client/screenshots; cd $SP/base
n=$(printf %04d $(($3+1))); for i in $(seq 1 25); do [ -n "$(find $S -maxdepth 1 -name "${n}_nm_*" -mmin -60 | head -1)" ] && break; sleep 4; done
F=$(python3 - $S $2 $3 <<'P'
import sys,os,glob,time
S,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); O=[]
for k in range(a,b+1):
    L=[f for f in glob.glob(f'{S}/{k:04d}_nm_*.png') if time.time()-os.path.getmtime(f)<3600]
    if L: O.append(max(L,key=os.path.getmtime))
print(' '.join(O))
P
)
echo $F | tr ' ' '\n' | xargs -n1 basename | tr '\n' ' '; echo
timeout 50 bash lim.sh 800 python3 sheet2.py $1 800 $F; date -u +%H:%M:%S
