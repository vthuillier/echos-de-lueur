"""Décors et police. Les personnages sont dans gens.py. Tout est dessiné ici, sans image externe."""

import numpy as np
from pix import Art, ramp, hexc, mix
from gens import LOOKS  # noqa: F401  (les autres outils le lisent ici)

# ---------- police ----------
F = {
    'A': '5ehhvhhh',
    'B': '5uhhuhhu',
    'C': '5ehggghe',
    'D': '5uhhhhhu',
    'E': '4f88e88f',
    'F': '4f88e888',
    'G': '5ehgnhhe',
    'H': '5hhhvhhh',
    'I': '37222227',
    'J': '41111196',
    'K': '5hikokih',
    'L': '4888888f',
    'M': '5hrllhhh',
    'N': '5hpljhhh',
    'O': '5ehhhhhe',
    'P': '5uhhuggg',
    'Q': '5ehhhlid',
    'R': '5uhhukih',
    'S': '5fgge11u',
    'T': '5v444444',
    'U': '5hhhhhhe',
    'V': '5hhhhha4',
    'W': '5hhhllrh',
    'X': '5hha4ahh',
    'Y': '5hha4444',
    'Z': '5v1248gv',
    '0': '46999996',
    '1': '32622227',
    '2': '4691248f',
    '3': '4e11611e',
    '4': '426aaf22',
    '5': '4f8e1196',
    '6': '4688e996',
    '7': '4f112244',
    '8': '46996996',
    '9': '46997116',
    'a': '40061797',
    'b': '488e999e',
    'c': '40078887',
    'd': '41179997',
    'e': '40069f87',
    'f': '33474444',
    'g': '4007999716',
    'h': '488e9999',
    'i': '11011111',
    'j': '2101111112',
    'k': '4889aca9',
    'l': '22222221',
    'm': '500qllll',
    'n': '400e9999',
    'o': '40069996',
    'p': '400e999e88',
    'q': '4007999711',
    'r': '30056444',
    's': '4007861e',
    't': '34474443',
    'u': '40099997',
    'v': '500hhha4',
    'w': '500hhlla',
    'x': '40099699',
    'y': '4009999716',
    'z': '400f248f',
    '.': '10000001',
    'ıx': '',
    '"': '355',
    '!': '11111101',
    '?': '46912202',
    "'": '111',
    ',': '200000112',
    ':': '10010001',
    ';': '200100112',
    '-': '30007',
    '+': '3002720',
    '/': '31122244',
    '(': '21222221',
    ')': '22111112',
    '%': '5pp248jj',
    '«': '4005a5',
    '»': '400a5a',
    '…': '5000000l',
    '*': '3525',
    '=': '300707',
    '>': '30042124'[:1] + '0042124',
    '_': '40000000f',
}


def font():
    G = {}
    B = lambda c: int(c, 32)
    for k, v in F.items():
        if len(k) > 1:
            continue
        r = [B(c) for c in v[1:]]
        G[k] = (int(v[0]), [0, 0] + r + [0] * (9 - len(r)))
    G['œ'] = (7, [0, 0, 0, 0, 0b0110110, 0b1001001, 0b1001111, 0b1001000, 0b0110111, 0, 0])
    G[' '] = (2, [0] * 11)
    acc = {'´': [2, 4], '`': [4, 2], '^': [6, 9], '¨': [9, 0]}

    def add(ch, base, a):
        w, r = G[base]
        r = list(r)
        if base == 'i':
            w, r = 3, [0, 0, 0, 0, 2, 2, 2, 2, 2, 0, 0]
            A = {'^': [2, 5], '¨': [5, 0]}[a]
        else:
            A = acc[a]
        if base.isupper():
            r[0] = A[0] if a != '^' else 6
        else:
            r[1], r[2] = A
        G[ch] = (w, r)

    for ch, b, a in [
        ('é', 'e', '´'),
        ('è', 'e', '`'),
        ('ê', 'e', '^'),
        ('ë', 'e', '¨'),
        ('à', 'a', '`'),
        ('â', 'a', '^'),
        ('ù', 'u', '`'),
        ('û', 'u', '^'),
        ('ü', 'u', '¨'),
        ('ô', 'o', '^'),
        ('ö', 'o', '¨'),
        ('î', 'i', '^'),
        ('ï', 'i', '¨'),
        ('É', 'E', '´'),
        ('È', 'E', '`'),
        ('Ê', 'E', '^'),
        ('À', 'A', '`'),
        ('Ô', 'O', '^'),
    ]:
        add(ch, b, a)
    for ch, b in (('ç', 'c'), ('Ç', 'C')):
        w, r = G[b]
        r = list(r)
        r[9] = 2
        r[10] = 4
        G[ch] = (w, r)
    out = []
    for i in range(256):
        c = chr(i) if i not in (1, 2) else {1: 'œ', 2: '…'}[i]
        w, r = G.get(c, (0, [0] * 11))
        out.append([w] + r)
    return out


