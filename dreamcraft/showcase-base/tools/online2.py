"""online2.py: is anybody on the community server?  Without its log (over 4 MiB the panel does not read it): network traffic and CPU of the
server, and how many player files were saved in the last minutes (Minecraft saves everybody who is on every five minutes).  Reads only, no names."""
import sys, time, json, datetime; sys.argv = ['x']; import deploy
S = deploy.Live(); deploy.S = S


def res():
    a = json.loads(S.bh.call('GET', f'/servers/{deploy.SID}/resources')[1])['attributes']; r = a['resources']
    return a['current_state'], r['cpu_absolute'], r['network_tx_bytes'], r['network_rx_bytes'], time.time()


def look(wait=12):
    a = res(); time.sleep(wait); b = res(); dt = b[4] - a[4]
    now = datetime.datetime.now(datetime.timezone.utc); ages = []
    for x in S.bh.ls(deploy.SID, '/world/players/data'):
        if x[0].endswith('.dat') and x[3]:
            ages.append((now - datetime.datetime.fromisoformat(str(x[3])[:19] + '+00:00')).total_seconds() / 60)
    ages.sort()
    return b[0], round(b[1]), round((b[2] - a[2]) / dt / 1024, 1), round((b[3] - a[3]) / dt / 1024, 1), sum(g < 6 for g in ages), [round(g, 1) for g in ages[:8]]


if __name__ == '__main__':
    st, cpu, tx, rx, n, ages = look(); print(st, '| cpu', cpu, '% | sent', tx, 'KiB/s, received', rx, 'KiB/s | player files saved in the last 6 min:', n, '| newest, minutes ago:', ages)
