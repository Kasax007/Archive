"""logscan.py [MINUTES]: warnings and errors in the community server's log of the last minutes, counted by kind (reads only, numbers and names masked)"""
import collections, re, sys, datetime
mins=float(sys.argv[1]) if len(sys.argv)>1 else 15; sys.argv=['x']; import deploy, biglog
S=deploy.Live(); deploy.S=S; t=biglog.text(S); L=t.split('\n')
def sec(l):
    m=re.match(r'\[(\d\d):(\d\d):(\d\d)\]',l); return int(m[1])*3600+int(m[2])*60+int(m[3]) if m else None
last=next(sec(l) for l in reversed(L) if sec(l) is not None); C=collections.Counter(); n=0; j=0
for l in L:
    s=sec(l)
    if s is None or s<last-60*mins: continue
    n+=1
    if ' left the game' in l or ' joined the game' in l or 'lost connection' in l: j+=1; C['~ '+('left' if 'left the' in l else 'joined' if 'joined the' in l else 'lost connection: '+l.split('lost connection:')[-1].strip()[:40])]+=1
    if re.search(r'/(WARN|ERROR|FATAL)\]',l): C[re.sub(r'\b\S*\d\S*\b','#',re.sub(r'^\[[^\]]*\] ','',l))[:170]]+=1
print('lines',n,'of the last',mins,'minutes | log',round(len(t)/2**20,2),'MiB | Neruina caught:',t.count('Neruina caught an exception'))
for k,v in C.most_common(24): print(v,k)
