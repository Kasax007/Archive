"""lf4path.py NAME [FROM TO] : the samples of one pet, design coordinates"""
import re,json,sys
B='/tmp/claude-0/s/227496826151/scratchpad/base/'; P=json.load(open(B+'private.json')); ox,oz=P['ox'],P['oz']; L=[]
for l in open(B+'out/lf4.log',errors='replace'):
    m=re.search(r'\[(\d\d:\d\d:\d\d)\].*?: (?:System chat: )?(.+?) has the following entity data: \[(-?[\d.E]+)d, (-?[\d.E]+)d, (-?[\d.E]+)d\]',l)
    if m and m[2]==sys.argv[1]: L.append((round(float(m[3])-ox),round(float(m[4])),round(float(m[5])-oz)))
a,b=(int(v) for v in sys.argv[2:4]) if len(sys.argv)>3 else (0,len(L)); out=[]
for q in L[a:b]:
    if not out or out[-1][0]!=q: out.append([q,1])
    else: out[-1][1]+=1
print(' '.join(f'{q[0]},{q[1]},{q[2]}'+(f'x{n}' if n>1 else '') for q,n in out))
