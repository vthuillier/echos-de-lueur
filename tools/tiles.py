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
    if kind == 'feuille':  # une feuille pliée, sous un caillou
        a = Art('#f4efe0', '#98a0b4', '#c9bfa4', w=16, h=16)
        a.p([(3, 5), (13, 3), (14, 13), (4, 15)], 'A', flat=1).p([(8, 4), (13, 3), (13.5, 8), (8.5, 9)], 'C', flat=1)
        a.e(5, 12, 3, 2.4, 'B')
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
        vert = {
            'tower': ('#8a6ad0', '#5a5190', '#8d85c6', '#ff7ad0'),
            'englouti': ('#2f9a86', '#34687e', '#5c9ca8', '#f0a04c'),
            'cave': ('#4a8a7a', '#5a5478', '#857fa8', '#c9fff2'),
            'blanc': ('#dcdcec', '#c8c8dc', '#d8d8ea', '#8fb8ff'),
        }.get(k, ('#4cae5c', '#c8744a', '#98a0b4', '#ff8fa8'))
        out[k] = [g, f, Art(*vert).pal, Art('#8a93b0', '#c9a25a', '#5a6380', '#fff2b0').pal] + [f] * 4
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


lieu = 'day'  # l'ambiance de la carte en cours, donnée par gen.py


