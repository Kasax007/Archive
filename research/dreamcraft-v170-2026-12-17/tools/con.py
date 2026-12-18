"""con.py: drive a test server console (srvctl FIFO) and read its answers from server.out."""
import os, time, re, subprocess
class Con:
    def __init__(self, d):
        self.d = d; self.out = os.path.join(d, 'server.out'); self.pos = os.path.getsize(self.out)
    def send(self, cmd, wait=1.5, until=None, timeout=60):
        self.pos = os.path.getsize(self.out)
        with open(os.path.join(self.d, 'console.fifo'), 'w') as f: f.write(cmd + '\n')
        t0 = time.time(); lines = []
        while time.time() - t0 < (timeout if until else wait):
            time.sleep(0.3)
            with open(self.out, 'rb') as f:
                f.seek(self.pos); new = f.read().decode('utf-8', 'replace')
            lines = [l for l in new.splitlines() if l.strip()]
            if until and any(re.search(until, l) for l in lines): break
        return [re.sub(r'^\[[0-9:]+\] \[[^\]]+\]: ', '', l) for l in lines if not l.startswith('\tat ')]
