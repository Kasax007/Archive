#!/bin/bash
# px.sh sp | s1 | s2 | restore : the in-game tests of the present (not for any repository before Christmas).
# Works on the test client/server only: today's date goes into a test copy of the options, "restore" puts the overlay's file back.
SP=/tmp/claude-0/s/227496826151/scratchpad; CL=$SP/rft/dctest/build/run/client/config/questsicons; SV=$SP/srv/config/questsicons; OV=$SP/ovl181/config/questsicons/pack_options.json
put() { cp --remove-destination "$1" $CL/pack_options.json; cp --remove-destination "$1" $SV/pack_options.json; }
today() { python3 $SP/xmas/present.py WRITE --out $SP/xmas/today.json --from 12-23 --to 12-23 && put $SP/xmas/today.json; }
case $1 in
sp) today || exit 1; cd $SP/rft
    # a second present that only exists when the world is opened again: the log says when the first session is nearly over
    python3 $SP/xmas/second.py $SP/xmas/today.json $SP/xmas/today2.json; rm -f $SP/rft/out/px_sp.log
    (for i in $(seq 700); do sleep 1; grep -q "MOD present last" $SP/rft/out/px_sp.log 2>/dev/null && { cp --remove-destination $SP/xmas/today2.json $CL/pack_options.json; echo "second options in place"; break; }; done) &
    DC_TIMEOUT=1500 bash run.sh px_sp -Pscene=newmods -Pplan=$SP/rft/plans/px_sp.json; r=$?;;
s1) today || exit 1; cd $SP/base; sed -i 's/^level-name=.*/level-name=wp/' $SP/srv/server.properties
    # the server's clock: midnight of the first day comes MIN minutes from now
    Z=$(python3 -c "
import datetime,sys
t=datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(minutes=int(sys.argv[1])); m=t.hour*60+t.minute
print('GMT-%02d:%02d'%(m//60,m%60))" ${2:-9}); echo "time zone $Z"
    SRV_JAVA="-Duser.timezone=$Z" DC_TIMEOUT=1700 bash duo.sh px_s1; r=$?;;
s2) today || exit 1; cd $SP/base; sed -i 's/^level-name=.*/level-name=wp/' $SP/srv/server.properties; DC_TIMEOUT=900 bash duo.sh px_s2; r=$?;;
restore) r=0;;
*) echo "sp|s1 [minutes]|s2|restore"; exit 2;;
esac
put $OV; sed -i 's/^level-name=.*/level-name=w11/' $SP/srv/server.properties; cmp $OV $CL/pack_options.json && cmp $OV $SV/pack_options.json && grep level-name $SP/srv/server.properties
exit $r
