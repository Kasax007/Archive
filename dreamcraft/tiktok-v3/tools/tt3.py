"""Schnitt, Ton und Render des Dreamcraft-TikToks v3 ("The Dream"), aufgebaut wie dreamcraft/tiktok/tools/dc.py.
Die Stimme fuehrt, der Schnitt folgt ihr: Absaetze aus script.py -> Wortzeiten (Whisper) -> Untertitel; Shots je Absatz
an Phrasen verankert (Shots ohne Anker teilen sich die Zeit gleichmaessig: Montage) -> Ton (Stimme + die echten
Spielgeraeusche aus sounds.jsonl, unter der Stimme geduckt, + Musik) -> Render (mit und ohne Untertitel in einem
Durchgang) mit den Einblendungen: Fortschrittsbalken EARLY-MID-LATE-END, Kapitel-Etikett, eigene Mods als kleine
Pillen, Shader-Hinweis, Logo-Titel, Hook-Zeile, Leviathan-Titel, Montage-Etiketten, Zahlenkarte und Endkarte.

  SP=... $SP/tts/bin/python tools/tt3.py [--plan] [--audio] [--deliver] [--film DIR] [--no-verify]
  --plan     nur Timing und Schnittplan (kein Ton, kein Render)
  --audio    Stimme, SRT, Mixe und Pruefung, aber kein Video
  --film     Ordner mit den Shot-Ordnern (Vorgabe $SP/tt3/film; zum Probeschnitt $SP/tt3/scout)
  --deliver  fertige Dateien nach Archive/dreamcraft/tiktok-v3 kopieren (zu grosse Dateien geteilt)
Shots im Skript: 'name' oder 'name@2.5' (die Aufnahme ab 2,5 s), 'name@0.8-4.2' (nur 0,8–4,2 s, langsamer bis 0,7),
'name?' (darf fehlen)."""
import os, sys, re, json, math, subprocess, shutil
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.environ.setdefault('SP', '/tmp/claude-0/s/227496826151/scratchpad')
import cut, sfx, v3lib, gamesound
from cut import Clip, Caption
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from v3lib import _load, script_tokens, align, captions, write_wav, ts, SR, FPS, norm1
from script import SCRIPTS, POST, MONTAGE_TAGS, MOD_TAGS, NUMS
from check import missing

SP = cut.SP
TT = SP + '/tt3'
VO = TT + '/vo/v3'
os.environ.setdefault('HF_HOME', SP + '/hf')
os.environ.setdefault('HF_HUB_OFFLINE', '1')
ARCH = os.path.abspath(os.path.join(HERE, '..'))
MUSIC_FILE = os.environ.get('DC_MUSIC', os.path.join(ARCH, 'music', 'Five Armies.mp3'))
MUSIC_NAME = 'Five Armies'
ASSETS = os.environ.get('DC_ASSETS', '/home/user/Modpack-Development/pack/overrides/config/fancymenu/assets/dreamcraft')
REAL_FILM = TT + '/film'
CARDS = TT + '/cards'
LEAD = 0.07                      # a cut lands this much before the word it belongs to
W, H = cut.W, cut.H
GOLD, WHITE, AQUA = (255, 205, 80), (255, 255, 255), (110, 225, 255)
FONT = cut.CAPTION_FONT

CFG = dict(file='dreamcraft_tiktok_v3', slow=1.06, lead_in=0.15, gap=0.25, gap_ch=0.35, tail=3.4,
           cap_size=80, cap_y=1390, maxc=28, maxw=6, crf=20, preset='slow', whoosh=0.05,
           fade_in=0.5, fade_out=2.8, music_under=0.14, music_gaps=0.36, duck=0.7, game_gain=0.85,
           music_offset=float(os.environ.get('DC_MUSIC_OFFSET', '7.1')))   # the track's first hit (14.2 s) lands on P02 (7.1 s)
END_CAP_Y = 1560

# synthetic accents on top of the real game sounds: shot -> [(offset s, 'impact' | vanilla sound path, gain)]
SHOT_SFX = {
    'endcard': [(0.0, 'impact', 0.4), (0.15, 'random/levelup', 0.3)],
}
ZOOMS = [(1.0, 1.05), (1.04, 1.08), (1.0, 1.04), (1.05, 1.08)]          # V3 rule: at most 1.08
SHOT_OPTS = {'leviathan': dict(zoom=(1.0, 1.1))}                    # punch zoom (<= 1.12) only on the Leviathan
FRAC = [0.0, 1.0, 0.5, 0.25, 0.75]                                         # where a re-used shot is entered
STAT_BG = 'wake_vista'                                                     # background of the numbers card (blurred)


# ------------------------------------------------------------------ voice

