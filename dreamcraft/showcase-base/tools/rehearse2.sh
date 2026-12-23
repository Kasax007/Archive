#!/bin/sh
# rehearse2.sh NAME : the installation on the test server in the same order and with the same commands as on the live server (steps A, B, C of LIVE.md), then the state of all 29 controllers.
SP=/tmp/claude-0/s/227496826151/scratchpad; cd $SP/base; D="python3 deploy.py --local"; export OPENBLAS_NUM_THREADS=2; N=$1
i=0; until grep -q "READY FOR REHEARSAL" out/$N.log 2>/dev/null; do sleep 2; i=$((i+1)); [ $i -gt 240 ] && { echo "server not ready"; exit 1; }; done
end() { python3 - <<'P'
import sys; sys.argv=['x','--local']; sys.path.insert(0,'.')
import deploy; deploy.Local().cmd('say REHEARSAL OVER')
P
exit $1; }
$D probe || end 1
sleep 70    # nobody is on: the server pauses now
$D push out/scan_new || end 1
rm -rf chk/live; $D data chk/live || end 1
echo "== design"; bash live_design.sh || end 1
$D clean; $D push out/pack_live || end 1
$D save || end 1
$D place out/pack_live.look.json || end 1
$D clean
sleep 20
echo "== controllers"; python3 wardask.py; python3 wardask.py -214,170,-17 -188,195,176 -144,173,-39 -124,67,-165 -111,173,-173 -83,171,5 -50,188,75 -48,174,176 54,147,131 60,159,-4 64,135,43 71,177,-152 149,151,149 187,143,22 189,201,-134 221,152,166 237,151,183
end 0