def small(kind):
    if kind == 'claude':
        a = Art('#ff9f55', '#fff1d0', '#e2603f', w=16, h=16)
        a.b([(8, 0), (12, 5), (14, 10), (11, 15), (5, 15), (2, 10), (4, 5)], 'A').e(8, 11, 3.6, 3.2, 'B', noline=1)
        a.e(6.5, 10.6, 0.8, 1.2, 1, noline=1).e(9.5, 10.6, 0.8, 1.2, 1, noline=1)
        return a
    if kind == 'item':
        a = Art('#e8604c', '#ffffff', '#ffd84a', w=16, h=16)
        a.p([(2, 6), (14, 6), (14, 15), (2, 15)], 'A').p([(1, 4), (15, 4), (15, 8), (1, 8)], 'A').p(
            [(7, 4), (10, 4), (10, 15), (7, 15)], 'C', flat=1
        )
        return a
    if kind == 'livre':
        a = Art('#4f94e0', '#ffffff', '#a8693f', w=16, h=16)
        a.p([(3, 9), (13, 9), (11, 15), (5, 15)], 'C').p([(1, 3), (8, 5), (15, 3), (15, 9), (8, 11), (1, 9)], 'A').p(
            [(2, 2), (8, 4), (14, 2), (14, 7), (8, 9), (2, 7)], 'B', flat=1
        ).l([(8, 4), (8, 9)], 0.6, 0.6, 1, noline=1)
        return a
    if kind == 'statue':
        a = Art('#a9b4cc', '#dfe6f2', '#5a6380', w=16, h=24)
        a.p([(2, 18), (14, 18), (15, 23), (1, 23)], 'C').b([(8, 6), (13, 12), (12, 19), (4, 19), (3, 12)], 'A').e(
            8, 6, 4.5, 5, 'B'
        ).e(6.5, 6, 0.7, 1, 1, noline=1).e(9.5, 6, 0.7, 1, 1, noline=1)
        return a
    if kind == 'fuite':  # un filet d'eau entre deux pierres, et sa flaque
        a = Art('#5a95dc', '#d9f3ff', '#98a0b4', w=16, h=16)
        a.p([(1, 1), (15, 1), (15, 6), (1, 6)], 'C').e(8, 12, 7, 3, 'A').p([(6, 4), (10, 4), (11, 12), (5, 12)], 'B')
        return a
    if kind == 'lampion':  # une lampe de barque, éteinte, au bout d'un piquet
        a = Art('#c8553d', '#fff0c0', '#8a5a3c', w=16, h=24)
        a.p([(7, 10), (9, 10), (9, 23), (7, 23)], 'C').b([(8, 1), (13, 5), (13, 10), (8, 14), (3, 10), (3, 5)], 'A')
        a.e(8, 7.5, 2.4, 3, 'B', noline=1)
        return a
    if kind == 'souche':  # une vieille souche au creux de laquelle on parle
        a = Art('#9a6a42', '#e2bf7e', '#5dbb62', w=16, h=16)
        a.p([(2, 6), (14, 6), (15, 15), (1, 15)], 'A').e(8, 6, 6, 3, 'B').e(8, 6, 2.6, 1.3, 1, noline=1)
        a.e(3, 13, 2.5, 1.6, 'C', noline=1)
        return a
    if kind == 'lampe':
        a = Art('#ffd84a', '#fff6d0', '#5a6380', w=16, h=24)
        a.p([(3, 17), (13, 17), (15, 23), (1, 23)], 'C').p([(3, 4), (13, 4), (13, 17), (3, 17)], 'B').b(
            [(8, 5), (11, 10), (10, 15), (6, 15), (5, 10)], 'A'
        ).p([(2, 2), (14, 2), (14, 5), (2, 5)], 'C')
        return a


# ---------- icônes de type (particules) ----------
def type_icons():
    cs = [
        ('#2fb8a6', 't'),
        ('#ffc93a', 'z'),
        ('#a48cf0', 's'),
        ('#8d93a6', 'o'),
        ('#f0675a', 'h'),
        ('#4f94e0', 'v'),
        ('#e9e4d8', 'c'),
    ]
    out = []
    for col, k in cs:
        a = Art(col, '#ffffff', col, w=16, h=16)
        if k == 't':
            a.p([(8, 1), (15, 14), (1, 14)], 'A').p([(8, 6), (11, 12), (5, 12)], 2, noline=1)
        if k == 'z':
            a.p([(9, 0), (2, 9), (7, 9), (5, 16), (14, 6), (9, 6)], 'A')
        if k == 's':
            a.p(
                [(8, 0), (10, 6), (16, 6), (11.5, 9.5), (13, 15.5), (8, 12), (3, 15.5), (4.5, 9.5), (0, 6), (6, 6)],
                'A',
            )
        if k == 'o':
            a.e(8, 8, 7, 7, 'A').e(8, 8, 3.6, 3.6, 1, noline=1)
        if k == 'h':
            a.b([(8, 14), (2, 8), (2, 4), (5, 2), (8, 5), (11, 2), (14, 4), (14, 8)], 'A')
        if k == 'v':
            a.b([(8, 2), (14, 4), (14, 10), (8, 12), (4, 15), (4, 11), (2, 9), (2, 4)], 'A').l(
                [(5, 7), (11, 7)], 0.8, 0.8, 2, noline=1
            )
        if k == 'c':
            a.e(8, 8, 6, 6, 'A')
        out.append((a.render(), a.pal))
    return out


# ---------- palettes de décor ----------
def tint(p, c, t):
    return [p[0]] + [mix(x, hexc(c), t) for x in p[1:]]


def full(l):
    l = [hexc(x) if isinstance(x, str) else x for x in l]
    return l + [(0, 0, 0)] * (16 - len(l))


GROUND = full(
    [
        '#78c850',
        '#4a9a4c',
        '#66b954',
        '#7ccb5e',
        '#97db72',
        '#c79a5c',
        '#e2bf7e',
        '#f0d79b',
        '#3673c4',
        '#4a90dc',
        '#6fb4ee',
        '#d9f3ff',
        '#3a6a48',
        '#f0675a',
        '#ffe27a',
        '#ffffff',
    ]
)
SNOW = full(
    [
        '#e8f0fa',
        '#b9cbe2',
        '#d9e5f3',
        '#e9f1fa',
        '#ffffff',
        '#a6a3b8',
        '#c3c1d2',
        '#d9d8e4',
        '#3a6fae',
        '#5a95cc',
        '#86bde4',
        '#eefaff',
        '#7d93b5',
        '#e2605f',
        '#9adcf0',
        '#ffffff',
    ]
)