def load16(path):
    """Audio as 16 kHz mono float32 for Whisper (faster-whisper's own decoder does not work with the installed PyAV)."""
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def expand_nums(ws):
    """Whisper writes '251' where the script says 'two hundred and fifty one': split such a word into the spoken words
    (times spread evenly over it), so every script word gets its own time."""
    out = []
    for w, a, b in ws:
        core = re.sub(r'[^0-9]', '', w)
        if core and core in NUMS and core == re.sub(r'[^0-9a-z]', '', w.lower()):
            parts = NUMS[core].split()
            tail = w[-1] if not w[-1].isalnum() else ''
            for k, pw in enumerate(parts):
                out.append((pw + (tail if k == len(parts) - 1 else ''), a + (b - a) * k / len(parts), a + (b - a) * (k + 1) / len(parts)))
        else:
            out.append((w, a, b))
    return out


def _wm():
    from faster_whisper import WhisperModel
    return WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=3)


def voice(cfg):
    """-> wav, words per paragraph [(display, hot, t0, t1)], speech end, paragraph start times"""
    paras = SCRIPTS['v3']
    slow = cfg['slow']
    wm = None
    wav = [np.zeros(int(cfg['lead_in'] * SR), np.float32)]
    t = cfg['lead_in']
    pstart, wbp = [], []
    for pi, p in enumerate(paras):
        if pi > 0:
            g = (cfg['gap_ch'] if p.get('ch') else cfg['gap']) + paras[pi - 1].get('pause', 0)   # pause: room for the game
            wav.append(np.zeros(int(g * SR), np.float32)); t += g
        pstart.append(t)
        src = f'{VO}/u{pi:03d}.wav'
        if not os.path.exists(src):
            raise SystemExit(f'voice missing: {src}  (run tools/tts_kokoro.py v3)')
        use = f'{VO}/u{pi:03d}.s{slow:.2f}.wav'
        if not os.path.exists(use) or os.path.getmtime(use) < os.path.getmtime(src):
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-filter:a', f'atempo={slow}', use], check=True)
        a = _load(use)
        a = a / (np.abs(a).max() + 1e-6) * 0.85
        jf = use[:-4] + '.words.json'
        if os.path.exists(jf) and os.path.getmtime(jf) >= os.path.getmtime(use):
            ws = json.load(open(jf))
        else:
            wm = wm or _wm()
            segs, _ = wm.transcribe(load16(use), language='en', word_timestamps=True)
            ws = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
            json.dump(ws, open(jf, 'w'))
        wav.append(a); t += len(a) / SR
        wbp.append(align(script_tokens(p['text']), expand_nums(ws), len(a) / SR, pstart[pi]))
    return np.concatenate(wav), wbp, t, pstart


# ------------------------------------------------------------------ plan (cut)

def _find(words, phrase, para):
    want = [norm1(x) for x in phrase.split()]
    toks = [norm1(w[0]) for w in words]
    for i in range(len(toks) - len(want) + 1):
        if toks[i:i + len(want)] == want:
            return i
    raise SystemExit(f'anchor {phrase!r} not found in paragraph {para}')


def parse_shot(spec):
    opt = spec.endswith('?')
    spec = spec.rstrip('?')
    off = None
    if '@' in spec:
        spec, o = spec.split('@')
        off = tuple(float(x) for x in o.split('-')) if '-' in o else float(o)   # 'name@0.8-4.2': only 0.8-4.2 s
    return spec, off, opt


ENDCARD = CARDS + '/endcard'
PARTIAL = False                  # --partial: shots without footage are left out (test cuts while filming)


def shot_dir(shot, root):
    if shot == 'endcard':
        return ENDCARD
    if shot == 'stats':
        shot = STAT_BG
    d = f'{root}/{shot}'
    if os.path.isdir(d) and cut._files(d):
        return d
    return None


