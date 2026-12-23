"""biglog.py: the community server's log also when it is over the panel's reading limit (4 MiB): packed by the panel, read, removed again."""
import io, tarfile, time
import deploy


def text(S):
    t = S.ls('/logs').get('latest.log')
    if not t:
        return ''
    if t[1] < (4 << 20) - 40000:
        return S.raw('/logs/latest.log').decode('utf-8', 'replace')
    before = set(S.ls('/logs'))
    S.bh.call('POST', f'/servers/{deploy.SID}/files/compress', {'root': '/logs', 'files': ['latest.log']})
    last = -1; name = None
    for _ in range(20):
        new = [(n, v[1]) for n, v in S.ls('/logs').items() if v[0] and n.startswith('archive-') and n not in before]
        if new and new[0][1] == last and last > 0:
            name = new[0][0]; break
        last = new[0][1] if new else -1
        time.sleep(2)
    if not name:
        raise RuntimeError('the log could not be packed')
    try:
        b = S.raw('/logs/' + name)
    finally:
        S.delete('/logs', [name])
    with tarfile.open(fileobj=io.BytesIO(b)) as z:
        return z.extractfile(next(m for m in z.getmembers() if m.name.endswith('latest.log'))).read().decode('utf-8', 'replace')


if __name__ == '__main__':
    S = deploy.Live(); deploy.S = S; a = time.time(); x = text(S)
    print('log', round(len(x) / 2**20, 2), 'MiB read in', round(time.time() - a, 1), 's; archives left behind:', [n for n in S.ls('/logs') if n.startswith('archive-')])
