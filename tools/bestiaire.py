"""148 Échos supplémentaires : anatomies paramétrées, puis une ligne par famille."""

import math
from pix import Art


class SA(Art):
    """Art avec une échelle : les petits stades sont dessinés plus petits, pieds au sol."""

    k = 1.0
    dy = 0

    def add(s, kind, d, c, **o):
        X = lambda x: 32 + (x - 32) * s.k
        Y = lambda y: 61 + (y - 61) * s.k + s.dy
        k = s.k
        if kind == 'e':
            d = (X(d[0]), Y(d[1]), max(0.7, d[2] * k), max(0.7, d[3] * k), d[4])
        elif kind == 'p':
            d = [(X(x), Y(y)) for x, y in d]
        else:
            d = ([(X(x), Y(y)) for x, y in d[0]], max(0.75, d[1] * k), max(0.7, d[2] * k))
        return Art.add(s, kind, d, c, **o)


F = dict(face=1)
FL = dict(face=1, flat=1, noline=1)
N = dict(noline=1)


def eyes(a, x, y, dx, r, st='n'):
    for s in (-1, 1):
        X = x + s * dx
        if st == 'un':
            if s > 0:
                break
            X = x
        if st == 'dodo':
            a.l([(X - r, y), (X, y + r * 0.5), (X + r, y)], 0.9, 0.9, 1, **N, face=1)
            continue
        if st == 'rond':
            a.e(X, y, r * 1.25, r * 1.25, 1, **FL).e(X, y, r * 0.8, r * 0.8, 15, **FL)
            continue
        if st == 'fente':
            a.e(X, y, r + 1, r * 0.9 + 0.6, 15, **FL).e(X, y, r * 0.3, r * 0.9, 1, **FL)
            continue
        a.e(X, y, r + 1, r + 1.5, 2, **FL).e(X, y + 0.3, r * 0.72, r * 1.05, 1, **FL).e(
            X - r * 0.3, y - r * 0.45, max(0.8, r * 0.33), max(0.8, r * 0.33), 2, **FL
        )
        if st == 'mad':
            a.l([(X + s * (r + 1.5), y - r - 2.4), (X - s * (r + 1), y - r * 0.3 - 0.8)], 1.3, 1.3, 1, **FL)


def deco(a, k, x, y, s=1, c=15):
    """ornements, posés au point (x,y)"""
    P = lambda q: [(x + u * s, y + v * s) for u, v in q]
    if k == 'feuille':
        a.l(P([(0, 0), (0, -6)]), 1.4 * s, 1.2 * s, 'C').b(P([(0, -5), (-9, -7), (-13, -14), (-5, -14)]), 'C').b(
            P([(0, -5), (9, -8), (12, -15), (4, -14)]), 'C'
        )
    if k == 'flamme':
        a.b(P([(0, -17), (4, -10), (8, -5), (5, 2), (-5, 2), (-8, -5), (-3, -9)]), 'C').b(
            P([(0, -9), (4, -4), (2, 1), (-2, 1), (-4, -4)]), 15, **N
        )
    if k == 'cristal':
        a.p(P([(0, -16), (4, -9), (3, 1), (-3, 1), (-4, -9)]), 15).p(P([(-6, -9), (-3, -4), (-4, 1), (-8, 0)]), 15).p(
            P([(6, -9), (3, -4), (4, 1), (8, 0)]), 15
        )
    if k == 'etoile':
        a.p(P([(0, -9), (2.4, -3), (9, -3), (4, 1), (6, 8), (0, 4), (-6, 8), (-4, 1), (-9, -3), (-2.4, -3)]), 15)
    if k == 'lune':
        a.e(x, y, 7 * s, 7 * s, 15).e(x + 3 * s, y - 1.5 * s, 5.6 * s, 5.6 * s, 'A', flat=1, **N)
    if k == 'corne':
        a.p(P([(-3.5, 1), (0, -14), (3.5, 1)]), 'B')
    if k == 'cornes':
        for t in (-1, 1):
            a.l(P([(t * 5, 0), (t * 10, -6), (t * 9, -13)]), 2.6 * s, 0.9 * s, 'B')
    if k == 'bois':
        for t in (-1, 1):
            a.l(P([(t * 4, 0), (t * 8, -9), (t * 7, -17)]), 1.8 * s, 1, 'B').l(
                P([(t * 8, -8), (t * 14, -13)]), 1.5 * s, 0.9, 'B'
            ).l(P([(t * 8, -12), (t * 3, -16)]), 1.2 * s, 0.8, 'B')
    if k == 'couronne':
        a.p(P([(-8, 1), (-9, -8), (-4, -4), (0, -10), (4, -4), (9, -8), (8, 1)]), 15)
    if k == 'fleur':
        for i in range(6):
            t = i * 1.047
            a.e(x + math.cos(t) * 6 * s, y + math.sin(t) * 6 * s, 4.2 * s, 4.2 * s, 'C')
        a.e(x, y, 3.6 * s, 3.6 * s, 15)
    if k == 'antennes':
        for t in (-1, 1):
            a.l(P([(t * 4, 0), (t * 7, -8), (t * 12, -11)]), 1.2, 1, 'C').e(
                x + t * 12 * s, y - 11 * s, 2.2 * s, 2.2 * s, 15
            )
    if k == 'eclair':
        a.p(P([(3, -16), (-6, -4), (-1, -4), (-4, 5), (7, -8), (1, -8)]), 15)
    if k == 'engrenage':
        for i in range(8):
            t = i * 0.785
            a.l([(x, y), (x + math.cos(t) * 9 * s, y + math.sin(t) * 9 * s)], 1.8 * s, 1.8 * s, 15)
        a.e(x, y, 6.4 * s, 6.4 * s, 15).e(x, y, 2.6 * s, 2.6 * s, 1, **N)
    if k == 'coeur':
        a.b(P([(0, 7), (-8, -1), (-7, -6), (-3, -6), (0, -3), (3, -6), (7, -6), (8, -1)]), 15)
    if k == 'plume':
        a.b(P([(0, 2), (-4, -8), (3, -20), (7, -10), (3, 0)]), 15).l(P([(0, 2), (3, -14)]), 0.7, 0.7, 1, **N)
    if k == 'huppe':
        for t in (-1, 0, 1):
            a.l(P([(0, 0), (t * 5, -8), (t * 8, -13)]), 2 * s, 1, 'C')
    if k == 'chapeau':
        a.e(x, y, 12 * s, 3 * s, 'C').b(P([(-7, 0), (-5, -11), (5, -11), (7, 0)]), 'C').l(
            P([(-6, -2), (6, -2)]), 1.2, 1.2, 15, **N
        )
    if k == 'nuage':
        for u, v, r in ((-8, -1, 5), (0, -4, 6.5), (8, -1, 5)):
            a.e(x + u * s, y + v * s, r * s, r * s * 0.85, 'B')
    if k == 'champi':
        a.b(P([(-15, 1), (-11, -9), (0, -13), (11, -9), (15, 1), (0, 3)]), 'C')
        [a.e(x + u * s, y + v * s, 2.4 * s, 2 * s, 'B', **N) for u, v in ((-7, -4), (1, -8), (8, -3))]


def oreilles(a, k, x, y, r):
    for s in (-1, 1):
        P = lambda q: [(x + s * u * r, y + v * r) for u, v in q]
        if k == 'rond':
            a.e(x + s * r * 0.78, y - r * 0.78, r * 0.42, r * 0.44, 'A').e(
                x + s * r * 0.78, y - r * 0.72, r * 0.2, r * 0.24, 'C', **F
            )
        if k == 'pointe':
            a.p(P([(0.9, -0.35), (0.88, -1.55), (0.2, -0.85)]), 'A').p(
                P([(0.75, -0.6), (0.76, -1.2), (0.42, -0.85)]), 'C', flat=1, **F
            )
        if k == 'long':
            a.l(P([(0.45, -0.8), (0.7, -1.5), (0.85, -2.1)]), r * 0.27, r * 0.2, 'A').l(
                P([(0.5, -1), (0.7, -1.5), (0.8, -1.9)]), r * 0.11, r * 0.09, 'C', face=1, **N
            )
        if k == 'tombe':
            a.b(P([(0.6, -0.8), (1.25, -0.5), (1.45, 0.35), (1.05, 0.6), (0.85, 0)]), 'C')
        if k == 'nageoire':
            a.p(P([(0.8, -0.4), (1.75, -0.9), (1.5, -0.1), (1.7, 0.5), (0.85, 0.35)]), 'C')
        if k == 'houppe':
            a.b(P([(0.5, -0.7), (1.2, -1.5), (1.3, -0.5), (0.9, -0.2)]), 'B')


def bouche(a, k, x, y, r):
    if k == 'sourire':
        a.l([(x - r * 0.22, y), (x, y + r * 0.12), (x + r * 0.22, y)], 0.85, 0.85, 1, face=1, **N)
    if k == 'bec':
        a.p([(x - r * 0.3, y - r * 0.22), (x + r * 0.3, y - r * 0.22), (x, y + r * 0.42)], 15, **F)
    if k == 'museau':
        a.e(x, y - r * 0.02, r * 0.45, r * 0.32, 'B', **F).e(x, y - r * 0.16, r * 0.16, r * 0.11, 1, **F).l(
            [(x - r * 0.16, y + r * 0.1), (x, y + r * 0.17), (x + r * 0.16, y + r * 0.1)], 0.8, 0.8, 1, face=1, **N
        )
    if k == 'crocs':
        a.b(
            [
                (x - r * 0.45, y - r * 0.08),
                (x, y + r * 0.05),
                (x + r * 0.45, y - r * 0.08),
                (x + r * 0.25, y + r * 0.32),
                (x - r * 0.25, y + r * 0.32),
            ],
            1,
            **F,
        ).p([(x - r * 0.3, y), (x - r * 0.12, y), (x - r * 0.2, y + r * 0.2)], 2, **FL).p(
            [(x + r * 0.3, y), (x + r * 0.12, y), (x + r * 0.2, y + r * 0.2)], 2, **FL
        )
    if k == 'o':
        a.e(x, y + r * 0.05, r * 0.13, r * 0.17, 1, **F)
    if k == 'groin':
        a.e(x, y, r * 0.34, r * 0.24, 'C', **F).e(x - r * 0.12, y, 0.9, 1.2, 1, **F).e(
            x + r * 0.12, y, 0.9, 1.2, 1, **F
        )


