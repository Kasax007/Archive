# lanes.py: every lane's running agents (label, age of the last entry, context, output so far) and its git state
import json,glob,os,time,subprocess
J='/root/.claude/projects/-home-user/e2686f39-d632-56d3-aa9e-a2a2f832009c/subagents/workflows/'
R=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/runs.json')); now=time.time()
sh=lambda c: subprocess.run(c,shell=True,capture_output=True,text=True).stdout.strip()
print(time.strftime('%H:%M:%S',time.gmtime()))
for lane,run in sorted(R.items()):
    started,done={},set(); order=[]
    try: L=[json.loads(l) for l in open(J+run+'/journal.jsonl')]
    except Exception: L=[]
    for e in L:
        if e.get('type')=='started': started[e['agentId']]=(e.get('label') or '','')
        elif e.get('type')=='result': done.add(e.get('agentId'))
    live=[a for a in started if a not in done]; w='/home/user/wt/'+lane.lower()
    g=sh(f"git -C {w} rev-list --left-right --count origin/claude/determined-edison-xwiksi...HEAD").split() or ['?','?']
    print(f"{lane} results {len(done)} | git ahead {g[1]} behind {g[0]} dirty {sh(f'git -C {w} status --short | wc -l')} | {sh(f'git -C {w} log -1 --format=%h\\ %cd\\ %s --date=format:%H:%M')[:90]}")
    for a in live[-3:]:
        p=J+run+'/agent-'+a+'.jsonl'
        if not os.path.exists(p): continue
        ctx=out=calls=0; txt=''
        for l in open(p):
            try: j=json.loads(l)
            except Exception: continue
            m=j.get('message') or {}
            u=m.get('usage') if isinstance(m,dict) else None
            if u: ctx=u.get('input_tokens',0)+u.get('cache_read_input_tokens',0)+u.get('cache_creation_input_tokens',0); out+=u.get('output_tokens',0)
            if j.get('type')=='assistant' and isinstance(m.get('content'),list):
                for b in m['content']:
                    if b.get('type')=='text' and b['text'].strip(): txt=b['text'].strip().replace('\n',' ')
                    calls+=b.get('type')=='tool_use'
        print(f"    {started[a][0]:32.32} age {now-os.path.getmtime(p):4.0f}s ctx {ctx//1000}k out {out//1000}k calls {calls} | {txt[:110]}")
