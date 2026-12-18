#!/bin/sh
# density.sh (under the build lock): a fresh world with seed "dreamcraft" on the V1.6.12 server (srvbase) and on the
# V1.7.0 server (srv), Chunky over 2048 x 2048 blocks of the Overworld and 1024 x 1024 of the Nether around 0/0, then
# the worlds go to $SP/maj/density/<tag>/world for counting the structure starts (count_structures.py).
SP=/tmp/claude-0/s/227496826151/scratchpad
T=$SP/maj/tools; OUT=$SP/maj/density; mkdir -p $OUT
export UNDER_LOCK=1 XMX=6G
say() { echo "[$(date -u +%T)] $*"; }
run() {
  S=$1; TAG=$2
  [ -d $S/world ] && mv $S/world $S/world.keep-density
  sh $T/srvctl.sh $S start
  sh $T/srvctl.sh $S wait 'Done (' 900 || { say "$TAG did not start"; sh $T/srvctl.sh $S stop; return 1; }
  say "$TAG up"
  for c in 'chunky world minecraft:overworld' 'chunky center 0 0' 'chunky shape square' 'chunky radius 1024' 'chunky start'; do
    sh $T/srvctl.sh $S cmd "$c"; sleep 1; done
  sh $T/srvctl.sh $S wait 'Task finished for minecraft:overworld' 5400 || say "$TAG overworld not finished"
  for c in 'chunky world minecraft:the_nether' 'chunky center 0 0' 'chunky shape square' 'chunky radius 512' 'chunky start'; do
    sh $T/srvctl.sh $S cmd "$c"; sleep 1; done
  sh $T/srvctl.sh $S wait 'Task finished for minecraft:the_nether' 3600 || say "$TAG nether not finished"
  grep -E "Task finished" $S/server.out | sed "s/^/$TAG: /"
  sh $T/srvctl.sh $S stop
  cp $S/server.out $OUT/$TAG.server.out
  rm -rf $OUT/$TAG; mkdir -p $OUT/$TAG; mv $S/world $OUT/$TAG/world
  [ -d $S/world.keep-density ] && mv $S/world.keep-density $S/world
  say "$TAG done: $(du -sh $OUT/$TAG/world | cut -f1)"
}
run $SP/maj/srvbase v1612
run $SP/maj/srv v170
say "density runs done"