def tete(a, x, y, r, o, g):
    oreilles(a, o.get('or', ''), x, y, r)
    a.b(
        [
            (x, y - r),
            (x + r * 0.82, y - r * 0.62),
            (x + r * 1.05, y + r * 0.1),
            (x + r * 0.68, y + r * 0.8),
            (x, y + r),
            (x - r * 0.68, y + r * 0.8),
            (x - r * 1.05, y + r * 0.1),
            (x - r * 0.82, y - r * 0.62),
        ],
        o.get('ct', 'A'),
    )
    if o.get('masque'):
        a.e(x - r * 0.42, y, r * 0.42, r * 0.5, o['masque'], face=1, flat=1).e(
            x + r * 0.42, y, r * 0.42, r * 0.5, o['masque'], face=1, flat=1
        )
    if o.get('raie'):
        a.p([(x - r * 0.16, y - r * 0.95), (x + r * 0.16, y - r * 0.95), (x, y - r * 0.2)], 'C', **FL)
    eyes(
        a,
        x,
        y + r * 0.02,
        r * 0.42,
        max(2.2, r * (0.25 if g else 0.28)),
        o.get('oe', 'n') if g or o.get('oe') not in ('mad',) else 'n',
    )
    if g < 2 and o.get('jo', 1):
        a.e(x - r * 0.68, y + r * 0.42, r * 0.18, r * 0.11, 'C', **FL).e(
            x + r * 0.68, y + r * 0.42, r * 0.18, r * 0.11, 'C', **FL
        )
    bouche(a, o.get('bo', 'sourire'), x, y + r * 0.52, r)


def queue(a, k, x, y):
    if k == 'touffe':
        a.l([(x, y), (x + 9, y - 7), (x + 10, y - 18)], 3.4, 6, 'A').e(x + 10, y - 22, 4, 4.6, 'B')
    if k == 'fine':
        a.l([(x, y), (x + 9, y - 3), (x + 11, y - 13)], 2, 1.2, 'A').e(x + 11, y - 14, 2.6, 2.6, 15)
    if k == 'feuille':
        a.l([(x, y), (x + 7, y - 6)], 2, 1.4, 'A').b(
            [(x + 6, y - 5), (x + 4, y - 18), (x + 13, y - 22), (x + 15, y - 10)], 'C'
        )
    if k == 'feu':
        a.l([(x, y), (x + 8, y - 5)], 2.4, 2, 'A')
        deco(a, 'flamme', x + 9, y - 6, 1)
    if k == 'pompon':
        a.l([(x, y), (x + 6, y - 3)], 2, 2, 'A').e(x + 8, y - 5, 5, 5, 'B')


def corps_quad(a, o, g):
    queue(a, o.get('q', 'fine'), 48, 42)
    for x in (27, 47):
        a.l([(x, 47), (x + 1, 58)], 3.4, 3, 'A').e(x + 0.5, 59.5, 3.8, 2, 'C')
    a.b([(20, 40), (32, 32), (48, 34), (53, 43), (47, 52), (30, 53), (20, 49)], 'A')
    d = o.get('dos')
    if d == 'piques':
        [a.p([(28 + i * 6, 36), (31 + i * 6, 22 - (i % 2) * 4 - g * 2), (35 + i * 6, 37)], 'C') for i in range(4)]
    if d == 'laine':
        [a.e(x, y, 7.5, 7, 'B') for x, y in ((30, 36), (40, 33), (49, 38), (34, 46), (45, 47))]
    if d == 'raies':
        [a.l([(32 + i * 6, 34), (33 + i * 6, 42)], 1.4, 0.8, 'C', **N) for i in range(3)]
    if d == 'taches':
        [a.e(x, y, 2.6, 2.2, 'C', **N) for x, y in ((34, 39), (42, 37), (46, 44), (37, 46))]
    if d == 'carapace':
        a.b([(26, 42), (29, 27), (41, 21), (53, 30), (55, 43)], 'C').l([(31, 38), (41, 25), (50, 38)], 1, 1, 15, **N)
    if d == 'ailes':
        a.b([(37, 36), (40, 14), (58, 6), (60, 20), (51, 33)], 'B').l([(42, 30), (55, 13)], 1, 0.8, 'C', **N)
    for x in (22, 38):
        a.l([(x, 47), (x - 1, 59)], 3.8, 3.3, 'A').e(x - 1.5, 60, 4.2, 2.2, 'C')
    if o.get('criniere'):
        [a.e(20 + math.cos(i * 0.9) * 13, 29 + math.sin(i * 0.9) * 13, 5.5, 5.5, 'C') for i in range(7)]
    tete(a, 20, 29, 13 if g else 15, o, g)
    hd(a, o, 20, 18 if g else 16, g)


def hd(a, o, x, y, g, s=1):
    for k in o.get('d', ('',) * 3)[min(g, len(o.get('d', ('',))) - 1)].split('+'):
        if k:
            deco(a, k, x, y, s * (0.8 + 0.12 * g))


def corps_bip(a, o, g):
    if o.get('q'):
        queue(a, o['q'], 43, 50)
    if o.get('dos') == 'ailes':
        a.b([(24, 34), (10, 14), (1, 18), (4, 34), (18, 46)], 'C', m=1)
    if o.get('dos') == 'cape':
        a.b([(20, 30), (6, 58), (32, 62), (58, 58), (44, 30)], 'C')
    a.e(23, 59, 7, 3.4, 'C', m=1)
    w = 2 if o.get('gros') else 0
    a.b([(32, 27), (46 + w, 34), (50 + w, 48), (43, 59), (21, 59), (14 - w, 48), (18 - w, 34)], 'A').e(
        32, 48, 10 + w, 10, 'B', **F
    )
    if o.get('dos') == 'raies':
        a.l([(26, 44), (38, 44)], 1, 1, 'C', face=1, **N).l([(25, 49), (39, 49)], 1, 1, 'C', face=1, **N)
    a.l(
        [(17 - w, 37), (8 - w, 46)] if g < 2 else [(16 - w, 36), (6 - w, 42), (9 - w, 51)],
        4,
        4.4,
        o.get('br', 'A'),
        m=1,
    )
    tete(a, 32, 21 if g else 23, 13.5 if g else 16, o, g)
    hd(a, o, 32, 9 if g else 8, g)
    if o.get('ventre'):
        deco(a, o['ventre'], 32, 48, 0.8)


def corps_oiseau(a, o, g):
    if g == 0:
        a.p([(24, 52), (32, 63), (40, 52)], 'C').l([(26, 54), (25, 61)], 1.5, 1.5, 15, m=1).b(
            [(32, 16), (47, 25), (50, 42), (42, 56), (22, 56), (14, 42), (17, 25)], 'A'
        ).e(32, 45, 10, 9, 'B', **F).b([(16, 34), (6, 42), (9, 52), (19, 49)], 'C', m=1)
        eyes(a, 32, 29, 7, 3.8, 'n')
        bouche(a, 'bec', 32, 36, 13)
        hd(a, o, 32, 17, g)
    else:
        a.b([(25, 34), (12, 8 if g > 1 else 16), (1, 10), (2, 28), (8, 42), (22, 48)], 'C', m=1).l(
            [(17, 24), (6, 16)], 1.3, 0.8, 'B', m=1, **N
        ).l([(17, 33), (5, 27)], 1.3, 0.8, 'B', m=1, **N)
        a.p([(25, 52), (20, 63), (32, 59), (44, 63), (39, 52)], 'C').l([(27, 54), (25, 62)], 1.7, 1.7, 15, m=1).b(
            [(32, 22), (42, 31), (43, 46), (36, 57), (28, 57), (21, 46), (22, 31)], 'A'
        ).b([(32, 33), (38, 39), (37, 49), (32, 54), (27, 49), (26, 39)], 'B', **F)
        a.b([(32, 6), (43, 11), (45, 22), (37, 30), (27, 30), (19, 22), (21, 11)], o.get('ct', 'A'))
        eyes(a, 32, 18, 5.4, 3, o.get('oe', 'mad'))
        bouche(a, 'bec', 32, 24, 11)
        hd(a, o, 32, 8, g)


def corps_poisson(a, o, g):
    a.b([(46, 38), (60, 24), (62, 38), (59, 54), (46, 44)], 'C').p(
        [(26, 26), (36, 10 - g * 2), (46, 14), (44, 30)], 'C'
    )
    a.b([(5, 40), (14, 26), (30, 21), (46, 29), (52, 40), (44, 51), (28, 56), (12, 52)], 'A').b(
        [(8, 44), (20, 46), (40, 45), (44, 50), (28, 56), (13, 52)], 'B', **N
    )
    if o.get('dos') == 'raies':
        [a.l([(30 + i * 6, 26 + i), (31 + i * 6, 42)], 1.4, 0.8, 'C', **N) for i in range(3)]
    if o.get('dos') == 'taches':
        [a.e(x, y, 2.3, 2.3, 15, **N) for x, y in ((32, 30), (39, 34), (33, 38), (43, 40))]
    a.b([(28, 42), (40, 46), (36, 58), (26, 52)], 'C')
    a.eye(17, 37, 4, m=0, mad=o.get('oe') == 'mad' and g > 0)
    bouche(a, o.get('bo', 'sourire'), 9, 45, 11)
    hd(a, o, 18, 27, g)
    a.e(6, 18, 2, 2, 15, **N).e(12, 11, 1.4, 1.4, 15, **N)


def corps_serpent(a, o, g):
    a.l([(50, 54), (60, 48), (58, 38)], 4, 1.4, 'A')
    a.e(33, 54, 23, 7.5, 'A').e(33, 47, 18, 6.5, 'A').e(33, 54.5, 14, 3, 'B', **N)
    if g > 1:
        a.e(33, 41, 14, 6, 'A')
    if o.get('dos') == 'raies':
        [a.l([(16 + i * 9, 50), (17 + i * 9, 57)], 1.5, 1.2, 'C', **N) for i in range(5)]
    if o.get('dos') == 'taches':
        [a.e(16 + i * 8, 49 + (i % 2) * 6, 2.2, 2.2, 15, **N) for i in range(5)]
    a.l([(34, 48), (38, 38), (32, 28)], 7, 6.5, 'A').l([(33, 46), (35, 38), (31, 31)], 3, 3, 'B', face=1, **N)
    if o.get('capuche'):
        a.b([(30, 8), (46, 16), (47, 31), (36, 40), (24, 40), (13, 31), (14, 16)], 'C')
    tete(a, 30, 21, 12 if g else 14, o, g)
    hd(a, o, 30, 11 if g else 9, g)


