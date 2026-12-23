"""ctxshow.py REGEX : clusters of empty containers of these kinds with their surroundings"""
import json,re,sys,collections
b='/tmp/claude-0/s/227496826151/scratchpad/base/'; O=[o for o in json.load(open(b+'out/ctx.json')) if re.search(sys.argv[1],o['k'])]
left=list(range(len(O))); C=[]
while left:
    q=[left.pop(0)]; i=0
    while i<len(q):
        a=O[q[i]]['p']; near=[k for k in left if abs(O[k]['p'][0]-a[0])<=4 and abs(O[k]['p'][2]-a[2])<=4 and abs(O[k]['p'][1]-a[1])<=2]
        for k in near: left.remove(k); q.append(k)
        i+=1
    C.append(q)
for q in sorted(C,key=lambda q:O[q[0]]['z']):
    c=collections.Counter()
    for k in q:
        for n,m in O[k]['c'].items(): c[n.split(':')[-1]]=max(c[n.split(':')[-1]],m)
    kinds=collections.Counter(O[k]['k'].split(':')[-1] for k in q)
    for w in kinds: c.pop(w,None)
    print(O[q[0]]['z'],O[q[0]]['p'],' '.join(f'{a}×{m}' for a,m in kinds.items()),'|',' '.join(n for n,m in c.most_common(13)))
print(len(C),'groups')
