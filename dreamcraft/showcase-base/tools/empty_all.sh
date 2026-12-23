#!/bin/bash
# empty_all.sh NPZ MIN : emptyareas.py for every district (start = a known walking place)
cd /tmp/claude-0/s/227496826151/scratchpad/base
run(){ timeout 100 bash lim.sh 1500 python3 emptyareas.py $NPZ live.pkl "$1" "$2" "$3" $MIN 2>&1 | grep -v "^   indoors" | cut -c1-150; }
NPZ=$1; MIN=${2:-12}
( run works "62,135,46" "15,112,-75,110,150,75"; run deep "60,119,14" "15,100,-75,110,132,75"; run citadel "60,166,-20" "20,155,-75,105,235,20" ) > out/ea1.txt &
( run tech "151,151,146" "130,144,110,245,185,215"; run harvest "56,147,128" "0,140,118,115,185,225"; run ember "189,143,19" "185,125,-35,262,190,50" ) > out/ea2.txt &
( run village "-98,173,-186" "-135,165,-240,-62,205,-160"; run villa "-140,173,-40" "-165,160,-70,-112,200,-25"; run sakura "-211,170,-15" "-262,160,-62,-180,215,25"; run hallow "-50,174,179" "-112,150,160,-40,205,222" ) > out/ea3.txt &
wait
( run end "187,201,-131" "170,180,-195,255,262,-105"; run cove "-127,67,-167" "-218,48,-218,-90,105,-110" ) > out/ea1b.txt &
( run wild "-185,195,178" "-215,180,40,-110,245,205"; run airship "-30,197,-150" "-70,185,-170,10,225,-125" ) > out/ea2b.txt &
( run winter "69,177,-149" "30,165,-235,120,205,-135"; run wizard "-48,188,72" "-75,175,55,-20,245,115" ) > out/ea3b.txt &
wait
cat out/ea1.txt out/ea2.txt out/ea3.txt out/ea1b.txt out/ea2b.txt out/ea3b.txt
