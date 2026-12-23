#!/bin/sh
# qi15test.sh on|off : server test of Quest Icons 1.3.15 (Tech Reborn recipe lookup, QuarryPlus energy) with the old QuarryPlus value; puts everything back
SP=/tmp/claude-0/s/227496826151/scratchpad; S=$SP/srv; O=$S/config/questsicons/pack_options.json; Q=/home/user/Kasax_Quests_Items_Mod-1.19.2/build/libs/QuestIcons-1.3.15+26.3.jar; H=$SP/base/hold; mkdir -p $H; cd $SP/base
exec 9>$SP/ref/build.lock; flock 9
mv $S/mods/QuestIcons-1.3.14+26.3.jar $H/ && cp "$Q" $S/mods/; cp $O $H/pack_options.json; cp $S/config/quarryplus.toml $H/
sed -i 's/^rebornEnergyConversionCoefficient = .*/rebornEnergyConversionCoefficient = 0.0625/' $S/config/quarryplus.toml
python3 - "$O" "$1" <<'P'
import sys
s=open(sys.argv[1]).read(); a='"rftools_claims": true'; assert s.count(a)==1; v='true' if sys.argv[2]=='on' else 'false'
open(sys.argv[1],'w').write(s.replace(a,a+f',\n    "techreborn_recipe_lookup": {v},\n    "quarryplus_energy_overflow": {v}'))
P
python3 srvrun.py qi15$1 proto/qi15$1.txt 5G > out/qi15$1.out 2>&1 9>&-
rm -f $S/mods/QuestIcons-1.3.15+26.3.jar; mv $H/QuestIcons-1.3.14+26.3.jar $S/mods/; cp $H/pack_options.json $O; cp $H/quarryplus.toml $S/config/
tail -2 out/qi15$1.out; grep -n "Average time per tick\|following block data\|TESSERACTS\|Neruina caught\|Too Many\|There are 0\|questsicons.*fix\|pack fix" out/qi15$1.log | cut -c1-260 | tail -24
