"""run.py NAME SCRIPT [xmx]: one session of the test server (srv). Lines are console commands; @wait N, @until TIMEOUT REGEX,
@test CLASS [args] (runs /ma and waits for its END, up to 600 s), @inbox N (reads more lines from inbox/NAME for up to N s, until
@done), @mem (heap after GC and RSS), @restart (stop and start again), @world NAME, @mods on|off (the five new mods), @sh CMD.
Run it under the build lock. Whole run at most MA_MAX seconds (default 840)."""
import os, re, subprocess, sys, threading, time, shutil
G = os.path.abspath(os.environ.get('MA_BENCH', '.')) + '/'
name, script = sys.argv[1], open(sys.argv[2]).read().splitlines()
xmx = sys.argv[3] if len(sys.argv) > 3 else '3500M'
MAX = float(os.environ.get('MA_MAX', '840'))
T0 = time.time()
os.makedirs(G + 'out', exist_ok=True); os.makedirs(G + 'inbox', exist_ok=True)
log = open(G + f'out/{name}.log', 'w')
JAVA = '/opt/jdk25/jdk-25.0.5.1+2/bin/'
NEW = G + 'jars/'
env = {k: v for k, v in os.environ.items() if k not in ('JAVA_TOOL_OPTIONS', '_JAVA_OPTIONS')}
env['MALLOC_ARENA_MAX'] = '2'; env['PATH'] = JAVA + ':' + env['PATH']; env['JAVA_HOME'] = JAVA[:-5]
state = {'p': None, 'lines': [], 'cond': threading.Condition()}


def say(*a):
    print(f'[{time.time() - T0:5.0f}s]', *a, flush=True)


def left():
    return MAX - (time.time() - T0)


def mods(on):
    for f in os.listdir(NEW):
        d = G + 'srv/mods/' + f
        if on and not os.path.exists(d): os.link(NEW + f, d)
        if not on and os.path.exists(d): os.unlink(d)
    say('new mods', 'on' if on else 'off', len(os.listdir(G + 'srv/mods')))


def prop(k, v):
    p = G + 'srv/server.properties'
    s = open(p).read()
    s = re.sub(rf'(?m)^{re.escape(k)}=.*$', lambda m: f'{k}={v}', s)
    open(p, 'w').write(s)


def start():
    if not os.path.exists(G + 'srv/mods/matest.jar') or open(G + 'srv/mods/matest.jar', 'rb').read() != open(G + 'tools/matest.jar', 'rb').read():
        shutil.copyfile(G + 'tools/matest.jar', G + 'srv/mods/matest.jar.tmp'); os.replace(G + 'srv/mods/matest.jar.tmp', G + 'srv/mods/matest.jar')
    t = time.time()
    p = subprocess.Popen([JAVA + 'java', '-Xmx' + xmx, *os.environ.get('SRV_JAVA', '').split(), '-Dma.classes=' + G + 'tools/classes', '-jar', 'fabric-server-launch.jar', 'nogui'],
                         cwd=G + 'srv', stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors='replace', env=env)
    state['p'] = p; state['mark'] = len(state['lines'])
    lines, cond = state['lines'], state['cond']

    def reader():
        for line in p.stdout:
            with cond:
                lines.append(line.rstrip()); log.write(line); log.flush(); cond.notify_all()
        with cond:
            cond.notify_all()
    threading.Thread(target=reader, daemon=True).start()
    r = until(r'Done \([\d.]+s\)!', min(420, left()), state['mark'])
    if r < 0:
        say('server did not start'); print('\n'.join(l[:300] for l in lines[state['mark']:] if re.search('ERROR|FATAL|Errors in|Caused by', l))[-6000:], flush=True); kill()
        return rescue()
    say(f'started after {time.time() - t:.0f} s:', re.search(r'Done.*', lines[r]).group(0)[:60])
    state['mark'] = len(lines)


def rescue():
    """The server did not come up: 150 s for lines in inbox/NAME.rescue (@sh, @mods, @prop, then @retry or @done)."""
    path = G + 'inbox/' + name + '.rescue'; open(path, 'a').close(); pos = 0; end = time.time() + 150
    say('waiting for', path)
    while time.time() < end and left() > 150:
        s = open(path).read()
        while '\n' in s[pos:]:
            line, pos = s[pos:s.index('\n', pos)].strip(), s.index('\n', pos) + 1
            if line == '@done': sys.exit(1)
            if line == '@retry': open(path, 'w').close(); return start()
            if line: do(line)
        time.sleep(0.5)
    sys.exit(1)


def until(rx, timeout, start):
    end, i = time.time() + timeout, start
    lines, cond, p = state['lines'], state['cond'], state['p']
    with cond:
        while True:
            while i < len(lines):
                if re.search(rx, lines[i]): return i
                i += 1
            l = end - time.time()
            if l <= 0 or p.poll() is not None: return -1
            cond.wait(min(l, 1))