def corps_insecte(a, o, g):
    al = o.get('ailes', 'B')
    if g or o.get('vole'):
        a.b([(29, 34), (14, 10), (3, 8), (4, 24), (18, 38)], al, m=1).b(
            [(29, 38), (12, 38), (6, 50), (16, 54), (28, 44)], al, m=1
        ).e(11, 17, 3, 3.4, 15, m=1, **N)
    for y in (42, 49, 55):
        a.l([(24, y - 3), (14, y), (10, y + 6)], 1.6, 1.2, 'C', m=1)
    a.b([(32, 30), (41, 37), (42, 50), (32, 61), (22, 50), (23, 37)], 'A')
    for y in (44, 50):
        a.l([(25, y), (39, y)], 1.3, 1.3, 'C', **N)
    if o.get('lueur'):
        a.e(32, 54, 6, 6, 15)
    if o.get('pinces'):
        a.l([(20, 36), (8, 30)], 2.8, 2.8, 'A', m=1).e(7, 24, 6, 7.5, 'A', m=1).p(
            [(4, 14), (10, 14), (7, 25)], 1, m=1, flat=1, **N
        )
    tete(a, 32, 24, 11.5 if g else 14, o, g)
    hd(a, o, 32, 14 if g else 11, g)


def corps_plante(a, o, g):
    f = o.get('forme', 'bulbe')
    if f == 'bulbe':
        a.l([(23, 56), (15, 61)], 3, 1.6, 'C', m=1).b(
            [(32, 24), (47, 33), (51, 47), (43, 59), (21, 59), (13, 47), (17, 33)], 'A'
        ).b([(16, 44), (3, 38), (3, 48), (14, 52)], 'C', m=1)
        if o.get('dos') == 'piques':
            [
                a.l([(x, y), (x + u, y + v)], 1, 0.8, 2, **N)
                for x, y, u, v in (
                    (20, 34, -4, -3),
                    (44, 34, 4, -3),
                    (17, 47, -4, 1),
                    (47, 47, 4, 1),
                    (24, 56, -2, 3),
                    (40, 56, 2, 3),
                    (32, 54, 0, 3),
                )
            ]
        eyes(a, 32, 41, 7, 3.6, o.get('oe', 'n') if g else 'n')
        a.e(22, 48, 2.8, 1.7, 'C', m=1, **FL)
        bouche(a, o.get('bo', 'sourire'), 32, 50, 14)
        hd(a, o, 32, 27, g, 1.25)
    if f == 'arbre':
        a.l([(26, 54), (17, 62)], 3.6, 2, 'B', m=1).p([(24, 34), (40, 34), (43, 61), (21, 61)], 'B').l(
            [(23, 42), (10, 38), (6, 30)], 3, 1.6, 'B', m=1
        )
        for x, y, r in ((32, 14, 13), (16, 20, 10), (48, 20, 10), (24, 27, 9), (40, 27, 9)):
            a.e(x, y, r, r * 0.88, 'A')
        eyes(a, 32, 44, 5.4, 3, o.get('oe', 'n'))
        bouche(a, o.get('bo', 'sourire'), 32, 52, 11)
        hd(a, o, 32, 14, g, 1)
    if f == 'cactus':
        a.l([(18, 46), (8, 44), (7, 32 - g * 3)], 4.4, 4.4, 'A', m=1).b(
            [(32, 10 - g * 2), (44, 17), (46, 42), (43, 60), (21, 60), (18, 42), (20, 17)], 'A'
        )
        for x in (26, 32, 38):
            a.l([(x, 16), (x, 28)], 0.8, 0.8, 'C', **N)
        [
            a.e(x, y, 1, 1, 2, **N)
            for x, y in ((22, 24), (42, 24), (21, 52), (43, 52), (7, 36), (57, 36), (29, 55), (36, 56))
        ]
        eyes(a, 32, 37, 6.4, 3.4, o.get('oe', 'n'))
        bouche(a, o.get('bo', 'sourire'), 32, 46, 12)
        hd(a, o, 32, 10 - g * 2, g, 1)


def corps_fantome(a, o, g):
    if g:
        a.b([(18, 30), (4, 28), (2, 40), (12, 44), (20, 40)], 'C', m=1)
    a.b(
        [
            (32, 8),
            (48, 16),
            (52, 36),
            (50, 60),
            (43, 52),
            (37, 62),
            (31, 53),
            (25, 62),
            (20, 52),
            (13, 59),
            (12, 36),
            (16, 16),
        ],
        'A',
    )
    if o.get('masque2'):
        a.b([(32, 14), (44, 19), (43, 34), (32, 42), (21, 34), (20, 19)], 'B', **F).p(
            [(32, 24), (29, 31), (35, 31)], 'C', **FL
        )
    if o.get('robe'):
        a.b([(20, 42), (32, 48), (45, 42), (48, 54), (38, 56), (31, 50), (24, 56), (15, 54)], 'C', **N)
    eyes(a, 32, 27, 6.6, 3.7, o.get('oe', 'n'))
    bouche(a, o.get('bo', 'o'), 32, 36, 13)
    hd(a, o, 32, 11, g, 1.1)


def corps_blob(a, o, g):
    p = o.get('pot')
    if p:
        a.l([(20, 58), (17, 62)], 2.6, 2.6, 'C', m=1).b(
            [(9, 38), (55, 38), (53, 53), (43, 61), (21, 61), (11, 53)], 'C'
        ).b([(32, 14), (46, 20), (51, 36), (32, 41), (13, 36), (18, 20)], 'A').e(32, 38, 24, 4.6, 'C').e(
            20, 28, 3, 3, 'B', **N
        )
    else:
        a.b([(32, 16 - g * 2), (45, 23), (50, 38), (59, 54), (46, 61), (18, 61), (5, 54), (14, 38), (19, 23)], 'A').e(
            23, 26, 4.5, 3, 'B', rot=-35, **N
        )
        if o.get('dos') == 'taches':
            [a.e(x, y, r, r, 15, **N) for x, y, r in ((46, 46, 2.6), (15, 49, 2), (40, 54, 1.8), (25, 56, 2.4))]
        if o.get('poils'):
            [
                a.l(
                    [(32 + math.cos(t) * 18, 42 + math.sin(t) * 15), (32 + math.cos(t) * 28, 42 + math.sin(t) * 21)],
                    3,
                    1,
                    'A',
                )
                for t in [i * 0.52 for i in range(13)]
            ]
    y = 48 if p else 39
    eyes(a, 32, y if p else y - 2, 8, 3.8, o.get('oe', 'n'))
    bouche(a, o.get('bo', 'sourire'), 32, y + 7, 15)
    hd(a, o, 32, 17 - g * 2, g, 1.15)


def corps_golem(a, o, g):
    a.p([(18, 50), (29, 50), (28, 62), (15, 62)], 'C', m=1).p([(7, 28), (17, 30), (15, 40), (3, 38)], 'A', m=1).p(
        [(2, 40), (14, 42), (13, 55), (3, 54)], 'C', m=1
    )
    a.p([(15, 24), (49, 24), (52, 40), (45, 54), (19, 54), (12, 40)], 'A').p(
        [(20, 30), (44, 30), (41, 48), (23, 48)], 'B', **F
    )
    if o.get('laby'):
        a.l([(23, 44), (23, 33), (41, 33), (41, 45), (29, 45), (29, 38), (36, 38)], 1, 1, 1, face=1, **N)
    elif o.get('lave'):
        a.l([(24, 31), (30, 38), (26, 47)], 1.4, 1, 15, face=1, **N).l([(30, 38), (40, 35)], 1.4, 1, 15, face=1, **N)
    else:
        hd2 = o.get('ventre')
        deco(a, hd2, 32, 40, 0.75) if hd2 else None
    a.p([(20, 8), (43, 6), (47, 20), (41, 28), (22, 28), (17, 19)], o.get('ct', 'A'))
    eyes(a, 32, 18, 6, 3, o.get('oe', 'rond'))
    bouche(a, o.get('bo', ''), 32, 24, 10)
    hd(a, o, 32, 8, g)


def corps_coquille(a, o, g):
    a.b([(6, 58), (10, 48), (26, 46), (52, 50), (61, 59), (40, 62), (14, 62)], 'B')
    a.e(39, 37, 19, 18, 'A').e(40, 38, 12.5, 12, 'C').e(41, 39, 7, 6.6, 'A').e(41.5, 39.5, 3, 2.8, 15, **N)
    if o.get('dos') == 'piques':
        [
            a.p(
                [
                    (39 + math.cos(t) * 17 - 3, 37 + math.sin(t) * 16),
                    (39 + math.cos(t) * 27, 37 + math.sin(t) * 25),
                    (39 + math.cos(t) * 17 + 3, 37 + math.sin(t) * 16),
                ],
                'C',
            )
            for t in (-2.2, -1.6, -1, -0.4)
        ]
    a.l([(14, 50), (13, 34)], 6.5, 6, 'B').l([(10, 28), (6, 16)], 1.6, 1.4, 'B').l(
        [(17, 28), (20, 16)], 1.6, 1.4, 'B'
    ).e(6, 14, 4, 4.4, 2, **F).e(20, 14, 4, 4.4, 2, **F).e(6, 14.4, 1.9, 2.6, 1, **FL).e(20, 14.4, 1.9, 2.6, 1, **FL)
    a.e(8, 39, 2, 1.3, 15, **FL).l([(11, 42), (14, 43.5), (17, 42)], 0.8, 0.8, 1, face=1, **N)
    hd(a, o, 40, 20, g)


def corps_chauve(a, o, g):
    a.p([(26, 30), (14, 8), (8, 16), (1, 14), (4, 28), (1, 42), (10, 38), (16, 46), (24, 42)], 'C', m=1).l(
        [(24, 32), (14, 12)], 1.3, 1, 'A', m=1, **N
    ).l([(23, 35), (6, 22)], 1.3, 1, 'A', m=1, **N)
    a.l([(28, 54), (26, 61)], 1.7, 1.7, 'C', m=1).b(
        [(32, 24), (43, 31), (45, 45), (37, 56), (27, 56), (19, 45), (21, 31)], 'A'
    ).e(32, 46, 7, 7, 'B', **F)
    tete(a, 32, 26, 12.5, o, g)
    hd(a, o, 32, 15, g)


def corps_tentacules(a, o, g):
    for x, y in ((8, 58), (17, 62), (26, 60)):
        a.l([(x * 0.55 + 15, 34), (x, 46), (x + 3, 54), (x - 2, y)], 3.4, 1.4, 'A', m=1)
    a.b([(32, 3), (47, 14), (50, 30), (43, 42), (21, 42), (14, 30), (17, 14)], 'A').p(
        [(20, 12), (6, 16), (16, 26)], 'C', m=1
    )
    if o.get('dos') == 'taches':
        [a.e(x, y, 2.2, 2.2, 15, **N) for x, y in ((25, 13), (38, 11), (32, 18))]
    eyes(a, 32, 30, 7.6, 4, o.get('oe', 'n'))
    bouche(a, o.get('bo', 'o'), 32, 38, 11)
    hd(a, o, 32, 7, g)