def nature(g):
    return Art(g, '#9a6a42', '#98a0b4', '#ff7f8f').pal + []


BUILD = lambda roof, wall, wood, acc: Art(roof, wall, wood, acc).pal
INT = full(
    [
        '#1a1426',
        '#1a1426',
        '#ffffff',
        '#b98250',
        '#cf9a62',
        '#dfb07a',
        '#7d8fb8',
        '#a9bbdc',
        '#d3dff0',
        '#c9524a',
        '#e0705c',
        '#ffd9a0',
        '#6b4a35',
        '#4a3550',
        '#2c2140',
        '#8fd3e8',
    ]
)
CAVE = full(
    [
        '#1a1426',
        '#1a1426',
        '#ffffff',
        '#5a5478',
        '#6d6790',
        '#857fa8',
        '#3c3658',
        '#4b4570',
        '#a49fc4',
        '#3f8fa0',
        '#5fc9c8',
        '#c9fff2',
        '#2c2644',
        '#3a3355',
        '#221c38',
        '#ffd84a',
    ]
)
TOWER = full(
    [
        '#120d20',
        '#120d20',
        '#ffffff',
        '#4d4478',
        '#5b5190',
        '#6f64ac',
        '#8d85c6',
        '#b3aee0',
        '#e2ddff',
        '#b04a9c',
        '#ff7ad0',
        '#ffd0ee',
        '#2e2750',
        '#3b3266',
        '#1c1533',
        '#a5f0ff',
    ]
)
PH = full(
    [
        '#1a1426',
        '#1a1426',
        '#ffffff',
        '#d9c9a8',
        '#e8dcc0',
        '#f5edd8',
        '#5b86b8',
        '#8fb4dc',
        '#cfe4f6',
        '#e08a3c',
        '#ffb95a',
        '#ffe7a8',
        '#6b4a35',
        '#4a3f5c',
        '#2c2140',
        '#8fd3e8',
    ]
)

OUT = ('day', 'forest', 'snow', 'dusk', 'dawn', 'sand', 'marsh', 'lava')
SAND = full(
    [
        '#ecd08a',
        '#c09050',
        '#dcb870',
        '#ecd08c',
        '#f8e4a8',
        '#b88a5a',
        '#d0a674',
        '#e2c08c',
        '#2f8fa8',
        '#48b0c0',
        '#78d0d4',
        '#e0fff4',
        '#8a6a40',
        '#f0675a',
        '#ffe27a',
        '#ffffff',
    ]
)
LAVA = full(
    [
        '#6a4a4c',
        '#3c262c',
        '#583a3e',
        '#6c4c4e',
        '#866462',
        '#8a7a78',
        '#a4928c',
        '#beaca2',
        '#c8401c',
        '#f07020',
        '#ffb030',
        '#fff0a0',
        '#2c1a20',
        '#ff7a3a',
        '#ffe27a',
        '#ffffff',
    ]
)
BIB = full(
    [
        '#1a1426',
        '#1a1426',
        '#ffffff',
        '#7a4f46',
        '#8a5c50',
        '#9c6e5e',
        '#5a4a68',
        '#786488',
        '#9c88a8',
        '#3f6a8c',
        '#5488ac',
        '#ffd9a0',
        '#3c2834',
        '#3a2a40',
        '#241a30',
        '#8fd3e8',
    ]
)
BLA = full(
    [
        '#e8e8f4',
        '#8a88a8',
        '#ffffff',
        '#dcdcec',
        '#ececf6',
        '#fafaff',
        '#b0b0cc',
        '#ccccde',
        '#f4f4fc',
        '#c8d8f4',
        '#dce8fc',
        '#ffffff',
        '#a8a8c4',
        '#d0d0e2',
        '#ffffff',
        '#8fb8ff',
    ]
)
ENG = full(
    [
        '#0c1c30',
        '#0c1c30',
        '#ffffff',
        '#2a5870',
        '#34687e',
        '#4a8494',
        '#1c4058',
        '#28566c',
        '#5c9ca8',
        '#3f8fa0',
        '#5fc9c8',
        '#c9fff2',
        '#143048',
        '#1c3c54',
        '#0a1828',
        '#ffd84a',
    ]
)


