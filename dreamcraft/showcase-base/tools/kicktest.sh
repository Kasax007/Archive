#!/bin/sh
# kicktest.sh NAME on|off : client test of Quest Icons' chunk_refresh_kick with the 1.3.15 jar; puts everything back afterwards
SP=/tmp/claude-0/s/227496826151/scratchpad; R=$SP/rft/dctest/build/run/client; O=$R/config/questsicons/pack_options.json; Q=/home/user/Kasax_Quests_Items_Mod-1.19.2/build/libs/QuestIcons-1.3.15+26.3.jar
mkdir -p $SP/rft/hold; mv $R/mods/QuestIcons-1.3.14+26.3.jar $SP/rft/hold/ && cp "$Q" $R/mods/ && cp $O $SP/rft/hold/pack_options.json
python3 - "$O" "$2" <<'P'
import sys
s=open(sys.argv[1]).read(); a='"rftools_claims": true'; assert s.count(a)==1
open(sys.argv[1],'w').write(s.replace(a,a+',\n    "chunk_refresh_kick": '+('true' if sys.argv[2]=='on' else 'false')))
P
DC_TIMEOUT=900 sh $SP/rft/run.sh "$1" -Pscene=newmods -Pplan=$SP/rft/plans/${KICK:-kick}.json
rm -f $R/mods/QuestIcons-1.3.15+26.3.jar; mv $SP/rft/hold/QuestIcons-1.3.14+26.3.jar $R/mods/; cp $SP/rft/hold/pack_options.json $O
grep -h "CHECK\|RESULT\|Network Protocol\|Failed to handle packet\|lost connection\|exit " $SP/rft/out/$1.log | cut -c1-220 | tail -14
