#!/bin/bash
# rehearse4.sh NAME : tonight's three additions on the test server with the same tool and packs as on the live server; nobody is on, two planned cells have been changed by "somebody" (they must be kept)
SP=/tmp/claude-0/s/227496826151/scratchpad; cd $SP/base; G="python3 golive181.py --local"; export OPENBLAS_NUM_THREADS=2; N=$1
i=0; until grep -q "READY FOR REHEARSAL" out/$N.log 2>/dev/null; do sleep 2; i=$((i+1)); [ $i -gt 240 ] && { echo "server not ready"; exit 1; }; done
$G probe; echo "probe: exit $?"
python3 guardtest.py set
sleep 65    # nobody is on: the server pauses now
$G place bounce life home; echo "place: exit $? (1 is right here: home keeps the two changed cells)"
python3 guardtest.py back; sleep 2
$G place home; echo "second time: exit $? (0 = everything stands)"
$G clean bounce life home; echo "clean: exit $?"
python3 - <<'P'
import sys; sys.argv=['x','--local']; sys.path.insert(0,'.')
import deploy; deploy.Local().cmd('say REHEARSAL OVER')
P