def corps_dragon(a, o, g):
    a.l([(42, 52), (57, 54), (61, 42)], 5, 1.6, 'A').e(61, 39, 3.4, 3.8, 15)
    if g or o.get('leg'):
        a.b([(27, 34), (14, 6), (2, 4), (3, 18), (1, 32), (12, 36), (22, 46)], 'C', m=1).l(
            [(23, 32), (7, 10)], 1.3, 1, 'A', m=1, **N
        ).l([(23, 36), (6, 28)], 1.3, 1, 'A', m=1, **N)
    a.e(23, 59, 6.5, 3.6, 'A', m=1).b([(32, 28), (44, 36), (47, 49), (40, 60), (24, 60), (17, 49), (20, 36)], 'A')
    for i in range(4):
        a.l([(27, 40 + i * 5), (37, 40 + i * 5)], 1.9, 1.9, 'B', face=1, **N)
    a.l([(19, 41), (11, 46)], 2.8, 2.6, 'A', m=1)
    tete(a, 32, 21, 12.5 if g else 15, o, g)
    hd(a, o, 32, 10, g)


def corps_objet(a, o, g):
    f = o['forme']
    if f == 'livre':
        if g:
            a.b([(18, 30), (4, 16), (2, 34), (14, 44)], 'B', m=1)
        a.l([(24, 56), (22, 62)], 2.2, 2.2, 'C', m=1).p(
            [(8, 16), (32, 21), (56, 16), (56, 52), (32, 58), (8, 52)], 'A'
        ).p([(12, 14), (32, 19), (52, 14), (52, 48), (32, 54), (12, 48)], 'B').l([(32, 19), (32, 54)], 1, 1, 1, **N)
        for y in (42, 46):
            a.l([(16, y), (27, y + 2)], 0.7, 0.7, 'C', **N)
            a.l([(48, y), (37, y + 2)], 0.7, 0.7, 'C', **N)
        eyes(a, 32, 30, 9, 3.8, o.get('oe', 'n'))
        bouche(a, o.get('bo', 'sourire'), 32, 38, 14)
    if f == 'theiere':
        a.l([(48, 44), (58, 38), (60, 28)], 4, 2.4, 'A').l([(15, 38), (5, 40), (7, 52), (16, 52)], 2, 2, 'C').e(
            32, 59, 12, 3, 'C'
        ).b([(32, 24), (49, 31), (52, 46), (43, 58), (21, 58), (12, 46), (15, 31)], 'A').e(32, 27, 13, 4, 'C').e(
            32, 20, 3.4, 3.4, 15
        )
        a.l([(18, 53), (46, 53)], 1.2, 1.2, 'B', **N)
        eyes(a, 32, 40, 8, 3.7, o.get('oe', 'n'))
        bouche(a, 'sourire', 32, 47, 14)
        if g:
            a.l([(60, 24), (56, 16), (61, 9)], 2, 1, 'B').l([(28, 16), (24, 9), (28, 2)], 1.8, 1, 'B')
    if f == 'cloche':
        a.l([(18, 56), (12, 61)], 2, 2, 'C', m=1).e(32, 57, 7, 5, 'C').b(
            [(32, 8), (44, 15), (48, 38), (56, 51), (32, 56), (8, 51), (16, 38), (20, 15)], 'A'
        ).e(32, 8, 4, 4, 'C').l([(14, 44), (50, 44)], 1.5, 1.5, 'B', **N)
        eyes(a, 32, 29, 7, 3.7, o.get('oe', 'n'))
        bouche(a, 'o', 32, 37, 13)
    if f == 'horloge':
        a.l([(22, 56), (18, 62)], 2.6, 2.6, 'C', m=1).e(16, 12, 7, 6, 'C', m=1).e(32, 35, 24, 23, 'C').e(
            32, 35, 19.5, 18.5, 'B'
        )
        for i in range(12):
            t = i * 0.5236
            a.e(32 + math.cos(t) * 16.5, 35 + math.sin(t) * 15.6, 1, 1, 1, **N)
        eyes(a, 32, 30, 7.5, 3.6, o.get('oe', 'n'))
        a.l([(32, 40), (24, 45)], 1.2, 1, 1, face=1, **N).l([(32, 40), (42, 42)], 1.2, 1, 15, face=1, **N).e(
            32, 40, 2, 2, 1, **F
        )
    if f == 'boussole':
        a.e(32, 8, 5, 5, 'C').e(32, 8, 2.4, 2.4, 1).e(32, 37, 24, 23, 'A').e(32, 37, 18.5, 17.5, 'B').p(
            [(32, 17), (36, 34), (28, 34)], 15, **N
        ).p([(32, 57), (36, 42), (28, 42)], 'C', **N)
        eyes(a, 32, 37, 9.5, 3.8, o.get('oe', 'n'))
        if g:
            a.p([(9, 30), (0, 37), (9, 44)], 15, m=1)
    if f == 'cadenas':
        a.l([(20, 30), (20, 16), (32, 8), (44, 16), (44, 30)], 3.4, 3.4, 'B').p(
            [(10, 27), (54, 27), (54, 58), (10, 58)], 'A'
        ).p([(14, 31), (50, 31), (50, 54), (14, 54)], 'C', flat=1)
        eyes(a, 32, 39, 9, 3.7, 'mad')
        a.e(32, 45, 3, 3, 1, **F).p([(30.5, 46), (33.5, 46), (35, 53), (29, 53)], 1, **F).l(
            [(12, 58), (8, 62)], 2.4, 2.4, 'B', m=1
        )
    if f == 'bougie':
        a.e(32, 58, 20, 4.5, 'C').b([(21, 28), (43, 28), (44, 57), (20, 57)], 'A').b(
            [(20, 28), (44, 28), (43, 38), (38, 33), (33, 41), (28, 34), (22, 39)], 'B', **N
        )
        eyes(a, 32, 43, 5.6, 3.3, o.get('oe', 'n'))
        bouche(a, 'sourire', 32, 50, 11)
        a.l([(32, 28), (32, 22)], 1, 1, 1)
        a.b([(32, 1), (39, 11), (41, 19), (32, 26), (23, 19), (26, 11)], 15).b(
            [(32, 10), (36, 17), (32, 23), (28, 17)], 2, **N
        )
    if f == 'parapluie':
        a.l([(32, 30), (32, 56), (38, 61), (43, 57)], 1.7, 1.7, 'B').b(
            [(32, 6), (52, 15), (61, 36), (47, 32), (39, 37), (32, 32), (25, 37), (17, 32), (3, 36), (12, 15)], 'A'
        ).p([(32, 7), (40, 20), (39, 36), (32, 32), (25, 36), (24, 20)], 'C', **N).e(32, 5, 2.4, 2.4, 15)
        eyes(a, 32, 23, 6, 3.5, o.get('oe', 'n'))
        bouche(a, 'sourire', 32, 30, 10)
        if g:
            a.l([(10, 42), (8, 50)], 1.6, 1, 15, m=1).l([(20, 44), (18, 54)], 1.6, 1, 15, m=1)
    hd(a, o, 32, 14, g)


def nageoire(a, pts, c='C', **o):
    """une nageoire et ses rayons, du premier point vers les autres"""
    a.p(pts, c, **o)
    x, y = pts[0]
    for u, v in pts[2:-1]:
        a.l([(x, y), ((x + u * 2) / 3, (y + v * 2) / 3)], 0.7, 0.6, 1, noline=1)


def corps_truite(a, o, g):
    if not g:  # l'alevin : tout rond, une grande queue
        nageoire(a, [(43, 44), (58, 30), (54, 43), (59, 56), (46, 49)])
        nageoire(a, [(30, 31), (30, 16), (38, 20), (43, 33)])
        a.e(28, 44, 19, 16, 'A').e(27, 51, 13, 8, 'B', **F)
        for x, y in ((36, 35), (41, 42), (30, 33)):
            a.e(x, y, 2, 1.8, 'C', **N)
        eyes(a, 22, 41, 7.5, 3.8)
        a.e(22, 51, 3.4, 2.6, 1, **F)
        a.e(11, 17, 3.2, 3.2, 'B', face=1).e(17, 9, 2, 2, 'B', face=1).e(9, 7, 1.4, 1.4, 'B', face=1)
        return
    nageoire(a, [(45, 24), (62, 6), (57, 19), (63, 32), (50, 30)])
    nageoire(a, [(28, 25), (27, 8), (38, 6), (45, 14), (47, 30)])
    a.b([(5, 46), (8, 30), (24, 20), (42, 20), (54, 26), (50, 40), (38, 56), (18, 60)], 'A')
    a.b([(7, 46), (22, 46), (36, 40), (46, 32), (38, 54), (18, 59)], 'B', **F)
    a.l([(12, 40), (26, 37), (38, 32), (49, 27)], 2.2, 1.4, 'C', **N)
    for x, y in ((31, 26), (39, 27), (46, 25), (25, 29), (35, 33)):
        a.e(x, y, 1.5, 1.5, 1, face=1, **N)
    nageoire(a, [(32, 47), (45, 48), (46, 56), (41, 62), (34, 56)])
    eyes(a, 19, 34, 7.5, 3.6)
    a.b([(9, 46), (19, 44), (29, 46), (24, 55), (14, 55)], 1, **F).e(19, 52, 5, 2.6, 'C', **FL)
    a.e(58, 48, 4, 4, 'B', face=1).e(53, 57, 2.6, 2.6, 'B', face=1)


def corps_baudroie(a, o, g):
    if g:
        nageoire(a, [(46, 44), (62, 32), (58, 44), (62, 58), (48, 52)])
        a.b([(6, 44), (10, 28), (28, 18), (46, 24), (54, 42), (46, 58), (26, 62), (10, 56)], 'A')
        for x in (34, 41, 48):
            a.p([(x - 4, 24), (x + 2, 12), (x + 4, 27)], 'C')
        nageoire(a, [(39, 45), (54, 46), (55, 56), (45, 59)], 'C')
        a.l([(24, 22), (22, 7), (12, 4), (7, 12)], 1.6, 1.2, 'C').e(7, 18, 6.4, 6.4, 15).e(5, 16, 2, 2, 2, **N)
        eyes(a, 25, 33, 9, 4)
        a.b([(8, 44), (25, 42), (42, 44), (36, 56), (25, 58), (14, 55)], 1, **F)
        for x in (13, 20, 27, 34):
            a.p([(x - 2.4, 43), (x + 2.4, 43), (x, 49)], 2, **FL)
            a.p([(x + 1, 56), (x + 5.4, 56), (x + 3, 51)], 2, **FL)
        a.e(47, 34, 2.6, 2.6, 15, **N).e(44, 52, 2, 2, 15, **N).e(36, 24, 1.6, 1.6, 15, **N)
    else:
        nageoire(a, [(44, 46), (57, 38), (54, 47), (57, 56), (46, 52)])
        a.e(30, 44, 18, 17, 'A').e(30, 52, 12, 8, 'B', **F)
        nageoire(a, [(42, 48), (54, 52), (50, 60), (41, 57)], 'C')
        nageoire(a, [(19, 48), (8, 52), (10, 60), (20, 57)], 'C')
        a.l([(31, 29), (33, 15), (24, 11), (18, 17)], 1.5, 1.2, 'C').e(17, 21, 5, 5, 15).e(15.6, 19.4, 1.6, 1.6, 2, **N)
        eyes(a, 29, 42, 8, 4.4)
        a.l([(25, 52), (29, 54), (33, 52)], 0.9, 0.9, 1, face=1, **N)
        a.p([(26, 53), (29, 53.6), (27.6, 56.4)], 2, **FL)