def grass(x, y, cx, cy):
    v = h2(cx, cy) % 9
    c = 3
    if (h2(cx // 3, cy // 3, 5) + (cx + cy) % 2) % 4 == 0 and (x * 5 + y * 3) % 16 in (0, 7) and (x ^ y) & 2:
        return 2  # une plaque plus rase
    q = h2(cx, cy, 9) % 14
    if q < 4:  # une petite chose par terre, selon le climat
        dx, dy = x - (4 + q * 2), y - (11 - q * 2)
        if lieu in ('day', 'dawn', 'dusk') and q < 3:  # pâquerette ou trèfle
            if (dx, dy) == (0, 0):
                return 14
            if abs(dx) + abs(dy) == 1:
                return 15 if q < 2 else 1
        if lieu in ('forest', 'marsh') and q < 3:  # champignon
            if dy == 0 and -2 < dx < 3 or dy == -1 and dx in (0, 1):
                return 13 if (dx, dy) != (1, 0) else 15
            if dy == 1 and dx in (0, 1):
                return 15
        if lieu == 'snow':  # traces de pattes
            if (dx, dy) in ((0, 0), (0, 1), (3, 3), (3, 4), (0, 6), (0, 7)):
                return 1
        if lieu == 'sand':  # coquillage, brindille
            if dy == 0 and -3 < dx < 3 or dy == -1 and dx in (-1, 0, 1):
                return 15 if q < 2 else 5
        if lieu == 'lava':  # braise dans une fente
            if dy == dx // 2 and -4 < dx < 4:
                return 13 if abs(dx) < 2 else 1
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


def paroi(X, Y, style):
    """Un mur vu de face, haut de 24 pixels. X : abscisse dans toute la carte."""
    if Y == 0:
        return 1
    if lieu == 'blanc':  # un mur que personne n'a fini de dessiner
        return 6 if (Y == 1 or Y == 22 or X % 24 == 0) and (X * 7 + Y * 3) % 11 < 7 else 8 if Y < 22 else 7
    if style == 'cave':
        X %= 112
        v = h2(X // 7, (Y + X // 7 * 3) // 6)
        if Y < 4:
            return 8 if (X + Y * 3) % 7 < 5 and Y < 3 else 7
        if Y > 20:
            return 12
        if (X + v % 5) % 7 == 0 or (Y + X // 7 * 3) % 6 == 0:
            return 6
        if v % 9 == 0 and lieu == 'englouti':
            return 9 if (X + Y) % 2 else 7  # mousse des profondeurs
        return 5 if v % 5 == 0 else 7 if (X + Y) % 9 else 8
    if style in ('tower', 'phare'):  # pierres de taille
        if Y < 4:
            return (8, 8, 6)[Y - 1]
        if Y > 21:
            return 12
        r = (Y - 4) // 6
        u = (X + r % 2 * 8) % 16
        if (Y - 4) % 6 == 5 or u == 15:
            return 6
        if (Y - 4) % 6 == 0 or u == 0:
            return 8
        if style == 'tower' and r == 1 and X // 16 % 3 == 1 and 4 < X % 16 < 12 and 1 < (Y - 4) % 6 < 4:
            return 10
        return 7 if h2(X // 16, r, 3) % 6 else 8
    # papier peint, puis boiseries
    if Y < 3:
        return 8
    if Y == 3:
        return 6
    if Y > 22:
        return 12
    if Y > 16:
        if Y == 17:
            return 12
        if Y == 18:
            return 5
        return 12 if X % 10 == 0 else 3 if X % 10 == 1 or Y == 22 else 4
    if (X + 4) % 12 == 5 and Y % 6 == 2 or (X + 4) % 12 in (4, 6) and Y % 6 == 1:
        return 6
    return 8 if X // 6 % 2 else 7


def plancher(x, y, cx, cy, style):
    X, Y = cx * 16 + x, cy * 16 + y
    if lieu == 'blanc':
        if x == 0 or y == 0:
            return 3 if (X + Y) % 5 < 3 else 5
        return 6 if h2(cx, cy, 4) % 17 == 0 and (x - y) in (0, 7) and 4 < x < 12 else 4
    if style == 'cave':
        v = h2(cx, cy, 2)
        o = np.pi / 32  # le motif revient tous les 64 pixels : moins de tuiles
        n = np.sin(X * 2 * o + 2 * np.sin(Y * o)) + np.sin((Y * 3 + X) * o)
        if n > 1.25:
            return 5 if (X + Y) % 2 else 4
        if n < -1.35:
            return 3
        if v % 5 == 0:  # caillou et son ombre
            dx, dy = x - 3 - v // 5 % 8, y - 4 - v // 40 % 8
            if dy == 0 and dx in (0, 1, 2) or dy == -1 and dx in (0, 1):
                return 8 if dy else 5
            if dy == 1 and dx in (0, 1, 2, 3):
                return 6
        if v % 7 == 1 and y == 8 + (x // 3 % 2) + x // 6 and 3 < x < 13:
            return 3
        return 4
    if style == 'tower':
        if x == 15 or y == 15:
            return 12
        if x == 0 or y == 0:
            return 5
        if h2(cx, cy) % 9 == 0 and (abs(x - 7) + abs(y - 7) in (4, 5) and (x + y) % 2 or (x, y) in ((7, 7), (6, 7), (8, 7))):
            return 6  # une rune usée
        return 3 if x == 14 or y == 14 or h2(cx, cy, 6) % 5 == 0 and y == x // 2 + 5 and x < 9 else 4
    if style == 'phare':
        if abs(x - 7.5) + abs(y - 7.5) > 13:
            return 7 if abs(x - 7.5) + abs(y - 7.5) > 14 else 3
        if x == 15 or y == 15:
            return 3
        return (4, 5)[(cx + cy) % 2] if x and y else 5
    if lieu == 'bibli':  # parquet à chevrons
        d = (Y + (x % 8 if x < 8 else 7 - x % 8)) % 8
        return 3 if d == 0 or x in (7, 15) and d % 2 else 5 if d == 1 else 4
    r = Y // 8  # lames de parquet
    u = (X + r * 23) % 48
    if Y % 8 == 7 or u == 0:
        return 3
    if Y % 8 == 0 or u == 1:
        return 5
    g = h2(u // 9, r % 6, 8)
    if g % 5 == 0 and Y % 8 == 2 + g % 4 and u % 9 > 1:
        return 5 if g % 2 else 3
    if g % 23 == 3 and u % 9 in (3, 4) and Y % 8 in (3, 4):
        return 3  # un noeud du bois
    return 4


PLUS_SOMBRE = {5: 4, 4: 3, 3: 12, 11: 10, 10: 9, 9: 12, 7: 3, 6: 3}


def inner_px(k, x, y, cx, cy, mur, meme, style):
    """Sols et murs d'intérieur. mur(dx, dy) : y a-t-il un mur à côté ; meme(dx, dy) : la même matière."""
    if k == 'w':
        if not mur(0, 1):
            return paroi(cx * 16 + x, y + 8, style)
        if not mur(0, 2) and y >= 8:
            return paroi(cx * 16 + x, y - 8, style)
        d = edge(x, y, mur)
        return 13 if 1 <= d < 2.5 else 1 if d < 1 else 14
    if k == 'r':
        d = edge(x, y, meme)
        if d < 3:
            c = 9 if d < 1 else 11 if d < 2 else 10
        else:
            m = abs(x - 7.5) + abs(y - 7.5)
            c = 11 if 4 < m < 6 or m < 2 else 9 if m > 13 else 10
    else:
        c = plancher(x, y, cx, cy, style)
    if mur(0, -1) and (y < 2 or y < 5 and (x + y) % 2):  # l'ombre du mur
        c = PLUS_SOMBRE.get(c, c) if lieu != 'blanc' else 6 if y < 1 else c
    return c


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


def arbre(ambiance, n):
    """Un arbre de 32x48, selon le climat. n : un nombre au hasard, toujours le même pour un même endroit."""
    n %= 12
    if ambiance == 'snow':
        return sapin(n % 2)
    if ambiance == 'sand':
        return palmier(n % 2)
    if ambiance == 'lava':
        return arbre_mort(n % 2, True)
    if ambiance == 'marsh':
        return arbre_mort(n % 2, False) if n < 3 else saule()
    if ambiance == 'forest' and n < 5:
        return sapin(n % 2)
    if ambiance in ('dusk', 'dawn', 'day') and n < 3:
        return bouleau()
    g = tree()
    if n in (3, 4) and ambiance != 'forest':  # en fleurs, ou chargé de fruits
        for x, y in ((9, 12), (17, 6), (21, 16), (12, 21), (24, 27), (6, 29), (17, 27), (12, 35), (25, 36), (19, 37)):
            if g[y, x] > 2 and g[y + 1, x + 1] > 2:
                g[y : y + 2, x : x + 2] = 15
                g[y, x] = 2
    return g


def arbuste(ambiance):
    if ambiance == 'snow':
        a = Art('#000', '#000', '#000', w=16, h=24)
        a.p([(7, 19), (9, 19), (10, 23), (6, 23)], 'B').p([(8, 7), (15, 20), (1, 20)], 'A').p([(8, 1), (13, 12), (3, 12)], 'A')
        return a.render()
    return tree(0)


def sapin(fin):
    a = Art('#000', '#000', '#000', w=32, h=48)
    k = 2 if fin else 0
    a.p([(13, 38), (19, 38), (20, 47), (12, 47)], 'B')
    for y, e, h in ((41, 15 - k, 16), (32, 12 - k, 15), (22, 9 - k, 14), (13, 6 - k // 2, 12)):
        a.p([(16, y - h), (16 + e, y), (16 + e * 0.4, y - 1), (16, y + 1), (16 - e * 0.4, y - 1), (16 - e, y)], 'A')
    g = a.render()
    for y, e in ((40, 11), (31, 8), (21, 5)):  # aiguilles
        for x in range(16 - e, 16 + e, 4):
            if g[y - 3, x] in (4, 5):
                g[y - 3, x] = g[y - 2, x + 1] = g[y - 3, x] - 1
            if g[y - 6, x + 1] in (4, 5):
                g[y - 6, x + 1] += 1
    return g


def bouleau():
    a = Art('#000', '#000', '#000', w=32, h=48)
    a.p([(14, 26), (18, 26), (19, 47), (13, 47)], 'C').p([(18, 32), (24, 26), (25, 28), (19, 36)], 'C')
    a.b([(16, 14), (25, 19), (28, 28), (23, 35), (16, 33), (9, 35), (4, 28), (7, 19)], 'A')
    a.b([(14, 1), (22, 5), (25, 14), (21, 22), (13, 24), (7, 19), (6, 9)], 'A')
    g = leaves(a.render(), 5)
    for y, x in ((37, 14), (40, 17), (43, 15), (35, 17), (45, 16)):
        g[y, x : x + 2] = 1
    return g


def palmier(penche):
    a = Art('#000', '#000', '#000', w=32, h=48)
    s = 3 if penche else -2
    a.p([(14, 46), (15 + s, 16), (18 + s, 16), (20, 46)], 'B')
    a.b([(9, 46), (12, 41), (17, 43), (22, 40), (27, 45), (24, 47), (12, 47)], 'A')
    c = 16 + s
    for dx, dy, h in ((-14, 12, 3), (14, 12, 3), (-13, 2, -4), (13, 2, -4), (-6, 17, 6), (7, 17, 6), (0, -11, -3)):
        x, y = c + dx, 14 + dy
        mx, my = c + dx * 0.55, 14 + dy * 0.25 + (-5 if dy > 0 else -3)
        a.p([(c, 12), (mx, my - 2), (x, y), (mx, my + 4), (c, 17)], 'A')
    a.e(c - 2, 17, 1.8, 1.8, 'B').e(c + 2.5, 17.5, 1.8, 1.8, 'B')
    g = a.render()
    for y in range(20, 40, 4):
        for x in range(8, 24):
            if g[y, x] in (8, 9):
                g[y, x] = 7
    return g


def saule():
    a = Art('#000', '#000', '#000', w=32, h=48)
    a.p([(13, 28), (19, 28), (22, 47), (10, 47)], 'B')
    a.b([(16, 2), (26, 7), (31, 18), (29, 26), (16, 24), (3, 26), (1, 18), (6, 7)], 'A')
    for x, h in ((3, 41), (8, 37), (13, 33), (20, 34), (25, 38), (29, 42)):
        a.p([(x - 2.5, 18), (x + 2.5, 18), (x + 1.4, h - 3), (x, h), (x - 1.4, h - 3)], 'A')
    return leaves(a.render(), 4)


def arbre_mort(penche, braise):
    a = Art('#000', '#000', '#000', w=32, h=48)
    s = 1 if penche else -1
    m = lambda l: [(16 + s * x, y) for x, y in l]
    a.p(m([(-5, 47), (-3, 26), (-1, 12), (2, 12), (3, 28), (7, 47)]), 'B')
    for l, e in (([(0, 27), (-7, 20), (-12, 9)], 1.8), ([(1, 22), (8, 16), (12, 6)], 1.7), ([(0, 15), (-3, 7), (-2, 2)], 1.3), ([(8, 16), (14, 15)], 1), ([(-8, 18), (-14, 19)], 1)):
        a.l(m(l), e, 0.7, 'B')
    g = a.render()
    if braise:
        for x, y in ((15, 40), (16, 34), (17, 28), (15, 45)):
            if g[y, x] > 2:
                g[y, x : x + 2] = 15
    else:
        for x, y in ((14, 42), (17, 37), (15, 31), (12, 45)):  # lichen
            if g[y, x] > 2:
                g[y, x : x + 2] = 5
    return g


def flottant(ambiance, n):
    """Ce qui flotte loin du bord : nénuphar, glaçon. None si rien ne convient."""
    p = Px(16, 16)
    if ambiance in ('day', 'forest', 'marsh', 'dawn'):
        for x, y, r in ((5, 6, 3.6), (11, 10, 2.8)) if n else ((8, 8, 4.2),):
            for j in range(16):
                for i in range(16):
                    d = ((i - x) / r) ** 2 + ((j - y) / (r * 0.65)) ** 2
                    if d <= 1.25 and not (i > x and abs(j - y) < (i - x) * 0.4):
                        p.a[j, i] = 3 if d > 0.95 else 5 if j < y else 4
        x, y = (5, 5) if n else (7, 7)
        p.r(x - 1, y - 1, 3, 2, 15).r(x, y - 2, 1, 1, 15).r(x, y - 1, 1, 1, 2)
        return p.a
    if ambiance == 'snow':
        p.r(3, 6, 10, 5, 13).r(2, 7, 12, 3, 13).r(4, 5, 8, 4, 2).r(3, 6, 10, 2, 2).r(4, 11, 8, 1, 11)
        return p.a
    return None


def joncs(n):
    p = Px(16, 16)
    for x, h, k in ((2, 9, 0), (4, 13, 1), (7, 10, 0), (9, 8, 0), (12, 12, 1), (14, 7, 0))[n:]:
        for j in range(h):
            p.a[14 - j, x + (j > h * 0.6)] = 4 if j < 3 else 5 if j < h - 2 else 6
        if k:
            p.r(x + 1, 13 - h, 2, 4, 8).r(x + 1, 13 - h, 1, 4, 9)
    return p.a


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
    p = Px(16, 32).box(6, 10, 4, 21, 12).box(3, 28, 10, 4, 12).box(3, 1, 10, 11, 15).r(4, 2, 8, 1, 2).r(4, 2, 1, 5, 2)
    p.r(3, 0, 10, 1, 12).r(5, 0, 6, 1, 1).r(7, 12, 1, 16, 13).r(2, 12, 12, 1, 1).r(2, 31, 12, 1, 1)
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


def house(kind, v=0):
    """Une maison. v : 0 simple, 1 volets et cheminée, 2 pignon à lucarne."""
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
    if v == 1 and kind != 'A':
        p.r(58, 0, 10, 13, 1).r(59, 2, 8, 11, 13).r(59, 1, 8, 1, 14).r(59, 5, 3, 1, 12).r(63, 8, 4, 1, 12).r(65, 2, 2, 11, 12)
        for x in (12, 54):
            p.box(x - 5, 45, 5, 15, 5).box(x + 14, 45, 5, 15, 5)
            for y in range(47, 58, 2):
                p.r(x - 4, y, 3, 1, 4).r(x + 15, y, 3, 1, 4)
    if v == 2 and kind in 'HhB':
        for y in range(6, 36):
            k = min(17, (y - 5) * 17 // 19)
            p.r(40 - k - 2, y, 2 * k + 4, 1, 1).r(40 - k - 1, y, 2 * k + 2, 1, 6 if y < 34 else 3)
            if y > 9:
                p.r(40 - k + 2, y, max(0, 2 * k - 4), 1, 9 if y > 12 else 10)
        p.box(33, 20, 14, 13, 15).r(34, 21, 12, 2, 2).r(39, 21, 2, 11, 1).r(34, 26, 12, 1, 1).r(31, 33, 18, 2, 12)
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


# meubles 16x16 sauf mention. Chacun rend son image et sa palette : 1 bois et tissus, 2 plantes, 3 métaux
def livres(p, x, y, l, h, graine):
    """Une rangée de livres."""
    X, k = x, 0
    while X < x + l:
        g = h2(k, y, graine)
        e = min(2 + g % 2, x + l - X)
        d = g // 3 % 3
        c = (13, 9, 15, 5, 12, 8, 10, 6)[g // 9 % 8]
        if g % 11 == 0:
            e, d = min(3, x + l - X), 1
            p.r(X, y + h - 3, e, 3, c)  # un livre couché
        else:
            p.r(X, y + d, e, h - d, c).r(X, y + d + 1, e, 1, 2 if g % 4 == 0 else c)
        X += e
        k += 1


def furn(k, g=0, voisin=lambda dx, dy: False):
    """g : un nombre au hasard, fixe pour ce meuble ; voisin(dx, dy) : le même meuble continue-t-il par là."""
    p = Px(16, 16)
    O, E, N, S = voisin(-1, 0), voisin(1, 0), voisin(0, -1), voisin(0, 1)
    if k == 'b':
        p = Px(16, 28).r(0, 0, 16, 28, 1).r(1 - O, 1, 14 + O + E, 26, 4).r(0, 1, 16, 1, 6).r(0, 2, 16, 1, 5)
        for i, y in enumerate((4, 12, 20)):
            p.r(2 - O, y, 12 + O + E, 7, 1).r(1 - O, y + 7, 14 + O + E, 1, 5)
            livres(p, 2 - O, y + 1, 12 + O + E, 6, g + i * 31)
        if g % 5 == 0:  # un globe parmi les livres
            y = 13 + g % 2 * 8
            p.r(4, y, 8, 6, 1).r(6, y, 4, 4, 8).r(5, y + 1, 6, 2, 9).r(6, y + 1, 2, 1, 15).r(7, y + 4, 2, 1, 6).r(6, y + 5, 4, 1, 6)
        return p.a, 1
    if k == 't':
        p.r(1 - O, 2, 14 + O + E, 10 + 4 * S, 5).r(0, 2, 1, 10, 0 if not O else 5)
        p.r(0 if O else 1, 1, 16 - (not O) - (not E), 1, 0 if N else 1).r(0 if O else 1, 2, 16 - (not O) - (not E), 1, 5 if N else 6)
        if not O:
            p.r(0, 2, 1, 14 if S else 10, 1)
        if not E:
            p.r(15, 2, 1, 14 if S else 10, 1)
        if not S:
            p.r(0, 10, 16, 1, 3).r(0, 11, 16, 1, 1).r(0 if O else 1, 9, 16 - (not O) - (not E), 1, 4)
            if not O:
                p.r(1, 12, 3, 4, 1).r(2, 12, 1, 3, 4)
            if not E:
                p.r(12, 12, 3, 4, 1).r(13, 12, 1, 3, 4)
        else:
            p.r(0, 12, 16, 4, 5).r(0, 12, 1, 4, 5 if O else 1).r(15, 12, 1, 4, 5 if E else 1)
        for x in range(2, 14, 5):
            p.r(x + g % 3, 4 + (x + g) % 4, 3, 1, 4)  # veines du bois
        q = g % 6
        if q == 0:  # une tasse fumante
            p.r(6, 5, 5, 4, 1).r(7, 5, 3, 3, 2).r(11, 6, 1, 2, 1).r(7, 5, 3, 1, 4).r(8, 2, 1, 2, 2)
        if q == 1:  # un livre ouvert
            p.r(3, 4, 10, 5, 1).r(4, 4, 4, 4, 2).r(9, 4, 3, 4, 2).r(5, 5, 2, 1, 7).r(5, 7, 2, 1, 7).r(10, 5, 2, 1, 7).r(10, 7, 1, 1, 7)
        if q == 2:  # une bougie
            p.r(7, 3, 3, 6, 1).r(8, 4, 1, 4, 2).r(8, 1, 1, 2, 15).r(6, 8, 5, 1, 1)
        if q == 3:  # une coupe de fruits
            p.r(4, 6, 8, 3, 1).r(5, 6, 6, 2, 8).r(5, 4, 2, 2, 13).r(7, 3, 2, 3, 15).r(9, 4, 2, 2, 13)
        return p.a, 1
    if k == 'd':
        p = Px(16, 34).r(0, 0, 16, 34, 1).r(1, 1, 14, 5, 5).r(1, 1, 14, 1, 6).r(3, 3, 10, 1, 4)
        p.r(1, 6, 14, 27, 2).r(2, 7, 12, 6, 2).r(3, 8, 10, 4, 10).r(3, 8, 10, 1, 2).r(1, 13, 14, 1, 1)
        p.r(1, 14, 14, 17, 13).r(1, 14, 14, 3, 14).r(1, 17, 14, 1, 12)
        for y in range(19, 30, 4):
            for x in range(1 + (y // 4 % 2) * 3, 15, 6):
                p.r(x, y, 2, 2, 15)
        return p.r(1, 31, 14, 2, 4).r(1, 30, 14, 1, 12).a, 1
    if k == 'c':
        p = Px(16, 20).r(0, 1, 16, 19, 1).r(0, 2, 16, 5, 6).r(0, 2, 16, 1, 2).r(0, 6, 16, 1, 5).r(0, 8, 16, 11, 4)
        p.r(0 if O else 0, 1, 1, 19, 6 if O else 1).r(15, 1, 1, 19, 6 if E else 1)
        p.r(0, 7, 16, 1, 1).r(0, 8, 1, 12, 4 if O else 1).r(15, 8, 1, 12, 4 if E else 1)
        p.r(3, 10, 10, 7, 3).r(4, 11, 8, 5, 5).r(4, 11, 8, 1, 6).r(0, 19, 16, 1, 1)
        if g % 3 == 0:  # une cloche
            p.r(5, 3, 6, 3, 1).r(6, 1, 4, 3, 15).r(6, 0, 4, 1, 1).r(5, 4, 6, 1, 15).r(7, 2, 1, 1, 2)
        elif g % 3 == 1:  # des papiers
            p.r(3, 3, 7, 3, 2).r(4, 4, 5, 1, 8).r(8, 2, 5, 3, 2).r(9, 3, 3, 1, 8)
        return p.a, 1
    if k == 'p':
        a = Art('#000', '#000', '#000', w=16, h=26)
        a.p([(3, 17), (13, 17), (11, 25), (5, 25)], 'B')
        for pts in ([(8, 18), (0, 14), (1, 7), (6, 11)], [(8, 18), (16, 14), (15, 7), (10, 11)], [(8, 18), (3, 9), (5, 2), (9, 8)], [(8, 18), (8, 7), (12, 1), (13, 9)]):
            a.b(pts, 'A')
        i = a.render()
        i[17, 3:13] = 10
        if g % 3 == 0:
            for x, y in ((3, 8), (12, 6), (6, 4)):
                i[y : y + 2, x : x + 2] = 15
        return i, 2
    if k == 'm':
        p = Px(16, 26).r(0, 0, 16, 26, 1).r(1, 1, 14, 24, 8).r(1, 1, 14, 1, 10).r(1, 1, 1, 24, 9).r(2, 3, 12, 11, 1).r(3, 4, 10, 9, 7)
        for i, l in enumerate((7, 4, 8, 5)):
            p.r(4, 5 + i * 2, l - g % 2 * (i % 2), 1, 15 if i % 2 else 10)
        p.r(2, 15, 12, 3, 7).r(3, 16, 2, 1, 13).r(6, 16, 2, 1, 15).r(9, 16, 4, 1, 10).r(2, 20, 12, 4, 7)
        for y in (20, 22):
            p.r(3, y, 10, 1, 9)
        return p.a, 1
    if k == 'k':
        a = Art('#000', '#000', '#000', w=16, h=26)
        a.p([(8, 1), (12, 8), (11, 23), (5, 23), (4, 8)], 'B').p([(2, 12), (5, 15), (6, 24), (1, 23), (0, 16)], 'B').p(
            [(13, 13), (16, 18), (15, 24), (10, 24), (11, 17)], 'B'
        )
        i = a.render()
        for y in range(5, 20):
            if i[y, 6] > 6:
                i[y, 6] = 15 if y < 15 else 10
            if i[y, 9] > 6:
                i[y, 9] = 7
        return i, 1
    if k == '>':
        for i in range(4):
            p.r(1, i * 4, 14, 4, 3 + i).r(1, i * 4 + 3, 14, 1, 1).r(1, i * 4, 14, 1, min(6, 4 + i))
        return p.r(0, 0, 1, 16, 1).r(15, 0, 1, 16, 1).a, 1
    if k == '<':
        return p.box(0, 0, 16, 16, 1).r(2, 1, 12, 4, 5).r(2, 1, 12, 1, 6).r(2, 6, 12, 3, 4).r(2, 10, 12, 3, 3).a, 1
    if k == 'D':
        p.r(1, 3, 14, 12, 1).r(2, 4, 12, 10, 13).r(2, 4, 12, 1, 14).r(3, 6, 10, 6, 12).r(4, 7, 8, 4, 13)
        return p.r(5, 8, 6, 2, 2).r(2, 15, 1, 1, 14).r(5, 15, 1, 1, 14).r(8, 15, 1, 1, 14).r(11, 15, 1, 1, 14).a, 1
    if k == '#':
        return rock_i(), 1
    if k == 's':
        p = Px(16, 26).r(2, 2, 12, 22, 1).r(3, 3, 10, 20, 8).r(3, 3, 2, 20, 9).r(1, 0, 14, 4, 1).r(2, 1, 12, 2, 10)
        p.r(1, 22, 14, 4, 1).r(2, 23, 12, 2, 9).r(4, 8, 8, 9, 1).r(5, 9, 6, 7, 15).r(7, 11, 2, 3, 1).r(5, 9, 6, 1, 2)
        return p.a, 1


def decor_mural(style, g):
    """Ce qui est accroché au mur, seize pixels de large. Rend (image, palette) ou None."""
    p = Px(16, 20)
    if lieu == 'blanc':
        return None
    if style == 'cave':
        if g % 3 == 0:  # une veine de cristal
            p.r(4, 8, 2, 4, 10).r(5, 6, 1, 3, 15).r(8, 10, 2, 3, 9).r(9, 9, 1, 2, 15).r(11, 7, 1, 3, 10).r(4, 12, 7, 1, 1)
            return p.a, 1
        return None
    if style == 'tower':
        if g % 2:  # une bannière
            p.r(3, 1, 10, 1, 6).r(4, 2, 8, 13, 1).r(5, 2, 6, 12, 13).r(5, 2, 2, 12, 14).r(5, 14, 2, 2, 13).r(9, 14, 2, 2, 13)
            return p.r(6, 5, 4, 4, 2).r(7, 6, 2, 2, 1).a, 1
        p.r(5, 2, 6, 15, 1).r(6, 1, 4, 1, 1).r(6, 3, 4, 13, 10).r(6, 3, 1, 13, 15).r(8, 3, 1, 13, 8).r(5, 9, 6, 1, 1)
        return p.a, 1
    if style == 'phare':  # un hublot sur la mer
        for y in range(16):
            for x in range(16):
                d = np.hypot(x - 7.5, y - 8)
                p.a[y + 1, x] = 0 if d > 7.4 else 1 if d > 6.6 else 9 if d > 4.8 else 1 if d > 4.2 else 10 if y < 9 else 8
        return p.r(6, 5, 2, 1, 2).a, 3 if g % 2 else 1
    q = g % 6
    if q < 2 and lieu != 'bibli':  # une fenêtre et ses rideaux
        p.r(1, 1, 14, 16, 1).r(2, 2, 12, 14, 9).r(3, 3, 10, 6, 10).r(4, 3, 3, 2, 2).r(8, 2, 1, 14, 2).r(2, 9, 12, 1, 2)
        p.r(1, 1, 3, 15, 13).r(12, 1, 3, 15, 13).r(1, 1, 1, 15, 14).r(14, 1, 1, 15, 12).r(1, 0, 14, 2, 5).r(1, 17, 14, 1, 5)
        return p.a, 1
    if q == 2:  # une horloge
        p.r(4, 1, 8, 17, 1).r(5, 2, 6, 15, 5).r(5, 3, 6, 6, 2).r(7, 4, 1, 3, 1).r(8, 6, 2, 1, 1).r(6, 11, 4, 4, 3).r(7, 11, 1, 3, 15).r(7, 13, 2, 2, 15)
        return p.a, 1
    if q == 3 or lieu == 'bibli' and q == 0:  # un paysage encadré
        p.r(1, 3, 14, 11, 1).r(2, 4, 12, 9, 15).r(3, 5, 10, 7, 10).r(3, 9, 10, 3, 8).r(5, 8, 4, 2, 8).r(9, 6, 2, 2, 2)
        return p.a, 1
    if q == 4:  # une étagère et ses bocaux
        p.r(1, 12, 14, 2, 1).r(1, 11, 14, 2, 5).r(2, 6, 3, 5, 1).r(3, 7, 1, 3, 9).r(6, 5, 3, 6, 1).r(7, 6, 1, 4, 13).r(11, 7, 3, 4, 1).r(12, 8, 1, 2, 15)
        return p.a, 1
    if lieu == 'bibli':  # une applique
        p.r(6, 6, 4, 6, 1).r(7, 7, 2, 4, 15).r(5, 12, 6, 1, 6).r(7, 13, 2, 3, 5).r(7, 5, 2, 1, 15)
        return p.a, 1
    return None


def rock_i():
    a = Art('#000', '#000', '#000', w=16, h=16)
    return a.p([(1, 14), (2, 6), (6, 2), (12, 3), (15, 8), (15, 14), (10, 15.5), (4, 15.5)], 'A').render()
