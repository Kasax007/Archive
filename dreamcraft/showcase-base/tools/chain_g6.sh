#!/bin/bash
# chain_g6.sh : last rehearsal with the final packs (furniture with contents) on a fresh copy of the clean base (w11 -> w16; proto/g6.txt first sets the music room's barrel as on the live server), then the client looks at the pet hall (pt2)
SP=/tmp/claude-0/s/227496826151/scratchpad; cd $SP/base; export SRV_ARGS="--world w16"
[ -d $SP/srv/w16 ] && { echo "w16 exists"; exit 1; }
cp -r $SP/srv/w11 $SP/srv/w16; mv $SP/srv/w16/datapacks $SP/srv/w16/datapacks.before; mkdir -p $SP/srv/w16/datapacks
cp -r out/packB $SP/srv/w16/datapacks/bounce; cp -r out/packL $SP/srv/w16/datapacks/life; cp -r out/packH $SP/srv/w16/datapacks/home
sed -i 's/^level-name=.*/level-name=w16/' $SP/srv/server.properties; rm -f out/g6.log
echo "$(date -u +%H:%M:%S) rehearsal"
bash rehearse4.sh g6 > out/g6.reh.out 2>&1 & R=$!
flock $SP/ref/build.lock python3 srvrun.py g6 proto/g6.txt 6G > out/g6.out 2>&1; wait $R
echo "$(date -u +%H:%M:%S) rehearsal over"; timeout 100 bash lim.sh 600 python3 diffstate.py w16 d_bounce d_life d_home | sed 's/-\?[0-9]\{5,\}/N/g'
echo "$(date -u +%H:%M:%S) client"
DC_TIMEOUT=1500 bash duo.sh pt2 2>&1 | tail -6 | cut -c1-300
sed -i 's/^level-name=.*/level-name=w11/' $SP/srv/server.properties
echo "$(date -u +%H:%M:%S) end"
