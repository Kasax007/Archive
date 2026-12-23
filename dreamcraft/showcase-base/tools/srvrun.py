"""srvrun.py NAME SCRIPT [xmx]: one session of the local test server ($SP/srv). SCRIPT lines are console commands;
@wait N = seconds, @until TIMEOUT REGEX = wait for a log line after the last command, @sh COMMAND = a shell command. The output goes to
$SP/base/out/NAME.log. Run it under the build lock. SRV_JAVA = more java options (for example another time zone)."""
import os, re, subprocess, sys, threading, time
SP = '/tmp/claude-0/s/227496826151/scratchpad/'
name, script = sys.argv[1], open(sys.argv[2]).read().splitlines()
xmx = sys.argv[3] if len(sys.argv) > 3 else '5G'
os.makedirs(SP + 'base/out', exist_ok=True)
log = open(SP + f'base/out/{name}.log', 'w')
p = subprocess.Popen(['/opt/jdk25/jdk-25.0.5.1+2/bin/java', '-Xmx' + xmx, *os.environ.get('SRV_JAVA', '').split(), '-jar', 'fabric-server-launch.jar', 'nogui', *os.environ.get('SRV_ARGS', '').split()],
                     cwd=SP + os.environ.get('DCSRV', 'srv'), stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors='replace')
lines, cond = [], threading.Condition()


def reader():
    for line in p.stdout:
        with cond:
            lines.append(line.rstrip())
            log.write(line)
            log.flush()
            cond.notify_all()
    with cond:
        cond.notify_all()


threading.Thread(target=reader, daemon=True).start()


def until(rx, timeout, start):
    end, i = time.time() + timeout, start
    with cond:
        while True:
            while i < len(lines):
                if re.search(rx, lines[i]):
                    return i
                i += 1
            left = end - time.time()
            if left <= 0 or p.poll() is not None:
                return -1
            cond.wait(min(left, 1))


t0 = time.time()
if until(r'Done \([\d.]+s\)!', 420, 0) < 0:
    print('server did not start\n' + '\n'.join(lines[-30:]))
    p.kill()
    sys.exit(1)
print(f'started after {time.time() - t0:.0f} s', flush=True)
mark = len(lines)
for c in script:
    c = c.strip()
    if not c or c.startswith('#'):
        continue
    if c.startswith('@wait'):
        time.sleep(float(c.split()[1]))
        continue
    if c.startswith('@until'):
        _, to, rx = c.split(' ', 2)
        r = until(rx, float(to), mark)
        print(('ok ' if r >= 0 else 'TIMEOUT ') + rx, f'{time.time() - t0:.0f}s', flush=True)
        continue
    if c.startswith('@sh '):
        print(c[:60], subprocess.run(c[4:], shell=True, capture_output=True, text=True, timeout=120).stdout[-600:], flush=True)
        continue
    mark = len(lines)
    p.stdin.write(c + '\n')
    p.stdin.flush()
    time.sleep(0.15)
p.stdin.write('stop\n')
p.stdin.flush()
try:
    p.wait(120)
except subprocess.TimeoutExpired:
    p.kill()
    print('killed')
print(f'done after {time.time() - t0:.0f} s, exit', p.returncode)
