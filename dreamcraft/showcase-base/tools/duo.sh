#!/bin/sh
# duo.sh NAME : local server and the real game client together (plan and server script from tour.py), under the shared build lock.
# Together they need about 13 GB: nothing else big may run in this time.
SP=/tmp/claude-0/s/227496826151/scratchpad; N=$1
export MALLOC_ARENA_MAX=2   # fewer malloc arenas: less native memory
exec 9>$SP/ref/build.lock; flock 9
cd $SP/base; python3 srvrun.py $N-s out/$N.srv.txt ${SRV_XMX:-3300M} > out/$N-s.out 2>&1 9>&- &
SRV=$!
i=0; while ! grep -q "started after" out/$N-s.out 2>/dev/null; do sleep 2; i=$((i+1)); [ $i -gt 210 ] && break; kill -0 $SRV 2>/dev/null || break; done
DC_OUT=$SP/base/out DC_DISPLAY=97 DC_XMX=${CL_XMX:-4700M} DC_TIMEOUT=${DC_TIMEOUT:-3000} sh $SP/rft/dctest/dcrun.sh $N -Pscene=newmods -Pplan=$SP/base/out/$N.plan.json -Pserver=127.0.0.1:25597 -Puser=Dreamer 9>&-
wait $SRV; tail -3 out/$N-s.out; grep -h "RESULT\|CHECK.*FAIL" out/$N.log | sed 's/-\?[0-9]\{4,\}/N/g' | cut -c1-300 | tail -20