def plan(cfg, wbp, pstart, total, root):
    """-> [(Clip, start s, cues)], paragraph table, montage spans [(t0, t1, shot)]"""
    paras = SCRIPTS['v3']
    n_total = int(round(total * FPS))
    use, out, table, missing_dirs, spans = {}, [], [], [], []
    gi = 0
    for pi, p in enumerate(paras):
        f0 = 0 if pi == 0 else int(round(max(0, pstart[pi] - LEAD) * FPS))
        f1 = n_total if pi + 1 == len(paras) else int(round(max(0, pstart[pi + 1] - LEAD) * FPS))
        wp = wbp[pi]
        marks = []                                       # [frame, [(shot, offset, dir)]]: anchored shot + its montage
        for spec, anchor in p['shots']:
            shot, off, opt = parse_shot(spec)
            d = shot_dir(shot, root)
            if d is None:
                if not opt and not PARTIAL:
                    missing_dirs.append(shot)
                continue
            if not marks:
                marks.append([f0, [(shot, off, d)]])
            elif anchor:
                f = int(round(max(0, wp[_find(wp, anchor, p['id'])][2] - LEAD) * FPS))
                marks.append([f, [(shot, off, d)]])
            else:
                marks[-1][1].append((shot, off, d))
        segs = []
        for mi, (f, shots) in enumerate(marks):
            fe = marks[mi + 1][0] if mi + 1 < len(marks) else f1
            for j, sh in enumerate(shots):
                a = f + int(round((fe - f) * j / len(shots)))
                b = f + int(round((fe - f) * (j + 1) / len(shots)))
                segs.append((sh, a, b, len(shots) > 1))
        for (shot, off, d), fa, fe, montage in segs:
            if fe - fa < int(0.45 * FPS):
                print(f'  warning: {p["id"]} {shot} only {(fe - fa) / FPS:.2f} s')
            l = (fe - fa) / FPS
            S = len(cut._files(d)) / FPS
            if isinstance(off, tuple):                   # an end inside the take: the clip slows down (>= 0.7) to fit
                off, S = off[0], min(S, off[1])
            k = use.get(shot, 0)
            use[shot] = k + 1
            speed, hold, start = 1.0, 0.0, 0.0
            if shot == 'stats':
                speed = min(1.0, S / l)                      # the blurred background plays slowly through
            elif shot == 'endcard':
                pass
            elif off is not None:
                start = max(0.0, min(off, S - 0.2))
                if S - start < l:
                    speed = max(0.7, (S - start) / l)
                    if (S - start) / l < 0.7:
                        hold = l - (S - start) / 0.7
            elif S >= l + 0.05:
                start = (S - l) * FRAC[k % len(FRAC)]
            else:
                speed = max(0.7, S / l)
                if S / l < 0.7:
                    hold = l - S / 0.7
            o = dict(zoom=ZOOMS[gi % len(ZOOMS)])
            if shot in ('endcard', 'stats'):
                o = dict(zoom=(1.0, 1.04))
            if shot in SHOT_OPTS and k == (1 if shot == 'leviathan' else 0):
                o = dict(SHOT_OPTS[shot])
            if max(o['zoom']) > 1.12 + 1e-6 or (max(o['zoom']) > 1.08 + 1e-6 and shot not in SHOT_OPTS):
                raise SystemExit('zoom rule broken for ' + shot)
            c = Clip(d, start, l, speed=speed, zoom=o['zoom'], hold_last=hold, label=shot)
            cues = [(t, nm, g) for t, nm, g in SHOT_SFX.get(shot, [])]
            out.append((c, fa / FPS, cues))
            if montage:
                spans.append((fa / FPS, fe / FPS, shot))
            gi += 1
        table.append(dict(id=p['id'], start=f0 / FPS, end=f1 / FPS, speech=pstart[pi],
                          shots=[(sh[0], a / FPS, (b - a) / FPS) for sh, a, b, _ in segs]))
    if missing_dirs:
        raise SystemExit('missing footage in %s: %s' % (root, ', '.join(sorted(set(missing_dirs)))))
    return out, table, spans


# ------------------------------------------------------------------ overlays (drawn on every frame, both versions)

OV = {}               # filled by build() before the render processes fork


def _font(size):
    return ImageFont.truetype(FONT, size)


