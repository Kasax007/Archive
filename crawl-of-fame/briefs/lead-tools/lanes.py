# one line per running lane agent: context, output, last text, last tool; then git state of the lanes
import json,glob,os,subprocess,time
J='/root/.claude/projects/-home-user/e2686f39-d632-56d3-aa9e-a2a2f832009c/subagents/workflows/'
R={'A':'wf_76b1c5d6-051','B':'wf_956c41a7-7ce','C':'wf_b694e9ca-e5f','D':'wf_76361c9d-31c','E':'wf_13ec618f-111','F':'wf_e30cb2cf-d79','G':'wf_a53cf3a9-605','H':'wf_2c1041b7-7de'}
try: R.update(json.load(open(os.path.dirname(os.path.abspath(__file__))+'/runs.json')))
except FileNotFoundError: pass
now=time.time()
for k,r in sorted(R.items()):
    d=J+r+'/'; res=0
    if os.path.exists(d+'journal.jsonl'): res=sum('"type":"result"' in l for l in open(d+'journal.jsonl'))
    for n in sorted(glob.glob(d+'agent-*.jsonl'),key=os.path.getmtime):
        age=now-os.path.getmtime(n)
        if age>1500: continue
        out=0;last=None;txt='';tool='';lab=''
        try: lab=json.load(open(n.replace('.jsonl','.meta.json'))).get('description','')
        except Exception: pass
        for l in open(n):
            try: j=json.loads(l)
            except Exception: continue
            m=j.get('message') or {}
            if not isinstance(m,dict): continue
            u=m.get('usage')
            if u: last=u; out+=u.get('output_tokens',0)
            if isinstance(m.get('content'),list) and j.get('type')=='assistant':
                for b in m['content']:
                    if b.get('type')=='text': txt=b['text']
                    if b.get('type')=='tool_use': tool=(b['input'].get('description') or b['input'].get('file_path') or b['name'])
        ctx=sum((last or {}).get(x,0) for x in('input_tokens','cache_read_input_tokens','cache_creation_input_tokens'))
        print('%s res=%d %s age=%ds ctx=%dk out=%dk | %s | TOOL %s'%(k,res,lab[:22],age,ctx/1000,out/1000,txt[-170:].replace('\n',' '),str(tool)[:80]))
def g(l,*a): return subprocess.run(['git','-C','/home/user/wt/'+l,*a],capture_output=True,text=True).stdout.strip()
subprocess.run(['git','-C','/home/user/dungeon-crawler-steve','fetch','-q','origin','claude/determined-edison-xwiksi'])
O='origin/claude/determined-edison-xwiksi'
print('origin',g('a','log','-1','--format=%h %cd %s','--date=format:%H:%M',O)[:110])
for l in 'abcdefgh':
    print(l,'ahead',g(l,'rev-list','--count',O+'..HEAD'),'behind',g(l,'rev-list','--count','HEAD..'+O),'dirty',len(g(l,'status','--short').split('\n')) if g(l,'status','--short') else 0,'|',g(l,'log','-1','--format=%h %cd %s','--date=format:%d.%m. %H:%M')[:95])
