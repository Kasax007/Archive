#!/bin/sh
# rehearse_live.sh : the whole installation on the test server, exactly as on the live server: pausing server, files, /reload, scan, merge, new design, build, check.
SP=/tmp/claude-0/s/227496826151/scratchpad; cd $SP/base; D="python3 deploy.py --local"; export OPENBLAS_NUM_THREADS=2
i=0; until grep -q "READY FOR REHEARSAL" out/p8.log 2>/dev/null; do sleep 2; i=$((i+1)); [ $i -gt 200 ] && { echo "server not ready"; exit 1; }; done
end() { python3 - <<'P'
import sys; sys.argv=['x','--local']; sys.path.insert(0,'.')
import deploy; deploy.Local().cmd('say REHEARSAL OVER')
P
exit $1; }
$D probe || end 1
sleep 70    # nobody is on: the server pauses now
$D push out/scan_new || end 1
$D reload || end 1
rm -rf $SP/base/chk/live; $D scan $SP/base/chk/live || end 1
python3 merge.py chk/live/r.30.30.mca chk/live/r.30.32.mca chk/live/r.32.30.mca chk/live/command_storage.dat > out/merge8.txt 2>&1 || { tail -3 out/merge8.txt; end 1; }
head -1 out/merge8.txt
(cd design; BASE_TERRAIN=live BASE_OUT=live nice -n 5 python3 main.py > ../out/main_live.log 2>&1) || { tail -3 out/main_live.log; end 1; }
grep "built by players" out/main_live.log | cut -c1-400
BASE_TERRAIN=live BASE_OUT=live nice -n 5 python3 mkbase.py out/pack_live > out/mkbase_live.log 2>&1 || { tail -3 out/mkbase_live.log; end 1; }
tail -1 out/mkbase_live.log | cut -c1-200
$D clean; $D push out/pack_live || end 1
$D save; $D reload || end 1
$D go out/pack_live.look.json || end 1
$D clean
end 0
