"""upload_stream.py FILE PARENT_FILE_ID DISPLAY CHANGELOG [MIB_PER_S] : the CurseForge upload of weekly_upload.py, but the body is
streamed in 1 MB pieces and the progress is logged, so a reset shows after how many bytes it came."""
import http.client, json, os, ssl, sys, time, uuid
path, parent, display, chlog = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
rate = float(sys.argv[5]) if len(sys.argv) > 5 else 0   # MiB/s, 0 = as fast as possible
meta = {'changelog': open(chlog, encoding='utf-8').read(), 'changelogType': 'markdown', 'displayName': display,
        'releaseType': 'release', 'parentFileID': parent}
b = uuid.uuid4().hex
head = (f'--{b}\r\nContent-Disposition: form-data; name="metadata"\r\n\r\n{json.dumps(meta)}\r\n'
        f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="{os.path.basename(path)}"\r\n'
        f'Content-Type: application/zip\r\n\r\n').encode()
tail = f'\r\n--{b}--\r\n'.encode()
size = len(head) + os.path.getsize(path) + len(tail)
ctx = ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt')
ph, pp = (os.environ.get('HTTPS_PROXY') or os.environ['https_proxy']).split('://')[-1].rstrip('/').split(':')
c = http.client.HTTPSConnection(ph, int(pp), context=ctx, timeout=1800)
c.set_tunnel('minecraft.curseforge.com', 443)
c.putrequest('POST', '/api/projects/545167/upload-file')
c.putheader('Content-Type', f'multipart/form-data; boundary={b}')
c.putheader('Content-Length', str(size))
c.putheader('User-Agent', 'Kasax007-release/1.0')
c.endheaders()
sent, t0, last = 0, time.time(), 0
try:
    c.send(head); sent += len(head)
    with open(path, 'rb') as f:
        while True:
            piece = f.read(1 << 20)
            if not piece:
                break
            c.send(piece); sent += len(piece)
            if rate:
                ahead = sent / 2**20 / rate - (time.time() - t0)
                if ahead > 0: time.sleep(ahead)
            if sent - last >= 50 << 20:
                print(f'{time.time() - t0:6.1f} s  {sent / 2**20:7.1f} MiB', flush=True); last = sent
    c.send(tail); sent += len(tail)
    r = c.getresponse()
    print('response', r.status, r.read().decode()[:300])
except Exception as e:
    print(f'reset after {sent / 2**20:.1f} MiB of {size / 2**20:.1f} MiB, {time.time() - t0:.1f} s:', type(e).__name__, e)
    sys.exit(1)