def _text(text, size, fill=WHITE, stroke=6, stroke_fill=(0, 0, 0)):
    f = _font(size)
    asc, desc = f.getmetrics()
    w = int(f.getlength(text)) + 2 * stroke + 8
    im = Image.new('RGBA', (w, asc + desc + 2 * stroke + 8), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((stroke + 4, stroke + 4), text, font=f, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
    return im.crop(im.getbbox())


def _pill(text, size, bg, fg=WHITE, outline=WHITE, pad=(30, 14)):
    t = _text(text, size, fg, stroke=4, stroke_fill=(30, 10, 60))
    w, h = t.width + 2 * pad[0], t.height + 2 * pad[1]
    im = Image.new('RGBA', (w + 8, h + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([4, 8, w + 3, h + 7], h // 2, fill=(0, 0, 0, 90))
    d.rounded_rectangle([4, 4, w + 3, h + 3], h // 2, fill=bg, outline=outline, width=4)
    im.alpha_composite(t, (4 + pad[0], 4 + pad[1]))
    return im


def _bounce(x):
    """0..1 -> scale with a small overshoot (pop in)."""
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2


def _scaled(im, s):
    if abs(s - 1) < 0.005:
        return im
    return im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BICUBIC)


def _alpha(im, a):
    if a >= 0.999:
        return im
    im = im.copy()
    im.putalpha(im.split()[3].point(lambda v: int(v * a)))
    return im


def _put(frame, im, cx, cy):
    frame.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def _env(t, t0, t1, pop=0.3, fade=0.25):
    """(scale, alpha) of an element shown from t0 to t1: bounce in, fade out."""
    if t < t0 or t >= t1:
        return 0.0, 0.0
    return max(0.01, _bounce((t - t0) / pop)), min(1.0, (t1 - t) / fade)


STAGES = ['EARLY', 'MID', 'LATE', 'END']


def _bar_images():
    """The four stage labels in three states (past, active, future)."""
    imgs = {}
    for s in STAGES:
        imgs[s, 'active'] = _pill(s, 40, GOLD + (255,), fg=(40, 16, 70), outline=WHITE + (255,), pad=(24, 10))
        imgs[s, 'past'] = _pill(s, 40, (255, 255, 255, 70), outline=(255, 255, 255, 160), pad=(24, 10))
        imgs[s, 'future'] = _alpha(_pill(s, 40, (20, 8, 40, 120), outline=(255, 255, 255, 90), pad=(24, 10)), 0.75)
    return imgs


def draw_overlay(frame, t):
    o = OV
    if not o:
        return
    # progress bar of the journey
    b0, b1 = o['bar']
    if b0 <= t < b1:
        cur = 0
        for k, (ts_, s) in enumerate(o['stages']):
            if t >= ts_:
                cur = k
        a = min(1.0, (t - b0) / 0.3, (b1 - t) / 0.3)
        slide = (1 - min(1.0, (t - b0) / 0.3)) * -40
        imgs = o['bar_imgs']
        ws = [imgs[s, 'active'].width for s in STAGES]
        gap = 26
        total_w = sum(ws) + gap * 3
        x = (W - total_w) / 2
        y = 236 + slide
        line = Image.new('RGBA', (int(total_w), 8), (0, 0, 0, 0))
        ImageDraw.Draw(line).rounded_rectangle([0, 0, int(total_w) - 1, 7], 4, fill=(255, 255, 255, 110))
        frame.alpha_composite(_alpha(line, a), (int(x), int(y - 4)))
        for k, s in enumerate(STAGES):
            state = 'active' if k == cur else ('past' if k < cur else 'future')
            im = imgs[s, state]
            if state == 'active':
                ts_ = o['stages'][cur][0]
                im = _scaled(im, 1.0 + 0.18 * max(0.0, 1 - (t - ts_) / 0.35) if t - ts_ < 0.35 else 1.0)
            _put(frame, _alpha(im, a), x + ws[k] / 2, y)
            x += ws[k] + gap
    # chapter label, mod pills, montage tags, hint, titles
    for t0, t1, im, cy, kind in o['items']:
        if t0 <= t < t1:
            s, a = _env(t, t0, t1, pop=0.32 if kind != 'hint' else 0.01)
            if kind == 'hint':
                a = min(a, (t - t0) / 0.4)
                s = 1.0
            _put(frame, _alpha(_scaled(im, s), a), W / 2, cy)
    # the numbers card
    st = o.get('stats')
    if st and st['t0'] <= t < st['t1']:
        for k, (tk, im, cy) in enumerate(st['rows']):
            if t >= tk:
                s = max(0.01, _bounce((t - tk) / 0.35))
                a = min(1.0, (st['t1'] - t) / 0.25)
                _put(frame, _alpha(_scaled(im, s), a), W / 2, cy)


def stat_row(num, label):
    n = _text(num, 168, GOLD, stroke=10, stroke_fill=(40, 16, 70))
    l = _text(label, 92, WHITE, stroke=8, stroke_fill=(40, 16, 70))
    gap = 26
    im = Image.new('RGBA', (n.width + gap + l.width, max(n.height, l.height)), (0, 0, 0, 0))
    im.alpha_composite(n, (0, im.height - n.height))
    im.alpha_composite(l, (n.width + gap, im.height - l.height - 10))
    return im


def chapter_text(ch):
    if ch[0].isdigit() and '. ' in ch:
        num, name = ch.split('. ', 1)
        return f'CHAPTER {num} · {name}'
    return ch.replace(': ', ' · ')


def make_overlay(cfg, wbp, pstart, total, table, spans):
    paras = SCRIPTS['v3']
    pid = {p['id']: i for i, p in enumerate(paras)}
    st = lambda i: table[i]['start']
    en = lambda i: table[i]['end']
    items = []
    # hook line (a no-break space keeps ONE DREAM together on the second line)
    items.append((0.0, min(2.9, en(0)), cut._caption_image('*250+ MODS.* ONE\u00a0DREAM.', 'hook', GOLD, 96), 330, 'title'))
    # the logo on "This is Dreamcraft"
    logo = Image.open(f'{ASSETS}/loading_logo.png').convert('RGBA')
    logo = logo.crop(logo.getbbox())
    s = 880 / logo.width
    logo = logo.resize((int(logo.width * s), int(logo.height * s)), Image.LANCZOS)
    glow = Image.new('RGBA', (logo.width + 120, logo.height + 120), (0, 0, 0, 0))
    glow.paste((20, 0, 40, 150), (60, 60), logo.split()[3])
    glow = glow.filter(ImageFilter.GaussianBlur(26))
    glow.alpha_composite(logo, (60, 60))
    i2 = pid['P02']
    items.append((pstart[i2] - 0.05, pstart[i2] + 2.5, glow, 760, 'title'))
    # discreet shader hint at the first vista
    items.append((pstart[i2] + 0.3, pstart[i2] + 3.4, _alpha(_text('FILMED WITH SHADERS · INCLUDED, JUST SWITCH THEM ON', 34, WHITE, stroke=4), 0.9),
                  1250, 'hint'))
    # chapter labels
    for i, p in enumerate(paras):
        if p.get('ch'):
            im = _pill(chapter_text(p['ch']), 46, (40, 16, 70, 200), outline=GOLD + (255,), pad=(28, 12))
            items.append((st(i) + 0.05, min(en(i), st(i) + 2.4), im, 330, 'chapter'))
    # own mods: small pills at their first shot
    first = {}
    for i, row in enumerate(table):
        for shot, a, l in row['shots']:
            first.setdefault(shot, (a, l))
    for shot, text in MOD_TAGS.items():
        if shot in first:
            a, l = first[shot]
            im = _pill(text, 40, (120, 60, 200, 215), pad=(26, 12))
            items.append((a + 0.25, a + min(l, 2.6), im, 430, 'mod'))
    # the Leviathan title: from "waking" to the end of the paragraph (its pause included)
    i8 = pid['P08']
    k = _find(wbp[i8], 'waking up', 'P08')
    t_lev = wbp[i8][k][2] - 0.1
    items.append((t_lev, en(i8), cut._caption_image('*THE LEVIATHAN*', 'hook', AQUA, 120), 560, 'title'))
    # montage tags
    for t0, t1, shot in spans:
        if shot in MONTAGE_TAGS:
            items.append((t0 + 0.05, t1, cut._caption_image(MONTAGE_TAGS[shot], 'tag', GOLD, 66), 1180, 'tag'))
    # the numbers card: a row on each spoken number
    i12 = pid['P12']
    wp = wbp[i12]
    rows = []
    for (phrase, num, label), cy in zip([('Over two', '250+', 'MODS'), ('Three hundred', '372', 'QUESTS'),
                                         ('Sixteen', '16', 'CHAPTERS'), ('One dream', '1', 'DREAM')], [560, 800, 1040, 1280]):
        k = _find(wp, phrase, 'P12')
        rows.append((wp[k][2] - 0.05, stat_row(num, label), cy))
    OV.update(bar=(st(pid['P02']), st(pid['P11'])),
              stages=[(st(i), p['stage']) for i, p in enumerate(paras) if p.get('stage')],
              bar_imgs=_bar_images(), items=items,
              stats=dict(t0=st(i12), t1=en(i12), rows=rows))
    return [r[0] for r in rows]


# ------------------------------------------------------------------ audio

def sound(nm):
    if nm == 'impact':
        s = sfx.impact()
    else:
        s = sfx.mc(nm)
        s = (s / (np.abs(s).max() + 1e-9) * 0.9).astype(np.float32)
    n = int(2.6 * SR)
    if len(s) > n:
        s = s[:n].copy()
        s[-int(0.2 * SR):] *= np.linspace(1, 0, int(0.2 * SR))
    return s


def accents(pl, total, whoosh, extra):
    mix = sfx.Mix(total + 1)
    for clip, s, cues in pl:
        if s > 0:
            mix.add(s - 0.05, sfx.whoosh(0.18, seed=int(s * 10)), whoosh)
        for off, nm, g in cues:
            mix.add(s + off, sound(nm), g)
    for t, nm, g in extra:
        mix.add(t, sound(nm), g)
    return mix


def movavg(x, n):
    """Moving average over n samples (centred) via cumulative sums."""
    c = np.concatenate([[0.0], np.cumsum(x, dtype=np.float64)])
    h = n // 2
    idx = np.arange(len(x))
    lo, hi = np.clip(idx - h, 0, len(x)), np.clip(idx - h + n, 0, len(x))
    return ((c[hi] - c[lo]) / n).astype(np.float32)


def music_bed(total, voice_wav, cfg):
    """The track from music_offset, ducked under the voice (`under`), fuller in the pauses (`gaps`)."""
    n = int(total * SR)
    a = _load(MUSIC_FILE)
    a = a[int(cfg['music_offset'] * SR):]
    a = a / (np.abs(a).max() + 1e-6)
    if len(a) < n:
        raise SystemExit(f'music too short: {len(a) / SR:.1f} s for {total:.1f} s')
    out = a[:n].copy()
    fi, fo = int(cfg['fade_in'] * SR), int(cfg['fade_out'] * SR)
    out[:fi] *= np.linspace(0, 1, fi) ** 0.8
    out[-fo:] *= np.linspace(1, 0, fo)
    v = np.pad(voice_wav, (0, max(0, n - len(voice_wav))))[:n]
    env = movavg((np.abs(v) > 0.02).astype(np.float32), int(0.5 * SR))
    env = np.clip(env * 4, 0, 1)
    under, gaps = cfg['music_under'], cfg['music_gaps']
    return out * (gaps + (under - gaps) * env)


def loudnorm(src, dst, target=-14):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', f'loudnorm=I={target}:TP=-1.5:LRA=11',
                    '-ar', str(SR), dst], check=True)


def verify(wav, tag, out):
    """Whisper (small.en) on the finished mix: share of script words recognised."""
    from faster_whisper import WhisperModel
    wm = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=3)
    segs, _ = wm.transcribe(load16(wav), language='en')
    heard = ' '.join(s.text for s in segs)
    want = ' '.join(p['text'] for p in SCRIPTS['v3'])
    miss, n = missing(want, heard)
    pct = 100.0 * (n - len(miss)) / n
    print(f'  verify {tag}: {pct:.1f}% of {n} words recognised, missed: {miss}')
    json.dump(dict(percent=round(pct, 2), words=n, missed=miss, heard=heard), open(f'{out}/verify_{tag}.json', 'w'), indent=1)
    return pct


# ------------------------------------------------------------------ render (parallel, both versions at once)

def _frame_for(clip, i):
    f = i / max(1, clip.frames - 1)
    z = clip.zoom[0] + (clip.zoom[1] - clip.zoom[0]) * (f * f * (3 - 2 * f))
    im = cut.shot_frame(clip.shot, clip.source_index(i))
    if clip.label == 'stats':
        im = im.filter(ImageFilter.GaussianBlur(14))
        im = Image.blend(im, Image.new('RGB', im.size, (24, 8, 48)), 0.45)
    return cut._zoomed(im, z, clip.focus).convert('RGBA')


def _render_part(args):
    k, clips, f0, caps, prefix, cfg = args

    def enc(path):
        return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                                 '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', cfg['preset'], '-crf', str(cfg['crf']),
                                 '-pix_fmt', 'yuv420p', '-threads', '1', path], stdin=subprocess.PIPE)
    pc, pk = enc(f'{prefix}_part{k:02d}_captions.mp4'), enc(f'{prefix}_part{k:02d}_clean.mp4')
    n = f0
    for clip in clips:
        for i in range(clip.frames):
            t = n / FPS
            im = _frame_for(clip, i)
            draw_overlay(im, t)
            pk.stdin.write(im.convert('RGB').tobytes())
            cut._draw_captions(im, t, caps)
            pc.stdin.write(im.convert('RGB').tobytes())
            n += 1
    for p in (pc, pk):
        p.stdin.close(); p.wait()
    return k


