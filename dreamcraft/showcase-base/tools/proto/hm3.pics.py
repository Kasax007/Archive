"""hm3.pics.py: the four round cellars below the towers of the Citadel (local design coordinates)"""
import json,sys
T='''cellar_a 80.2,142.8,-9.8;87,141.8,-2.5
cellar_b 82.5,142.8,-3.5;87,141.6,-9.5
cellar_c 82,142.8,-8.5;86,142,-1.5
game_a 39.8,142.8,-50.2;33,142.2,-57.5
game_chess 36.6,143.3,-56.3;35.5,142.1,-57.5
game_c 33.5,142.8,-55.6;40,142,-56.5
game_d 36.6,142.8,-53.2;32.5,141.8,-50.8
crystal_a 80.2,142.8,-50.2;87,142,-57
crystal_b 87,143,-51.2;80.5,142,-57
exped_a 39.8,142.8,-9.8;33,141.9,-3
exped_b 34.6,142.8,-7.6;38,142.2,-2.5
exped_c 38.4,142.8,-6.2;32,142,-5
exped_d 37,142.8,-4;32.8,141.5,-9'''
L=[]
for q in T.split('\n')+[a for a in sys.argv[1:]]:
    n,c=q.split(' ',1); a,b,*t=c.split(';'); L.append([n,[float(v) for v in a.split(',')],[float(v) for v in b.split(',')],6,int(t[0]) if t else 5000])
L.sort(key=lambda e:e[4])
json.dump(L,open('/tmp/claude-0/s/227496826151/scratchpad/base/out/hm3.pics.json','w')); print(len(L),'pictures')