def moods():
    base = dict(
        day=(GROUND, '#4cae5c'),
        forest=(tint(GROUND, '#1d3a5c', 0.30), '#2f8a5e'),
        snow=(SNOW, '#cfe3ee'),
        dusk=(tint(GROUND, '#7a3a7c', 0.30), '#7a6fae'),
        dawn=(tint(GROUND, '#ffb08a', 0.22), '#8fae58'),
        sand=(SAND, '#6f9a4a'),
        marsh=(tint(GROUND, '#2f4a3c', 0.48), '#4f7a58'),
        lava=(LAVA, '#7a4a5a'),
    )
    out = {}
    for k, (g, leaf) in base.items():
        P = [
            g,
            nature(leaf),
            BUILD('#e0604f', '#fbeed2', '#8a5a3c', '#9ee0ff'),
            BUILD('#4a83d0', '#fbeed2', '#8a5a3c', '#9ee0ff'),
            BUILD('#f0679a', '#fff6ee', '#8a5a3c', '#9ee0ff'),
            BUILD('#f0b03a', '#fbeed2', '#8a5a3c', '#9ee0ff'),
            BUILD('#e0604f', '#fffaf0', '#5a6380', '#ffe27a'),
            BUILD('#5a4a8c', '#9a92c8', '#33284f', '#ff7ad0'),
        ]
        if k == 'snow':
            P[1] = Art('#dbe9f4', '#8a6a52', '#98a0b4', '#e2605f').pal
            P[1][3:5] = [hexc('#3f7f78'), hexc('#6fb0a4')]
        if k == 'lava':
            P[7] = BUILD('#c8c8e0', '#f4f4fc', '#6a6890', '#8fb8ff')
        if k in ('forest', 'dusk'):
            P = [P[0]] + [tint(x, '#1d3a5c' if k == 'forest' else '#7a3a7c', 0.22) for x in P[1:]]
        out[k] = P
    for k, g in (
        ('int', INT),
        ('cave', CAVE),
        ('tower', TOWER),
        ('phare', PH),
        ('englouti', ENG),
        ('bibli', BIB),
        ('blanc', BLA),
    ):
        f = Art('#b9793f', '#6fa8dc', '#d9574c', '#ffe27a').pal
        if k == 'tower':
            f = Art('#7a6fc0', '#a5f0ff', '#d0559c', '#ff7ad0').pal
        if k == 'cave':
            f = Art('#6d6790', '#5fc9c8', '#8d86b4', '#c9fff2').pal
        if k == 'englouti':
            f = Art('#34687e', '#5fc9c8', '#4a8494', '#c9fff2').pal
        if k == 'blanc':
            f = Art('#d8d8ea', '#b8d0f8', '#c0b8e0', '#8fb8ff').pal
        out[k] = [g, f] + [f] * 6
    return out


# ---------- sols ----------
def h2(x, y, s=0):
    return ((x * 73856093) ^ (y * 19349663) ^ (s * 83492791)) >> 3 & 0xFFFF


def edge(px, py, n):
    """distance au bord pour un pixel 0..15 ; n(dx,dy) vrai si même matière."""
    sx = -1 if px < 8 else 1
    sy = -1 if py < 8 else 1
    dx = px if px < 8 else 15 - px
    dy = py if py < 8 else 15 - py
    a, b = n(sx, 0), n(0, sy)
    if a and b:
        return 99 if n(sx, sy) else (dx * dx + dy * dy) ** 0.5 - 1
    if not a and not b:
        if dx < 6 and dy < 6:
            return 6 - ((6 - dx) ** 2 + (6 - dy) ** 2) ** 0.5
        return min(dx, dy)
    return dx if not a else dy


def grass(x, y, cx, cy):
    v = h2(cx, cy) % 9
    c = 3
    if v < 5:
        ox, oy = ((3, 4), (9, 9), (5, 10), (10, 3), (2, 8))[v]
        if (x - ox, y - oy) in ((0, 0), (3, 0), (1, 1), (2, 2)):
            c = 4
        if (x - ox, y - oy) in ((0, 1), (1, 2), (3, 1), (2, 3)):
            c = 2
    if v in (1, 3, 6) and (x - 11, y - 12) in ((0, 0), (1, 1), (2, 0)):
        c = 2
    if v == 7:  # petit caillou
        if (x - 8, y - 7) in ((0, 0), (1, 0)):
            c = 4
        if (x - 8, y - 7) in ((0, 1), (1, 1), (2, 1)):
            c = 2
    if v == 8 and 3 < x < 13 and 4 < y < 12 and (x * 3 + y * 5) % 11 == 0:
        c = 2
    return c


def path(x, y, cx, cy):
    v = h2(cx, cy, 3) % 6
    for k, (ox, oy) in enumerate(((3, 3), (11, 6), (6, 12))):
        if (v >> k) & 1 or v == 5:
            if (x - ox, y - oy) in ((0, 0), (1, 0)):
                return 7
            if (x - ox, y - oy) in ((0, 1), (1, 1), (2, 0)):
                return 5
    return 6


def plaza(x, y):
    r = y // 8
    xx = (x + (r % 2) * 8) % 16
    return 5 if y % 8 == 7 or xx == 15 else (7 if y % 8 == 0 or xx == 0 else 6)


def water(x, y, t=0):
    """Deux vaguelettes qui s'allongent et se retirent l'une après l'autre. t : image, de 0 à 3."""
    for ox, oy, d in ((5, 4, 0), (12, 11, 2)):
        l = (1, 2, 3, 2)[(t + d) % 4]
        dx, dy = (x - ox + 8) % 16 - 8, y - oy
        if dy == -1 and -l < dx <= l - 1 or dy == 0 and dx in (-l, l):
            return 11 if l == 3 and dx in (-1, 0) else 10
        if dy == 0 and -l < dx < l or dy == 1 and l == 3 and abs(dx) < 2:
            return 8
    if (x + y * 5 + t * 4) % 16 == 0 and y in (0, 7, 8, 15):
        return 8 if y & 7 else 10
    return 9


def ground_px(kind, x, y, cx, cy, n, t=0):
    """Un pixel de sol. t : image de l'animation, de 0 à 3 (eau et fleurs)."""
    if kind in '.':
        return grass(x, y, cx, cy)
    if kind == ',':
        for ox, oy, c in ((3, 3, 13), (11, 5, 14), (6, 11, 15)):
            if t > 1 and y < oy + 2:  # les têtes penchent sous le vent
                ox += 1
            if abs(x - ox) + abs(y - oy) == 1:
                return c
            if (x, y) == (ox, oy):
                return 14 if c != 14 else 13
            if (x, y) in ((ox, oy + 2), (ox + 1, oy + 2)):
                return 1
        return grass(x, y, 1, 0)
    if kind in ':_':
        d = edge(x, y, n)
        if d < 1:
            return 2
        if d < 2:
            return 5
        return path(x, y, cx, cy) if kind == ':' else plaza(x, y)
    if kind == '~':
        d = edge(x, y, n)
        if d < 1:
            return 12
        if d < 2.4:
            return 5
        f = d - (4, 4.8, 5.4, 4.8)[t]  # l'écume avance et recule
        if f < 0:
            return 11 if f > -1.6 else 10
        return water(x, y, t)
    return 3


