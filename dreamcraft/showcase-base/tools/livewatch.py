"""livewatch.py MINUTES [--empty]: watches the community server (reads only).  Ends with 1 when it is down or Neruina catches exceptions,
with 0 when nobody has been on for a minute (--empty) or when the time is over (3).  PRIVATE: prints counts only, no names."""
import re, sys, time
args = sys.argv[1:]; sys.argv = ['x']; sys.path.insert(0, '.')
import deploy
S = deploy.Live(); deploy.S = S; end = time.time() + 60 * float(args[0]); last = None; empty = 0; seen = 0
while time.time() < end:
    try:
        st = S.state(); t = S.raw('/logs/latest.log').decode('utf-8', 'replace')
    except Exception as e:
        deploy.log('no answer:', str(e)[:90]); time.sleep(60); continue
    on = set()
    for l in t.split('\n'):
        m = re.search(r'(?:System chat: |INFO\]: )(\S+) (joined|left) the game', l)
        if m:
            (on.add if m[2] == 'joined' else on.discard)(m[1])
    ex = t.count('Neruina caught an exception'); now = (st, len(on), ex)
    if now != last:
        deploy.log(st, '| players', len(on), '| exceptions', ex, '| joined so far', len(re.findall('joined the game', t)), '| log', round(len(t) / 2**20, 2), 'MiB'); last = now
    if st == 'offline' or ex:
        deploy.log('PROBLEM'); sys.exit(1)
    empty = empty + 1 if not on and st == 'running' else 0
    if '--empty' in args and empty >= 2:
        deploy.log('EMPTY'); sys.exit(0)
    time.sleep(40)
sys.exit(3)