def corps_silure(a, o, g):
    if g:
        a.l([(38, 47), (53, 50), (57, 36), (48, 28)], 10, 3, 'A')
        nageoire(a, [(49, 29), (38, 15), (46, 18), (52, 13), (58, 20), (53, 29)])
        a.l([(40, 53), (53, 54), (60, 44)], 2.4, 1.2, 'C')
        nageoire(a, [(22, 24), (26, 7), (34, 14), (34, 25)])
        a.b([(6, 40), (12, 26), (28, 21), (44, 29), (48, 46), (40, 59), (16, 59), (7, 52)], 'A')
        a.b([(9, 50), (27, 45), (45, 50), (38, 58), (17, 58)], 'B', **F)
        a.l([(15, 45), (5, 41), (2, 28), (6, 20)], 2.3, 1.2, 'B').l([(39, 45), (50, 39), (59, 24), (55, 12)], 2.3, 1.2, 'B')
        a.l([(20, 52), (10, 57), (6, 63)], 1.9, 1.1, 'B').l([(34, 52), (44, 58), (54, 62)], 1.9, 1.1, 'B')
        eyes(a, 26, 34, 10, 2.8, 'dodo')
        a.l([(12, 46), (18, 49), (27, 49.6), (36, 49), (42, 46)], 1.2, 1.2, 1, face=1, **N)
        a.e(27, 27, 2.4, 2.4, 15, **N).e(40, 34, 1.6, 1.6, 15, **N)
        for x, y in ((20, 30), (31, 36), (24, 43), (37, 45)):  # les taches du dos
            a.e(x, y, 3, 2.4, 'C', back=1, **N)
    else:
        a.l([(34, 48), (46, 54), (52, 44)], 7, 2.6, 'A')
        nageoire(a, [(51, 45), (45, 34), (54, 36), (61, 33), (58, 47)])
        a.e(27, 43, 17, 15, 'A').e(27, 51, 11, 7, 'B', **F)
        nageoire(a, [(41, 44), (52, 46), (48, 54), (39, 52)], 'C')
        a.l([(16, 47), (6, 45), (4, 35)], 2.1, 1.1, 'B').l([(38, 47), (47, 38), (46, 27)], 2.1, 1.1, 'B')
        a.l([(21, 55), (15, 62)], 1.7, 1, 'B').l([(33, 55), (39, 62)], 1.7, 1, 'B')
        eyes(a, 27, 40, 7.6, 3.8)
        a.e(27, 50, 2.6, 2, 1, **F)


def corps_tortue(a, o, g):
    a.l([(50, 50), (60, 54)], 3, 1.2, 'A')
    a.b([(44, 48), (56, 54), (58, 62), (46, 60)], 'A')
    a.b([(18, 46), (10, 56), (6, 62), (22, 60), (28, 50)], 'A')
    a.b([(17, 45), (21, 24), (36, 14), (52, 22), (59, 44), (52, 52), (26, 52)], 'C')
    a.l([(17, 47), (28, 52), (48, 52), (59, 45)], 2.6, 2.6, 'B')
    a.b([(31, 26), (37, 20), (40, 27), (44, 20), (49, 27), (40, 39)], 15, **N)
    for p, q in (((24, 34), (31, 40)), ((50, 34), (47, 41)), ((28, 46), (31, 40)), ((47, 41), (50, 47))):
        a.l([p, q], 0.8, 0.8, 1, **N)
    a.l([(20, 42), (16, 36)], 6, 6, 'A')
    a.e(16, 29, 13, 12, 'A').e(16, 36, 7, 4, 'B', **F)
    eyes(a, 16, 28, 5.6, 3.2)
    a.l([(13, 36), (16, 37.6), (19, 36)], 0.9, 0.9, 1, face=1, **N)
    a.e(7, 33, 2.4, 1.5, 15, **FL).e(25, 33, 2.4, 1.5, 15, **FL)
    a.e(55, 10, 3.4, 3.4, 'B', face=1).e(60, 19, 1.8, 1.8, 'B', face=1)


def corps_brochet(a, o, g):
    nageoire(a, [(45, 27), (61, 8), (55, 21), (63, 28), (50, 33)])
    nageoire(a, [(32, 28), (30, 8), (36, 17), (40, 5), (44, 18), (52, 12), (47, 30)])
    a.b([(4, 55), (13, 40), (29, 27), (48, 23), (56, 29), (47, 40), (30, 53), (14, 62)], 'A')
    a.l([(14, 58), (30, 50), (46, 38), (52, 32)], 3.4, 1.6, 'B', face=1, **N)
    for x, y in ((33, 32), (40, 29), (47, 28)):
        a.l([(x, y), (x + 4, y + 8)], 1.8, 1, 'C', **N)
    nageoire(a, [(36, 46), (50, 46), (48, 51), (52, 56), (38, 54)])
    nageoire(a, [(22, 57), (30, 60), (26, 63), (19, 62)])
    eyes(a, 21, 40, 6.2, 3.2, 'mad')
    a.b([(3, 51), (16, 49), (31, 44), (27, 52), (13, 60), (5, 59)], 1, **F)
    for x, y in ((8, 51), (13, 50), (18, 48.6), (23, 47)):
        a.p([(x - 2, y), (x + 2, y - 0.6), (x + 0.4, y + 4.4)], 2, **FL)
    for x, y in ((11, 58), (17, 55.4), (23, 52)):
        a.p([(x - 2, y + 0.6), (x + 2, y - 0.6), (x - 0.4, y - 3.6)], 2, **FL)


BODY = dict(
    quad=corps_quad,
    bip=corps_bip,
    oiseau=corps_oiseau,
    poisson=corps_poisson,
    serpent=corps_serpent,
    insecte=corps_insecte,
    plante=corps_plante,
    fantome=corps_fantome,
    blob=corps_blob,
    golem=corps_golem,
    coquille=corps_coquille,
    chauve=corps_chauve,
    tentacules=corps_tentacules,
    dragon=corps_dragon,
    objet=corps_objet,
    truite=corps_truite,
    baudroie=corps_baudroie,
    silure=corps_silure,
    tortue=corps_tortue,
    brochet=corps_brochet,
)
TEX = dict(
    quad='poil',
    bip='poil',
    oiseau='plume',
    poisson='ecaille',
    serpent='ecaille',
    dragon='ecaille',
    plante='feuille',
    golem='pierre',
    coquille='pierre',
    chauve='poil',
    truite='ecaille',
    brochet='ecaille',
    tortue='pierre',
)


def draw(body, cols, o, g, n):
    a = SA(*cols)
    a.k = {1: (1,), 2: (0.78, 1), 3: (0.7, 0.85, 1)}[n][g]
    if body in ('fantome', 'chauve', 'poisson', 'tentacules'):
        a.dy = -3 * (1 - a.k) * 4
    G = g if n == 3 else (2 if n == 1 else g * 2)
    a.tex = TEX.get(body, 'lisse')
    BODY[body](a, o, G)
    return a


# noms | type | cartes où vivre | rareté | couleurs A B C accent | anatomie | options | descriptions
R, C_, V, S, K, B = range(6)


def D(s):
    return s.split('|')


