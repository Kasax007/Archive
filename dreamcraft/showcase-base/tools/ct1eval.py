import re,json,collections
b='/tmp/claude-0/s/227496826151/scratchpad/base/'; K=json.load(open(b+'out/ct1.kinds.json')); cur=None; R=collections.OrderedDict()
for l in (l for f in('ct1','ct1b') for l in open(b+f'out/{f}.log',errors='replace')):
    m=re.search(r'\[Server\] KIND (\S+)',l)
    if m: cur=m[1]; R[cur]=dict(slots=[],data='',err=set()); continue
    if '[Server] TRY ' in l or 'ALL KINDS ASKED' in l: cur=None
    if not cur: continue
    m=re.search(r'Replaced a slot at .*? with \[?(\d+)?',l)
    if 'Replaced 1 slot' in l: R[cur]['slots'].append(1); continue
    if 'is not a container' in l: R[cur]['err'].add('no container'); continue
    if 'has the following block data' in l: R[cur]['data']=l.split('block data: ',1)[1].strip()
    if 'is not a block entity' in l: R[cur]['err'].add('no BE')
P=[0,1,2,4,5,8,14,17,26,53]
for k,r in R.items():
    n=len(r['slots']); r['n']=n
    if n==0 and not r['data']: continue
    print(k,'×%d'%len(K[k]),'slots≥%s'%(P[n-1]+1 if n else 0),'' if n else 'NOT A CONTAINER',re.sub(r'-?\d{4,}','N',r['data'])[:170])
json.dump({k:dict(n=P[r['n']-1]+1 if r['n'] else 0,data=r['data']) for k,r in R.items()},open(b+'out/ct1.res.json','w'))
print(len(R),'kinds;',sum(r['n']>0 for r in R.values()),'containers with',sum(len(K[k]) for k,r in R.items() if r['n']),'blocks')
