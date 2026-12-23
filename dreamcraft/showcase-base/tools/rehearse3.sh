#!/bin/bash
# rehearse3.sh NAME : tonight's two additions on the test server with the same tool and the same packs as on the live server (nobody online: the server pauses before we start)
SP=/tmp/claude-0/s/227496826151/scratchpad; cd $SP/base; G="python3 golive181.py --local"; export OPENBLAS_NUM_THREADS=2; N=$1
i=0; until grep -q "READY FOR REHEARSAL" out/$N.log 2>/dev/null; do sleep 2; i=$((i+1)); [ $i -gt 240 ] && { echo "server not ready"; exit 1; }; done
end() { python3 - <<'P'
import sys; sys.argv=['x','--local']; sys.path.insert(0,'.')
import deploy; deploy.Local().cmd('say REHEARSAL OVER')
P
exit $1; }
$G probe || end 1
sleep 70    # nobody is on: the server pauses now
$G place ${PACKS:-bounce life home} || end 1
$G clean ${PACKS:-bounce life home}
end 0
