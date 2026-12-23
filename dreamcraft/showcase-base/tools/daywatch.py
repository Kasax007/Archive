"""daywatch.py UNTIL(HH:MM UTC): quiet watch on the community server. Reads only (state, uptime, number of player files saved lately) every three
minutes and the GitHub issues every half hour. Ends at once when the server is not running or was restarted, or when somebody opens or answers an
issue; otherwise at UNTIL with one line. Prints no names."""
import sys, time, json, subprocess, datetime
sys.path.insert(0, '/tmp/claude-0/s/227496826151/scratchpad/p1/wt/tools'); import bisecthosting as bh
SID = 'cea4ac7f'; U = datetime.timezone.utc; now = lambda: datetime.datetime.now(U)
h, m = map(int, sys.argv[1].split(':')); end = now().replace(hour=h, minute=m, second=0, microsecond=0)
REPOS = ['modpack-development', 'kasax_quests_items_mod-1.19.2', 'kasax_raft_mod', 'archive', 'tamagotchi']


def res():
    a = json.loads(bh.call('GET', f'/servers/{SID}/resources')[1])['attributes']; r = a['resources']
    return a['current_state'], r['uptime'] / 3.6e6, r['memory_bytes'] / 2**30, r['cpu_absolute']


def players():
    n = 0
    for x in bh.ls(SID, '/world/players/data'):
        if x[0].endswith('.dat') and x[3] and (now() - datetime.datetime.fromisoformat(str(x[3])[:19] + '+00:00')).total_seconds() < 360: n += 1
    return n


def issues(since):
    out = []
    for r in REPOS:
        q = subprocess.run(['gh', 'api', f'repos/Kasax007/{r}/issues?state=all&since={since}&per_page=20', '--jq', '.[]|[.number,.updated_at,.title]|@tsv'], capture_output=True, text=True, timeout=60)
        out += [f'{r} #{l}' for l in q.stdout.splitlines() if l.strip()]
    return out


start = now(); since = start.strftime('%Y-%m-%dT%H:%M:%SZ'); up0 = None; bad = err = k = 0; most = 0; ram = []; cpu = []
print(start.strftime('%H:%M:%S'), 'watching until', end.strftime('%H:%M'), flush=True)
while now() < end:
    try:
        st, up, mem, c = res(); err = 0; ram.append(mem); cpu.append(c)
        if st != 'running':
            bad += 1; print(now().strftime('%H:%M:%S'), 'state', st, flush=True)
            if bad >= 3: print('ALARM: the server is not running'); sys.exit(1)
            time.sleep(40); continue
        bad = 0
        if up0 is not None and up < up0 - .02: print(now().strftime('%H:%M:%S'), f'ALARM: restarted, uptime now {up:.2f} h, before {up0:.2f} h'); sys.exit(1)
        up0 = up
        if k % 2 == 0: most = max(most, players())
        if k % 10 == 0:
            i = issues(since)
            if i: print(now().strftime('%H:%M:%S'), 'GITHUB:', *i, sep='\n'); sys.exit(2)
    except SystemExit: raise
    except Exception as e:
        err += 1; print(now().strftime('%H:%M:%S'), 'no answer', type(e).__name__, str(e)[:120], flush=True)
        if err >= 8: print('ALARM: no answer from the panel for a while'); sys.exit(1)
    k += 1; time.sleep(max(1, min(180, (end - now()).total_seconds())))
print(now().strftime('%H:%M:%S'), f'quiet: running the whole time, uptime {up0:.1f} h, at most {most} players, RAM {min(ram):.1f}-{max(ram):.1f} GB, CPU {min(cpu):.0f}-{max(cpu):.0f} %, no new GitHub issue')