def inner_px(k, x, y, cx, cy, below, style):
    """sols et murs d'intérieur"""
    if k == 'w':
        if not below:
            return 14 if y > 1 else 13
        if style == 'cave':
            v = h2(x // 4 + cx * 4, y // 4 + cy * 4) % 4
            if y > 13:
                return 12
            if y < 2:
                return 8
            return 6 if (x + y // 4 * 3) % 8 == 0 or y % 5 == 4 else (7 if v else 5)
        if y < 1:
            return 13
        if y > 12:
            return 12 if y > 13 else 13
        if style == 'tower':
            return 10 if x in (7, 8) and 3 < y < 10 else (6 if (x % 8 == 0) else 7 if y % 6 else 6)
        return 6 if y == 12 or x % 8 == 0 else (8 if y < 3 else 7)
    if k == 'r':
        return 11 if x % 16 in (2, 13) and y % 4 < 2 else (9 if (x + y) % 8 == 0 else 10)
    if style == 'cave':
        v = h2(cx, cy) % 6
        if v == 1 and (x - 4, y - 6) in ((0, 0), (1, 0), (2, 1)):
            return 3
        if v == 2 and (x - 10, y - 9) in ((0, 0), (1, 0)):
            return 5
        return 4
    if style == 'tower':
        return 3 if x == 15 or y == 15 else (5 if x == 0 or y == 0 else 4)
    if style == 'phare':
        return (4 if ((x // 8 + y // 8) % 2) else 5) if x % 8 and y % 8 else 3
    return 3 if y % 8 == 7 or (x + (y // 8) * 7) % 16 == 0 else (5 if y % 8 == 0 else 4)


# ---------- objets ----------
class Px:
    def __init__(s, w, h):
        s.a = np.zeros((h, w), np.uint8)

    def r(s, x, y, w, h, c):
        s.a[max(0, y) : max(0, y + h), max(0, x) : max(0, x + w)] = c
        return s

    def box(s, x, y, w, h, c, o=1):
        return s.r(x, y, w, h, o).r(x + 1, y + 1, w - 2, h - 2, c)


def leaves(g, seed=1):
    """grappes de feuilles : une touche claire bordée de sombre, posée en quinconce"""
    o = g.copy()
    H, W = g.shape
    for y in range(2, H - 3):
        for x in range(1, W - 2):
            if (x + (y // 3 % 2) * 3) % 6 == 1 and y % 3 == 0 and h2(x, y, seed) % 4:
                if g[y, x] in (4, 5) and g[y, x + 1] in (4, 5):
                    o[y, x] = o[y, x + 1] = g[y, x] + 1
                if g[y + 1, x + 1] in (4, 5):
                    o[y + 1, x + 1] = g[y + 1, x + 1] - 1
                if g[y + 1, x + 2] in (4, 5):
                    o[y + 1, x + 2] = g[y + 1, x + 2] - 1
    return o


def tree(big=1):
    if big:
        a = Art('#000', '#000', '#000', w=32, h=48)
        a.p([(12, 34), (20, 34), (21, 43), (25, 47), (7, 47), (11, 43)], 'B').l(
            [(15, 38), (14, 45)], 0.6, 0.6, 7, noline=1
        ).l([(18, 37), (18, 44)], 0.6, 0.6, 10, noline=1)
        a.b([(16, 16), (25, 22), (31, 32), (28, 40), (22, 39), (16, 42), (10, 39), (4, 40), (1, 32), (7, 22)], 'A').b(
            [(16, 8), (24, 14), (28, 25), (24, 31), (16, 33), (8, 31), (4, 25), (8, 14)], 'A'
        ).b([(16, 1), (22, 7), (24, 16), (20, 21), (12, 21), (8, 16), (10, 7)], 'A')
        return leaves(a.render())
    a = Art('#000', '#000', '#000', w=16, h=24)
    a.p([(6, 17), (10, 17), (12, 23), (4, 23)], 'B').b(
        [(8, 2), (13, 7), (15, 15), (12, 20), (4, 20), (1, 15), (3, 7)], 'A'
    )
    return leaves(a.render(), 2)


def bush():
    a = Art('#000', '#000', '#000', w=16, h=16)
    return leaves(
        a.b([(8, 3), (14, 6), (15, 12), (11, 15), (5, 15), (1, 12), (2, 6)], 'A')
        .e(5, 8, 1.5, 1.5, 15, noline=1)
        .e(11, 11, 1.5, 1.5, 15, noline=1)
        .e(10, 6, 1.2, 1.2, 15, noline=1)
        .render(),
        3,
    )


def rock():
    a = Art('#000', '#000', '#000', w=16, h=16)
    g = a.p([(1, 14), (2, 6), (6, 2), (12, 3), (15, 8), (15, 14), (10, 15.5), (4, 15.5)], 'C').render()
    for x, y, c in (
        (5, 6, 14),
        (6, 6, 14),
        (8, 8, 11),
        (9, 9, 11),
        (9, 10, 11),
        (11, 7, 12),
        (4, 10, 12),
        (5, 11, 12),
        (3, 13, 5),
        (4, 13, 6),
        (5, 13, 5),
    ):
        g[y, x] = c  # fissure et mousse
    return g


def fence(l, r):
    p = Px(16, 16).box(6, 3, 5, 12, 8 + 1)
    if l:
        p.r(0, 6, 6, 3, 9).r(0, 5, 6, 1, 1).r(0, 9, 6, 1, 1)
    if r:
        p.r(11, 6, 5, 3, 9).r(11, 5, 5, 1, 1).r(11, 9, 5, 1, 1)
    return p.a


def sign():
    p = Px(16, 16).box(6, 9, 4, 7, 8).box(1, 2, 14, 9, 9).r(3, 4, 10, 1, 7).r(3, 6, 8, 1, 7).r(3, 8, 9, 1, 7)
    return p.a


def lamp():
    p = Px(16, 32).box(6, 10, 4, 21, 12).box(3, 28, 10, 4, 12).box(3, 1, 10, 11, 15).r(4, 2, 8, 1, 2).r(6, 4, 4, 5, 2)
    return p.a


def tallg(t=0):
    g = np.zeros((16, 16), np.uint8)
    for ox, oy in ((0, 1), (8, 1), (4, 8), (12, 8), (-4, 8)):
        for x, y, c in [
            (3, 0, 6),
            (4, 1, 6),
            (3, 1, 5),
            (1, 2, 5),
            (2, 3, 5),
            (3, 2, 5),
            (3, 3, 5),
            (4, 2, 5),
            (4, 3, 4),
            (5, 3, 5),
            (6, 2, 6),
            (1, 3, 4),
            (2, 4, 5),
            (3, 4, 4),
            (4, 4, 5),
            (5, 4, 4),
            (6, 3, 4),
            (2, 5, 4),
            (3, 5, 3),
            (4, 5, 4),
            (5, 5, 3),
            (2, 6, 3),
            (3, 6, 3),
            (4, 6, 3),
            (5, 6, 3),
            (1, 4, 3),
            (6, 4, 3),
            (1, 5, 3),
            (6, 5, 3),
        ]:
            X, Y = (x + ox + (t > 1 and y < 3)) % 16, y + oy
            if 0 <= Y < 16:
                g[Y, X] = c
    return g


def house(kind):
    W, H = 80, 72
    p = Px(W, H)
    p.box(4, 34, 72, 37, 9).r(5, 35, 70, 3, 7).r(5, 66, 70, 4, 8)
    for y in range(4, 36):
        k = max(0, 6 - (y - 4) // 2) if y < 16 else 0
        p.r(k, y, W - 2 * k, 1, 1).r(k + 1, y, W - 2 * k - 2, 1, [6, 5, 5, 5, 5, 4, 3, 1][y % 8] if y < 34 else 3)
    p.r(6, 4, W - 12, 1, 1).r(7, 5, W - 14, 2, 6)
    for y in range(8, 34, 8):
        for x in range(((y // 8) % 2) * 5 + 4, W - 4, 10):
            p.r(x, y, 1, 6, 4)
    p.box(32, 46, 16, 25, 12).r(34, 48, 12, 21, 13).r(43, 58, 2, 2, 15).r(33, 46, 14, 2, 11).r(31, 69, 18, 2, 5)
    for x in (12, 54):
        p.box(x, 46, 14, 13, 15).r(x + 1, 47, 12, 2, 2).r(x + 6, 47, 2, 11, 1).r(x + 1, 52, 12, 1, 1).r(
            x - 1, 59, 16, 2, 12
        )
    for x in range(5, 75, 7):
        p.r(x, 67, 1, 3, 7).r(x + 3, 68, 3, 1, 9)  # pierres du soubassement
    for x in (8, 24, 51, 67):
        p.r(x + 1, 38, 3, 1, 10 if kind != 'C' else 8)  # crépi
    p.r(5, 36, 70, 1, 8)  # ombre du toit
    for x in (12, 54):
        p.r(x, 60, 14, 3, 1).r(x + 1, 61, 12, 1, 12)  # jardinière fleurie
        for i in range(5):
            p.r(x + 1 + i * 3, 58, 2, 2, (5, 15, 6)[i % 3])
    p.r(28, 47, 3, 5, 1).r(29, 48, 1, 3, 15)  # lanterne près de la porte
    p.r(36, 51, 8, 1, 11).r(36, 57, 8, 1, 11).r(39, 49, 1, 19, 11)  # planches de la porte
    for x in range(9, 72, 9):
        p.r(x, 5, 1, 2, 3)  # tuiles faîtières
    if kind == 'C':
        p.box(27, 14, 26, 20, 2)
        for y, (x0, w) in enumerate(
            [(33, 5), (32, 7), (32, 8), (32, 16), (33, 14), (34, 12), (35, 10), (36, 8), (37, 6), (38, 4), (39, 2)]
        ):
            p.r(x0, 18 + y, w, 1, 5)
        p.r(42, 18, 5, 1, 5).r(41, 19, 7, 1, 5).r(40, 20, 8, 1, 5)
    if kind == 'M':
        p.box(26, 14, 28, 20, 2).box(32, 21, 16, 10, 5).r(36, 17, 8, 1, 1).r(35, 18, 1, 3, 1).r(44, 18, 1, 3, 1)
        for i in range(8):
            p.r(6 + i * 9, 36, 5, 7, 5).r(6 + i * 9, 42, 5, 1, 1)
    if kind == 'N':  # théâtre : fronton, rideau rouge et deux masques
        p.box(20, 8, 40, 26, 15).r(21, 9, 38, 2, 2).r(24, 13, 32, 17, 1)
        for x in range(25, 55):
            d = min(x - 25, 54 - x)
            p.r(x, 14, 1, max(4, 15 - d), 5 if x % 4 else 3)
        p.box(27, 21, 11, 9, 2).box(42, 21, 11, 9, 2)
        p.r(29, 24, 2, 2, 1).r(34, 24, 2, 2, 1).r(30, 27, 5, 1, 1).r(44, 24, 2, 2, 1).r(49, 24, 2, 2, 1)
        p.r(45, 28, 5, 1, 1).r(44, 27, 1, 1, 1).r(50, 27, 1, 1, 1)
    if kind == 'B':  # maison de pêcheur : une bouée et un filet
        for x in range(18):
            for y in range(18):
                r = (x - 8.5) ** 2 + (y - 8.5) ** 2
                if 14 < r < 74:
                    p.a[13 + y, 31 + x] = 1 if r > 58 or r < 24 else (2 if (x < 9) == (y < 9) else 15)
        for y in range(38, 58, 4):
            for x in range(24 + y // 4 % 2 * 2, 31, 4):
                p.r(x, y, 2, 1, 12).r(x + 1, y + 1, 1, 2, 12)
    if kind == 'A':
        p.r(60, 0, 8, 12, 1).r(61, 1, 6, 11, 13)
        p.box(28, 16, 24, 16, 15).r(29, 17, 22, 2, 2).r(39, 17, 2, 14, 1)
    return p.a


def light():
    W, H = 64, 120
    p = Px(W, H)
    for y in range(30, 118):
        k = int(14 - (y - 30) * 10 / 88)
        p.r(k, y, W - 2 * k, 1, 1)
        band = ((y - 30) // 15) % 2
        w = W - 2 * k - 2
        for x in range(w):
            t = x / w
            p.a[y, k + 1 + x] = (
                (6 if t < 0.2 else 5 if t < 0.62 else 4) if band else (10 if t < 0.2 else 9 if t < 0.62 else 8)
            )
    p.box(4, 112, 56, 8, 13).r(5, 113, 54, 2, 14)
    p.box(8, 25, 48, 7, 13).r(9, 26, 46, 2, 14).box(16, 9, 32, 17, 15).r(17, 10, 30, 2, 2).r(26, 10, 2, 15, 12).r(
        37, 10, 2, 15, 12
    )
    for i, y in enumerate(range(0, 10)):
        p.r(32 - 6 - i * 2 if i < 8 else 12, y, (6 + i * 2) * 2 if i < 8 else 40, 1, 5 if i % 3 else 6)
    p.r(12, 9, 40, 1, 1)
    for y in range(34, 110, 15):
        p.r(int(14 - (y - 30) * 10 / 88) + 3, y, 3, 1, 2).r(40, y + 6, 5, 1, 4)  # pierres
    p.r(9, 24, 46, 1, 15)
    for x in range(10, 54, 5):
        p.r(x, 20, 1, 6, 1)  # garde-corps
    p.box(24, 94, 16, 25, 12).r(26, 96, 12, 22, 13).r(35, 106, 2, 2, 15).box(26, 54, 12, 14, 15).r(27, 55, 10, 2, 2)
    return p.a


def moulin():
    W, H = 64, 112
    p = Px(W, H)
    for y in range(44, 111):  # le corps, en pierre claire, s'élargit vers le bas
        k = int(18 - (y - 44) * 10 / 67)
        w = W - 2 * k - 2
        p.r(k, y, W - 2 * k, 1, 1)
        for x in range(w):
            t = x / w
            c = 10 if t < 0.3 else 9 if t < 0.72 else 8
            if y % 9 == 0 and c > 8 and (x + y) % 5:
                c -= 1
            p.a[y, k + 1 + x] = c
    for y in range(24, 46):  # le toit
        k = int(32 - (y - 24) * 18 / 21)
        p.r(k, y, W - 2 * k, 1, 1).r(k + 1, y, W - 2 * k - 2, 1, 5 if y % 5 else 4)
        p.r(k + 1, y, 3, 1, 6)
    p.box(25, 90, 14, 21, 12).r(27, 92, 10, 18, 13).r(34, 101, 2, 2, 15).box(27, 66, 10, 12, 15).r(28, 67, 8, 2, 2)
    p.r(9, 108, 46, 3, 12)
    for sx in (-1, 1):  # quatre ailes en croix
        for sy in (-1, 1):
            for i in range(5, 34):
                x, y = 32 + sx * i, 40 + sy * i
                p.r(x - 1, y - 1, 3, 3, 1)
                if i > 9:
                    for j in range(2, 9):
                        X = x + sx * sy * j * sy
                        Y = y - sx * sy * j * sx
                        if 0 <= X < W and 0 <= Y < H:
                            c = 1 if j == 8 or i in (10, 33) else (8 if i % 5 == 0 or j == 5 else 2)
                            p.r(X, Y, 1, 1, c)
                            if X + 1 < W and not p.a[Y, X + 1]:
                                p.a[Y, X + 1] = c
            for i in range(5, 34):
                p.r(32 + sx * i, 40 + sy * i, 1, 1, 13)
    return p.box(28, 36, 9, 9, 13).r(30, 38, 3, 3, 15).a


def tente():
    W, H = 80, 74
    p = Px(W, H)
    for y in range(8, 72):  # toile rayée qui tombe d'un mât
        t = (y - 8) / 63
        k = int(38 * (1 - t) ** 1.7) if y < 46 else max(1, 8 - (y - 46) // 3)
        w = W - 2 * k
        p.r(k, y, w, 1, 1)
        for x in range(k + 1, W - k - 1):
            u = (x - 40) / max(6, w / 2)
            b = int((u + 1) * 4.5)
            c = 5 if b % 2 else 10
            if u > 0.45:
                c -= 1
            if u < -0.55:
                c += 1 if c == 5 else 0
            p.a[y, x] = c
        if y in (44, 45, 46):
            for x in range(k + 1, W - k - 1):
                p.a[y, x] = 15 if (x // 4) % 2 else 1
    for i in range(20):  # l'entrée : deux pans relevés
        p.r(40 - i // 2 - 1, 50 + i, i + 2, 1, 13)
        p.r(40 - i // 2 - 3, 50 + i, 2, 1, 15).r(40 + i // 2 + 1, 50 + i, 2, 1, 15)
    p.r(39, 0, 2, 12, 12).r(41, 1, 10, 6, 1).r(41, 2, 9, 4, 5)
    p.r(2, 70, 76, 2, 1)
    return p.a


def mine():
    a = Art('#000', '#000', '#000', w=80, h=72)
    a.tex = 'pierre'
    a.b([(2, 71), (4, 44), (14, 26), (26, 10), (42, 4), (58, 12), (70, 28), (77, 46), (78, 71)], 'C')
    a.b([(6, 71), (9, 52), (22, 44), (28, 71)], 'C').b([(52, 71), (58, 46), (70, 50), (75, 71)], 'C')
    g = a.render()
    p = Px(80, 72)
    p.a[:] = g
    p.box(24, 38, 32, 33, 1).r(28, 44, 24, 27, 1)
    p.box(23, 36, 34, 7, 9).box(23, 42, 6, 29, 9).box(51, 42, 6, 29, 9).r(25, 38, 30, 1, 10)
    p.box(36, 45, 8, 9, 10).r(38, 47, 4, 5, 2)
    p.r(33, 60, 2, 11, 13).r(45, 60, 2, 11, 13)
    for y in (63, 67):
        p.r(30, y, 20, 2, 8)
    return p.a


def tower():
    W, H = 96, 136
    p = Px(W, H)
    for y in range(8, 134):
        k = int(26 - (y - 8) * 20 / 126)
        w = W - 2 * k - 2
        p.r(k, y, W - 2 * k, 1, 1)
        for x in range(w):
            t = x / w
            s = (x * 2 + y) % 46
            p.a[y, k + 1 + x] = 10 if s < 4 else (9 if t < 0.35 else 8 if t < 0.7 else 7)
        if y % 21 == 0:
            p.r(k, y, W - 2 * k, 2, 4)
    for i in range(12):
        p.r(48 - i * 2, i, i * 4 + 1, 1, 5)
    p.box(38, 30, 20, 24, 1).box(40, 32, 16, 20, 15).r(42, 34, 4, 14, 2).box(4, 128, 88, 8, 12).box(
        39, 108, 18, 27, 1
    ).r(41, 110, 14, 24, 11).r(47, 110, 2, 24, 15)
    return p.a


# meubles 16x16 sauf mention
def furn(k):
    p = Px(16, 16)
    if k == 'b':
        p = Px(16, 24).box(0, 0, 16, 24, 4)
        for y in (2, 9, 16):
            p.r(2, y, 12, 6, 1)
            for i, c in enumerate((13, 9, 15, 5, 10, 13)):
                p.r(2 + i * 2, y + (i % 3 == 1), 2, 6 - (i % 3 == 1), c)
        return p.a
    if k == 't':
        return p.box(0, 2, 16, 11, 5).r(1, 3, 14, 2, 6).box(1, 12, 4, 4, 4).box(11, 12, 4, 4, 4).a
    if k == 'd':
        return Px(16, 32).box(0, 2, 16, 30, 4).box(1, 4, 14, 9, 2).box(1, 12, 14, 18, 13).r(2, 13, 12, 2, 14).a
    if k == 'c':
        return p.box(0, 3, 16, 13, 4).r(0, 3, 16, 1, 1).r(0, 4, 16, 3, 6).r(0, 7, 16, 1, 3).a
    if k == 'p':
        a = Art('#000', '#000', '#000', w=16, h=24)
        a.p([(4, 16), (12, 16), (11, 23), (5, 23)], 'A').b([(8, 16), (1, 12), (2, 5)], 'B').b(
            [(8, 16), (15, 12), (14, 5)], 'B'
        ).b([(8, 16), (5, 8), (8, 1), (11, 8)], 'B')
        return a.render()
    if k == 'm':
        return (
            Px(16, 24)
            .box(0, 2, 16, 22, 8)
            .box(2, 4, 12, 9, 1)
            .r(4, 6, 8, 1, 15)
            .r(4, 8, 5, 1, 15)
            .r(4, 10, 7, 1, 15)
            .r(3, 15, 3, 3, 13)
            .r(8, 15, 5, 1, 10)
            .r(8, 17, 5, 1, 10)
            .a
        )
    if k == 'k':
        a = Art('#000', '#000', '#000', w=16, h=24)
        a.p([(8, 1), (13, 9), (11, 22), (5, 22), (3, 9)], 'B').p([(3, 14), (6, 17), (5, 23), (1, 22)], 'B').p(
            [(13, 15), (15, 19), (14, 23), (10, 23)], 'B'
        )
        return a.render()
    if k == '>':
        for i in range(4):
            p.r(1, i * 4, 14, 4, 3 + i).r(1, i * 4 + 3, 14, 1, 1)
        return p.r(0, 0, 1, 16, 1).r(15, 0, 1, 16, 1).a
    if k == '<':
        return p.box(0, 0, 16, 16, 1).r(2, 2, 12, 3, 5).r(2, 6, 12, 3, 4).r(2, 10, 12, 3, 3).a
    if k == 'D':
        return p.box(1, 3, 14, 12, 13).r(3, 5, 10, 8, 14).r(5, 8, 6, 2, 2).a
    if k == '#':
        return rock_i()
    if k == 's':
        return Px(16, 24).box(2, 4, 12, 20, 8).r(4, 6, 8, 2, 10).box(4, 10, 8, 8, 15).a


def rock_i():
    a = Art('#000', '#000', '#000', w=16, h=16)
    return a.p([(1, 14), (2, 6), (6, 2), (12, 3), (15, 8), (15, 14), (10, 15.5), (4, 15.5)], 'A').render()
