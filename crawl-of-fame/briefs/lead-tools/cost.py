# usage per lane agent (and the lead) in the last N minutes, in units of one input token (cache read 0.1, write 1.25/2, output 5)
import json,glob,sys,time,os,datetime
N=float(sys.argv[1]) if len(sys.argv)>1 else 25
P='/root/.claude/projects/-home-user/e2686f39-d632-56d3-aa9e-a2a2f832009c'
R={'wf_76b1c5d6-051':'A','wf_956c41a7-7ce':'B','wf_b694e9ca-e5f':'C','wf_76361c9d-31c':'D','wf_13ec618f-111':'E','wf_e30cb2cf-d79':'F','wf_a53cf3a9-605':'G','wf_2c1041b7-7de':'H'}
now=time.time(); rows=[]
def scan(p,name):
    seen={}
    size=os.path.getsize(p)
    with open(p,'rb') as f:
        if size>40e6: f.seek(size-40_000_000); f.readline()
        for l in f:
            try: j=json.loads(l)
            except Exception: continue
            m=j.get('message')
            if not isinstance(m,dict) or 'usage' not in m or 'timestamp' not in j: continue
            t=datetime.datetime.fromisoformat(j['timestamp'].replace('Z','+00:00')).timestamp()
            if now-t>N*60: continue
            seen[m.get('id') or l[:80]]=m['usage']
    r=w=o=i=0
    for u in seen.values():
        r+=u.get('cache_read_input_tokens',0); i+=u.get('input_tokens',0); o+=u.get('output_tokens',0)
        c=u.get('cache_creation') or {}
        w+=1.25*c.get('ephemeral_5m_input_tokens',0)+2*c.get('ephemeral_1h_input_tokens',0) if c else 1.25*u.get('cache_creation_input_tokens',0)
    if seen: rows.append((i+0.1*r+w+5*o,name,len(seen),r,w,o))
for d,n in R.items():
    for p in glob.glob(P+'/subagents/workflows/'+d+'/agent-*.jsonl'):
        if now-os.path.getmtime(p)<N*60: scan(p,n+' '+json.load(open(p.replace('.jsonl','.meta.json'))).get('description','')[:20])
scan(P+'.jsonl','LEAD')
tot=sum(x[0] for x in rows)
for c,n,k,r,w,o in sorted(rows,reverse=True): print('%-24s %5.1f%%  calls %3d  read %6.2fM (%.2f)  write %.2fM  out %4dk (%.2f)'%(n,100*c/tot,k,r/1e6,r/1e7,w/1e6,o/1e3,5*o/1e6))
print('total %.2fM units in %.0f min'%(tot/1e6,N))
