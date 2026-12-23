#!/bin/bash
# chain_g7.sh : the rehearsal once more, now with a player standing in the tavern (fresh copy w11 -> w17): warning, countdown, the three additions, is the player still connected, what do they see
SP=/tmp/claude-0/s/227496826151/scratchpad; cd $SP/base; export SRV_ARGS="--world w17"; G="bash lim.sh 600 python3 golive181.py --local"
flock $SP/ref/build.lock true
[ -d $SP/srv/w17 ] && { echo "w17 exists"; exit 1; }
cp -r $SP/srv/w11 $SP/srv/w17; mv $SP/srv/w17/datapacks $SP/srv/w17/datapacks.before; mkdir -p $SP/srv/w17/datapacks
cp -r out/packB $SP/srv/w17/datapacks/bounce; cp -r out/packL $SP/srv/w17/datapacks/life; cp -r out/packH $SP/srv/w17/datapacks/home
sed -i 's/^level-name=.*/level-name=w17/' $SP/srv/server.properties; rm -f out/g7-s.log
( i=0; until grep -q "PLAYER READY" out/g7-s.log 2>/dev/null; do sleep 2; i=$((i+1)); [ $i -gt 500 ] && exit 1; done
  $G probe; echo "probe: exit $?"; $G place bounce life home; echo "place: exit $?"; $G clean bounce life home; echo "clean: exit $?" ) > out/g7.reh.out 2>&1 & R=$!
DC_TIMEOUT=1500 bash duo.sh g7 2>&1 | tail -8 | cut -c1-300; wait $R
sed -i 's/^level-name=.*/level-name=w11/' $SP/srv/server.properties
echo "$(date -u +%H:%M:%S) end"; timeout 100 bash lim.sh 600 python3 diffstate.py w17 d_bounce d_life d_home | sed 's/-\?[0-9]\{5,\}/N/g'
