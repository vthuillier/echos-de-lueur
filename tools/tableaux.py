"""Tableaux des cinématiques : grandes images de 256 pixels de large, en trois plans.

Plan 0 : le fond (palette 0). Plan 1 : le sujet (palette 1). Plan 2 : la lumière (palette 2), dont les couleurs
s'ajoutent à ce qui est derrière. Dans le plan 2, une même couleur désigne un secteur de faisceau, un anneau de halo
ou un groupe de points : src/cinema/ les allume et les éteint en changeant la palette.

python3 tools/tableaux.py planche.png     pour voir tous les tableaux
"""

import sys

import numpy as np

import legendes
from pix import hexc, png

L = 256  # le décor boucle tous les 256 pixels
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 + 1 / 32


def tramage(h):
    return np.tile(BAYER, (h // 4 + 1, L // 4))[:h, :L]


class Plan:
    """Une image de couleurs numérotées ; 0 est transparent."""

    def __init__(s, h):
        s.h = h
        s.i = np.zeros((h, L), np.uint8)
        s.y, s.x = np.mgrid[0:h, 0:L]
        s.t = tramage(h)

    def ou(s, m, c):
        s.i[m] = c
        return s

    def rect(s, x, y, w, h, c):
        s.i[max(0, y) : max(0, y + h), max(0, x) : max(0, x + w)] = c
        return s

    def degrade(s, y0, y1, cols):
        """Dégradé vertical, tramé, d'une couleur à la suivante."""
        v = np.clip((s.y - y0) / max(1, y1 - y0), 0, 0.9999) * (len(cols) - 1)
        k = v.astype(int) + ((v % 1) > s.t)
        m = (s.y >= y0) & (s.y < y1)
        s.i[m] = np.array(cols, np.uint8)[k][m]
        return s

    def poly(s, pts, c):
        m = np.zeros(s.i.shape, bool)
        for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
            if y1 != y2:
                m ^= ((y1 > s.y + 0.5) != (y2 > s.y + 0.5)) & (s.x + 0.5 < (x2 - x1) * (s.y + 0.5 - y1) / (y2 - y1) + x1)
        return s.ou(m, c)

    def ovale(s, x, y, rx, ry, c, seuil=None):
        d = ((s.x - x) / rx) ** 2 + ((s.y - y) / ry) ** 2
        return s.ou(d <= 1 if seuil is None else d + (s.t - 0.5) * seuil <= 1, c)

    def trait(s, pts, e, c):
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            k = np.clip(((s.x - x1) * (x2 - x1) + (s.y - y1) * (y2 - y1)) / ((x2 - x1) ** 2 + (y2 - y1) ** 2 + 1e-9), 0, 1)
            s.ou((s.x - x1 - k * (x2 - x1)) ** 2 + (s.y - y1 - k * (y2 - y1)) ** 2 <= e * e, c)
        return s

    def contour(s, c):
        p = np.pad(s.i > 0, 1)
        bord = (s.i > 0) & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:])
        bord[-1] = False
        return s.ou(bord, c)


def pal(*cols):
    p = [hexc(c) for c in cols]
    return [(0, 0, 0)] + p + [(0, 0, 0)] * (15 - len(p))


def etoiles(p, h, n, claire, pale, graine=1):
    r = np.random.RandomState(graine)
    for k in range(n):
        x, y = r.randint(0, L), int(r.rand() ** 1.4 * h)
        p.i[y, x] = claire if k % 3 else pale
        if k % 13 == 0 and 2 < y < h - 2:  # quelques grandes étoiles en croix
            for d in (-1, 1):
                p.i[y + d, x] = p.i[y, (x + d) % L] = pale


def vagues(p, y0, y1, clair, graine=2):
    r = np.random.RandomState(graine)
    for _ in range((y1 - y0) * 3):
        y = r.randint(y0, y1)
        w = 2 + int((y - y0) / (y1 - y0) * 12 * (0.4 + r.rand()))
        x = r.randint(0, L)
        p.i[y, np.arange(x, x + w) % L] = clair


def secteurs(p, x, y, n, ouverture=0.13, rayon=200):
    """Faisceaux partant de (x, y) : un secteur par couleur, sur un tour complet, estompés avec la distance."""
    dx, dy = p.x - x, (p.y - y) * 2.2
    a = (np.arctan2(dy, dx) / (2 * np.pi)) % 1 * n
    d = np.hypot(dx, dy)
    m = (np.abs((a + 0.5) % 1 - 0.5) < 0.5) & (d > 7) & (1 - d / rayon > p.t * 0.95)
    p.i[m] = 1 + ((a + 0.5).astype(int) % n)[m]


def anneaux(p, x, y, n, pas, ry=1.0):
    d = np.hypot(p.x - x, (p.y - y) / ry) / pas + (p.t - 0.5) * 0.9
    k = np.clip(d, 0, 99).astype(int)
    m = k < n
    p.i[m] = 1 + k[m]


def points(p, n, groupes, graine, y0=0, y1=None, croix=True):
    r = np.random.RandomState(graine)
    for k in range(n):
        x, y = r.randint(1, L - 1), r.randint(y0 + 1, (y1 or p.h) - 1)
        g = 1 + k % groupes
        p.i[y, x] = g
        if croix:
            p.i[y - 1, x] = p.i[y + 1, x] = p.i[y, x - 1] = p.i[y, x + 1] = g


# ---------------------------------------------------------------- les tableaux


