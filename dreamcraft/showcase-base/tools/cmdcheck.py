"""cmdcheck.py FILE…: check the block ids and states in setblock/fill commands of a function before a server run"""
import json,re,sys
B={}
for l in open('/tmp/claude-0/s/227496826151/scratchpad/base/blocks.jsonl'):
    o=json.loads(l); B[o['id']]=o['p']
I=set(json.load(open('/tmp/claude-0/s/227496826151/scratchpad/base/items.json'))); bad=0
for f in sys.argv[1:]:
    for n,l in enumerate(open(f),1):
        l=l.strip(); m=re.match(r'(?:setblock \S+ \S+ \S+|fill \S+ \S+ \S+ \S+ \S+ \S+) ([a-z0-9_.:/-]+)(?:\[([^\]]*)\])?',l)
        e=None
        if m:
            b=m[1] if ':' in m[1] else 'minecraft:'+m[1]
            if b not in B: e='unknown block '+b
            else:
                for q in (m[2] or '').split(','):
                    if q:
                        k,v=q.split('=')
                        if v not in B[b].get(k,()): e=f'{b}: {q}'
        for q in re.findall(r'id:"([^"]+)"',l):
            if q not in I and q not in B and ':' in q and 'inventory' not in l[:0]: e=e or 'unknown item '+q
        if e: bad+=1; print(f.split('/')[-1],n,e)
print('bad:',bad)
