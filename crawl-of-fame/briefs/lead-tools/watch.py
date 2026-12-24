# watch.py calib <t0> <t1>          units used between two times (UTC, HH:MM:SS today)
# watch.py run <t0> <u0> <limit> <end> [units per window]: ends when the estimate reaches the limit or the time is up
import json,glob,sys,time,os,datetime
P='/root/.claude/projects/-home-user/e2686f39-d632-56d3-aa9e-a2a2f832009c'
D=datetime.datetime.now(datetime.timezone.utc).date()
def ts(s): return datetime.datetime.combine(D,datetime.time.fromisoformat(s),datetime.timezone.utc).timestamp()
def units(a,b):
    tot=0; by={}
    for p in glob.glob(P+'/subagents/**/agent-*.jsonl',recursive=True)+[P+'.jsonl']:
        if os.path.getmtime(p)<a: continue
        seen={}; size=os.path.getsize(p)
        with open(p,'rb') as f:
            if size>40e6: f.seek(size-40_000_000); f.readline()
            for l in f:
                if b'"usage"' not in l: continue
                try: j=json.loads(l)
                except Exception: continue
                m=j.get('message')
                if not isinstance(m,dict) or 'usage' not in m or 'timestamp' not in j: continue
                t=datetime.datetime.fromisoformat(j['timestamp'].replace('Z','+00:00')).timestamp()
                if a<t<=b: seen[m.get('id') or l[:80]]=m['usage']
        s=0
        for u in seen.values():
            c=u.get('cache_creation') or {}
            w=1.25*c.get('ephemeral_5m_input_tokens',0)+2*c.get('ephemeral_1h_input_tokens',0) if c else 1.25*u.get('cache_creation_input_tokens',0)
            s+=u.get('input_tokens',0)+0.1*u.get('cache_read_input_tokens',0)+w+5*u.get('output_tokens',0)
        if s: by[os.path.basename(p)[:14]]=round(s/1e6,2)
        tot+=s
    return tot,by
if sys.argv[1]=='calib':
    t,b=units(ts(sys.argv[2]),ts(sys.argv[3])); print('%.2fM'%(t/1e6),b)
else:
    t0,u0,lim,end=ts(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),ts(sys.argv[5]); W=float(sys.argv[6]) if len(sys.argv)>6 else 47.5
    while True:
        now=time.time(); t,b=units(t0,now); e=u0+t/1e6/W
        print(time.strftime('%H:%M:%S',time.gmtime(now)),'%.3f'%e,b,flush=True)
        if e>=lim or now>=end: break
        time.sleep(min(45,max(1,end-now)))