def render_parallel(clips, caps, prefix, cfg, workers=4):
    import multiprocessing as mp
    total = sum(c.frames for c in clips)
    parts, cur, f0, start = [], [], 0, 0
    for c in clips:
        cur.append(c); f0 += c.frames
        if f0 - start >= total / workers and len(parts) < workers - 1:
            parts.append((cur, start)); cur, start = [], f0
    if cur:
        parts.append((cur, start))
    jobs = [(k, cl, st, caps, prefix, cfg) for k, (cl, st) in enumerate(parts)]
    with mp.get_context('fork').Pool(len(jobs)) as pool:
        for k in pool.imap_unordered(_render_part, jobs):
            print('  part', k, 'done', flush=True)
    for vid in ('captions', 'clean'):
        lst = f'{prefix}_{vid}_parts.txt'
        with open(lst, 'w') as f:
            for k in range(len(jobs)):
                f.write(f"file '{prefix}_part{k:02d}_{vid}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy',
                        f'{prefix}_{vid}_video.mp4'], check=True)
        for k in range(len(jobs)):
            os.remove(f'{prefix}_part{k:02d}_{vid}.mp4')
        os.remove(lst)


def flicker_check(video, cut_times):
    """Frame differences of the clean video; reports spikes that are not at a cut (two takes mixed in one folder)."""
    w, h = 108, 192
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', video, '-vf', f'scale={w}:{h},format=gray', '-f', 'rawvideo', '-'],
                         check=True, capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)
    d = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))
    cuts = {int(round(t * FPS)) for t in cut_times}
    bad = []
    for i in range(2, len(d) - 2):
        if any(abs(i + 1 - c) <= 1 for c in cuts):
            continue
        base = np.median(d[max(0, i - 6):i + 7]) + 0.5
        if d[i] > 4 * base and d[i] > 6:
            bad.append(round((i + 1) / FPS, 2))
    print(f'  flicker check: {"no spikes" if not bad else "spikes at " + str(bad[:20])}')
    return bad


