"""Footage of the TikTok v3 into the archive: one MP4 per shot (CRF 16, 30 fps) plus the sound log and shot data.

  python3 tools/export_footage.py FILM [shot ...]

FILM is the film folder ($SP/tt3/film): one folder of JPEG frames per shot (f00000.jpg ...), with sounds.jsonl and
shot.json from FilmSound. Writes footage/dc3/<shot>.mp4, <shot>.sounds.jsonl and <shot>.shot.json. Without shot
names every shot folder is exported. A file over 90 MB is re-encoded with a higher CRF (GitHub limit). To get the
frames back: ffmpeg -i footage/dc3/<shot>.mp4 -q:v 2 f%05d.jpg
"""
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FOOTAGE = os.path.abspath(os.path.join(HERE, '..', '..', '..', 'footage', 'dc3'))
LIMIT = 90 * 2 ** 20


def frames(d):
    return sorted(f for f in os.listdir(d) if f.startswith('f') and f.endswith(('.jpg', '.png')))


def export(film, shot):
    d = os.path.join(film, shot)
    fs = frames(d)
    if not fs:
        print('  no frames:', shot)
        return
    if len({os.path.splitext(f)[1] for f in fs}) > 1:
        raise SystemExit(f'{shot}: JPEG and PNG frames mixed (two takes in one folder)')
    ext = os.path.splitext(fs[0])[1]
    out = os.path.join(FOOTAGE, shot + '.mp4')
    for crf in (16, 18, 20, 23):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-start_number', fs[0][1:6], '-i', os.path.join(d, 'f%05d' + ext),
                        '-c:v', 'libx264', '-preset', 'slow', '-crf', str(crf), '-pix_fmt', 'yuv420p', '-threads', '2',
                        '-movflags', '+faststart', out], check=True)
        if os.path.getsize(out) <= LIMIT:
            break
        print(f'  {shot}: {os.path.getsize(out) / 2 ** 20:.0f} MB at CRF {crf}, trying higher')
    for src, dst in (('sounds.jsonl', '.sounds.jsonl'), ('shot.json', '.shot.json')):
        if os.path.exists(os.path.join(d, src)):
            shutil.copy(os.path.join(d, src), os.path.join(FOOTAGE, shot + dst))
    print(f'  {shot}: {len(fs)} frames, {os.path.getsize(out) / 2 ** 20:.1f} MB (CRF {crf})')


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    film = sys.argv[1]
    shots = sys.argv[2:] or sorted(x for x in os.listdir(film) if os.path.isdir(os.path.join(film, x)) and frames(os.path.join(film, x)))
    os.makedirs(FOOTAGE, exist_ok=True)
    for s in shots:
        export(film, s)


if __name__ == '__main__':
    main()
