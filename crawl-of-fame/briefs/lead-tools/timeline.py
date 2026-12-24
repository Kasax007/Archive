import re,sys,collections
rows=[]
for l in open(sys.argv[1],errors='replace'):
    m=re.match(r'\[(\d\d):(\d\d):(\d\d)\]',l)
    if m: rows.append((int(m[1])*3600+int(m[2])*60+int(m[3]),l.rstrip()[:200]))
ct=[(t,l) for t,l in rows if '[crawltest]' in l]
print('span',rows[-1][0]-rows[0][0],'s; first crawltest line after',ct[0][0]-rows[0][0],'s; crawltest lines',len(ct))
kinds=collections.Counter(); n=collections.Counter()
for i in range(len(ct)-1):
    m=re.search(r'\[crawltest\] \d+: (\w+)',ct[i][1]); k=m[1] if m else re.sub(r'.*\[crawltest\] ','(',ct[i][1])[:14]+')'
    kinds[k]+=ct[i+1][0]-ct[i][0]; n[k]+=1
for k,v in kinds.most_common(14): print('%5d s  %4d x  %s'%(v,n[k],k))
