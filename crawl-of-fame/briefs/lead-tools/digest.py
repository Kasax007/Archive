# digest.py <agent.jsonl> <out.md> [n]: the last n steps of a stopped agent (texts, commands, start and end of the results) for its successor
import json,sys,re
src,out,n=sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 40
rows=[]
def cut(s,a,b): s=s.strip(); return s if len(s)<=a+b+20 else s[:a]+' [...] '+s[-b:]
for l in open(src):
    try: e=json.loads(l)
    except Exception: continue
    m=e.get('message') or {}; c=m.get('content'); ts=(e.get('timestamp') or '')[11:16]
    if not isinstance(c,list): continue
    for b in c:
        if b.get('type')=='text' and e['type']=='assistant' and b['text'].strip(): rows.append(ts+' SAID '+cut(b['text'],900,300))
        elif b.get('type')=='tool_use':
            i=b['input']; rows.append(ts+' DID '+b['name']+': '+cut(str(i.get('command') or i.get('file_path') or json.dumps(i)),420,160))
        elif b.get('type')=='tool_result':
            r=b.get('content'); r=r if isinstance(r,str) else ' '.join(x.get('text','(picture)') for x in r or [] if isinstance(x,dict))
            if r.strip(): rows.append('      GOT '+cut(r,260,340))
open(out,'w').write('# The last steps of the engineer before you (newest last)\n\n'+'\n'.join(rows[-n:])+'\n')
print(out,len(rows),'steps, kept',min(n,len(rows)),'size',len('\n'.join(rows[-n:])))