def kill():
    if state['p'] and state['p'].poll() is None: state['p'].kill()


def stop():
    p = state['p']
    if p is None or p.poll() is not None:
        say('server is not running, exit', p.returncode if p else None); return
    try:
        p.stdin.write('stop\n'); p.stdin.flush(); p.wait(120)
    except (subprocess.TimeoutExpired, BrokenPipeError):
        p.kill(); say('killed')
    say('stopped, exit', p.returncode)


def mem():
    pid = state['p'].pid
    subprocess.run([JAVA + 'jcmd', '-J-Xmx64m', str(pid), 'GC.run'], capture_output=True, env=env); time.sleep(2)
    h = subprocess.run([JAVA + 'jcmd', '-J-Xmx64m', str(pid), 'GC.heap_info'], capture_output=True, text=True, env=env).stdout
    rss = re.search(r'VmRSS:\s+(\d+)', open(f'/proc/{pid}/status').read()).group(1)
    say('MEM rss', int(rss) // 1024, 'MB; heap', ' '.join(h.split())[:300])


def do(c):
    c = c.strip()
    if not c or c.startswith('#'): return True
    if left() < 20:
        say('time is up'); return False
    if c.startswith('@wait'):
        time.sleep(min(float(c.split()[1]), max(0, left() - 20))); return True
    if c.startswith('@until'):
        _, to, rx = c.split(' ', 2)
        r = until(rx, min(float(to), left() - 15), state['mark'])
        say(('ok ' if r >= 0 else 'TIMEOUT ') + rx, state['lines'][r][:300] if r >= 0 else ''); return True
    if c.startswith('@test'):
        a = c.split(' ', 1)[1]
        m = len(state['lines'])
        send('ma ' + a)
        r = until(r'\[ma\] END ' + re.escape(a.split()[0]) + ' ', min(600, left() - 15), m)
        for l in state['lines'][m:]:
            if '[ma]' in l and ('PASS' in l or 'FAIL' in l or 'INFO' in l or 'ERROR' in l or 'END' in l): print('   ', l.split('[ma] ', 1)[1][:700], flush=True)
        if r < 0 and state['p'].poll() is not None:
            time.sleep(1)
            say('SERVER DIED in test', a, 'exit', state['p'].returncode)
            w = [l for l in state['lines'][m:] if re.search('ERROR|FATAL|Exception|Caused by|\\tat ', l)]
            i = next((k for k, l in enumerate(w) if 'unexpected exception' in l), max(0, len(w) - 25))
            print('\n'.join(l[:260] for l in w[i:i + 25]), flush=True)
            state['died'] = state.get('died', 0) + 1
            if state['died'] <= 3 and left() > 160: start()
            return True
        if r < 0: say('TIMEOUT test', a)
        return True
    if c.startswith('@inbox'):
        end = time.time() + float(c.split()[1]); path = G + 'inbox/' + name; pos = 0
        say('inbox open'); open(path, 'a').close()
        while time.time() < end and left() > 25:
            s = open(path).read()
            while '\n' in s[pos:]:
                line, pos = s[pos:s.index('\n', pos)], s.index('\n', pos) + 1
                if line.strip() == '@done': return True
                if not do(line): return False
                end = max(end, time.time() + 30)
            if state['p'].poll() is not None and time.time() > end - 1: say('server ended, exit', state['p'].returncode); return False
            time.sleep(0.5)
        return True
    if c.startswith('@mem'): mem(); return True
    if c.startswith('@restart'): stop(); start(); return True
    if c.startswith('@stop'): stop(); return True
    if c.startswith('@start'): start(); return True
    if c.startswith('@world'): prop('level-name', c.split()[1]); return True
    if c.startswith('@prop'): prop(*c.split(' ', 1)[1].split('=', 1)); return True
    if c.startswith('@mods'): mods(c.split()[1] == 'on'); return True
    if c.startswith('@sh '):
        r = subprocess.run(c[4:], shell=True, capture_output=True, text=True, timeout=120); say(c[:80]); print((r.stdout + r.stderr)[-1500:], flush=True); return True
    state['mark'] = len(state['lines']); send(c); time.sleep(0.15); return True


def send(c):
    p = state['p']
    try:
        p.stdin.write(c + '\n'); p.stdin.flush()
    except BrokenPipeError:
        say('server is gone')


say('lock taken', name)
try:
    # leading @world/@mods/@prop/@sh lines come before the first start
    while script and (not script[0].strip() or script[0].startswith(('#', '@world', '@mods', '@prop', '@sh'))):
        do(script.pop(0))
    start()
    for c in script:
        if not do(c): break
finally:
    stop()
say('done')
