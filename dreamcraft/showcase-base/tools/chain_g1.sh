#!/bin/bash
# chain_g1.sh PID : after the release check - the rehearsal of tonight's additions on the world copy w13, then the client looks at the furniture there
SP=/tmp/claude-0/s/227496826151/scratchpad; cd $SP/base
while kill -0 $1 2>/dev/null; do sleep 3; done
echo "$(date -u +%H:%M:%S) rehearsal"
sed -i 's/^level-name=.*/level-name=w13/' $SP/srv/server.properties; rm -f out/g2.log
bash rehearse4.sh g2 > out/g2.reh.out 2>&1 & R=$!
flock $SP/ref/build.lock python3 srvrun.py g2 proto/g2.txt 6G > out/g2.out 2>&1; wait $R
echo "$(date -u +%H:%M:%S) rehearsal over"; timeout 100 bash lim.sh 600 python3 diffstate.py w13 d_bounce d_life d_home
cp -r out/packH.new $SP/srv/w13/datapacks/home
echo "$(date -u +%H:%M:%S) client"
SRV_ARGS="--world w13" DC_TIMEOUT=2400 bash duo.sh hm1 2>&1 | tail -12 | cut -c1-300
sed -i 's/^level-name=.*/level-name=w11/' $SP/srv/server.properties
echo "$(date -u +%H:%M:%S) end"; timeout 100 bash lim.sh 600 python3 diffstate.py w13 d_bounce d_life d_home
