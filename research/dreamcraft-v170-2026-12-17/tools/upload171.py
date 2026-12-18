"""upload171.py [--dry] : uploads Dreamcraft 26.3 V1.7.1 (client pack, then the server pack as its additional file)
to CurseForge project 545167 as a release for Minecraft 26.3 / Fabric, with the functions of tools/weekly/weekly_upload.py.

--dry only checks that every file of the manifest downloads (HTTP 307 from CurseForge). The state (file ids) is kept in
$SP/maj/upload171_state.json, so a second run never uploads a file twice.
"""
import json, os, sys, time, zipfile
SP = '/tmp/claude-0/s/227496826151/scratchpad'
sys.path.insert(0, f'{SP}/p1/wt/tools/weekly')
import weekly_upload as wu  # noqa: E402

PROJECT = 545167
VERSIONS = [17045, 7499]          # Minecraft 26.3, Fabric (as V1.6.12)
CLIENT = f'{SP}/maj/out171/Dreamcraft 26.3 V1.7.1.zip'
SERVER = f'{SP}/maj/out171/Dreamcraft 26.3 V1.7.1 Server Pack.zip'
CHANGELOG = f'{SP}/p1/wt/docs/curseforge/changelog-26.3-V1.7.1.md'
DISPLAY, SERVER_DISPLAY = 'Dreamcraft 26.3 V1.7.1', 'Dreamcraft 26.3 V1.7.1 Server Pack'
STATE = f'{SP}/maj/upload171_state.json'


def main():
    dry = '--dry' in sys.argv
    state = json.load(open(STATE)) if os.path.exists(STATE) else {}
    save = lambda: json.dump(state, open(STATE, 'w'), indent=1)
    files = json.loads(zipfile.ZipFile(CLIENT).read('manifest.json'))['files']
    bad = [(f['projectID'], f['fileID'], c) for f in files if (c := wu.download_code(f['projectID'], f['fileID'])) != 307]
    wu.log(f'manifest: {len(files)} files, not downloadable: {bad}')
    if bad:
        sys.exit('STOP: manifest files do not download')
    if dry:
        wu.log('dry run: would upload', CLIENT, 'and', SERVER)
        return
    changelog = open(CHANGELOG, encoding='utf-8').read()
    if not state.get('client'):
        fid, err = wu.upload(PROJECT, CLIENT, changelog, DISPLAY, VERSIONS)
        if not fid:
            sys.exit(f'client upload failed: {err}')
        state['client'] = fid
        save()
        wu.log('client uploaded', fid)
    if not state.get('server'):
        fid, err = None, None
        for attempt in range(5):
            fid = wu.additional_named(PROJECT, state['client'], SERVER_DISPLAY)
            if fid:
                wu.log('server pack is already on CurseForge:', fid)
                break
            try:
                fid, err = wu.upload(PROJECT, SERVER, changelog, SERVER_DISPLAY, parent=state['client'])
            except OSError as e:
                fid, err = None, repr(e)
            if fid:
                break
            wu.log('server upload failed, retrying in a minute:', err)
            time.sleep(60)
        if not fid:
            sys.exit(f'server upload failed: {err}')
        state['server'] = fid
        save()
        wu.log('server pack uploaded', fid)
    wu.wait_approved(lambda: wu.status(PROJECT, state['client']), f'Dreamcraft {state["client"]}')
    wu.wait_approved(lambda: wu.additional_status(PROJECT, state['client'], state['server']), f'server pack {state["server"]}')
    wu.log('DONE', json.dumps(state))


if __name__ == '__main__':
    main()