def phare():
    """La mer, la nuit, et le Grand Phare. 256 de haut : la caméra descend des étoiles."""
    a, b, c = Plan(256), Plan(256), Plan(256)
    a.degrade(0, 196, [1, 1, 2, 3, 4, 5])
    etoiles(a, 176, 190, 7, 8)
    a.ovale(206, 118, 13, 13, 9).ovale(202, 114, 3, 3, 10).ovale(210, 122, 2.4, 2, 10).ovale(209, 112, 1.6, 1.4, 10)
    for x, w, h in ((0, 46, 9), (30, 30, 14), (222, 50, 11), (150, 40, 6)):
        a.ovale(x, 197, w, h, 6)
    a.degrade(196, 256, [11, 12, 13])
    vagues(a, 197, 256, 14)
    r = np.random.RandomState(4)
    for y in range(198, 250, 2):
        w = 5 + (y - 196) // 4 + r.randint(0, 5)
        a.rect(206 - w // 2 + r.randint(-3, 4), y, w, 1, 9)
    # falaise
    b.poly([(38, 256), (52, 232), (74, 222), (92, 210), (108, 205), (150, 205), (166, 214), (184, 226), (206, 256)], 9)
    b.poly([(38, 256), (52, 232), (74, 222), (92, 210), (108, 205), (118, 205), (104, 222), (100, 240), (92, 256)], 10)
    r = np.random.RandomState(7)
    for _ in range(46):
        x, y = r.randint(56, 186), r.randint(214, 254)
        if b.i[y, x]:
            b.trait([(x, y), (x + r.randint(3, 9), y + r.randint(1, 5))], 0.7, 11 if r.rand() < 0.6 else 8)
    b.poly([(74, 222), (92, 209), (108, 203), (150, 203), (168, 214), (150, 209), (108, 209), (92, 216)], 12)
    for x in range(80, 166, 3):
        y = np.argmax(b.i[:, x] > 0)
        b.rect(x, y - 1 - x % 2, 1, 2 + x % 2, 13)
    # tour
    for y in range(140, 205):
        w = 9 + (y - 140) * 7 / 65
        bande = (y - 140) // 13
        x0, x1 = int(128 - w), int(128 + w)
        for x in range(x0, x1 + 1):
            u = (x - x0) / (x1 - x0)
            clair, moyen, sombre = ((2, 3, 4), (5, 6, 7))[bande & 1]
            v = u + (BAYER[y % 4, x % 4] - 0.5) * 0.12
            b.i[y, x] = clair if v < 0.42 else moyen if v < 0.72 else sombre
    for y in (150, 176):
        b.rect(126, y, 5, 8, 1).rect(127, y + 1, 3, 6, 15)
    b.rect(122, 190, 13, 15, 1).rect(124, 192, 9, 13, 8).rect(131, 198, 1, 2, 15)
    b.rect(113, 137, 31, 4, 1).rect(114, 138, 29, 1, 3)
    for x in range(113, 144, 5):
        b.rect(x, 131, 1, 6, 1)
    b.rect(113, 131, 31, 1, 1)
    b.rect(119, 122, 19, 15, 1).rect(120, 123, 17, 13, 14).rect(125, 123, 1, 13, 1).rect(131, 123, 1, 13, 1)
    b.poly([(116, 123), (128, 111), (129, 111), (141, 123)], 6).poly([(116, 123), (128, 111), (127, 123)], 5)
    b.rect(115, 122, 27, 1, 1).rect(128, 105, 1, 7, 1).ovale(128, 105, 1.6, 1.6, 1)
    # cabane du gardien
    b.rect(150, 192, 24, 15, 3).rect(150, 192, 7, 15, 2).rect(160, 196, 6, 6, 1).rect(161, 197, 4, 4, 15)
    b.poly([(146, 193), (153, 184), (171, 184), (178, 193)], 6).rect(146, 193, 32, 1, 1)
    # les faisceaux
    secteurs(c, 128, 130, 14, rayon=180)
    c.i[206:] = 0  # rien sous l'horizon : la console ne garde que 1024 tuiles
    return dict(
        nom='PHARE',
        plans=[a, b, c],
        pals=[
            pal('#0a0c26', '#10163a', '#1a2450', '#2a376c', '#41508a', '#0e1530', '#ffffff', '#7f8fc8', '#fff4d0', '#e2cfa0',
                '#16295a', '#1a3468', '#0f1f48', '#3d62a4'),
            pal('#140d22', '#fdf3e0', '#d9c9cc', '#9a86a6', '#f06a55', '#cf4540', '#8e2c40', '#2a2036', '#5a4c62', '#83707e',
                '#3b3048', '#2f6a55', '#4d9468', '#38304a', '#5a4a58'),
            None,
        ],
    )


def lampe():
    """La chambre de la lampe, en haut du phare : c'est là que vit Claude."""
    a, b, c = Plan(160), Plan(160), Plan(160)
    a.degrade(0, 100, [1, 2, 3, 4])
    etoiles(a, 84, 90, 7, 8, 11)
    a.degrade(100, 160, [11, 12])
    vagues(a, 101, 132, 13, 5)
    for x, w, h in ((30, 34, 7), (200, 44, 10)):
        a.ovale(x, 101, w, h, 6)
    # charpente
    b.rect(0, 0, L, 14, 3).rect(0, 12, L, 3, 1).rect(0, 4, L, 1, 4)
    for x in (14, 66, 174, 226):
        b.rect(x, 14, 7, 104, 3).rect(x, 14, 2, 104, 4).rect(x + 6, 14, 1, 104, 1).rect(x - 1, 14, 1, 104, 1)
    b.rect(0, 66, L, 2, 1).rect(0, 66, 84, 1, 4)
    b.rect(76, 60, 95, 10, 0)
    b.rect(0, 116, L, 4, 1).rect(0, 117, L, 2, 4)
    b.degrade(120, 160, [6, 5, 7])
    for y in (127, 137, 149):
        b.rect(0, y, L, 1, 1)
    for k, y in enumerate((120, 128, 138, 150)):
        for x in range((k * 37) % 50, L, 52):
            b.rect(x, y, 1, 8 + k * 2, 1)
    # socle et lentille
    b.poly([(96, 134), (102, 112), (138, 112), (144, 134)], 9).poly([(96, 134), (102, 112), (112, 112), (108, 134)], 10)
    b.rect(98, 106, 44, 7, 8).rect(98, 106, 44, 2, 10).rect(92, 132, 56, 5, 8).rect(92, 132, 56, 1, 10)
    b.ovale(120, 68, 31, 39, 11).ovale(120, 68, 28, 36, 12)
    for k in range(-3, 4):
        b.trait([(120 + k * 9 + (28 if k > 3 else 0), 68 - (36 ** 2 - (k * 11) ** 2) ** 0.5 * 0.98),
                 (120 + k * 9, 68 + (36 ** 2 - (k * 11) ** 2) ** 0.5 * 0.98)], 0.6, 13)  # fmt: skip
    for y in (44, 56, 80, 92):
        w = int(28 * (1 - ((y - 68) / 36) ** 2) ** 0.5)
        b.rect(120 - w, y, 2 * w, 1, 13)
    b.ovale(120, 70, 10, 15, 14).ovale(108, 48, 4, 8, 2)
    b.rect(114, 24, 12, 6, 8).rect(118, 14, 4, 12, 9)
    # le bureau du gardien
    b.rect(180, 110, 60, 4, 8).rect(184, 114, 4, 22, 9).rect(232, 114, 4, 22, 9).rect(180, 110, 60, 1, 10)
    b.rect(192, 105, 20, 5, 2).rect(192, 109, 20, 1, 13).rect(201, 105, 1, 5, 13)
    b.rect(222, 99, 8, 11, 15).rect(223, 97, 6, 2, 8)
    b.contour(1)
    anneaux(c, 120, 69, 14, 11)
    return dict(
        nom='LAMPE',
        plans=[a, b, c],
        pals=[
            pal('#0a0c26', '#121a42', '#22305f', '#3a4a80', '#41508a', '#0e1530', '#ffffff', '#7f8fc8', '#fff4d0', '#e2cfa0',
                '#16295a', '#0f1f48', '#3d62a4'),
            pal('#140d22', '#fff3dc', '#3a2c4e', '#6a5580', '#6b4238', '#8a5a44', '#4c2c30', '#4e3a2c', '#7a5a3a', '#b08a52',
                '#54508a', '#2c3468', '#8a94c8', '#46467c', '#a03c3c'),
            None,
        ],
    )


def mots():
    """Le ciel d'où viennent les mots. Les anneaux s'ouvrent comme une voix."""
    a, b, c = Plan(160), Plan(160), Plan(160)
    a.degrade(0, 160, [1, 2, 3, 4, 5])
    etoiles(a, 150, 150, 7, 8, 21)
    b.poly([(0, 160), (0, 146), (40, 138), (90, 134), (150, 134), (200, 139), (256, 146), (256, 160)], 2)
    b.poly([(0, 160), (0, 152), (60, 144), (120, 141), (190, 146), (256, 153), (256, 160)], 3)
    r = np.random.RandomState(3)
    for _ in range(90):
        x = r.randint(0, L)
        y = np.argmax(b.i[:, x] > 0)
        b.rect(x, y - r.randint(1, 4), 1, 4, 2)
    anneaux(c, 120, 66, 14, 12)
    return dict(
        nom='MOTS',
        plans=[a, b, c],
        pals=[
            pal('#0c0a28', '#181040', '#2a1a58', '#44286e', '#6a3a80', '#0e1530', '#ffffff', '#a08cd8'),
            pal('#140d22', '#150e2a', '#0d0818'),
            None,
        ],
    )


def village():
    """Brumeval vu de la colline. Chaque groupe de fenêtres s'allume à part."""
    a, b, c = Plan(160), Plan(160), Plan(160)
    a.degrade(0, 84, [1, 2, 3, 4, 5])
    etoiles(a, 60, 60, 7, 8, 31)
    for x, w, h in ((20, 40, 12), (90, 60, 8), (230, 50, 16)):
        a.ovale(x, 85, w, h, 6)
    a.degrade(84, 160, [11, 12])
    vagues(a, 85, 118, 13, 8)
    b.poly([(0, 160), (0, 112), (30, 106), (80, 112), (130, 108), (190, 114), (240, 106), (256, 108), (256, 160)], 9)
    fen = []

    def maison(x, y, w, h, toit, g):
        b.rect(x, y, w, h, 3).rect(x, y, w // 3, h, 2).rect(x + w - 3, y, 3, h, 4)
        t1, t2 = (5, 6) if toit else (7, 8)
        k = w // 4
        b.poly([(x - 4, y + 1), (x + k, y - h * 0.62), (x + w - k, y - h * 0.62), (x + w + 4, y + 1)], t1)
        b.poly([(x + w * 0.55, y + 1), (x + w * 0.62, y - h * 0.62), (x + w - k, y - h * 0.62), (x + w + 4, y + 1)], t2)
        b.rect(x - 4, y, w + 8, 1, 1)
        b.rect(x + w - k - 4, int(y - h * 0.62) - 5, 4, 7, 1)
        for i in range(max(1, w // 14)):
            fx, fy = x + 5 + i * 13, y + h // 3
            b.rect(fx - 1, fy - 1, 7, 8, 1).rect(fx, fy, 5, 6, 10 + g).rect(fx + 2, fy, 1, 6, 1)
            fen.append((fx + 2, fy + 3, g))


    for m in ((14, 96, 26, 15, 1, 0), (58, 100, 30, 16, 0, 1), (112, 95, 24, 15, 1, 2), (160, 102, 32, 16, 0, 3),
              (214, 95, 26, 15, 1, 4)):  # fmt: skip
        maison(*m)
    b.poly([(0, 160), (0, 126), (60, 122), (120, 128), (180, 124), (256, 128), (256, 160)], 9)
    for m in ((-6, 118, 34, 22, 0, 2), (40, 124, 40, 24, 1, 3), (100, 122, 38, 24, 0, 5), (154, 126, 42, 24, 1, 0),
              (212, 120, 38, 24, 0, 1)):  # fmt: skip
        maison(*m)
    b.rect(0, 150, L, 10, 9)
    for x in range(0, L, 5):
        b.rect(x, 148 - (x * 7) % 3, 2, 4, 9)
    for x, y, g in fen:
        d = np.hypot(c.x - x, c.y - y) / 15
        c.ou((d + c.t * 0.7 < 1) & ((c.i == 0) | (d < 0.4)), 1 + g)
    return dict(
        nom='VILLAGE',
        plans=[a, b, c],
        pals=[
            pal('#0b0f2c', '#141d48', '#243262', '#3f4c80', '#6a6a98', '#121a38', '#ffffff', '#8c98cc', '#fff4d0', '#e2cfa0',
                '#1b3166', '#12244e', '#3d62a4'),
            pal('#140d22', '#a89cb8', '#857a9c', '#5a5078', '#8c3c50', '#5e2a44', '#3c5a8c', '#28406c', '#1a2438', '#2a2440',
                '#2a2440', '#2a2440', '#2a2440', '#2a2440', '#2a2440'),
            None,
        ],
    )


def miroir():
    """La Tour Miroir sous l'orage. 256 de haut : la caméra monte jusqu'au sourire."""
    a, b, c = Plan(256), Plan(256), Plan(256)
    a.degrade(0, 256, [1, 2, 3, 4, 5])
    r = np.random.RandomState(12)
    for _ in range(26):  # nuages
        x, y, w = r.randint(0, L), r.randint(6, 180), r.randint(20, 48)
        for k in range(5):
            for dx in (-L, 0, L):
                a.ovale(x + dx + (k - 2) * w / 3, y + r.randint(-3, 4), w / 3.2, 5 + r.randint(0, 5), 6 if y < 90 else 7, 0.7)
    b.poly([(0, 256), (0, 236), (40, 226), (78, 214), (100, 206), (150, 206), (180, 216), (220, 230), (256, 236), (256, 256)], 9)
    b.poly([(100, 206), (150, 206), (180, 216), (150, 212), (100, 212), (60, 224), (78, 214)], 10)
    for x, y in ((16, 238), (44, 230), (206, 230), (236, 238)):
        b.poly([(x - 8, y), (x, y - 26), (x + 8, y)], 11).poly([(x - 6, y - 8), (x, y - 32), (x + 6, y - 8)], 11)
    for y in range(44, 208):
        w = 20 + (y - 44) * 11 / 164
        x0, x1 = int(128 - w), int(128 + w)
        for x in range(x0, x1 + 1):
            u = (x - x0) / (x1 - x0)
            e = ((x - 128) * 0.9 + y * 0.5) % 34 / 34  # reflets en biais
            v = 2 if e < 0.16 else 3 if e < 0.42 else 4
            b.i[y, x] = min(6, v + (u > 0.72) + (u > 0.9))
    for y in range(60, 206, 18):
        w = int(20 + (y - 44) * 11 / 164)
        b.rect(128 - w, y, 2 * w + 1, 2, 1).rect(128 - w, y, w, 1, 7)
    for k in (-0.34, 0.34):
        b.trait([(128 + 20 * k * 2, 46), (128 + 31 * k * 2, 206)], 0.7, 1)
    # le sommet : un miroir ovale, et son sourire
    b.poly([(100, 48), (110, 36), (146, 36), (156, 48)], 7).rect(98, 46, 60, 4, 1)
    b.ovale(128, 26, 25, 24, 1).ovale(128, 26, 23, 22, 7).ovale(128, 26, 19, 18, 3).ovale(122, 20, 8, 8, 2, 0.5)
    b.ovale(121, 24, 2.2, 4, 1).ovale(135, 24, 2.2, 4, 1)
    b.trait([(116, 32), (120, 37), (128, 39), (136, 37), (140, 32)], 1.1, 1)
    b.rect(120, 192, 17, 16, 1).rect(122, 194, 13, 14, 8).rect(128, 194, 1, 14, 1)
    # éclairs (couleurs 1 à 3), puis halo du sommet (4 à 9)
    anneaux(c, 128, 26, 6, 9)
    c.i[c.i > 0] += 3
    for k, (x, y) in enumerate(((34, 0), (222, 10), (76, 30))):
        q = [(x, y)]
        for _ in range(9):
            q.append((q[-1][0] + r.randint(-9, 10), q[-1][1] + r.randint(10, 20)))
        c.trait(q, 1.2, k + 1)
        c.trait([q[4], (q[4][0] + 14, q[4][1] + 14), (q[4][0] + 20, q[4][1] + 30)], 0.7, k + 1)
    return dict(
        nom='MIROIR',
        plans=[a, b, c],
        pals=[
            pal('#0d0a1e', '#1a1534', '#2c224a', '#46325e', '#6a4668', '#241c3e', '#3a2c54'),
            pal('#120c20', '#eef4ff', '#a8b4dc', '#7280b4', '#4c5688', '#343a66', '#c8a45c', '#241a34', '#231c36', '#3a304e',
                '#141026'),
            None,
        ],
    )


def vague():
    """Quarante barques, un phare, et la mer qui se lève. La vague attend plus bas dans le plan 1."""
    a, b, c = Plan(256), Plan(256), Plan(256)
    a.degrade(0, 70, [1, 2, 3, 4])
    r = np.random.RandomState(6)
    for _ in range(14):
        x, y, w = r.randint(0, L), r.randint(4, 44), r.randint(26, 60)
        for k in range(5):
            for dx in (-L, 0, L):
                a.ovale(x + dx + (k - 2) * w / 3, y + r.randint(-2, 3), w / 3.2, 4 + r.randint(0, 4), 6, 0.7)
    a.degrade(70, 256, [11, 12, 13])
    vagues(a, 72, 160, 14, 9)
    # le petit phare d'Élias, au loin à droite
    a.poly([(186, 78), (196, 66), (226, 66), (238, 78)], 5)
    for y in range(34, 68):
        w = 4 + (y - 34) // 9
        a.rect(211 - w, y, 2 * w, 1, 8 if (y - 34) // 7 % 2 else 7).rect(211, y, w, 1, 9 if (y - 34) // 7 % 2 else 10)
    a.rect(205, 32, 12, 2, 5).rect(207, 25, 8, 7, 15).poly([(204, 26), (211, 19), (218, 26)], 9)
    # la vague, haute de 96 pixels
    for x in range(L):
        t = 2 * np.pi * x / L
        haut = 168 + 8 * np.sin(t) + 5 * np.sin(2 * t + 1) + 3 * np.sin(5 * t)
        for y in range(int(haut), 256):
            d = y - haut
            v = d / 60 + (BAYER[y % 4, x % 4] - 0.5) * 0.35 + 0.12 * np.sin(x / 7 + d / 5)
            b.i[y, x] = 2 if d < 3 else 3 if v < 0.16 else 4 if v < 0.45 else 5 if v < 0.85 else 6
    for _ in range(170):  # écume
        x = r.randint(0, L)
        y = int(np.argmax(b.i[:, x] > 0)) + int(abs(r.randn()) * 9)
        b.ovale(x, y, 1 + r.rand() * 3.4, 1 + r.rand() * 1.8, 2)
    for _ in range(46):
        x = r.randint(0, L)
        y0 = int(np.argmax(b.i[:, x] > 0)) + 10
        b.trait([(x, y0), (x + r.randint(-9, 10), y0 + r.randint(12, 34))], 0.8, 3)
    # les lampes des barques : 40, en 13 groupes ; la 14e couleur est celle du phare
    k = 0
    for j in range(5):
        for i in range(8):
            x, y = int(12 + i * 22 + (j * 13) % 20 + r.randint(-3, 4)), 82 + j * 13 + r.randint(-2, 3)
            g = 1 + k % 13
            a.rect(x - 3, y + 1, 7, 2, 1).rect(x - 2, y + 3, 5, 1, 1).rect(x, y - 3, 1, 4, 1)
            c.ovale(x, y - 3, 2.6, 2.6, g).rect(x - 1, y + 5, 3, 1, g).rect(x, y + 7, 1, 1, g)
            k += 1
    assert k == 40
    d = np.hypot(c.x - 211, (c.y - 28) * 1.3) / 26
    c.ou((d + c.t * 0.8 < 1) & (c.i == 0), 14)
    return dict(
        nom='VAGUE',
        plans=[a, b, c],
        pals=[
            pal('#0b0a1c', '#1c1a38', '#33305a', '#555080', '#1a1830', '#2a2848', '#d8cdd4', '#b84a4a', '#7c2f44', '#8e809c',
                '#1a2c58', '#142450', '#0e1a40', '#3a5a92', '#fff0b0'),
            pal('#0a0818', '#eef6ff', '#9cc4e8', '#4c84c0', '#2c5a9a', '#1a3a74'),
            None,
        ],
    )


def blanc():
    """Le Blanc : tout ce qu'on a voulu oublier."""
    a, b, c = Plan(256), Plan(256), Plan(256)
    a.degrade(0, 128, [1, 2, 3, 4])
    a.degrade(128, 256, [4, 3, 2, 1])
    r = np.random.RandomState(8)
    for _ in range(30):  # pages qui flottent
        x, y, k = r.randint(0, L), r.randint(6, 236), r.randint(0, 3)
        s = [(0, 3), (9, 0), (12, 10), (3, 13)] if k else [(2, 0), (12, 2), (9, 13), (0, 10)]
        a.poly([(x + u, y + v) for u, v in s], 5)
        for j in range(3):
            a.rect(x + 4, y + 4 + j * 3, 5, 1, 6)
    for x in range(L):  # un voile, en bas
        t = 2 * np.pi * x / L
        haut = 118 + 9 * np.sin(t + 1) + 6 * np.sin(3 * t)
        for y in range(int(haut), 160):
            v = np.sin(4 * t + np.sin(y / 13.0) * 2) * 0.5 + 0.5 + (BAYER[y % 4, x % 4] - 0.5) * 0.4
            b.i[y, x] = 2 if v > 0.72 else 3 if v > 0.3 else 4
    points(c, 190, 14, 5)
    return dict(
        nom='BLANC',
        plans=[a, b, c],
        pals=[
            pal('#5c5c84', '#7c7ca4', '#a0a0c0', '#c4c4d8', '#e8e8f2', '#9c9cbc'),
            pal('#3c3c60', '#e0e0ee', '#b4b4d0', '#8888ae'),
            None,
        ],
    )


def arene():
    """Les Quatre Vents, un soir de finale."""
    a, b, c = Plan(160), Plan(160), Plan(160)
    a.degrade(0, 60, [1, 2, 3, 4])
    etoiles(a, 40, 34, 7, 8, 41)
    r = np.random.RandomState(9)
    for j in range(9):  # le public, rangée après rangée
        y = 52 + j * 7
        bas = 9 * ((np.arange(L) - 128) / 128.0) ** 2
        for x in range(L):
            a.rect(x, int(y - bas[x]), 1, 8, 9 if j % 2 else 10)
        for x in range(j % 2 * 4, L, 7):
            t = r.randint(11, 15)
            yy = int(y - bas[x]) - r.randint(0, 3)
            a.rect(x, yy - 4, 4, 4, 15).rect(x - 1, yy, 6, 5, t)
    b.poly([(0, 160), (0, 126), (40, 118), (216, 118), (256, 126), (256, 160)], 3)
    b.poly([(0, 126), (40, 118), (216, 118), (256, 126), (256, 130), (216, 122), (40, 122), (0, 130)], 2)
    b.ovale(128, 146, 92, 17, 5).ovale(128, 145, 88, 15, 4).ovale(128, 145, 60, 9, 5).ovale(128, 145, 57, 8, 4)
    for x, k in ((14, 6), (70, 8), (178, 10), (234, 12)):  # quatre bannières, une par vent
        b.rect(x, 30, 3, 92, 1).rect(x, 30, 1, 92, 2)
        b.poly([(x + 3, 34), (x + 23, 38), (x + 17, 46), (x + 23, 56), (x + 3, 58)], k)
        b.poly([(x + 3, 48), (x + 18, 48), (x + 23, 56), (x + 3, 58)], k + 1)
        b.ovale(x + 1, 28, 3, 3, 2)
    for k, x in enumerate((-20, 60, 128, 196, 276)):  # projecteurs
        for j in range(2):
            z = 128 + (x - 128) * (0.15 + j * 0.5)
            m = np.abs((c.x - x) - (z - x) * (c.y / 146.0)) < 3 + c.y * 0.09
            c.ou(m & (c.i == 0) & (c.t < 0.75), 1 + k * 2 + j)
    return dict(
        nom='ARENE',
        plans=[a, b, c],
        pals=[
            pal('#0e0d2e', '#1c1a4c', '#3c2c6c', '#74447c', '#6a3a80', '#0e1530', '#ffffff', '#8f8fd0', '#2c2350', '#352a5c',
                '#a04a5c', '#4a6ca0', '#5a8a64', '#b08a4c', '#c89a80'),
            pal('#140d22', '#fff0cc', '#4a3a68', '#d8b078', '#b48858', '#40b4a8', '#287c80', '#6c9ce4', '#4468ac', '#f07c78',
                '#b04858', '#b090f0', '#7458b4'),
            None,
        ],
    )


def rive():
    """L'autre rive, à l'aube. Sur la plage, quelqu'un lève les yeux."""
    a, b, c = Plan(160), Plan(160), Plan(160)
    a.degrade(0, 92, [1, 2, 3, 4, 5])
    etoiles(a, 40, 40, 7, 8, 51)
    a.ovale(84, 93, 17, 17, 9)
    for x, w, h in ((150, 40, 6), (20, 34, 5)):
        a.ovale(x, 93, w, h, 6)
    a.degrade(92, 160, [11, 12, 13])
    vagues(a, 94, 150, 14, 13)
    r = np.random.RandomState(5)
    for y in range(94, 146, 2):
        w = 14 + (y - 92) // 3 + r.randint(0, 8)
        a.rect(84 - w // 2 + r.randint(-3, 4), y, w, 1, 9)
    # la ville, à moitié effacée : le trait devient pointillé
    for x, w, h in ((150, 16, 26), (168, 12, 38), (182, 18, 24), (202, 10, 44), (214, 20, 30), (236, 14, 22)):
        for yy in range(100 - h, 104):
            for xx in range(x, min(L, x + w)):
                if BAYER[yy % 4, xx % 4] > (xx - 176) / 70.0:
                    b.i[yy, xx] = 3 if xx < x + w * 0.4 else 4
        b.poly([(x - 2, 101 - h), (x + w / 2, 92 - h), (x + w + 2, 101 - h)], 5 if x < 205 else 4)
    b.poly([(256, 160), (256, 98), (200, 100), (150, 104), (120, 116), (96, 132), (60, 148), (30, 160)], 6)
    b.poly([(256, 160), (256, 112), (200, 114), (150, 122), (118, 136), (92, 148), (76, 160)], 7)
    b.trait([(256, 98), (200, 100), (150, 104), (120, 116), (96, 132), (60, 148), (30, 160)], 1.2, 2)
    for _ in range(80):
        x, y = r.randint(90, L), r.randint(116, 160)
        if b.i[y, x] == 7:
            b.rect(x, y, 2, 1, 8)
    # la silhouette, écharpe au vent
    b.rect(150, 116, 3, 12, 1).rect(155, 116, 3, 12, 1).poly([(147, 118), (150, 100), (158, 100), (161, 118)], 1)
    b.ovale(154, 95, 5, 5.4, 1).poly([(156, 99), (172, 95), (178, 99), (170, 101), (158, 104)], 9)
    b.rect(158, 104, 7, 6, 10).rect(159, 105, 5, 1, 2)
    secteurs(c, 84, 90, 14, rayon=230)
    c.i[96:] = 0
    return dict(
        nom='RIVE',
        plans=[a, b, c],
        pals=[
            pal('#1c2058', '#4a3a7c', '#9a5486', '#e8807a', '#ffc07c', '#5a4478', '#ffffff', '#b0a4d8', '#fff2c0', '#e2cfa0',
                '#b87090', '#6c5a94', '#40467e', '#ffb890'),
            pal('#1c1230', '#fff6e4', '#8a78a8', '#6c5c90', '#b05468', '#f0cc98', '#d8a878', '#b88860', '#e85a4c', '#8a5a44'),
            None,
        ],
    )


def bateau():
    """Le bateau d'Octave en pleine mer."""
    a, b, c = Plan(160), Plan(160), Plan(160)
    a.degrade(0, 96, [1, 2, 3, 4])
    r = np.random.RandomState(15)
    for _ in range(9):
        x, y, w = r.randint(0, L), r.randint(10, 74), r.randint(24, 50)
        for k in range(5):
            for dx in (-L, 0, L):
                a.ovale(x + dx + (k - 2) * w / 4, y + r.randint(-3, 3), w / 4, 5 + r.randint(0, 5), 5)
        for dx in (-L, 0, L):
            a.rect(x + dx - w // 2, y + 5, w, 3, 6)
    a.degrade(96, 160, [11, 12, 13])
    vagues(a, 98, 160, 14, 17)
    # coque, mât, voiles
    b.poly([(64, 112), (186, 112), (172, 136), (84, 136)], 4).poly([(64, 112), (186, 112), (184, 116), (67, 116)], 2)
    b.poly([(76, 126), (178, 126), (172, 136), (84, 136)], 5)
    for y in (120, 125, 131):
        b.trait([(72 + (y - 116) * 0.7, y), (180 - (y - 116) * 0.6, y)], 0.5, 5)
    b.rect(120, 22, 4, 90, 6).rect(120, 22, 1, 90, 7).rect(154, 50, 3, 62, 6)
    b.poly([(118, 28), (74, 96), (90, 101), (118, 100)], 8).poly([(118, 28), (92, 68), (98, 100), (118, 100)], 9)
    b.poly([(126, 30), (148, 58), (152, 98), (126, 100)], 8).poly([(126, 60), (150, 70), (152, 98), (126, 100)], 9)
    b.poly([(159, 54), (178, 96), (159, 100)], 10).poly([(159, 78), (170, 80), (178, 96), (159, 100)], 11)
    b.poly([(124, 16), (140, 20), (124, 25)], 10)
    b.trait([(120, 26), (66, 111)], 0.5, 1).trait([(156, 50), (184, 111)], 0.5, 1)
    # à bord : Octave à la barre, toi, et la lanterne
    b.ovale(100, 102, 4, 4.4, 12).rect(96, 106, 9, 8, 3).rect(95, 97, 10, 3, 1)
    b.ovale(138, 103, 3.6, 4, 12).rect(134, 106, 9, 7, 10).rect(134, 98, 8, 4, 6)
    b.rect(146, 104, 5, 6, 13).rect(147, 103, 3, 1, 1)
    b.contour(1)
    b.i[136:, :] = 0
    r = np.random.RandomState(16)
    for k in range(60):  # écume contre la coque
        x = 70 + r.randint(0, 118)
        b.ovale(x, 135 + r.randint(0, 5), 2 + r.rand() * 4, 1.4, 14 if k % 3 else 15)
    d = np.hypot(c.x - 148, c.y - 106) / 30
    c.ou(d + c.t * 0.8 < 1, 1)
    points(c, 60, 6, 9, 100, 159, False)
    c.i[(c.i > 0) & (d > 1)] += 1
    return dict(
        nom='BATEAU',
        plans=[a, b, c],
        pals=[
            pal('#3f78cc', '#64a0e0', '#94c8f0', '#d0ecf4', '#ffffff', '#c4dcf0', '#ffffff', '#ffffff', '#fff4d0', '#e2cfa0',
                '#3a7cc4', '#2c62ac', '#20488c', '#8ccaf0'),
            pal('#1d1430', '#f0c478', '#2c4a80', '#b4684a', '#844238', '#8a5a3c', '#c08a5c', '#fff6e4', '#dcc8c4', '#ec6450',
                '#b4403e', '#f0b890', '#ffd45c', '#ffffff', '#a8d8f4'),
            None,
        ],
    )


def moulin():
    """Le moulin de Mathurin en plein jour. La lumière dessine ses ailes : quatorze positions sur un quart de tour."""
    a, b, c = Plan(160), Plan(160), Plan(160)
    a.degrade(0, 112, [1, 2, 3, 4])
    r = np.random.RandomState(41)
    for _ in range(7):
        x, y, w = r.randint(0, L), r.randint(12, 70), r.randint(24, 46)
        for k in range(5):
            for dx in (-L, 0, L):
                a.ovale(x + dx + (k - 2) * w / 4, y + r.randint(-3, 3), w / 4, 4 + r.randint(0, 5), 5)
        for dx in (-L, 0, L):
            a.rect(x + dx - w // 2, y + 4, w, 3, 6)
    for x, w, h, k in ((30, 70, 26, 9), (210, 80, 32, 9), (120, 90, 16, 10)):
        a.ovale(x, 114, w, h, k)
    a.rect(0, 112, L, 48, 11)
    b.poly([(0, 160), (0, 130), (60, 120), (120, 114), (176, 118), (256, 134), (256, 160)], 9)
    b.poly([(0, 160), (0, 146), (90, 136), (180, 140), (256, 150), (256, 160)], 10)
    for y in range(66, 124):  # la tour
        w = 13 + (y - 66) * 9 / 58
        x0, x1 = int(120 - w), int(120 + w)
        for x in range(x0, x1 + 1):
            u = (x - x0) / (x1 - x0) + (BAYER[y % 4, x % 4] - 0.5) * 0.1
            b.i[y, x] = 2 if u < 0.4 else 3 if u < 0.74 else 4
    for y in range(74, 122, 9):
        b.rect(108, y, 5, 1, 4).rect(121, y + 4, 6, 1, 4)
    b.poly([(103, 67), (120, 44), (137, 67)], 5).poly([(120, 44), (128, 67), (137, 67)], 6)
    b.rect(114, 104, 12, 20, 1).rect(116, 106, 8, 18, 7).rect(115, 78, 9, 10, 1).rect(116, 79, 7, 8, 14)
    for x, y, h in ((36, 128, 0), (190, 124, 1), (216, 130, 0)):  # le village autour
        b.rect(x, y, 26, 14, 2).rect(x + 18, y, 8, 14, 4)
        b.poly([(x - 4, y + 1), (x + 6, y - 10), (x + 20, y - 10), (x + 30, y + 1)], 5 + 3 * h)
        b.rect(x + 5, y + 4, 5, 5, 14).rect(x + 15, y + 5, 5, 9, 7)
    b.contour(1)
    r = np.random.RandomState(42)
    for _ in range(80):  # blés
        x, y = r.randint(0, L), r.randint(146, 160)
        b.rect(x, y - 4, 1, 5, 11 if x % 3 else 12)
    b.ovale(120, 60, 4, 4, 1).ovale(120, 60, 2.4, 2.4, 12)
    # les ailes : chaque couleur est une position de la croix
    dx, dy = c.x - 120, c.y - 60
    d = np.hypot(dx, dy)
    ang = (np.arctan2(dy, dx) / (2 * np.pi) * 4) % 1
    m = (d > 7) & (d < 50)
    c.i[m] = 1 + (ang * 14).astype(int)[m] % 14
    c.i[(d > 7) & (d < 50) & ((d.astype(int) % 9) == 0)] = 0
    return dict(
        nom='MOULIN',
        plans=[a, b, c],
        pals=[
            pal('#3f8ce0', '#6cb0f0', '#a4d4f8', '#dcf0fc', '#ffffff', '#d4e6f6', '#ffffff', '#ffffff', '#6cae7c', '#84c07c',
                '#9ccc78', '#6cb0f0', '#6cb0f0', '#6cb0f0'),
            pal('#1d1430', '#fff6e4', '#e4d4cc', '#b8a4b4', '#ec6450', '#b4403e', '#6a4634', '#4a83d0', '#58a852', '#7cc458',
                '#e8c85c', '#ffe48c', '#c8a040', '#fff0a8'),
            None,
        ],
    )


def hiver():
    """La maison d'Honorine sous la neige, et deux enfants dans la lumière de la fenêtre."""
    a, b, c = Plan(160), Plan(160), Plan(160)
    a.degrade(0, 110, [1, 2, 3, 4])
    etoiles(a, 70, 80, 7, 8, 51)
    a.poly([(0, 116), (0, 74), (28, 52), (50, 70), (84, 38), (118, 76), (150, 56), (190, 84), (226, 50), (256, 76), (256, 116)], 9)
    a.poly([(28, 52), (50, 70), (40, 72), (30, 64), (18, 68), (12, 64)], 10).poly([(84, 38), (106, 62), (92, 58), (84, 66), (72, 56), (64, 58)], 10)
    a.poly([(226, 50), (244, 66), (232, 62), (222, 70), (208, 64)], 10)
    a.rect(0, 114, L, 46, 5)
    b.poly([(0, 160), (0, 118), (50, 110), (120, 114), (200, 108), (256, 116), (256, 160)], 2)
    b.poly([(0, 160), (0, 136), (70, 128), (150, 134), (256, 126), (256, 160)], 3)
    b.rect(140, 78, 66, 40, 6).rect(140, 78, 20, 40, 5).rect(198, 78, 8, 40, 7)  # la maison
    b.poly([(130, 80), (148, 48), (198, 48), (216, 80)], 2).poly([(180, 48), (198, 48), (216, 80), (192, 80)], 3)
    b.rect(186, 34, 9, 16, 7).rect(184, 32, 13, 4, 2)
    b.rect(150, 88, 20, 16, 1).rect(152, 90, 16, 12, 14).rect(159, 90, 2, 12, 1).rect(152, 95, 16, 1, 1)
    b.rect(180, 90, 14, 28, 1).rect(182, 92, 10, 26, 8).rect(189, 104, 2, 2, 14)
    for x, y in ((18, 116), (44, 112), (232, 114)):  # sapins blancs
        b.rect(x - 1, y - 6, 3, 8, 8)
        for k in range(3):
            w = 15 - k * 4
            b.poly([(x - w, y - 4 - k * 13), (x, y - 26 - k * 13), (x + w, y - 4 - k * 13)], 9)
            b.poly([(x - w * 0.4, y - 13 - k * 13), (x, y - 26 - k * 13), (x + w * 0.5, y - 13 - k * 13)], 2)
    # Vesper et Lucien, un bonhomme de neige entre eux
    b.ovale(98, 114, 9, 8, 2).ovale(98, 102, 6, 6, 2).rect(96, 100, 1, 2, 1).rect(100, 100, 1, 2, 1).rect(98, 103, 5, 1, 12)
    b.rect(92, 107, 13, 2, 12)
    b.poly([(74, 120), (77, 104), (85, 104), (88, 120)], 10).ovale(81, 99, 6, 6, 11).ovale(82, 101, 3.6, 3.6, 13)
    b.poly([(112, 120), (114, 109), (121, 109), (123, 120)], 12).ovale(117, 104, 5, 5, 11).ovale(116, 106, 3, 3, 13)
    b.contour(1)
    anneaux(c, 160, 96, 14, 9, 0.7)
    return dict(
        nom='HIVER',
        plans=[a, b, c],
        pals=[
            pal('#0c1236', '#1a2658', '#34467e', '#5a72a8', '#6a80b4', '#121a38', '#ffffff', '#8c98cc', '#2c3a6c', '#8ea4d0',
                '#1b3166', '#1a2658', '#1a2658', '#1a2658'),
            pal('#140d22', '#e4ecfa', '#b4c4e4', '#8498c4', '#8a6a62', '#6a4e54', '#4a3648', '#5a3a38', '#2f5a64', '#4a4080',
                '#6a4a9c', '#d0604f', '#f0c8b0', '#ffd878'),
            None,
        ],
    )


def desert():
    """La caravane sous l'étoile rouge. Quatorze lanternes, une par chameau."""
    a, b, c = Plan(160), Plan(160), Plan(160)
    a.degrade(0, 104, [1, 2, 3, 4, 5])
    etoiles(a, 84, 170, 7, 8, 61)
    a.rect(0, 103, L, 57, 9)
    a.poly([(0, 118), (0, 98), (40, 84), (96, 104), (150, 88), (214, 104), (256, 98), (256, 118)], 9)
    a.poly([(40, 84), (96, 104), (60, 106), (44, 98)], 10).poly([(150, 88), (214, 104), (176, 106), (156, 98)], 10)
    b.poly([(0, 160), (0, 130), (60, 116), (130, 126), (200, 112), (256, 130), (256, 160)], 2)
    b.poly([(60, 116), (130, 126), (100, 146), (76, 134)], 3).poly([(200, 112), (256, 130), (256, 150), (216, 130)], 3)
    b.poly([(0, 160), (0, 152), (90, 140), (180, 150), (256, 144), (256, 160)], 4)

    def sol(x):
        return int(np.interp(x, [0, 60, 130, 200, 256], [130, 116, 126, 112, 130]))

    for k in range(14):
        x = 14 + k * 17
        y = sol(x)
        if k % 3 == 0:  # un marcheur
            b.poly([(x - 3, y + 1), (x - 1, y - 9), (x + 2, y - 9), (x + 4, y + 1)], 5).ovale(x, y - 11, 2, 2.2, 5)
        else:
            b.ovale(x, y - 8, 6, 3.4, 5).ovale(x - 1, y - 11, 2.6, 2.6, 5)
            b.trait([(x + 5, y - 8), (x + 8, y - 13)], 1, 5).rect(x + 7, y - 15, 4, 2, 5)
            for d in (-4, -1, 2, 5):
                b.rect(x + d, y - 6, 1, 7, 5)
        d = np.hypot(c.x - x - 7, c.y - y + 17) / 8  # la lanterne, au-dessus des têtes
        c.ou(d + c.t * 0.9 < 1, 1 + k)
        b.rect(x + 6, y - 18, 2, 3, 6)
    b.rect(190, 26, 1, 1, 6)
    for k, (r, col) in enumerate(((5, 7), (2.6, 6))):  # l'étoile rouge
        for y in range(18, 36):
            for x in range(182, 200):
                if abs(x - 190.5) + abs(y - 26.5) < r + 0.6:
                    b.i[y, x] = col
    b.rect(190, 17, 1, 20, 7).rect(181, 26, 20, 1, 7).rect(188, 24, 5, 5, 6)
    return dict(
        nom='DESERT',
        plans=[a, b, c],
        pals=[
            pal('#0b0c2e', '#171548', '#2f2264', '#5a3478', '#8c4c80', '#121a38', '#ffffff', '#a89cd8', '#4a2f66', '#5e3c74',
                '#1b3166', '#171548', '#171548', '#171548'),
            pal('#140d22', '#8a5a78', '#6e4568', '#4a2f52', '#1a1028', '#ffd0b0', '#ff5a48', '#140d22', '#140d22', '#140d22',
                '#140d22', '#140d22', '#140d22', '#140d22'),
            None,
        ],
    )


def mine():
    """La galerie effondrée. Les cristaux clignent dans la roche."""
    a, b, c = Plan(160), Plan(160), Plan(160)
    a.degrade(0, 160, [1, 2, 3, 2, 1])
    r = np.random.RandomState(71)
    for _ in range(60):
        x, y = r.randint(0, L), r.randint(0, 150)
        a.ovale(x, y, 4 + r.rand() * 9, 2 + r.rand() * 5, 1 + r.randint(0, 4))
    b.poly([(0, 0), (256, 0), (256, 30), (210, 22), (160, 34), (110, 20), (60, 34), (0, 26)], 2)
    b.poly([(0, 160), (0, 128), (70, 122), (140, 128), (256, 120), (256, 160)], 2)
    b.poly([(0, 160), (0, 142), (90, 134), (180, 142), (256, 136), (256, 160)], 3)
    for x in (22, 108, 214):  # étais
        b.rect(x, 26, 9, 100, 5).rect(x, 26, 3, 100, 6).rect(x - 12, 24, 34, 8, 5).rect(x - 12, 24, 34, 2, 6)
    r = np.random.RandomState(72)
    for k in range(34):  # l'éboulis
        x, y = 150 + r.randint(0, 60), 126 - int(abs(r.randn()) * 16)
        b.ovale(x, y, 5 + r.rand() * 7, 4 + r.rand() * 5, 3 + k % 2)
    for y in (128, 134):
        b.rect(0, y + (y > 130) * 4, 150, 2, 7)
    for x in range(4, 150, 14):
        b.rect(x, 126, 5, 15, 5)
    crist = ((40, 40), (76, 104), (92, 44), (140, 36), (170, 96), (196, 52), (236, 98), (244, 40), (8, 92), (128, 112), (60, 70), (150, 66))
    for k, (x, y) in enumerate(crist):
        b.poly([(x - 4, y + 7), (x - 2, y - 5), (x + 1, y - 9), (x + 4, y - 2), (x + 5, y + 7)], 9)
        b.poly([(x - 4, y + 7), (x - 2, y - 5), (x + 1, y - 9), (x, y + 7)], 10)
        d = np.hypot(c.x - x, c.y - y) / 16
        c.ou((d + c.t * 0.8 < 1) & (c.i == 0), 1 + k)
    b.contour(1)
    return dict(
        nom='MINE',
        plans=[a, b, c],
        pals=[
            pal('#140f26', '#1e1738', '#2a204a', '#241b42'),
            pal('#0c0818', '#3c3258', '#544670', '#463a60', '#6a4634', '#9a6a48', '#8a8ea8', '#140d22', '#3f8fa0', '#8fe8e0'),
            None,
        ],
    )


def lanternes():
    """La Nuit des Lanternes. 256 de haut : la foule sur la grève en bas, puis la caméra monte avec les lumières."""
    a, b, c = Plan(256), Plan(256), Plan(256)
    a.degrade(0, 172, [1, 2, 3, 4, 5])
    etoiles(a, 150, 150, 7, 8, 81)
    for x, w, h in ((20, 46, 10), (92, 38, 7), (236, 44, 13)):
        a.ovale(x, 173, w, h, 6)
    a.rect(224, 146, 5, 18, 9).rect(222, 143, 9, 4, 9).rect(224, 144, 5, 2, 10)  # le Grand Phare, au loin
    a.degrade(172, 256, [11, 12, 13])
    vagues(a, 173, 214, 14, 82)
    r = np.random.RandomState(83)
    for _ in range(60):  # les reflets des lanternes
        x, y = r.randint(2, L - 8), r.randint(176, 206)
        a.rect(x, y, 2 + (y - 172) // 6, 1, 10)
    # la grève et la foule, de dos
    b.poly([(0, 256), (0, 208), (60, 204), (128, 206), (200, 203), (256, 208), (256, 256)], 3)
    b.poly([(0, 256), (0, 220), (80, 216), (170, 219), (256, 220), (256, 256)], 2)
    gens = [(12, 26, 'q'), (31, 28, 'h'), (49, 18, 'e'), (66, 29, 'l'), (84, 27, 't'), (104, 25, 'q'), (150, 25, 'l'),
            (168, 17, 'e'), (184, 29, 'm'), (203, 27, 'b'), (221, 25, 'q'), (241, 28, 'l')]  # fmt: skip
    for k, (x, h, genre) in enumerate(gens):
        y = 222 + (k * 5) % 7
        corps = 4 + k % 3
        b.poly([(x - 5, y), (x - 4, y - h + 9), (x + 4, y - h + 9), (x + 5, y)], corps)
        b.ovale(x, y - h + 5, 4, 4.6, 7 if k % 2 else 8)
        if genre == 't':
            b.rect(x - 7, y - h + 1, 14, 2, 9).rect(x - 4, y - h - 6, 8, 8, 9)
        if genre == 'm':
            b.ovale(x, y - h + 3, 5.4, 4, 10)
        if genre == 'l':
            b.poly([(x - 5, y - h + 14), (x - 4, y - h + 2), (x + 4, y - h + 2), (x + 5, y - h + 14)], 7 if k % 2 else 9)
        if genre == 'b':
            b.rect(x - 5, y - h + 1, 10, 3, 11)
        if genre == 'h':
            b.ovale(x + 4, y - h, 2.4, 2.4, 7)
        if k % 2:  # un bras levé
            b.trait([(x + 4, y - h + 11), (x + 9, y - h + 1)], 1.1, corps)
    # toi, au bout, avec la lanterne de Claude à ton côté
    b.poly([(122, 224), (123, 206), (132, 206), (133, 224)], 11).ovale(127.5, 202, 4.2, 4.6, 7)
    b.trait([(131, 208), (136, 198)], 1.2, 11)
    b.contour(1)
    for y in range(180, 230):  # un liseré de lumière sur les épaules
        for x in range(1, L - 1):
            if b.i[y, x] == 1 and b.i[y - 1, x] == 0 and b.i[y + 1, x] > 3:
                b.i[y, x] = 12
    # les lanternes : 14 groupes, posées sur la grille des tuiles pour qu'un même dessin resserve. Le plan défile
    # vers le haut et se répète : il doit être rempli partout.
    pris = np.zeros((32, 32), bool)
    n = 0
    for _ in range(4000):
        t = 3 if n < 34 else 2
        u, v = r.randint(0, 33 - t), r.randint(0, 33 - t)
        if n >= 120 or pris[v : v + t, u : u + t].any():
            continue
        pris[v : v + t, u : u + t] = True
        g = 1 + n % 14
        x, y, rayon = u * 8 + t * 4, v * 8 + t * 4, t * 4.2
        c.ou(np.hypot(c.x - x, c.y - y) / rayon + c.t * 0.9 < 1, g)
        c.rect(x - t // 2, y - t // 2, t, t + 1, g)
        n += 1
    return dict(
        nom='LANTERNES',
        plans=[a, b, c],
        pals=[
            pal('#070a24', '#0d1234', '#172050', '#2b3272', '#4a4488', '#0c1230', '#ffffff', '#8c98d8', '#8a86b0', '#e8a85c',
                '#15265a', '#101d48', '#0b1434', '#35559c'),
            pal('#0a0718', '#17132c', '#231c3c', '#2c2650', '#38264c', '#223250', '#4a3040', '#2e2438', '#2a1a30', '#7a5a2c',
                '#7a3440', '#ffc470'),
            None,
        ],
    )


def aube():
    """Le chemin du retour, au petit matin. Le plan 1 défile : le motif se répète tous les 256 pixels."""
    a, b, c = Plan(160), Plan(160), Plan(160)
    a.degrade(0, 84, [1, 2, 3, 4, 5])
    etoiles(a, 26, 26, 7, 8, 91)
    a.ovale(70, 85, 20, 20, 9)
    r = np.random.RandomState(92)
    for _ in range(6):
        x, y, w = r.randint(0, L), r.randint(18, 56), r.randint(20, 40)
        for k in range(5):
            for dx in (-L, 0, L):
                a.ovale(x + dx + (k - 2) * w / 4, y + r.randint(-2, 3), w / 4, 3 + r.randint(0, 3), 10)
    for x, w, h in ((140, 40, 8), (22, 34, 6)):
        a.ovale(x, 85, w, h, 6)
    a.degrade(84, 160, [11, 12, 13])
    vagues(a, 86, 112, 14, 93)
    for y in range(86, 112, 2):
        w = 16 + (y - 84) // 2 + r.randint(0, 8)
        a.rect(70 - w // 2 + r.randint(-3, 4), y, w, 1, 9)
    a.poly([(186, 90), (196, 80), (226, 78), (244, 90)], 6)  # le Grand Phare
    for y in range(44, 80):
        w = 4 + (y - 44) / 14
        for x in range(int(210 - w), int(211 + w)):
            a.i[y, x] = (15 if (y - 44) // 7 % 2 else 7) if x < 211 else (4 if (y - 44) // 7 % 2 else 8)
    a.rect(204, 41, 13, 3, 6).rect(207, 34, 7, 7, 9).poly([(203, 35), (210, 28), (211, 28), (218, 35)], 15)

    def onde(x, h, *k):
        return h + sum(u * np.sin(2 * np.pi * n * x / L + p) for u, n, p in k)

    for x in range(L):
        y1 = int(onde(x, 101, (4, 1, 0), (2, 3, 1)))
        b.i[y1:, x] = 2
        b.i[y1 : y1 + 2, x] = 3
        y2 = int(onde(x, 111, (2, 2, 2)))
        for y in range(y2, 126):  # le chemin
            b.i[y, x] = 5 if BAYER[y % 4, x % 4] < 0.8 else 6
        b.i[y2, x] = 4
        y3 = int(onde(x, 124, (1.5, 3, 0)))
        b.i[y3:, x] = 7
        b.i[y3 : y3 + 1, x] = 3
    for k in range(70):  # herbes et fleurs
        x = (k * 37 + r.randint(0, 9)) % L
        y = int(onde(x, 101, (4, 1, 0), (2, 3, 1))) if k % 2 else 125 + r.randint(0, 10)
        for d in (-1, 1):
            b.rect((x + d) % L, y - 2, 1, 4, 3)
        if k % 5 == 0:
            b.rect(x, y - 5, 1, 5, 2).rect(max(0, x - 1), y - 6, 3, 2, 8 + k // 5 % 3)
    for x in (36, 164):  # une barrière
        for d in (0, 14, 28):
            b.rect(x + d, 92, 3, 14, 11)
        b.rect(x - 3, 95, 38, 2, 11).rect(x - 3, 100, 38, 2, 11)
    b.contour(1)
    b.i[:, 0], b.i[:, -1] = b.i[:, 1], b.i[:, -2]  # pas de trait au raccord, le plan défile
    secteurs(c, 70, 82, 14, rayon=230)
    c.i[92:] = 0
    return dict(
        nom='AUBE',
        plans=[a, b, c],
        pals=[
            pal('#4a5cae', '#8a86cc', '#d898bc', '#f8b498', '#ffdc9c', '#5c5a94', '#ffffff', '#c8bce4', '#fff6cc', '#ffd8cc',
                '#7c98d4', '#5a78bc', '#40589c', '#ffe4b8', '#e85c50'),
            pal('#1c1a38', '#4c9c60', '#8cd070', '#d8a878', '#f0cc98', '#e0b484', '#3c8454', '#ff8c9c', '#ffe07c', '#ffffff',
                '#a87850'),
            None,
        ],
    )


def feu():
    """Un feu de camp sous les étoiles, dans une clairière. Les gens et les Échos sont des sprites, posés par le jeu."""
    a, b, c = Plan(160), Plan(160), Plan(160)
    fx, fy = 158, 104  # le pied du feu
    a.degrade(0, 96, [1, 2, 3, 4, 5])
    etoiles(a, 74, 110, 7, 8, 91)
    d = np.abs((a.y - 30) * 1.0 + (a.x - 128) * 0.35 + 9 * np.sin(a.x / 23))  # une voie lactée
    r = np.random.RandomState(92)
    a.ou((a.y < 78) & (d < 13) & (r.rand(160, L) > 0.93 + d / 260), 9)
    a.ovale(44, 24, 9, 9, 7).ovale(48, 21, 8, 8, 2)
    a.poly([(0, 100), (0, 74), (34, 62), (70, 76), (112, 58), (160, 76), (206, 60), (256, 78), (256, 100)], 6)
    # la colline de devant dépasse les flammes : une flamme éteinte prend sa couleur, et disparaît
    a.poly([(0, 104), (0, 86), (60, 78), (112, 80), (140, 70), (166, 66), (190, 71), (222, 82), (256, 88), (256, 104)], 10)
    a.rect(0, 96, L, 64, 10)

    def sapin(x, y, h, w, clair):
        b.rect(x - 1, y - 8, 3, 10, 1)
        for k in range(4):
            yy, ww = y - 5 - k * h * 0.2, w * (1 - k * 0.21)
            b.poly([(x - ww, yy), (x, yy - h * 0.38), (x + ww, yy)], 3)
            cote = 1 if x < fx else -1  # le côté tourné vers le feu prend la lumière
            b.poly([(x + cote * ww * 0.35, yy), (x, yy - h * 0.38), (x + cote * ww, yy)], clair)

    for x, y, h, w in ((22, 98, 56, 15), (62, 95, 42, 11), (232, 97, 60, 16), (206, 93, 38, 10), (96, 92, 30, 8), (250, 99, 44, 12)):
        sapin(x, y, h, w, 4)
    # la clairière
    b.poly([(0, 160), (0, 95), (50, 91), (120, 93), (200, 91), (256, 96), (256, 160)], 5)
    d = np.hypot((b.x - fx) / 1.9, (b.y - fy - 4)) + (b.t - 0.5) * 9
    sol = b.i == 5
    b.ou(sol & (d < 46), 6).ou(sol & (d < 30), 7).ou(sol & (d < 15), 8)
    r = np.random.RandomState(93)
    for _ in range(150):  # l'herbe
        x, y = r.randint(2, L - 3), r.randint(97, 158)
        n = b.i[y, x]
        if n in (5, 6, 7):
            b.i[y - 2 : y + 1, x] = n - 1 if n > 5 else 9
            b.i[y - 1, x + 1] = n - 1 if n > 5 else 9
    # deux flammes, l'une penchée à gauche (couleur 10), l'autre à droite (11) ; 13 brûle toujours
    formes = []
    for dx, h in ((-4, 28), (4, 31)):
        f = Plan(160)
        f.poly([(fx - 9, fy - 2), (fx - 10, fy - 9), (fx - 6 + dx, fy - 16), (fx + dx, fy - h), (fx + 5 + dx, fy - 15), (fx + 10, fy - 8), (fx + 9, fy - 2)], 1)
        formes.append(f.i > 0)
    b.ou(formes[0], 10).ou(formes[1], 11).ou(formes[0] & formes[1], 13).ou((formes[0] | formes[1]) & (b.y > 91), 13)
    b.poly([(fx - 9, fy - 2), (fx - 11, fy - 8), (fx - 8, fy - 17), (fx - 4, fy - 12), (fx, fy - 23), (fx + 4, fy - 13), (fx + 7, fy - 18), (fx + 11, fy - 8), (fx + 9, fy - 2)], 13)
    b.poly([(fx - 7, fy - 2), (fx - 7, fy - 8), (fx - 2, fy - 18), (fx + 3, fy - 13), (fx + 7, fy - 8), (fx + 7, fy - 2)], 13)
    b.poly([(fx - 5, fy - 2), (fx - 4, fy - 7), (fx, fy - 13), (fx + 4, fy - 7), (fx + 5, fy - 2)], 14).ovale(fx, fy - 4, 2.6, 3.4, 15)
    b.trait([(fx - 13, fy + 2), (fx + 11, fy - 3)], 2.2, 1).trait([(fx + 13, fy + 2), (fx - 11, fy - 3)], 2.2, 1)
    b.trait([(fx - 12, fy + 1), (fx + 10, fy - 4)], 0.8, 8).trait([(fx + 12, fy + 1), (fx - 6, fy - 2)], 0.8, 8)
    for x, y in ((-18, 1), (-14, 5), (-6, 7), (3, 7), (11, 6), (17, 2)):  # les pierres
        b.ovale(fx + x, fy + y, 4, 3, 1).ovale(fx + x, fy + y - 1, 3, 2, 9).ovale(fx + x, fy + y - 1.6, 1.8, 0.8, 8)
    anneaux(c, fx, fy - 6, 14, 9, 0.62)
    return dict(
        nom='FEU',
        plans=[a, b, c],
        pals=[
            pal('#070b26', '#0d1438', '#16204e', '#223064', '#33447c', '#101a3c', '#fff6d8', '#7c88c4', '#46548e', '#0b1230'),
            pal('#1d1220', '#0b1230', '#0d2230', '#1c3a3c', '#142c34', '#2c4636', '#5c5a34', '#a07038', '#37465a',
                '#ff8a2c', '#ff8a2c', '#0b1230', '#ff8a2c', '#ffc648', '#fff2b8'),
            None,
        ],
    )


# ---------------------------------------------------------------- les six Premiers Mots
# Un gros plan chacun : le ciel de son sanctuaire, lui en deux fois plus grand (son dessin, tools/legendes.py, refait
# à 128 pixels avec ses propres couleurs), et derrière lui une lumière en couronne que src/cinema/ fait battre.
PREMIER_H, PREMIER_X, PREMIER_Y = 200, 64, 60  # hauteur du tableau, coin haut gauche de la créature


def grand_portrait(nom):
    """La créature en 128x128, et ses quinze couleurs."""
    m = legendes.ARTS[nom]()
    m.w = m.h = 128
    return m.render(zoom=2, ox=64, oy=64), m.pal[1:]


def premier(nom, ciel, astres, sol, decor, couronne='anneaux'):
    """ciel : cinq couleurs du haut vers le bas ; astres : deux ; sol : quatre ; decor(a, h) : ce qui lui est propre."""
    h = PREMIER_H
    a, b, c = Plan(h), Plan(h), Plan(h)
    a.degrade(0, h, [1, 2, 3, 4, 5])
    etoiles(a, 120, 80, 7, 8, sum(map(ord, nom)) % 97)
    decor(a, h)
    im, couleurs = grand_portrait(nom)
    b.i[PREMIER_Y : PREMIER_Y + 128, PREMIER_X : PREMIER_X + 128] = im
    cx, cy = PREMIER_X + 64, PREMIER_Y + 60
    dx, dy = c.x - cx, c.y - cy
    d = np.hypot(dx, dy)
    if couronne == 'anneaux':  # des cercles qui s'éloignent
        k = (d / 8).astype(int)
        m = (k >= 5) & (k < 14) & ((d % 8) < 2.6) & (b.i == 0)
    elif couronne == 'rayons':
        a_ = (np.arctan2(dy, dx) / (2 * np.pi)) % 1 * 28
        k = 1 + (d / 10).astype(int)
        m = (d > 26) & (d < 112) & (a_.astype(int) % 2 == 0) & (1 - d / 130 > c.t * 0.9) & (b.i == 0)
        k = np.where(m, k, 0)
    else:  # une spirale
        a_ = (np.arctan2(dy, dx) / (2 * np.pi)) % 1
        u = d / 14 - a_ * 2
        k = 1 + (d / 8).astype(int)
        m = (d > 10) & (d < 104) & ((u % 1) < 0.24) & (b.i == 0)
    c.i[m] = np.clip(k, 1, 14)[m]
    return dict(
        nom=nom.upper(),
        plans=[a, b, c],
        pals=[
            pal(*ciel, '#000000', *astres, *sol),
            [(0, 0, 0)] + list(couleurs),
            None,
        ],
    )


def _axiarque(a, h):
    r = np.random.RandomState(11)
    pts = [(r.randint(4, 252), r.randint(6, 130)) for _ in range(16)]
    for p, q in zip(pts[::2], pts[1::2]):  # des constellations tracées au compas
        a.trait([p, q], 0.5, 13)
        for x, y in (p, q):
            a.ovale(x, y, 1.6, 1.6, 7)
    for rr in (100, 122):
        d = np.abs(np.hypot(a.x - 128, a.y - 110) - rr)
        a.ou((d < 0.7) & (a.y < 150), 14)
    a.poly([(0, h), (0, 176), (48, 168), (208, 168), (256, 176), (256, h)], 9)
    for x in (-96, -48, 0, 48, 96):  # les dalles en perspective
        a.trait([(128 + x * 0.45, 168), (128 + x * 1.5, h)], 0.6, 11)
    for y in (172, 180, 192):
        a.rect(0, y, L, 1, 11)


def _tourmalice(a, h):
    for k, (y, c) in enumerate(((150, 9), (164, 10), (180, 11))):
        a.poly([(0, h), (0, y)] + [(x, y + 12 * np.sin(x / 31 + k * 2.1)) for x in range(8, 257, 8)] + [(256, h)], c)
    r = np.random.RandomState(12)
    for _ in range(14):  # ce qui ne tient plus au sol
        x, y, s = r.randint(8, 248), r.randint(10, 150), r.randint(3, 8)
        a.poly([(x - s, y), (x, y - s * 0.8), (x + s, y + 1), (x - 1, y + s * 0.7)], 9 + r.randint(0, 3))
        a.trait([(x - s, y), (x, y - s * 0.8)], 0.6, 12)


def _onirelle(a, h):
    a.ovale(128, 62, 60, 60, 13, seuil=0.25).ovale(128, 62, 54, 54, 14)
    for x, y, r in ((106, 40, 9), (148, 84, 12), (160, 46, 5), (98, 82, 6)):
        a.ovale(x, y, r, r * 0.9, 13)
    for x, y, w in ((30, 120, 52), (214, 104, 60), (70, 150, 70), (200, 156, 66), (128, 176, 90)):
        a.ovale(x, y, w, 9, 9).ovale(x - 8, y - 4, w * 0.6, 7, 10)
    a.rect(0, 176, L, h - 176, 9)


def _mutombre(a, h):
    for x, w, y in ((14, 11, 60), (44, 8, 104), (214, 9, 96), (242, 12, 52)):  # les pierres levées
        a.poly([(x - w, 176), (x - w + 3, y + 6), (x, y), (x + w - 2, y + 9), (x + w, 176)], 10)
        a.poly([(x - w, 176), (x - w + 3, y + 6), (x, y), (x - 1, 176)], 11)
        a.trait([(x, y + 22), (x, y + 40)], 0.6, 13)
    a.poly([(0, h), (0, 170), (256, 170), (256, h)], 9)
    a.ovale(128, 182, 92, 9, 10).ovale(128, 182, 80, 7, 9)


def _cordialion(a, h):
    for k, (y, c) in enumerate(((128, 11), (148, 10), (170, 9))):
        a.poly([(0, h), (0, y + 14)] + [(x, y + 14 * np.sin(x / 41 + k * 1.7)) for x in range(8, 257, 8)] + [(256, h)], c)
    for x, y, s in ((18, 150, 34), (40, 162, 24), (232, 146, 38), (206, 166, 22)):  # les sapins
        for k in range(3):
            yy, w = y - k * s * 0.26, s * 0.36 * (1 - k * 0.22)
            a.poly([(x - w, yy), (x, yy - s * 0.42), (x + w, yy)], 12)
    a.ovale(128, 190, 76, 12, 13, seuil=0.6)


def _logorque(a, h):
    a.ovale(44, 36, 13, 13, 14).ovale(50, 32, 12, 12, 2)
    for k, (y, c) in enumerate(((140, 9), (154, 10), (170, 11), (186, 9))):
        a.poly([(0, h), (0, y)] + [(x, y + (6 + k) * np.sin(x / (17 + k * 5) + k * 2)) for x in range(4, 257, 4)] + [(256, h)], c)
        for x in range(10 + k * 17, 256, 53):
            yy = y + (6 + k) * np.sin(x / (17 + k * 5) + k * 2)
            a.trait([(x - 6, yy + 1), (x, yy - 1), (x + 6, yy + 1)], 0.7, 12)


def t_axiarque():
    return premier('Axiarque', ('#0b1030', '#121a48', '#1b2862', '#27397c', '#3a5296'), ('#ffffff', '#8fa8e8'),
                   ('#171c40', '#242c5c', '#39447c', '#cfa14a', '#4a66b0', '#6f8cd0'), _axiarque)  # fmt: skip


def t_tourmalice():
    return premier('Tourmalice', ('#2a0c3c', '#4a1458', '#7c2670', '#c04a78', '#f08a6c'), ('#fff0c0', '#f0a0c0'),
                   ('#5a2450', '#86386a', '#b4546c', '#ffd890', '#3fb0a8', '#ffe94a'), _tourmalice, 'spirale')  # fmt: skip


def t_onirelle():
    return premier('Onirelle', ('#0c0a2a', '#171448', '#261f6a', '#3c3090', '#5c4cb0'), ('#ffffff', '#b8a8f0'),
                   ('#3a3278', '#5248a0', '#7468c0', '#b8acec', '#d8d0fc', '#f4f0ff'), _onirelle)  # fmt: skip


def t_mutombre():
    return premier('Mutombre', ('#04040c', '#080816', '#0e0e22', '#161630', '#202042'), ('#8890b8', '#484c78'),
                   ('#0c0c1a', '#1c1c34', '#2c2c4c', '#3cc0c0', '#1c6870', '#28506c'), _mutombre)  # fmt: skip


def t_cordialion():
    return premier('Cordialion', ('#10122e', '#1c1c48', '#34285c', '#5c3060', '#8c3c54'), ('#fff0d0', '#c8a0b0'),
                   ('#c8d4f0', '#8c98c4', '#5c648c', '#2a2c50', '#e8943c', '#ffc860'), _cordialion, 'rayons')  # fmt: skip


def t_logorque():
    return premier('Logorque', ('#061028', '#0a1c44', '#103064', '#1a4a88', '#2c6ca8'), ('#ffffff', '#80c0e0'),
                   ('#0c2c54', '#124476', '#1a6098', '#90e4f0', '#d8f4fc', '#fff0c0'), _logorque)  # fmt: skip


TABLEAUX = [phare, lampe, mots, village, miroir, vague, blanc, arene, rive, bateau, moulin, hiver, desert, mine, lanternes, aube, feu,
            t_axiarque, t_tourmalice, t_onirelle, t_mutombre, t_cordialion, t_logorque]  # fmt: skip


def apercu(t, cy=0, lum=None):
    """L'image composée, pour vérifier à l'oeil."""
    h = t['plans'][0].h
    im = np.zeros((h, L, 3), int)
    for k in range(2):
        i = t['plans'][k].i
        im[i > 0] = np.array(t['pals'][k])[i[i > 0]]
    if lum:
        i = t['plans'][2].i
        p = np.zeros((16, 3), int)
        for a, c in lum.items():
            p[a] = hexc(c)
        im = np.minimum(255, im + p[i] // 2)
    return im[cy : cy + 160, :].astype(np.uint8)


if __name__ == '__main__':
    J = '#ffe08a'
    lum = {
        'PHARE': (96, {1: J, 2: J, 8: J, 9: J}),
        'LAMPE': (0, {k: '#%02x%02x%02x' % (255 - k * 17, 200 - k * 13, 90) for k in range(1, 12)}),
        'MOTS': (0, {2: '#c8a0ff', 5: '#a070ff', 8: '#6040c0', 11: '#302080'}),
        'VILLAGE': (0, {1: J, 2: J, 4: J, 6: J}),
        'MIROIR': (0, {1: '#ffffff', 4: '#a0c0ff', 5: '#8090e0', 6: '#5060a0'}),
        'VAGUE': (0, {k: J for k in range(1, 15)}),
        'BLANC': (0, {1: J, 4: '#ff9080', 7: '#80c0ff'}),
        'ARENE': (0, {2: '#8080ff', 5: J, 8: '#ff8080'}),
        'RIVE': (0, {8: J, 10: J, 12: J}),
        'BATEAU': (0, {1: J, 2: '#ffffff', 4: '#ffffff'}),
        'MOULIN': (0, {3: '#ffffff', 4: '#ffffff'}),
        'HIVER': (0, {k: '#%02x%02x%02x' % (250 - k * 20, 180 - k * 14, 80) for k in range(1, 10)}),
        'DESERT': (0, {k: J for k in range(1, 15)}),
        'LANTERNES': (96, {k: '#ffb850' for k in range(1, 15)}),
        'AUBE': (0, {k: '#a08040' for k in (2, 9, 11, 13)}),
        'FEU': (0, {k: '#%02x%02x%02x' % (190 - k * 13, 110 - k * 7, 44 - k * 3) for k in range(1, 15)}),
        'MINE': (0, {k: '#60e0e0' for k in range(1, 13, 2)}),
    }
    ims = []
    for f in TABLEAUX:
        t = f()
        n = sum(len({p.i[y : y + 8, x : x + 8].tobytes() for y in range(0, p.h, 8) for x in range(0, L, 8)}) for p in t['plans'])
        print(t['nom'], n, 'tuiles')
        ims.append(np.pad(apercu(t, *lum[t['nom']]), ((0, 6), (0, 6), (0, 0)), constant_values=255))
    png(sys.argv[1], np.concatenate([np.concatenate(ims[i : i + 2], 1) for i in range(0, len(ims), 2)]), 2)
