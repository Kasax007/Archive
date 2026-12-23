"""keepup.py [n]: 'Can't keep up' lines per log file of the community server (time behind), newest files first; numbers only"""
import sys, re, gzip, collections
n=int(sys.argv[1]) if len(sys.argv)>1 else 6; sys.argv=['x']; sys.path.insert(0,'/tmp/claude-0/s/227496826151/scratchpad/base'); import deploy
S=deploy.S=deploy.Live(); L=S.ls('/logs'); F=[f for f in sorted(L) if re.match(r'\d{4}-\d\d-\d\d-\d+\.log\.gz',f)][-n:]+['latest.log']
for f in F:
    if L[f][1]>4e6: print(f,'too big to read',L[f][1]); continue
    b=S.raw('/logs/'+f); t=(gzip.decompress(b) if f.endswith('.gz') else b).decode('utf-8','replace'); q=[(l[1:9],int(m[1])) for l in t.split('\n') for m in [re.search(r"Can't keep up!.*?Running (\d+)ms",l)] if m]
    a=re.search(r'\[(\d\d:\d\d:\d\d)\]',t); e=re.findall(r'\n\[(\d\d:\d\d:\d\d)\]',t); print(f,a and a[1],'-',e[-1] if e else '','| lines',len(q),'| over 2 s:',sum(v>=2000 for _,v in q),'| over 5 s:',sum(v>=5000 for _,v in q),'| last',q[-6:])