# ------------------------------------------------------------------ build

def build(plan_only=False, audio_only=False, root=REAL_FILM, do_verify=True):
    cfg = CFG
    OUT = f'{TT}/out' + ('' if root == REAL_FILM else '_' + os.path.basename(root.rstrip('/')))
    os.makedirs(OUT, exist_ok=True)
    wav, wbp, vend, pstart = voice(cfg)
    total = round((vend + cfg['tail']) * FPS) / FPS
    words = [w for wp in wbp for w in wp]
    v3lib.MAXC, v3lib.MAXW = cfg['maxc'], cfg['maxw']
    paras = SCRIPTS['v3']
    caps = []                                                    # per paragraph: chunks never cross a paragraph
    for pi, wp in enumerate(wbp):
        c = captions(wp, pstart[pi + 1] if pi + 1 < len(wbp) else total, size=cfg['cap_size'], y=cfg['cap_y'])
        if paras[pi].get('end'):
            for x in c:
                x.y = END_CAP_Y
        caps += c
    pl, table, spans = plan(cfg, wbp, pstart, total, root)
    stat_times = make_overlay(cfg, wbp, pstart, total, table, spans)
    i12 = [p['id'] for p in paras].index('P12')
    srt_caps = list(caps)
    caps = [c for c in caps if not (table[i12]['start'] - 0.01 <= c.t0 < table[i12]['end'])]   # the card shows the numbers
    clips = [c for c, _, _ in pl]
    print(f'v3: voice ends {vend:.1f} s, video {total:.1f} s, {len(clips)} clips, avg {total / len(clips):.2f} s/clip, '
          f'{len(words)} words, {len(srt_caps)} captions')
    for t in table:
        print(f"  {t['id']:>3} {t['start']:6.1f}-{t['end']:6.1f} s ({t['end'] - t['start']:4.1f} s)  " +
              ', '.join(f'{s}@{a:.1f}({l:.1f})' for s, a, l in t['shots']))
    json.dump(dict(total=total, voice_end=vend, paragraphs=table,
                   captions=[dict(t0=c.t0, t1=c.t1, text=c.text) for c in srt_caps],
                   clips=[dict(shot=c.label, start=c.start, length=c.length, t=t, speed=c.speed, zoom=c.zoom, hold=c.hold_last)
                          for c, t, _ in pl]),
              open(f'{OUT}/timeline.json', 'w'), indent=1)
    if plan_only:
        return OUT
    n = int(total * SR)
    extra = [(t, 'random/orb', 0.35) for t in stat_times[:3]] + [(stat_times[3], 'impact', 0.35)]
    i8 = [p['id'] for p in paras].index('P08')
    extra.append((wbp[i8][_find(wbp[i8], 'waking up', 'P08')][2] - 0.1, 'impact', 0.4))
    acc = accents(pl, total, cfg['whoosh'], extra)
    awav = f'{OUT}/accents.wav'
    acc.write(awav, total)
    a = _load(awav)
    g, glog = gamesound.track([x for x in pl if x[0].label != 'stats'], total)
    json.dump(glog, open(f'{OUT}/game_sounds.json', 'w'), indent=0)
    g = g * cfg['game_gain']
    v = np.pad(wav, (0, max(0, n - len(wav))))[:n]
    s = np.pad(a, (0, max(0, n - len(a))))[:n] + np.pad(g, (0, max(0, n - len(g))))[:n]
    env = movavg((np.abs(v) > 0.02).astype(np.float32), int(0.3 * SR))
    s = s * (1.0 - cfg['duck'] * np.clip(env * 3, 0, 1))   # game sounds ducked under the voice
    write_wav(f'{OUT}/voice.wav', v)
    mb = music_bed(total, v, cfg)
    sp = np.abs(v) > 0.02
    print(f'  music vs voice during speech: {20 * np.log10(np.sqrt((mb[sp] ** 2).mean()) / np.sqrt((v[sp] ** 2).mean())):.1f} dB (target about -14)')
    print(f'  game sounds: {len(glog)} events')
    for tag, bed in (('nomusic', None), ('music', mb)):
        m = v + s
        if bed is not None:
            m = m + bed
        m = m / max(1.0, np.abs(m).max() / 0.95)
        write_wav(f'{OUT}/{tag}0.wav', m)
        loudnorm(f'{OUT}/{tag}0.wav', f'{OUT}/{tag}.wav')
        os.remove(f'{OUT}/{tag}0.wav')
    with open(f'{OUT}/{cfg["file"]}.srt', 'w') as f:
        for k, c in enumerate(srt_caps, 1):
            f.write(f'{k}\n{ts(c.t0)} --> {ts(c.t1)}\n{c.text.replace("*", "")}\n\n')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{OUT}/voice.wav', '-c:a', 'aac', '-b:a', '160k',
                    f'{OUT}/{cfg["file"]}_voice.m4a'], check=True)
    write_post(OUT)
    if do_verify:
        for tag in ('music', 'nomusic'):
            verify(f'{OUT}/{tag}.wav', tag, OUT)
    if audio_only:
        return OUT
    render_parallel(clips, caps, f'{OUT}/v', cfg, workers=int(os.environ.get('DC_WORKERS', '4')))
    for vid in ('captions', 'clean'):
        for tag in ('music', 'nomusic'):
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{OUT}/v_{vid}_video.mp4', '-i', f'{OUT}/{tag}.wav', '-c:v', 'copy',
                            '-af', 'volume=2dB,alimiter=limit=0.89', '-c:a', 'aac', '-b:a', '192k', '-shortest',
                            '-movflags', '+faststart', f'{OUT}/{cfg["file"]}_{vid}_{tag}.mp4'], check=True)
    flicker_check(f'{OUT}/v_clean_video.mp4', [t for _, t, _ in pl])
    cut.contact_sheet(f'{OUT}/v_captions_video.mp4', f'{OUT}/sheet.png', every=2.0, cols=8, thumb=150)
    for vid in ('captions', 'clean'):
        os.remove(f'{OUT}/v_{vid}_video.mp4')
    print('done v3', f'{total:.1f} s ->', OUT)
    return OUT