FAM = [
    (
        D('Virgulin|Pointvirgule|Serpentexte'),
        B,
        'sentier dunes',
        25,
        ('#58b0d8', '#fff4d8', '#2f5f94', '#ffcf4a'),
        'serpent',
        dict(dos='taches', d=('', 'corne', 'plume')),
        D(
            "Il s'enroule entre deux mots pour qu'on reprenne son souffle.|Trop long pour une pause, trop court pour une fin. Il assume.|Son corps est une phrase entière. Personne ne l'a lue jusqu'au bout."
        ),
    ),
    (
        D('Brindouille|Broussaille|Sylvabri'),
        K,
        'bois',
        22,
        ('#a9764a', '#f3e2bf', '#5dae5b', '#ffd35a'),
        'quad',
        dict(q='feuille', **{'or': 'pointe'}, bo='museau', d=('feuille', 'bois', 'bois+fleur'), dos='taches'),
        D(
            "Une brindille qui voulait marcher. Elle marche très bien.|Il laisse derrière lui un sentier de jeunes pousses.|On s'abrite sous ses bois quand la pluie dure. Il attend la fin avec nous."
        ),
    ),
    (
        D('Tictoque|Horlobec|Chronaigle'),
        R,
        'crete',
        16,
        ('#c98b46', '#fff0cf', '#6b7ea8', '#ffe06a'),
        'oiseau',
        dict(d=('', 'engrenage', 'couronne')),
        D(
            "Il est toujours en avance d'une seconde et s'en excuse.|Il pond à heure fixe. Des oeufs durs, trois minutes.|Il voit le moment juste. Il attend, il attend... et il plonge."
        ),
    ),
    (
        D('Mijotin|Marmitou|Chaudronde'),
        C_,
        'braises',
        22,
        ('#f08a3c', '#ffe7a8', '#4c4660', '#ffe04a'),
        'blob',
        dict(pot=1, d=('', 'flamme', 'flamme+couronne'), oe='n'),
        D(
            "Il goûte à tout, même aux cailloux. Surtout aux cailloux.|La recette change à chaque pas. Elle est toujours presque bonne.|Il nourrit tout un village avec une seule carotte et beaucoup d'audace."
        ),
    ),
    (
        D('Plouffin|Ondulune|Marélune'),
        V,
        'englouti',
        22,
        ('#5f8fe0', '#eaf4ff', '#8a6fd0', '#fff0a0'),
        'poisson',
        dict(dos='taches', d=('', 'lune', 'lune+cristal')),
        D(
            "Il rate tous ses plongeons avec une joie intacte.|Ses écailles montrent la lune d'hier.|Quand il soupire, la marée hésite."
        ),
    ),
    (
        D('Fumignon|Brumeloup|Loubrouillard'),
        S,
        'marais crete',
        20,
        ('#7f8aa6', '#e6ebf4', '#4b5274', '#9ff0e4'),
        'quad',
        dict(q='touffe', **{'or': 'pointe'}, bo='museau', oe='mad', d=('', '', 'lune'), criniere=0),
        D(
            "Un petit museau dans la brume. Le reste arrive ensuite.|Il ne hurle pas. Il attend que le silence le fasse pour lui.|On dit qu'il raccompagne les égarés sans jamais se montrer."
        ),
    ),
    (
        D('Gravillon|Éboulis|Montagrave'),
        S,
        'grotte braises',
        20,
        ('#a08c7a', '#d8cbb8', '#66574e', '#ffb347'),
        'golem',
        dict(d=('', 'cristal', 'cristal'), oe='rond'),
        D(
            "On le garde dans la poche par erreur. Il s'y plaît.|Il descend la pente en s'excusant auprès de chaque arbre.|Une montagne qui s'est levée un matin pour voir l'autre versant."
        ),
    ),
    (
        D('Étincelin|Flambavard|Volcandide'),
        B,
        'braises',
        12,
        ('#e8553f', '#ffe2a8', '#8c2f4a', '#ffd23f'),
        'dragon',
        dict(d=('cornes', 'flamme+cornes', 'flamme+cornes'), oe='mad', **{'or': 'nageoire'}),
        D(
            "Il crache des mots brûlants, puis demande si ça va.|Il raconte ses exploits à la braise, qui en a vu d'autres.|Il dit tout ce qu'il pense. La vallée en porte encore les traces."
        ),
    ),
    (
        D('Moussin|Matelou|Capitanoue'),
        K,
        'englouti',
        18,
        ('#3e5f9c', '#ffffff', '#f0a03c', '#ffdf5a'),
        'bip',
        dict(bo='bec', br='C', d=('', 'chapeau', 'chapeau+plume')),
        D(
            "Il a le mal de mer mais n'en parle à personne.|Il fait des noeuds que seuls ses amis savent défaire.|Il coule toujours le dernier. En vrai, il n'a jamais coulé."
        ),
    ),
    (
        D('Gélatin|Flasquelet|Blobaroque'),
        V,
        'marais',
        20,
        ('#e58ad0', '#ffe3f6', '#9a55b8', '#fff28a'),
        'blob',
        dict(dos='taches', d=('', 'fleur', 'couronne+fleur')),
        D(
            "Il prend la forme de ce dont tu as rêvé. En plus mou.|Il tremble d'enthousiasme, jamais de peur.|Dorures, volutes, éclats : il a décidé que rien n'était trop."
        ),
    ),
    (
        D('Lumignon|Lanterlu|Phosphorêve'),
        V,
        'bois jardin',
        18,
        ('#5b5fa8', '#cfe8ff', '#33345e', '#fff27a'),
        'insecte',
        dict(lueur=1, ailes='B', d=('antennes', 'antennes', 'antennes+etoile')),
        D(
            "Il s'allume quand on pense à lui. Essaie.|Les enfants le suivent, puis il les ramène à la maison.|Sa lumière montre les choses comme elles pourraient être."
        ),
    ),
    (
        D('Colimaçot|Spiralente|Labyrescargot'),
        R,
        'sentier marais',
        20,
        ('#e09a5a', '#f8ecc8', '#a05a48', '#7fd8d0'),
        'coquille',
        dict(d=('', '', 'cristal')),
        D(
            "Il avance d'un raisonnement par jour.|Sa coquille est un plan. Il ne sait plus de quoi.|On entre dans sa coquille avec une question, on en sort avec deux."
        ),
    ),
    (
        D('Grognon|Grommelours|Ourageux'),
        C_,
        'crete bois',
        16,
        ('#8a5f4a', '#e9c9a0', '#4e3444', '#ffcf3f'),
        'bip',
        dict(gros=1, oe='mad', bo='museau', **{'or': 'rond'}, d=('', '', 'eclair')),
        D(
            "Il est de mauvaise humeur jusqu'à midi. Il ne dit pas de quel jour.|Il râle en rendant service. Surtout en rendant service.|L'orage, c'est lui qui cherche ses clés."
        ),
    ),
    (
        D('Murmurin|Chuchauve|Vampirade'),
        B,
        'grotte bibli',
        20,
        ('#7d5aa8', '#e8d8f4', '#4a3270', '#ff8fb0'),
        'chauve',
        dict(**{'or': 'pointe'}, bo='crocs', d=('', '', 'couronne')),
        D(
            "Il répète les secrets tout bas, donc à tout le monde.|Il dort la tête en bas pour que les idées descendent.|Il ne boit que les fins de phrase. Tu n'as pas remarq"
        ),
    ),
    (
        D('Cactounet|Épinoble|Saguarroi'),
        K,
        'dunes',
        20,
        ('#62b27a', '#e8f6d0', '#2f7f62', '#ff8fa8'),
        'plante',
        dict(forme='cactus', d=('fleur', 'fleur', 'couronne+fleur')),
        D(
            "Il adore les câlins. C'est tout son drame.|Il offre l'eau qu'il a gardée tout l'été.|Il règne sur un désert où personne n'a jamais eu soif."
        ),
    ),
    (
        D('Sablin|Dunard|Siroccobra'),
        C_,
        'dunes',
        22,
        ('#e0b45a', '#fff0c4', '#b0643a', '#6fe0d0'),
        'serpent',
        dict(capuche=0, dos='raies', oe='mad', bo='crocs', d=('', 'cornes', 'couronne')),
        D(
            "Il change d'avis comme la dune change de place.|Il fait des tourbillons pour qu'on croie qu'il est nombreux.|Le vent chaud, c'est lui qui rit."
        ),
    ),
    (
        D('Encrillon|Encrevague|Kalligraken'),
        B,
        'englouti',
        16,
        ('#3b3f78', '#c9d4ff', '#6a4ab0', '#ffd35a'),
        'tentacules',
        dict(d=('', 'plume', 'plume+couronne'), dos='taches'),
        D(
            "Il signe tout ce qu'il touche. Même toi, regarde.|Il écrit huit lettres à la fois, à huit personnes différentes.|Ses courbes sont si belles que les marins oublient de fuir."
        ),
    ),
    (
        D('Feuillard|Grimoirin|Encyclopage'),
        R,
        'bibli',
        18,
        ('#b5513f', '#fff6dc', '#6d2f3a', '#ffd35a'),
        'objet',
        dict(forme='livre', d=('', '', 'couronne')),
        D(
            "Une page seule cherche son livre. Elle demande partout.|Il se referme quand on saute un chapitre.|Il sait énormément de choses et adore quand on le corrige."
        ),
    ),
    (
        D('Pelotin|Tricoton|Mailleureux'),
        K,
        'sentier crete',
        20,
        ('#5a4a5e', '#fdf3e4', '#f08fa0', '#ffe07a'),
        'quad',
        dict(q='pompon', **{'or': 'tombe'}, dos='laine', d=('nuage', 'nuage', 'cornes+nuage')),
        D(
            "Il roule quand il est content. Il est souvent en bas des collines.|Il tricote des écharpes pour les gens qui font semblant d'avoir chaud.|Chaque maille est quelqu'un qu'il n'a pas laissé tomber."
        ),
    ),
    (
        D('Vaporin|Nébulon|Cumulonimbe'),
        V,
        'crete',
        16,
        ('#b8cdf0', '#ffffff', '#7a8fd0', '#ffe67a'),
        'fantome',
        dict(robe=1, d=('nuage', 'nuage', 'nuage+eclair')),
        D(
            "Un soupir qui n'a pas voulu partir.|Il ressemble à un lapin. Non, à un bateau. Non...|Il est immense, et pleure pour un rien. Les jardins l'adorent."
        ),
    ),
    (
        D('Sifflune|Rossignuit'),
        V,
        'bois',
        18,
        ('#4b4f94', '#dfe4ff', '#7f6fd0', '#fff0a0'),
        'oiseau',
        dict(d=('', 'huppe', 'lune'), oe='n'),
        D(
            "Il chante faux exprès, pour que tu oses chanter aussi.|Sa berceuse n'a pas de fin connue. Tout le monde dort avant."
        ),
    ),
    (
        D('Grelottin|Frimarmotte'),
        S,
        'crete',
        18,
        ('#e8f0fa', '#ffffff', '#8fb0d8', '#6fd8f0'),
        'bip',
        dict(**{'or': 'rond'}, bo='museau', d=('', '', 'cristal'), q='touffe'),
        D(
            "Il a froid, mais il trouve que ça fait partie du charme.|Elle dort huit mois et se réveille avec un avis sur tout."
        ),
    ),
    (
        D('Champinote|Symphonge'),
        B,
        'bois marais',
        18,
        ('#f3dcc0', '#fff8ea', '#d8574c', '#ffd84a'),
        'plante',
        dict(forme='bulbe', d=('champi', '', 'champi'), jo=1),
        D("Il donne le la. Toujours le même la.|Après la pluie, elle dirige l'orchestre des gouttières."),
    ),
    (
        D('Théiron|Samovaste'),
        K,
        'bibli encrier',
        14,
        ('#7fb8a8', '#fff6e0', '#c96a4a', '#ffd35a'),
        'objet',
        dict(forme='theiere'),
        D(
            "Il ne supporte pas qu'on boive seul.|Il a servi le thé à deux ennemis. Ils n'ont jamais trouvé le temps de se battre."
        ),
    ),
    (
        D('Clochin|Carillourd'),
        B,
        'crete palim',
        16,
        ('#e0b04a', '#fff4c8', '#9a6a3a', '#ff7f6a'),
        'objet',
        dict(forme='cloche', d=('', '', 'couronne')),
        D(
            "Il sonne pour dire bonjour, pardon, et rien du tout.|On l'entend à trois vallées. Il voulait juste parler au voisin."
        ),
    ),
    (
        D('Parapluch|Averseau'),
        S,
        'marais',
        16,
        ('#5a6fae', '#e8ecfa', '#8f9fd8', '#7fe0f0'),
        'objet',
        dict(forme='parapluie'),
        D(
            "On l'oublie partout. Il commence à le prendre pour lui.|Il s'ouvre au-dessus de ceux qui pleurent, et regarde ailleurs."
        ),
    ),
    (
        D('Boulonne|Engrenard'),
        R,
        'braises',
        16,
        ('#c8703a', '#f8e2c0', '#6a7286', '#ffd84a'),
        'quad',
        dict(q='touffe', **{'or': 'pointe'}, bo='museau', d=('', '', 'engrenage')),
        D(
            "Elle démonte tes lacets pour comprendre comment ça tient.|Il répare tout, à condition qu'on lui laisse une pièce en trop."
        ),
    ),
    (
        D('Coassin|Crapolémique'),
        B,
        'marais',
        22,
        ('#7fbf4f', '#f2f6c0', '#3f7f52', '#ff9f4a'),
        'bip',
        dict(gros=1, bo='o', d=('', '', 'couronne'), jo=1),
        D("Il répond toujours. À quoi, c'est moins clair.|Il a un avis contraire. Donne-lui le tien, tu verras."),
    ),
    (
        D('Tournesolo|Héliorateur'),
        K,
        'dunes jardin',
        18,
        ('#6fb060', '#fff0c0', '#ffb52e', '#8a4a2a'),
        'plante',
        dict(forme='bulbe', d=('fleur', '', 'fleur+couronne')),
        D(
            "Il se tourne vers la personne qui parle. Et il écoute vraiment.|Son discours réchauffe. On ne se souvient pas des mots, juste du soleil."
        ),
    ),
    (
        D('Piquépin|Hérissade'),
        C_,
        'bois',
        20,
        ('#b98a5e', '#f6e4c6', '#5a3d3a', '#ff6f61'),
        'quad',
        dict(dos='piques', bo='museau', **{'or': 'rond'}, q='', oe='mad'),
        D(
            "Il pique d'abord, il présente ses excuses ensuite.|Une barricade à elle toute seule. Elle laisse passer les gens polis."
        ),
    ),
    (
        D('Pincenez|Homardeur'),
        C_,
        'englouti',
        18,
        ('#e0533f', '#ffe0c8', '#8a2f3f', '#5fd0e0'),
        'insecte',
        dict(pinces=1, ailes='A', d=('antennes', '', 'antennes'), oe='mad'),
        D(
            "Il pince pour vérifier que tu ne rêves pas. Tu ne rêves pas.|Il croque la vie à pleines pinces, y compris la tienne."
        ),
    ),
    (
        D('Méandrin|Labyrinthon'),
        R,
        'bibli',
        14,
        ('#b8b0a0', '#f4efdf', '#77705f', '#6fe0b8'),
        'golem',
        dict(laby=1, d=('', '', 'cornes')),
        D(
            "Il se perd dans ses pensées, au sens propre.|Le chemin est gravé sur son ventre. La sortie est dans le dos."
        ),
    ),
    (
        D('Rature|Gommorphe'),
        S,
        'blanc bibli',
        18,
        ('#f2f2f8', '#ffffff', '#e88fa0', '#6a6f94'),
        'blob',
        dict(d=('', '', ''), oe='mad', dos='taches'),
        D(
            "Elle efface une lettre par jour. Aujourd'hui, le ' '.|Il n'a plus de contour. Il s'en refait un quand on l'appelle par son nom."
        ),
    ),
    (
        D('Papelin|Origrue'),
        R,
        'dunes bibli',
        18,
        ('#fdfbf4', '#ffffff', '#e0665a', '#4f94e0'),
        'oiseau',
        dict(d=('', '', ''), oe='n'),
        D("Plié en deux de rire, puis en quatre.|Mille plis et pas une erreur. Enfin si, une. Elle ne dira pas où."),
    ),
    (
        D('Tisonnet|Brasérénade'),
        K,
        'braises',
        18,
        ('#5a3a48', '#ffd9a8', '#ff8a3c', '#ffe04a'),
        'quad',
        dict(q='feu', **{'or': 'pointe'}, bo='museau', d=('', '', 'flamme')),
        D(
            "Il ronronne à soixante degrés. Attention aux genoux.|Elle joue sous les fenêtres jusqu'à ce que la braise réponde."
        ),
    ),
    (
        D('Fossilence|Ammonoir'),
        S,
        'dunes',
        16,
        ('#6a6478', '#d8cfb8', '#3f3a52', '#a0f0d0'),
        'coquille',
        dict(dos='', d=('', '', 'cornes')),
        D(
            "Il se tait depuis si longtemps que c'est devenu une langue.|Dans sa spirale dort le bruit d'une mer disparue."
        ),
    ),
    (
        D('Mirageau|Oasilence'),
        V,
        'dunes',
        14,
        ('#8fe0d8', '#ffffff', '#5aa8c8', '#ffd98a'),
        'fantome',
        dict(robe=1, d=('', '', 'feuille')),
        D("Il n'est pas là. Il est là. Il hésite.|Une source qui n'existe que si on ne la cherche plus."),
    ),
    (
        D('Salamoureux|Ardentendre'),
        K,
        'braises',
        18,
        ('#f0586a', '#ffe8d0', '#a82f5a', '#ffd84a'),
        'quad',
        dict(q='feu', dos='taches', d=('', '', 'coeur'), bo='sourire'),
        D("Il rougit. Puis il prend feu. C'est la même chose, chez lui.|Sa flamme ne brûle que ce qui blesse."),
    ),
    (
        D('Barbotin|Castorchitecte'),
        R,
        'marais',
        18,
        ('#9a6238', '#f0d4a4', '#5a3a2c', '#ffd84a'),
        'bip',
        dict(**{'or': 'rond'}, bo='museau', gros=1, d=('', '', 'engrenage')),
        D(
            "Il fait un barrage avec tes chaussures. Il te doit des chaussures.|Il a refait les plans de la digue de Franchecombe. Elle tient."
        ),
    ),
    (
        D('Libellune|Demoisaile'),
        V,
        'marais jardin',
        18,
        ('#4fb0c8', '#dff8ff', '#3a5f9a', '#ffb0e0'),
        'insecte',
        dict(vole=1, d=('antennes', '', 'antennes+lune')),
        D("Elle se pose sur l'eau sans la réveiller.|Elle salue chaque reflet. Certains répondent."),
    ),
    (
        D('Fulminet|Tonnerrible'),
        C_,
        'crete',
        16,
        ('#4a4a6a', '#ffe88a', '#f0b02e', '#ffe94a'),
        'oiseau',
        dict(d=('eclair', '', 'eclair')),
        D(
            "Il s'emporte pour un rien, puis oublie pourquoi.|Il arrive avant son propre bruit, et fait semblant de rien."
        ),
    ),
    (
        D('Boussolin|Nordacle'),
        R,
        'dunes',
        14,
        ('#d8a94a', '#fdf6e0', '#5f6f94', '#e8503f'),
        'objet',
        dict(forme='boussole'),
        D(
            "Il indique toujours le nord. Il ne sait pas pourquoi, et ça le travaille.|Il ne montre plus le nord, mais ce que tu cherches vraiment."
        ),
    ),
    (
        D('Anguillustre|Murénigme'),
        C_,
        'englouti',
        16,
        ('#4fa08a', '#e8f6c8', '#2f5f6a', '#fff04a'),
        'serpent',
        dict(dos='raies', **{'or': 'nageoire'}, d=('', '', 'eclair'), bo='crocs'),
        D(
            "Elle fait des dessins lumineux que personne ne sait nommer.|Elle pose une devinette. Si tu trouves, elle en a une autre."
        ),
    ),
    (
        D('Corailleur|Récifée'),
        K,
        'englouti',
        16,
        ('#f08a7a', '#fff0e4', '#e0508a', '#7fe8e0'),
        'plante',
        dict(forme='arbre', d=('', '', 'fleur'), bo='sourire'),
        D(
            "Il se moque de tout le monde, mais héberge tout le monde.|Elle a mille locataires et n'a jamais demandé de loyer."
        ),
    ),
    (
        D('Spectaclou|Masquarade'),
        B,
        'bibli',
        16,
        ('#5a2f6a', '#fff4e0', '#d8485a', '#ffd35a'),
        'fantome',
        dict(masque2=1, d=('', '', 'plume'), oe='mad'),
        D("Il joue tous les rôles, sauf le sien.|Derrière le masque, un masque. Derrière encore, un petit trac."),
    ),
    (
        D('Poussiérin|Moutonoir'),
        S,
        'bibli',
        20,
        ('#8a8494', '#c8c4d0', '#5a5568', '#ffe07a'),
        'blob',
        dict(poils=1, d=('', '', 'cornes')),
        D(
            "Il vit sous les meubles et connaît toutes tes pièces perdues.|Une vie entière de choses remises à plus tard."
        ),
    ),
    (
        D('Lutrain|Pupitroll'),
        B,
        'bibli',
        14,
        ('#9a6a42', '#fff2d0', '#5a3a34', '#6fc0f0'),
        'golem',
        dict(ventre='plume', d=('', '', 'couronne')),
        D(
            "Il se tient bien droit pour que les autres osent parler.|Il lit à voix haute. Les murs ont demandé une suite."
        ),
    ),
    (
        D('Scorilège|Magmage'),
        C_,
        'braises',
        16,
        ('#4a3a48', '#7a4a4a', '#2f2634', '#ff8a2e'),
        'golem',
        dict(lave=1, d=('', 'flamme', 'flamme')),
        D(
            "Il jette des sorts qui ratent. Ça chauffe quand même.|Il a mis mille ans à refroidir, et une minute à se fâcher."
        ),
    ),
    (
        D('Vagabulle|Raillerie'),
        V,
        'englouti',
        18,
        ('#6fc0e8', '#ffffff', '#3f7fc0', '#ffb0d0'),
        'poisson',
        dict(d=('', '', 'etoile')),
        D(
            "Elle suit le courant et prétend que c'était son idée.|Elle rit des vagues. Les vagues rient aussi, plus tard."
        ),
    ),
    (
        D('Oublion|Amnésphinx'),
        S,
        'blanc',
        18,
        ('#e4d8c0', '#fff8e8', '#a89880', '#8fb8ff'),
        'quad',
        dict(**{'or': 'rond'}, q='fine', bo='museau', criniere=1, d=('', '', 'couronne')),
        D("Il allait dire quelque chose. Voilà.|Il pose une énigme dont il a lui-même perdu la réponse."),
    ),
    (
        D('Quiproquo'),
        C_,
        'dunes',
        12,
        ('#f0605a', '#fff2d0', '#3fa8c0', '#ffd84a'),
        'oiseau',
        dict(d=('huppe',), oe='un'),
        D("On lui parle de poires, il comprend victoire. Il fête ça."),
    ),
    (
        D('Métronhomme'),
        R,
        'bibli',
        10,
        ('#a06a3a', '#fff4d8', '#6a4030', '#e8503f'),
        'objet',
        dict(forme='horloge'),
        D("Il bat la mesure de tout, y compris des silences gênants."),
    ),
    (
        D('Cadenard'),
        S,
        'bibli',
        10,
        ('#d0a030', '#c8ccd8', '#e8c050', '#5a4a3a'),
        'objet',
        dict(forme='cadenas'),
        D("Il garde un secret. Il a oublié lequel, mais il le garde."),
    ),
    (
        D('Souvenille'),
        K,
        'marais',
        12,
        ('#e8a0b8', '#fff0e0', '#b05a88', '#ffe07a'),
        'coquille',
        dict(d=('coeur',)),
        D("Elle porte sur son dos les bons moments des autres."),
    ),
    (
        D('Ricochat'),
        C_,
        'sentier',
        12,
        ('#f0a050', '#fff6e4', '#c0603a', '#5fc8e8'),
        'quad',
        dict(**{'or': 'pointe'}, q='fine', dos='raies', bo='museau'),
        D("Il saute sur l'eau sept fois. À la huitième, il fait semblant de nager."),
    ),
    (
        D('Girouettard'),
        R,
        'crete',
        12,
        ('#8a9ab8', '#f4f6fc', '#c0503f', '#ffd84a'),
        'oiseau',
        dict(d=('chapeau',)),
        D("Il montre d'où vient le vent, avec dix minutes de retard."),
    ),
    (
        D('Bougivre'),
        V,
        'grotte',
        12,
        ('#cfe8f8', '#ffffff', '#6f9fc8', '#8fe8ff'),
        'objet',
        dict(forme='bougie'),
        D("Sa flamme est froide. Elle éclaire les rêves sans les faire fondre."),
    ),
    (
        D('Zéphibulle'),
        B,
        'jardin',
        14,
        ('#d8f0e0', '#ffffff', '#8fd0b8', '#ffb0c0'),
        'fantome',
        dict(d=('plume',), robe=1),
        D("Il porte les mots doux d'un bout à l'autre du jardin, sans les lire. Presque."),
    ),
    (
        D('Aubéole'),
        V,
        '',
        0,
        ('#ffb0a0', '#fff4e0', '#8f7fe0', '#fff08a'),
        'dragon',
        dict(leg=1, d=('etoile+cornes',), **{'or': 'nageoire'}),
        D("Elle apporte le matin sur son dos, un peu en retard le dimanche."),
    ),
    (
        D('Tempêtrice'),
        C_,
        '',
        0,
        ('#4a5f9a', '#d8e8ff', '#2f3a6a', '#ffe94a'),
        'dragon',
        dict(leg=1, oe='mad', d=('eclair+cornes',), bo='crocs'),
        D("Elle ne détruit rien. Elle déplace, très vite, et beaucoup."),
    ),
    (
        D('Racinelle'),
        K,
        '',
        0,
        ('#4fa860', '#e8c898', '#f0a0c0', '#ffe07a'),
        'plante',
        dict(forme='arbre', d=('fleur+couronne',), oe='dodo'),
        D("Toutes les forêts de l'archipel se tiennent la main sous terre. C'est elle."),
    ),
    (
        D('Logosaure'),
        R,
        '',
        0,
        ('#3f8f8a', '#f4ecd0', '#e0a03f', '#ffe07a'),
        'bip',
        dict(gros=1, q='fine', d=('cristal',), bo='crocs', dos='raies'),
        D("Le premier à avoir demandé pourquoi. On lui doit tous les autres."),
    ),
    (
        D('Omblanc'),
        S,
        '',
        0,
        ('#f6f6fc', '#ffffff', '#b8b8d0', '#3f3a60'),
        'fantome',
        dict(robe=1, oe='rond', bo='', d=('couronne',)),
        D("Ce qui reste quand on a voulu tout effacer. Il a gardé la douleur, pour que personne d'autre ne l'ait."),
    ),
    (
        D('Mnémoria'),
        K,
        '',
        0,
        ('#ffe0b0', '#fffaf0', '#c05a8a', '#ffd35a'),
        'quad',
        dict(q='touffe', dos='ailes', **{'or': 'pointe'}, d=('plume+corne',), bo='museau'),
        D("Elle ne se souvient pas à ta place. Elle s'assied, et elle t'aide à retrouver."),
    ),
]
# --- les eaux : huit Échos qu'on n'obtient qu'à la pêche (ni carte, ni herbes)
EAUX = [
    (
        D('Clapotin|Baratruite'),
        B,
        '',
        1,
        ('#8fc86a', '#fff3d6', '#e0705a', '#ffd84a'),
        'truite',
        dict(),
        D(
            "Il clapote pour dire bonjour. Il clapote aussi pour le reste.|Elle te raconte sa remontée de la rivière. Elle en est à la troisième fois."
        ),
    ),
    (
        D('Merlutin|Merlueur'),
        V,
        '',
        1,
        ('#4a4486', '#b9a8ee', '#2c2a5c', '#fff27a'),
        'baudroie',
        dict(),
        D(
            "Il dort avec sa veilleuse allumée. La veilleuse, c'est lui.|Au fond de l'eau, il lit des histoires à ceux qui n'arrivent pas à dormir."
        ),
    ),
    (
        D('Silurot|Silurence'),
        S,
        '',
        1,
        ('#7d8694', '#f3e6cc', '#4a7f8c', '#9ff0e4'),
        'silure',
        dict(),
        D(
            "Il ouvre grand la bouche, puis il se ravise. Toujours.|Ses barbillons entendent ce que tu n'oses pas dire. Ils le gardent pour eux."
        ),
    ),
    (
        D('Tortendre'),
        K,
        '',
        1,
        ('#6cc4a8', '#fff0cc', '#c8667c', '#ffb0c0'),
        'tortue',
        dict(),
        D("Elle met une heure à dire « je t'aime ». Elle le dit jusqu'au bout."),
    ),
    (
        D('Brochaos'),
        C_,
        '',
        1,
        ('#8f9a3e', '#f0e6b0', '#d8502e', '#ffe04a'),
        'brochet',
        dict(),
        D("Il coupe la parole aux bulles. Elles éclatent, il est ravi."),
    ),
]
# --- les Premiers Mots : ceux d'avant toutes les langues, un par humeur, dans l'ordre des humeurs
PREMIERS = [
    (
        D('Axiarque'),
        R,
        '',
        0,
        ('#4f7fd0', '#f6f0d8', '#e0b04a', '#ffe06a'),
        'bip',
        dict(gros=1, q='fine', d=('cristal+couronne',), oe='rond', dos='cape'),
        D("Avant toutes les langues, il y eut Pourquoi. Il attend encore la réponse, et il est très patient."),
    ),
    (
        D('Tourmalice'),
        C_,
        '',
        0,
        ('#d8487a', '#fff0d0', '#3fb0a8', '#ffe94a'),
        'dragon',
        dict(leg=1, d=('eclair+huppe',), bo='crocs', **{'or': 'nageoire'}),
        D("C'est le premier Et si. Depuis, plus rien ne tient tout à fait en place, et c'est tant mieux."),
    ),
    (
        D('Onirelle'),
        V,
        '',
        0,
        ('#a890e8', '#ffffff', '#5f6fc0', '#fff0a0'),
        'fantome',
        dict(robe=1, d=('lune+cornes',), oe='dodo'),
        D("Le premier qui a dit Imagine, c'était elle. Personne n'avait encore de quoi, alors elle a prêté."),
    ),
    (
        D('Mutombre'),
        S,
        '',
        0,
        ('#3d3a58', '#a8a4c8', '#1f1c34', '#8ff0e0'),
        'fantome',
        dict(masque2=1, d=('cornes',), bo=''),
        D("Il est le premier silence, celui où les autres ont pu naître. Il n'a jamais demandé qu'on le remercie."),
    ),
    (
        D('Cordialion'),
        K,
        '',
        0,
        ('#f0a040', '#fff0c8', '#d0503a', '#ffd84a'),
        'quad',
        dict(criniere=1, q='touffe', bo='museau', d=('coeur',), **{'or': 'rond'}),
        D("Le premier Reste a été rugi tout bas. Ceux qui l'ont entendu sont encore là."),
    ),
    (
        D('Logorque'),
        B,
        '',
        0,
        ('#26386a', '#f4f8ff', '#4f94d0', '#ffd35a'),
        'poisson',
        dict(d=('couronne',)),
        D("Elle a chanté Écoute avant qu'il y ait des oreilles. L'océan s'est tu, pour voir."),
    ),
]
# statistiques (pv, attaque, défense, vitesse) et capacités, les meilleures de l'humeur
LEGENDES = dict(
    Axiarque=((118, 122, 130, 90), '1:Carapace,1:Analyse,1:Théorème,1:Eurêka,50:Axiome'),
    Tourmalice=((104, 138, 96, 122), '1:Élan vif,1:Pagaille,1:Tohu-bohu,1:Big Bang,50:Cataclysme'),
    Onirelle=((112, 134, 100, 114), '1:Berceuse,1:Vol de songe,1:Rêverie,1:Nuit étoilée,50:Songe absolu'),
    Mutombre=((122, 112, 132, 94), '1:Étouffer,1:Mutisme,1:Riposte,1:Néant,50:Silence blanc'),
    Cordialion=((138, 126, 108, 88), '1:Réconfort,1:Racines,1:Grand élan,1:Coeur battant,50:Embrasement'),
    Logorque=((142, 118, 104, 96), "1:Rumeur,1:Soif d'encre,1:Tirade,1:Plaidoyer,50:Dernier mot"),
)
FAM += EAUX + PREMIERS
ARTS = []
INFO = []
for names, ty, maps_, rar, cols, body, o, desc in FAM:
    n = len(names)
    assert len(desc) == n, names
    for g in range(n):
        ARTS.append(lambda b=body, c=cols, o=o, g=g, n=n: draw(b, c, o, g, n))
        INFO.append((names[g], ty, g, n, maps_.split(), rar, body, desc[g], names[0]))
