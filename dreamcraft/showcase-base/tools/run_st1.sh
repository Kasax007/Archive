#!/bin/bash
# run_st1.sh NAME : fresh copy of the clean base (w11) -> w15, the three additions as they go live tonight, then server and client (duo.sh); private data stays in out/
SP=/tmp/claude-0/s/227496826151/scratchpad; cd $SP/base; export SRV_ARGS="--world w15"; N=${1:-st1}
flock $SP/ref/build.lock true
[ -d $SP/srv/w15 ] && mv $SP/srv/w15 $SP/srv/w15.old.$(date +%s)
cp -r $SP/srv/w11 $SP/srv/w15; mv $SP/srv/w15/datapacks $SP/srv/w15/datapacks.before; mkdir -p $SP/srv/w15/datapacks
cp -r out/packB $SP/srv/w15/datapacks/bounce; cp -r out/packL $SP/srv/w15/datapacks/life; cp -r out/packH $SP/srv/w15/datapacks/home
DC_TIMEOUT=2400 bash duo.sh $N 2>&1 | tail -30 | cut -c1-300
echo "$(date -u +%H:%M:%S) end"
