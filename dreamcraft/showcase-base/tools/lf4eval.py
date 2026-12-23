"""lf4eval.py : where the pets of the hall were over the time (design coordinates), from out/lf4.log"""
import re,json,collections,math
B='/tmp/claude-0/s/227496826151/scratchpad/base/'; P=json.load(open(B+'private.json')); ox,oz=P['ox'],P['oz']; T=collections.defaultdict(list); marks=[]
for l in open(B+'out/lf4.log',errors='replace'):
    m=re.search(r'\[(\d\d:\d\d:\d\d)\].*?: (?:System chat: )?(.+?) has the following entity data: \[(-?[\d.E]+)d, (-?[\d.E]+)d, (-?[\d.E]+)d\]',l)
    if m: T[m[2]].append((m[1],float(m[3])-ox,float(m[4]),float(m[5])-oz))
    elif 'Sprint completed' in l or 'DAY' in l: marks.append(l.strip()[:120])
print(*marks,sep='\n')
for n in sorted(T):
    L=T[n]; far=max(math.hypot(x+196,z-165) for _,x,y,z in L); low=next((i for i,q in enumerate(L) if q[2]<190),None)
    print(f'{n:16s} samples {len(L):4d} farthest from the middle of the hall {far:5.1f}  y {min(q[2] for q in L):.0f}..{max(q[2] for q in L):.0f}  last {tuple(round(v) for v in L[-1][1:])}'+('' if low is None else '  LEFT: '+' > '.join(str(tuple(round(v) for v in q[1:])) for q in L[max(0,low-6):low+2])))
