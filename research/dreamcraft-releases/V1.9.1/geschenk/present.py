"""Writes the Christmas present into the pack's Quest Icons options.  present.py CHECK|WRITE --out FILE [--from MM-DD] [--to MM-DD]
CHECK only tests ids and page lengths.  FILE = the pack_options.json of the release's overlay or of a test copy, never the one in the (public) repository before Christmas."""
import json, re, sys
SP = '/tmp/claude-0/s/227496826151/scratchpad/'
F = SP + 'p1/wt/pack/overrides/config/questsicons/pack_options.json'
T = lambda t, c=None, **k: dict({'text': t}, **({'color': c} if c else {}), **k)
LORE = [T('A Christmas present', 'gold', italic=False)]


def it(i, n=1, lore=False, name=None, **comp):
    d = {'id': i if ':' in i else 'minecraft:' + i}
    if n > 1: d['count'] = n
    c = dict(comp)
    if name: c['minecraft:custom_name'] = name
    if lore: c['minecraft:lore'] = LORE
    if c: d['components'] = c
    return d


H = 'mcwholidays:'
TREE = H + 'colorful_decorated_christmas_tree_'
PAGES = [
    [T('Merry Christmas!\n\n', 'dark_red', bold=True), T('Thank you for playing Dreamcraft.\n\nIn this box: a slingshot, boots made of slime and a steak that never runs out.\n\nTurn the page to see how they work.', 'black')],
    [T('Slime Slingshot\n', 'dark_green', bold=True), T('Stand still, aim at the ground in front of you, pull it like a bow and let go. You fly the other way.\n\n', 'black'),
     T('Slime Boots\n', 'dark_green', bold=True), T('For the landing: you bounce. Sneak to land softly.', 'black')],
    [T('Infinite Steak\n', 'dark_green', bold=True), T('Eat it. It grows back in 20 seconds.\n\n', 'black'),
     T('Christmas tree\n', 'dark_green', bold=True), T('Four parts, from the ground up: base, bottom, middle, top.\n\n', 'black'), T('Have a lovely time!', 'dark_red')],
]
BOOK = it('written_book', **{'minecraft:written_book_content': {'title': 'Merry Christmas!', 'author': 'Dreamcraft', 'pages': [dict(T(''), extra=p) for p in PAGES]}})
RED, GREEN, GOLD, WHITE = 0xD42426, 0x2E8B3D, 0xFFD24A, 0xFFFFFF
FIRE = it('firework_rocket', 16, name=T('Christmas Firework', 'green', italic=False), **{'minecraft:fireworks': {'flight_duration': 2, 'explosions': [
    {'shape': 'star', 'colors': [RED, GOLD], 'fade_colors': [WHITE], 'has_trail': True, 'has_twinkle': True},
    {'shape': 'large_ball', 'colors': [GREEN, WHITE], 'has_twinkle': True}]}})
CONTENTS = [
    it(H + 'colorful_string_lights', 16), it(H + 'wreath_wall_deco_1', 2), it(H + 'red_stocking', 2), it(H + 'big_red_present'), BOOK,
    it(H + 'big_green_present'), it(H + 'candy_cane', 4), it(H + 'snowman_with_santa_hat'), it(H + 'snowman_bottom'),
    it('farmersdelight:hot_cocoa', 4), it('ubesdelight:cookie_ginger', 16), it('tamacraft:golden_biscuit', 2),
    it('raft:slime_slingshot', lore=True), it('raft:infinite_steak', lore=True), it('raft:slime_boots', lore=True),
    it('nameless_trinkets:mysterious_trinket'), it('questsicons:rare_crate'), it('experience_bottle', 16),
    it(TREE + 'base'), it(TREE + 'bottom'), it(TREE + 'middle'), it(TREE + 'top'), FIRE,
    it('waystones:warp_scroll', 2), it('immersive_melodies:tiny_drum'), it('ironfurnaces:item_xmas'), it('diamond', 3)]
TUNE = '10 . 10 . 10 . . . 10 . 10 . 10 . . . 10 . 13 . 6 . . 8 10 . . . . . . . 11 . 11 . 11 . . 11 11 . 10 . 10 . 10 10 13 . 13 . 11 . 8 . 6 . . . . . . .'
PRESENT = {
    'id': 'christmas', 'from': '12-24', 'to': '12-25', 'extra_hours_on_servers': 9,
    'title': T('Merry Christmas!', 'red', bold=True),
    'subtitle': T('There is a present for you', 'green'),
    'message': dict(T(''), extra=[T('Merry Christmas! ', 'red', bold=True), T('A present is waiting in your inventory, or at your feet if your pockets are full. Put it down and open it.', 'green')]),
    'wrapping': it('chest', name=T('Christmas Present', 'red', bold=True, italic=False), **{'minecraft:lore': [T('Put it down and open it', 'gray', italic=False)]}),
    'contents': CONTENTS, 'tune': TUNE, 'snow': True}


def check():
    sys.path.insert(0, SP + 'base/design')
    items = json.load(open(SP + 'maj/rc180/regdump.json'))['items']; items = set(items)
    new = {'raft:slime_slingshot', 'raft:infinite_steak', 'raft:slime_boots'}
    bad = [q['id'] for q in CONTENTS if q['id'] not in items | new]
    assert len(CONTENTS) == 27 and not bad, (len(CONTENTS), bad)
    assert len(TUNE.split()) == 64
    from PIL import ImageFont  # noqa: F401  (only to say early that PIL is there)
    W = {}
    exec(open(SP + 'xmas/width.py').read(), W)
    for i, p in enumerate(PAGES):
        n = W['lines'](p); print('page', i + 1, 'lines', n); assert n <= 14
    print('ok', len(CONTENTS), 'slots')


if __name__ == '__main__':
    check()
    if sys.argv[1] == 'WRITE':
        s = open(F, encoding='utf-8').read(); d = json.loads(s)
        if '--from' in sys.argv: PRESENT['from'] = sys.argv[sys.argv.index('--from') + 1]
        if '--to' in sys.argv: PRESENT['to'] = sys.argv[sys.argv.index('--to') + 1]
        out = sys.argv[sys.argv.index('--out') + 1]; assert 'p1/wt' not in out
        s = re.sub(r',\n  "presents": \[.*\n  \]\n\}\s*$', '\n}\n', s, flags=re.S)
        one = lambda q: json.dumps(q, ensure_ascii=False)
        body = ['      ' + json.dumps(k) + ': ' + (one(v) if k != 'contents' else '[\n        ' + ',\n        '.join(one(q) for q in v) + '\n      ]') for k, v in PRESENT.items()]
        s = s.rstrip(); assert s.endswith('\n}'); s = s[:-2] + ',\n  "presents": [\n    {\n' + ',\n'.join(body) + '\n    }\n  ]\n}\n'
        q = json.loads(s); assert q.pop('presents') == [PRESENT] and q == {k: v for k, v in d.items() if k != 'presents'}
        import os; os.makedirs(os.path.dirname(out), exist_ok=True); open(out, 'w', encoding='utf-8').write(s); print('written', out)