# les vrais dessins des Premiers Mots : s'il y a un tools/legendes.py, son dictionnaire ARTS (nom : fabrique d'Art
# de 64x64) remplace le dessin provisoire
try:
    import legendes
except ModuleNotFoundError as e:
    if e.name != 'legendes':
        raise
else:
    for i, x in enumerate(INFO):
        ARTS[i] = getattr(legendes, 'ARTS', {}).get(x[0], ARTS[i])
# les dessins faits à la main (tools/echos_*.py) prennent la place de ceux d'ici et de creatures.py
import atelier, content, creatures

ANCIENS = {s[0]: f for s, f in zip(content.SPECIES, creatures.SPECIES)} | {x[0]: f for x, f in zip(INFO, ARTS)}
_mains = atelier.galerie()
creatures.SPECIES[:] = [_mains.get(s[0], f) for s, f in zip(content.SPECIES, creatures.SPECIES)]
ARTS[:] = [_mains.get(x[0], f) for x, f in zip(INFO, ARTS)]
print('nouveaux Échos', len(ARTS)) if __name__ == '__main__' else None
if __name__ == '__main__':
    import numpy as np
    from pix import png, rgb

    ims = [rgb(a.render(), a.pal) for a in (f() for f in ARTS)]
    while len(ims) % 17:
        ims.append(ims[0] * 0 + 120)
    png('build/best.png', np.concatenate([np.concatenate(ims[i : i + 17], 1) for i in range(0, len(ims), 17)]), 1)
