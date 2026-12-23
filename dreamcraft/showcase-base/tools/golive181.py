"""golive181.py [--local] STEP: brings the additions (Bounce Bay = bounce, creatures = life, furniture = home) into the running server.  No coordinates here; the packs are PRIVATE.
  probe          players, packs, are the functions there
  place NAME...  a warning and 30 seconds of countdown when somebody is on, then NAME:go for each NAME; waits for its note and compares it with the pack
  clean NAME...  removes the packs' folders and flags (their functions stay in memory until the next restart)
The numbers a pack must report come from its diff file (cells, entities).  Uses the helpers of deploy.py."""
import json, os, re, sys, time
import deploy
from deploy import log
SP = deploy.SP
MOD = dict(bounce='d_bounce', life='d_life', home='d_home', spawn='d_spawn')
TEXT = dict(base='Heads-up: a few new things are about to be placed at the showcase base. The server may lag for a moment. No restart - you can keep playing.',
            spawn='Heads-up: the new spawn is about to be built. The server may lag for a moment. No restart - you can keep playing. If you stand at the spawn you are brought to a safe place first.')


def want(name):
    D = json.load(open(SP + f'base/out/{MOD[name]}.diff.json')); return len(D['blocks']), len(D['ents'])


def run(name, what='go', limit=600):
    """starts NAME:what and waits for the note in the storage NAME:v; sprints only while nobody is on (an empty server pauses and scheduled functions stand still)"""
    S = deploy.S; sprint = not deploy.guard(); mark = deploy.size(); S.cmd(f'data remove storage {name}:v say')
    if sprint:
        S.cmd('tick sprint 1000000'); time.sleep(1)
    S.cmd(f'function {name}:{what}'); t0 = time.time(); last = ''
    while time.time() - t0 < limit:
        S.cmd(f'data get storage {name}:v say'); time.sleep(3 if S.name == 'local' else 5); t = deploy.tail(mark)
        if t is None:
            S.cmd('tick sprint stop'); sys.exit('STOP: the log is too large to read')
        new = re.findall(rf'Storage {name}:v has the following contents: "([^"\n]*)"', t); note = new[-1] if new else ''
        if note and note != last:
            last = note; log(name, note)
        if sprint and 'joined the game' in t:
            S.cmd('tick sprint stop'); sprint = False; log('somebody has joined: no more sprint')
        if re.search(r'Unknown function|Failed to execute function|Unknown or incomplete', t):
            S.cmd('tick sprint stop'); sys.exit('STOP: the function is not there or failed')
        if re.search('UNDONE' if what == 'undo' else r'^DONE', note):
            if sprint:
                S.cmd('tick sprint stop')
            E = [q for q in t.split('\n') if '/ERROR' in q]; log('finished after', round(time.time() - t0), 's, longest delay', deploy.behind(t), 's, error lines', len(E))
            for q in E[:5]:
                log('  ', re.sub(r'-?\d{4,}', 'N', q)[:200])
            return note
    S.cmd('tick sprint stop'); sys.exit(f'STOP: no note within {limit} s')


def place(*names):
    if deploy.guard():
        deploy.say((TEXT['spawn' if 'spawn' in names else 'base'], 'yellow')); end = time.time() + 30
        for q in (30, 20, 10, 5, 4, 3, 2, 1):
            while time.time() < end - q:
                time.sleep(.05)
            deploy.say((f'Starting in {q} seconds.' if q >= 10 else f'{q} ...', 'yellow'))
        while time.time() < end:
            time.sleep(.05)
    ok = True
    for n in names:
        note = run(n); c, e = want(n); m = re.search(r'DONE, (\d+) blocks, wrong (\d+), entities (\d+) of (\d+)', note); good = bool(m) and (int(m[1]), int(m[2]), int(m[3]), int(m[4])) == (c, 0, e, e); ok &= good
        if n in ('home', 'spawn') and m and int(m[2]):
            log(n + ':', m[2], 'cells were kept as they are (somebody has changed them since the design)')
        q = re.search(r'filled (\d+), still empty (\d+)', note)
        if q:
            log(n + ':', int(q[1]) - int(q[2]), 'of', q[1], 'containers hold their contents')
        log(n, 'as planned' if good else f'NOT as planned ({c} blocks, {e} entities)')
    if deploy.players():
        deploy.say(('Done - thank you for your patience!', 'yellow'))
    sys.exit(0 if ok else 1)


def probe():
    global MOD
    S = deploy.S; MOD = {k: v for k, v in MOD.items() if os.path.exists(SP + f'base/out/{v}.diff.json')}; log(S.name, S.state(), '| log', round(deploy.size() / 2**20, 2), 'MiB | packs', sorted(S.ls('/world/datapacks'))); deploy.guard(); mark = deploy.size(); S.cmd('datapack list enabled')
    for _ in range(8):
        time.sleep(1.5); q = deploy.tail(mark) or ''
        if 'data pack(s) enabled' in q:
            break
    for n in MOD:
        log(n, 'enabled' if f'file/{n}' in q else 'NOT enabled', 'planned', want(n))


def clean(*names):
    assert 'spawn' not in names, 'the spawn pack stays: its functions run the gate, the welcome and the upkeep'
    S = deploy.S; have = [n for n in names if n in S.ls('/world/datapacks')]
    if have:
        S.delete('/world/datapacks', have)
    for n in names:
        for q in ('bad', 'say'):
            S.cmd(f'data remove storage {n}:v {q}')
    log('packs:', sorted(S.ls('/world/datapacks')))


if __name__ == '__main__':
    a = sys.argv[1:]; deploy.S = deploy.Local() if '--local' in a else deploy.Live(); a = [q for q in a if q != '--local']; dict(probe=probe, place=place, clean=clean)[a[0]](*a[1:])
