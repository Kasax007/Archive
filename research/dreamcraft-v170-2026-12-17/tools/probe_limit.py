"""probe_limit.py N... : does the session proxy accept an HTTPS POST that announces Content-Length N? Sends the headers
and 64 KB of zeros to the CurseForge API host (an endpoint that only reads), waits 3 s, and reports whether the
connection was reset. Nothing is uploaded to a project."""
import http.client, ssl, sys, time, os
ctx = ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt')
proxy = os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
ph, pp = proxy.split('://')[-1].rstrip('/').split(':')
for n in map(int, sys.argv[1:]):
    c = http.client.HTTPSConnection(ph, int(pp), context=ctx, timeout=20)
    c.set_tunnel('minecraft.curseforge.com', 443)
    try:
        c.putrequest('POST', '/api/game/versions')
        c.putheader('Content-Type', 'application/octet-stream')
        c.putheader('Content-Length', str(n))
        c.putheader('User-Agent', 'Kasax007-release/1.0')
        c.endheaders()
        for _ in range(4):
            c.send(b'\0' * 16384)
            time.sleep(0.5)
        time.sleep(1)
        c.send(b'\0' * 16384)
        print(n, round(n / 2**20, 1), 'MiB: accepted (no reset after 64 KB)')
    except Exception as e:
        print(n, round(n / 2**20, 1), 'MiB: ', type(e).__name__, str(e)[:80])
    finally:
        c.close()
