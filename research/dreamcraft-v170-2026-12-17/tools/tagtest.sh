#!/bin/sh
# tagtest.sh (under the build lock): is the structure tag of wover-packs/dreamcraft-fixes known on a fresh world and after a restart?
SP=/tmp/claude-0/s/227496826151/scratchpad; T=$SP/maj/tools; S=$SP/maj/srv
export UNDER_LOCK=1 XMX=6G
[ -d $S/world ] && mv $S/world $S/world.keep-tagtest
for round in 1 2; do
  sh $T/srvctl.sh $S start; sh $T/srvctl.sh $S wait 'Done (' 900 || { sh $T/srvctl.sh $S stop; exit 1; }
  python3 - "$round" <<'PY'
import sys
sys.path.insert(0, '/tmp/claude-0/s/227496826151/scratchpad/maj/tools')
from con import Con
c = Con('/tmp/claude-0/s/227496826151/scratchpad/maj/srv')
r = sys.argv[1]
print('round', r, 'datapack list enabled:', [l for l in c.send('datapack list enabled', wait=3) if 'enabled' in l.lower()][:2])
print('round', r, 'locate tag:', c.send('locate structure #dreamcraft:formations', wait=60, until=r'(?i)nearest|could not|unknown|invalid|error|<--', timeout=120))
print('round', r, 'locate one:', c.send('locate structure formationsoverworld:well', wait=60, until=r'(?i)nearest|could not|unknown|invalid|error|<--', timeout=120))
PY
  sh $T/srvctl.sh $S stop
done
grep -n -i "dreamcraft" $S/server.out | head -5
rm -rf $S/world; [ -d $S/world.keep-tagtest ] && mv $S/world.keep-tagtest $S/world
