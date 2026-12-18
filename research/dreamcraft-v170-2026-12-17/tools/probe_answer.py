"""probe_answer.py FILE PARENT CHANGELOG [ANNOUNCED_SIZE...] : sends the real metadata part and the first 1 MiB of FILE
to CurseForge's upload endpoint with the announced Content-Length, waits 5 s and prints CurseForge's early answer
(for example "413 Payload Too Large"). The body always stays incomplete, so no file can be created."""
import http.client, json, os, select, ssl, sys, time, uuid

path, parent, chlog = sys.argv[1], int(sys.argv[2]), sys.argv[3]
meta = {'changelog': open(chlog, encoding='utf-8').read(), 'changelogType': 'markdown',
        'displayName': 'Dreamcraft 26.3 V1.7.0 Server Pack', 'releaseType': 'release', 'parentFileID': parent}
b = uuid.uuid4().hex
head = (f'--{b}\r\nContent-Disposition: form-data; name="metadata"\r\n\r\n{json.dumps(meta)}\r\n'
        f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="{os.path.basename(path)}"\r\n'
        f'Content-Type: application/zip\r\n\r\n').encode()
real = len(head) + os.path.getsize(path) + len(f'\r\n--{b}--\r\n')
ctx = ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt')
ph, pp = (os.environ.get('HTTPS_PROXY') or os.environ['https_proxy']).split('://')[-1].rstrip('/').split(':')


def probe(size):
    c = http.client.HTTPSConnection(ph, int(pp), context=ctx, timeout=30)
    c.set_tunnel('minecraft.curseforge.com', 443)
    try:
        c.putrequest('POST', '/api/projects/545167/upload-file')
        c.putheader('Content-Type', f'multipart/form-data; boundary={b}')
        c.putheader('Content-Length', str(size))
        c.putheader('User-Agent', 'Kasax007-release/1.0')
        c.endheaders()
        c.send(head)
        with open(path, 'rb') as f:
            c.send(f.read(1 << 20))
        time.sleep(5)
        r, _, _ = select.select([c.sock], [], [], 0)
        if not r:
            return 'no answer yet (size accepted so far)'
        return c.sock.recv(4000).decode('latin-1').split('\r\n')[0]
    except Exception as e:
        return f'{type(e).__name__}: {str(e)[:80]}'
    finally:
        c.close()


for n in ([int(x) for x in sys.argv[4:]] or [real]):
    print(n, f'({n / 2**20:.1f} MiB) ->', probe(n), flush=True)