def write_post(out):
    p = POST['v3']
    txt = f"""TITLE (suggestion)
{p['title']}

DESCRIPTION
{p['body']}
{p['tags']}
"""
    open(f'{out}/{CFG["file"]}_post.txt', 'w').write(txt)


def deliver(root=REAL_FILM):
    cfg = CFG
    OUT = f'{TT}/out' + ('' if root == REAL_FILM else '_' + os.path.basename(root.rstrip('/')))
    dst = ARCH
    files = [f'{cfg["file"]}_{v}_{t}.mp4' for v in ('captions', 'clean') for t in ('music', 'nomusic')]
    files += [f'{cfg["file"]}.srt', f'{cfg["file"]}_voice.m4a', f'{cfg["file"]}_post.txt']
    for f in files:
        src = f'{OUT}/{f}'
        if not os.path.exists(src):
            raise SystemExit('missing output ' + src)
        if f.endswith('.mp4') and os.path.getsize(src) > 90 * 2 ** 20:            # GitHub: < 95 MB per file
            half = json.load(open(f'{OUT}/timeline.json'))['total'] / 2
            base = f[:-4]
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-c', 'copy', '-map', '0', '-f', 'segment',
                            '-segment_times', f'{half:.2f}', '-reset_timestamps', '1', '-segment_start_number', '1',
                            f'{dst}/{base}_part%d.mp4'], check=True)
            print('  split (too big):', f)
        else:
            shutil.copy(src, f'{dst}/{f}')
    shutil.copy(f'{OUT}/sheet.png', f'{dst}/{cfg["file"]}_contact_sheet.png')
    print('delivered v3 ->', dst)


if __name__ == '__main__':
    a = sys.argv[1:]
    flags = {x for x in a if x.startswith('--')}
    root = a[a.index('--film') + 1] if '--film' in a else REAL_FILM
    PARTIAL = '--partial' in flags
    ENDCARD = CARDS + '/endcard' + ('' if root == REAL_FILM else '_' + os.path.basename(root.rstrip('/')))
    if not os.path.isdir(ENDCARD) or '--endcard' in flags:
        subprocess.run([sys.executable, HERE + '/endcard.py', root, ENDCARD], check=True)
    build(plan_only='--plan' in flags, audio_only='--audio' in flags, root=root, do_verify='--no-verify' not in flags)
    if '--deliver' in flags and '--plan' not in flags and '--audio' not in flags:
        deliver(root)
