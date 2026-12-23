"""hm2.pics.py: second look at the furnished rooms - the four tree houses of the Wild Island, and whatever the first look made me change (local design coordinates)"""
import json,sys
T='''tree_ranger1 -163.4,222.7,68.6;-160.5,221.4,59
tree_ranger2 -170.4,222.7,60.4;-165.5,221.4,60
tree_ranger3 -168.4,222.9,69;-172.4,221.4,63
tree_ranger4 -162.4,222.8,60.6;-167,221.3,59.4
tree_herb1 -143.4,219.7,50.6;-138.6,218.8,49.2
tree_herb2 -138.4,219.7,55.4;-144.6,218.8,56.4
tree_herb3 -138.5,219.7,51.4;-144.5,219.2,48.6
tree_birds1 -140.3,225.9,84.4;-146,224.5,87.5
tree_birds2 -141.6,225.8,79.4;-139,224.6,85
tree_birds3 -147.6,225.9,80.4;-141,224.6,77.6
tree_nest1 -167.4,216.8,94.4;-174,215.4,95.6
tree_nest2 -172.4,216.8,94.6;-172.2,215.3,101
tree_nest3 -166.9,216.8,97.6;-169.6,215.4,101.4
tree_nest4 -172.6,216.9,98.6;-172.2,215.3,93
tree_out -128,231,66;-160,221,66
tree_out2 -156,226,46;-142,220,53
tree_night -167.4,216.8,94.4;-174,215.4,95.6;18000'''
L=[]
for q in T.split('\n')+[a for a in sys.argv[1:]]:
    n,c=q.split(' ',1); a,b,*t=c.split(';'); L.append([n,[float(v) for v in a.split(',')],[float(v) for v in b.split(',')],6,int(t[0]) if t else 5000])
L.sort(key=lambda e:e[4])
json.dump(L,open('/tmp/claude-0/s/227496826151/scratchpad/base/out/hm2.pics.json','w')); print(len(L),'pictures')
