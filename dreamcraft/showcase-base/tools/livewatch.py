"""livewatch.py MINUTES [--empty]: watches the community server (reads only).  Ends with 1 when it is down or Neruina catches exceptions,
with 0 when nobody has been on for a minute (--empty) or when the time is over (3).  PRIVATE: prints counts only, no names."""
import re, sys, time
args = sys.argv[1:]; sys.argv = ['x']; sys.path.insert(0, '.')
import deploy
S = deploy.Live(); deploy.S = S; end = time.time() + 60 * float(args[0]); last = None; empty = 0; before = set(); on = set(); length = 0      # before: who was on when the log started anew (midnight)
while time.time() < end:
    try:
        st = S.state(); t = S.raw('/logs/latest.log').decode('utf-8', 'replace')
    except Exception as e:
        if 'Large' in str(e) or 'too many' in str(e):       # over 4 MiB: ask the game itself, seldom
            n = deploy.players(); deploy.log('log too large; players', n); empty = empty + 1 if n == 0 else 0
            if '--empty' in args and empty >= 2:
                deploy.log('EMPTY'); sys.exit(0)
            time.sleep(150); continue
        deploy.log('no answer:', str(e)[:90]); time.sleep(60); continue
    if len(t) < length:
        before = set() if 'Starting minecraft server' in t else set(on)      # a restart, or the new log at midnight
    length = len(t); on = set(before)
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
