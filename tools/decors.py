"""Décors de combat : un par ambiance, en trois plans de 256x120.

Plan 0 : le ciel ou le mur du fond (palette 0). Il dérive lentement, donc il boucle.
Plan 1 : le paysage (palette 1, au-dessus de la ligne d'horizon) puis le sol et ses deux socles (palette 2).
Plan 2 : la lumière (palette 3), ajoutée à tout le reste. Ses couleurs s'allument selon l'heure :
  1 à 4 la nuit (étoiles, aurore), 5 à 8 toujours, 9 à 12 le jour (rayons), 13 à 15 en respirant.

python3 tools/decors.py planche.png     pour voir tous les décors, de jour puis de nuit
"""

import sys

import numpy as np

from pix import hexc, png
from tableaux import L, Plan, etoiles, pal

H = 120
SOL = 56  # ligne d'horizon : un multiple de 8, la palette change là
NUIT, FIXE, JOUR, SOUFFLE = 1, 5, 9, 13
SOCLES = ((184, 69, 50, 9), (58, 111, 68, 15))  # l'adversaire au loin, l'allié tout près


def alea(n):
    return np.random.RandomState(n)


def onde(graine, base, ampleur, rangs=(1, 2, 3, 5)):
    """Une ligne de crête qui boucle."""
    r = alea(graine)
    x = np.arange(L)
    y = sum(np.sin(2 * np.pi * (k * x / L + r.rand())) / k for k in rangs)
    return base - ampleur * y / 1.6


def crete(p, y, c, clair=None, ombre=None, bas=SOL):
    """Remplit sous la ligne y. clair : liseré du sommet ; ombre : bas tramé."""
    y = np.asarray(y)[None, :]
    m = (p.y >= y) & (p.y < bas)
    p.ou(m, c)
    if ombre:
        p.ou(m & ((p.y - y) / (bas - y + 0.01) > p.t + 0.15), ombre)
    if clair:
        p.ou(m & (p.y < y + 1.5), clair)
    return p


def pic(p, x, haut, large, c, neige=None, ombre=None, bas=SOL, graine=1):
    """Une montagne en dents de scie, son versant à l'ombre et sa neige."""
    r = alea(graine)
    bord = np.cumsum(r.randint(-1, 2, 200)) * 0.6
    for y in range(haut, bas):
        t = (y - haut) / (bas - haut)
        d = large * t
        g, e = x - d + bord[y - haut], x + d + bord[y - haut + 60]
        for X in range(int(g), int(e) + 1):
            milieu = x + (y - haut) * 0.25 + 2 * np.sin(y * 0.7)
            k = c if X < milieu else (ombre or c)
            if neige and t < 0.34 + 0.1 * np.sin(X * 0.9 + graine):
                k = neige if X < milieu else (ombre if (X + y) % 2 else neige)
            p.i[y, X % L] = k


def sapin(p, x, y, h, c, clair, tronc):
    p.rect(x - 1, y - 2, 2, 3, tronc)
    for j in range(h):
        e = (j % (h // 3 + 1)) * 0.55 + j * 0.2 + 0.6
        p.rect(int(x - e), y - 2 - h + j, int(2 * e) + 1, 1, c)
        if j % (h // 3 + 1) < 2:
            p.rect(int(x - e), y - 2 - h + j, max(1, int(e)), 1, clair)


def rond(p, x, y, r, c, clair, ombre, tronc=None):
    """Un arbre en boule."""
    if tronc:
        p.rect(x - 1, y - 4, 2, 5, tronc)
    p.ovale(x, y - 3 - r, r * 1.05, r, ombre).ovale(x - 0.6, y - 3.8 - r, r * 0.86, r * 0.8, c)
    p.ovale(x - r * 0.35, y - 4 - r * 1.4, r * 0.4, r * 0.3, clair)


def cumulus(p, x, y, e, blanc, pale, gris, graine=1):
    r = alea(graine)
    boules = [(x + (k - 2) * e * 0.55 + r.randint(-2, 3), y - (2 - abs(k - 2)) * e * 0.25, e * (0.62 - 0.1 * abs(k - 2))) for k in range(5)]
    for c, dy, z in ((gris, 1.5, 1.0), (pale, 0.4, 0.95), (blanc, -1.2, 0.8)):
        for bx, by, br in boules:
            for tour in (-L, 0, L):
                m = ((p.x - bx - tour) / (br * z)) ** 2 + ((p.y - by - dy) / (br * z * 0.8)) ** 2 <= 1
                p.ou(m & (p.y <= y + e * 0.22), c)


def bandes(p, y0, y1, c, n, graine):
    """Longs nuages plats."""
    r = alea(graine)
    for _ in range(n):
        y, w, x = r.randint(y0, y1), r.randint(24, 80), r.randint(0, L)
        for j, k in ((0, 1.0), (1, 0.7), (-1, 0.5)):
            q = int(w * k)
            if 0 <= y + j < p.h:
                p.i[y + j, (np.arange(q) + x + (w - q) // 2) % L] = c


def sol(p, cols, graine, grain=2, y0=SOL):
    """Le sol, du loin vers le près, avec des touches qui grandissent en approchant."""
    p.degrade(y0, H, cols)
    r = alea(graine)
    for _ in range(170 * grain):
        y = int(y0 + 2 + (H - y0 - 4) * r.rand() ** 0.8)
        t = (y - y0) / (H - y0)
        w = 1 + int(t * 7 * r.rand())
        x = r.randint(0, L)
        c = cols[min(len(cols) - 1, max(0, int(t * len(cols)) + r.choice((-1, 1))))]
        p.i[y, np.arange(x, x + w) % L] = c
    return p


def herbes(p, n, c, clair, graine, y0=SOL + 4):
    r = alea(graine)
    for _ in range(n):
        y = int(y0 + (H - y0 - 6) * r.rand())
        k = 1 + (y - y0) // 22
        x = r.randint(4, L - 8)
        for d in (-2, 0, 2):
            for j in range(k + (d == 0)):
                p.i[y - j, x + d * (j + 1) // 2 + d // 2] = clair if j == k - (d != 0) else c


def socles(p, cote, fonce, dessus, clair, bord='rond', graine=3):
    """Les deux ronds où se tiennent les Échos."""
    r = alea(graine)
    for x, y, rx, ry in SOCLES:
        e = 2 + ry // 4
        a = np.arctan2((p.y - y) / ry, (p.x - x) / rx)
        d = np.hypot((p.x - x) / rx, (p.y - y) / ry)
        dd = np.hypot((p.x - x) / rx, (p.y - y - e) / ry)
        if bord == 'pierre':
            k = 1 + 0.035 * np.sign(np.sin(a * 9 + 1))
        elif bord == 'mou':
            k = 1 + 0.05 * np.sin(a * 5 + 1) + 0.03 * np.sin(a * 11)
        else:
            k = 1
        p.ou(np.hypot((p.x - x - 3) / rx, (p.y - y - e - 2) / ry) <= k * 1.05, 1)  # ombre portée
        p.ou(dd <= k, cote)
        p.ou(d <= k, fonce)
        p.ou(d <= k * 0.93, dessus)
        p.ou(((p.x - x + rx * 0.12) / rx) ** 2 + ((p.y - y + ry * 0.12) / ry) ** 2 + (p.t - 0.5) * 0.3 <= 0.52, clair)
        for _ in range(rx // 2):
            q, s = r.rand() * 6.28, r.rand() ** 0.5 * 0.86
            X, Y = int(x + np.cos(q) * rx * s), int(y + np.sin(q) * ry * s)
            if 0 <= X < L - 2 and 0 <= Y < H:
                p.i[Y, X : X + 1 + ry // 7] = fonce
    return p


def perspective(p, c, y0=SOL, pas=26, fuite=(128, 30), lignes=(2, 6, 12, 21, 34, 52)):
    """Un carrelage qui fuit vers l'horizon."""
    for k in range(-14, 15):
        x0 = fuite[0] + k * pas
        for y in range(y0, H):
            X = fuite[0] + (x0 - fuite[0]) * (y - fuite[1]) / (y0 - fuite[1])
            if 0 <= X < L:
                p.i[y, int(X)] = c
    for d in lignes:
        if y0 + d < H:
            p.i[y0 + d] = c
    return p


def rayons(p, x, y, angles, large, c, long=170, haut=H):
    """Des rayons qui partent d'un point : c, c+1... un par angle."""
    dx, dy = p.x - x, p.y - y
    d = np.hypot(dx, dy)
    a = np.degrees(np.arctan2(dy, dx))
    for k, b in enumerate(angles):
        m = (np.abs((a - b + 180) % 360 - 180) < large) & (d > 6) & (1 - d / long > p.t) & (p.y < haut)
        p.ou(m, c + k % 4)


def lueur(p, x, y, r, c, ry=None):
    """Un halo de quatre anneaux tramés, du plus vif (c) au plus pâle (c+3)."""
    d = np.hypot(p.x - x, (p.y - y) * r / (ry or r)) / r * 4 + (p.t - 0.5) * 0.9
    k = np.clip(d, 0, 9).astype(int)
    m = k < 4
    p.i[m] = c + k[m]


def ciel_nocturne(c, n=60, bas=44, graine=5):
    r = alea(graine)
    for k in range(n):
        x, y = r.randint(0, L), int(r.rand() ** 1.3 * bas)
        c.i[y, x] = NUIT + k % 4
        if k % 11 == 0 and y > 1:
            for d in (-1, 1):
                c.i[y + d, x] = c.i[y, (x + d) % L] = NUIT + 3


def plans():
    return Plan(H), Plan(H), Plan(H)


ETOILES = ('#c8d8ff', '#a0b8f0', '#f0e8d0', '#5a6aa0')
OR = ('#3c3620', '#322c1a', '#282314', '#1c180e')


# ---------------------------------------------------------------- les décors


def day():
    a, b, c = plans()
    a.degrade(0, 58, [1, 2, 3, 4, 5])
    a.rect(0, 58, L, H, 5)
    for x, y, e, g in ((40, 30, 24, 1), (150, 20, 17, 2), (214, 38, 20, 3), (96, 44, 12, 4)):
        cumulus(a, x, y, e, 6, 7, 8, g)
    crete(b, onde(3, 42, 6), 2, 3, 1)
    for x in range(6, L, 9):
        rond(b, x, int(onde(3, 42, 6)[x]) + 3, 2 + x % 3, 2, 3, 1)
    crete(b, onde(8, 50, 4), 5, 6, 4)
    for x, r in ((12, 6), (26, 4), (134, 5), (148, 7), (236, 6), (222, 4), (92, 4), (104, 5)):
        rond(b, x, int(onde(8, 50, 4)[x]) + 4, r, 8, 9, 7, 10)
    b.rect(112, 36, 5, 14, 11).rect(116, 36, 1, 14, 12).poly([(110, 37), (114, 31), (119, 37)], 13)  # un moulin au loin
    b.trait([(107, 29), (121, 43)], 0.7, 14).trait([(121, 29), (107, 43)], 0.7, 14)
    sol(b, [5, 4, 3, 4, 5], 4)
    herbes(b, 80, 2, 5, 6)
    socles(b, 6, 7, 8, 9, 'mou')
    r = alea(9)
    for k in range(46):  # fleurs
        x, y = r.randint(3, L - 3), r.randint(62, 112)
        q = 10 + k % 4
        b.i[y, x] = q
        if y > 80:
            b.i[y - 1, x] = b.i[y + 1, x] = b.i[y, x - 1] = b.i[y, x + 1] = q
            b.i[y, x] = 14
    ciel_nocturne(c)
    rayons(c, 236, -14, (112, 124, 135, 146, 158, 168), 3.2, JOUR, 230)
    lueur(c, 236, 2, 26, JOUR)
    return (a, b, c), (
        pal('#5fb0ee', '#7cc2f3', '#9ad2f6', '#b9e2f9', '#d8f0fb', '#ffffff', '#eaf5fd', '#c0dcf2'),
        pal('#7fb4c4', '#8fc4c8', '#a8d6d0', '#5aa86c', '#6abb70', '#8ad482', '#2f7a4c', '#46985a', '#6cbc68', '#6a4a38', '#f4ead6', '#c8b8a4', '#d8604f', '#fff8e8'),
        pal('#3a7a44', '#4c9a4e', '#6cc060', '#7ccc68', '#90da76', '#8a6a44', '#5aa450', '#9ae47c', '#b8f094', '#f0675a', '#ffe27a', '#ffffff', '#c48cf0', '#fff6c8'),
        pal(*ETOILES, '#000', '#000', '#000', '#000', *OR),
    )


def forest():
    a, b, c = plans()
    a.degrade(0, 60, [2, 3, 4, 5]).rect(0, 60, L, H, 4)
    r = alea(3)
    for k in range(22):  # troncs perdus dans la brume
        x, w = r.randint(0, L), r.randint(3, 9)
        a.i[:60, (np.arange(w) + x) % L] = 3 if k % 3 else 2
        a.i[:60, x % L] = 4
    for k in range(26):
        x, y = r.randint(0, L), r.randint(-4, 12)
        for t in (-L, 0, L):
            a.ovale(x + t, y, r.randint(10, 22), r.randint(5, 10), 1 + k % 2)
    for x, w in ((-4, 22), (122, 15), (226, 26), (150, 7), (92, 6)):  # grands troncs
        for y in range(0, SOL):
            e = 0 if y < SOL - 12 else (y - SOL + 12) ** 2 // 26
            b.rect(x - e, y, w + 2 * e, 1, 2).rect(x - e, y, max(2, w // 4), 1, 4).rect(x + w // 4, y, w // 3, 1, 3)
            b.rect(x + w + e - 2, y, 2, 1, 1)
        for y in range(3, SOL, 7):
            b.rect(x + 3 + y % 5, y, max(1, w // 5), 1, 1)
    for k in range(50):  # voûte de feuilles
        x, y, e = r.randint(-6, L + 6), r.randint(-6, 9) + (6 if k % 5 == 0 else 0), r.randint(6, 13)
        b.ovale(x, y + 1, e, e * 0.6, 5).ovale(x - 1, y - 0.5, e * 0.85, e * 0.45, 6)
        if k % 2:
            b.ovale(x - 2, y - 1, e * 0.45, e * 0.2, 7)
    for k in range(34):  # fougères au pied
        x, e = k * 8 + r.randint(-3, 4), r.randint(4, 9)
        b.ovale(x, SOL + 1, e, e * 0.9, 5).ovale(x - 1, SOL + 1, e * 0.7, e * 0.6, 6)
    b.i[SOL:] = 0
    sol(b, [2, 3, 4, 3, 4], 7)
    herbes(b, 110, 2, 5, 9)
    socles(b, 6, 7, 8, 9, 'mou')
    for k in range(16):  # champignons
        x, y = r.randint(4, L - 6), r.randint(64, 110)
        b.rect(x, y, 2, 2, 12).rect(x - 1, y - 2, 4, 2, 10).rect(x, y - 2, 1, 1, 12)
    for x in (30, 78, 140, 190, 232):
        m = (np.abs(c.x - x + (c.y - 10) * 0.42) < 7 + c.y * 0.07) & (c.y < 104) & (0.86 - c.y / 170 > c.t)
        c.ou(m, JOUR + (x // 7) % 4)
    for k in range(40):  # lucioles
        x, y = r.randint(2, L - 2), r.randint(12, 104)
        c.i[y, x] = NUIT + k % 4
        c.i[y - 1, x] = c.i[y + 1, x] = c.i[y, x - 1] = c.i[y, x + 1] = NUIT + k % 4
    return (a, b, c), (
        pal('#2f6a5c', '#3c7c68', '#528f76', '#78ab88', '#a6cc9c'),
        pal('#2a2a34', '#48404a', '#5e5254', '#8a7a68', '#245a48', '#33785a', '#5aa46c'),
        pal('#1e4238', '#2a5a46', '#387050', '#447e58', '#64a468', '#5a4638', '#2f6a4a', '#5c9a60', '#7cb874', '#d85a4a', '#e8a04a', '#f8ecd8'),
        pal('#d8f070', '#a8d850', '#f0e080', '#78b048', '#000', '#000', '#000', '#000', '#38401c', '#2c361a', '#343c18', '#262e16'),
    )


def snow():
    a, b, c = plans()
    a.degrade(0, 58, [1, 2, 3, 4]).rect(0, 58, L, H, 4)
    bandes(a, 6, 40, 5, 16, 4)
    for x, h, w, g in ((30, 14, 46, 1), (100, 24, 38, 2), (170, 8, 56, 3), (236, 20, 44, 4)):
        pic(b, x, h, w, 3, 5, 2, SOL, g)
    crete(b, onde(5, 49, 3), 6, 5, 4)
    for x in list(range(4, 60, 10)) + list(range(128, 160, 8)) + list(range(206, 250, 9)):
        sapin(b, x, SOL - 2 + x % 3, 12 + x * 7 % 8, 8, 9 if x % 3 else 5, 10)
    sol(b, [5, 4, 5, 4, 5], 5, 1)
    r = alea(4)
    for k in range(20):  # congères
        x, y = r.randint(0, L), r.randint(62, 112)
        b.ovale(x, y, 5 + (y - 56) * 0.35, 1.5 + (y - 56) * 0.04, 3).ovale(x - 1, y - 1, 4 + (y - 56) * 0.33, 1.2 + (y - 56) * 0.04, 5)
    socles(b, 6, 7, 8, 9, 'pierre')
    for x, y, rx, ry in SOCLES:  # éclats de la glace
        for k in range(5):
            X = int(x - rx * 0.6 + k * rx * 0.3)
            b.trait([(X, y - ry * 0.4), (X + ry * 0.7, y + ry * 0.35)], 0.5, 10)
    for k in range(4):  # aurore boréale
        y = 10 + k * 8 + 5 * np.sin(2 * np.pi * (c.x * (1 + k % 2) / L + k * 0.3))
        c.ou((np.abs(c.y - y) < 7) & (np.abs(c.y - y) / 8 < c.t) & (c.y < 46), NUIT + k)
    rayons(c, 20, -20, (30, 42, 54, 66), 4, JOUR, 180)
    return (a, b, c), (
        pal('#9cc0e4', '#b2d0ec', '#c8dff3', '#e0effa', '#f4faff'),
        pal('#5a78a0', '#7c98c0', '#9cb8d8', '#b4cce4', '#f8fcff', '#d4e4f4', '#8aa4c4', '#3f7470', '#6aa094', '#5a4a48'),
        pal('#8ca4c8', '#a4bcd8', '#c0d4ea', '#dce8f6', '#f4f9ff', '#6a94c0', '#86b4dc', '#b4dcf2', '#d4f0fc', '#ffffff'),
        pal('#185848', '#20684a', '#24486c', '#443464', '#000', '#000', '#000', '#000', *OR),
    )


def dusk():
    a, b, c = plans()
    a.degrade(0, 60, [1, 2, 3, 4, 5]).rect(0, 60, L, H, 5)
    bandes(a, 8, 48, 6, 20, 7)
    bandes(a, 26, 52, 7, 12, 8)
    b.ovale(128, 52, 19, 19, 1).ovale(128, 52, 16, 16, 2)
    for y in (42, 47, 51):
        b.i[y, 108:148] = 0
    crete(b, onde(12, 46, 6), 4, 3, 5)
    crete(b, onde(17, 51, 4), 6, 5, 7)
    b.poly([(206, 18), (214, 18), (217, 54), (203, 54)], 7).rect(204, 12, 12, 7, 8).poly([(203, 12), (210, 6), (217, 12)], 7)  # phare
    b.rect(206, 13, 8, 4, 9).rect(204, 30, 13, 4, 6).rect(203, 42, 14, 4, 6)
    for x, h in ((20, 14), (32, 18), (42, 11), (150, 9), (160, 13), (238, 12)):
        b.rect(x, SOL - h, 9, h, 7).poly([(x - 1, SOL - h), (x + 4, SOL - h - 6), (x + 10, SOL - h)], 7).rect(x + 3, SOL - h + 4, 2, 3, 9)
    sol(b, [4, 3, 4, 3, 4], 14)
    herbes(b, 100, 2, 5, 15)
    socles(b, 6, 7, 8, 9, 'mou')
    ciel_nocturne(c, 46, 36)
    lueur(c, 128, 52, 46, FIXE, 26)
    lueur(c, 210, 15, 14, SOUFFLE)
    c.i[c.i > 15] = 0
    return (a, b, c), (
        pal('#5a4a90', '#84589a', '#b86a9a', '#ec8e8e', '#fcc08e', '#d8809c', '#f8a894'),
        pal('#ffd890', '#fff0c0', '#a46a9c', '#8a5890', '#744c84', '#5c4078', '#443064', '#fce8c8', '#ffd860'),
        pal('#3c3a4c', '#4c5450', '#66745a', '#788862', '#9aa870', '#5c4450', '#54604c', '#94a068', '#b4bc80'),
        pal(*ETOILES, '#5c3018', '#48240f', '#341a10', '#201008', '#000', '#000', '#000', '#000', '#806428', '#4c3c18', '#281e0c'),
    )


def dawn():
    a, b, c = plans()
    a.degrade(0, 58, [1, 2, 3, 4, 5]).rect(0, 58, L, H, 5)
    for x, y, e, g in ((60, 34, 18, 5), (190, 26, 22, 6), (120, 16, 13, 7)):
        cumulus(a, x, y, e, 6, 7, 8, g)
    b.rect(0, 45, L, SOL - 45, 1).degrade(45, SOL, [1, 2, 3])
    r = alea(6)
    for k in range(70):
        y = r.randint(46, SOL)
        x = r.randint(0, L)
        b.i[y, np.arange(x, x + 3 + (y - 45) // 2) % L] = 4 if k % 3 else 5
    for k in range(20):
        y = r.randint(45, SOL)
        b.i[y, (np.arange(3 + y % 9) + 92 - y % 5) % L] = 5
    b.poly([(170, 45), (196, 36), (228, 34), (256, 40), (256, 46), (170, 46)], 6).poly([(0, 45), (0, 39), (26, 41), (44, 45)], 6)
    b.rect(222, 22, 6, 14, 8).rect(221, 19, 8, 4, 9).rect(222, 27, 6, 3, 10)
    for x, k in ((66, 0), (140, 1), (118, 0)):  # barques
        b.poly([(x - 7, 48 + k), (x + 7, 48 + k), (x + 4, 51 + k), (x - 4, 51 + k)], 7).rect(x, 38 + k, 1, 10, 7)
        b.poly([(x + 1, 38 + k), (x + 7, 46 + k), (x + 1, 46 + k)], 9)
    for x in range(0, L, 6):  # la haie du quai
        b.ovale(x, SOL + 1, 5, 4 + x * 5 % 3, 11).ovale(x - 1, SOL, 3, 2, 12)
    b.i[SOL:] = 0
    sol(b, [4, 3, 4, 5, 4], 16)
    herbes(b, 80, 2, 5, 17)
    socles(b, 6, 7, 8, 9, 'mou')
    for k in range(36):
        x, y = r.randint(3, L - 3), r.randint(62, 112)
        b.i[y, x] = 10 + k % 3
        if y > 84:
            b.i[y - 1, x] = b.i[y, x + 1] = 10 + k % 3
    ciel_nocturne(c)
    rayons(c, 92, 46, (200, 222, 244, 266, 288, 310, 332), 5, JOUR, 110, 46)
    lueur(c, 92, 45, 30, JOUR, 24)
    return (a, b, c), (
        pal('#8ab4e0', '#b4c0e4', '#dcc4dc', '#f8d0c4', '#fee8c4', '#fff6ec', '#fce0d8', '#e8bcc8'),
        pal('#7ca4cc', '#6c98c8', '#5c8cc4', '#a8c8e0', '#fff0cc', '#a090b8', '#6a4a58', '#f4ece0', '#fffaf0', '#e07060', '#5c8c5c', '#8cb86c'),
        pal('#5a7a50', '#74985a', '#94b868', '#a8c874', '#c4dc8c', '#947050', '#7ca05c', '#c0dc88', '#dcf0a8', '#f08a7a', '#fff0a0', '#ffffff'),
        pal(*ETOILES, '#000', '#000', '#000', '#000', '#5c3c20', '#48301c', '#342416', '#20160e'),
    )


def sand():
    a, b, c = plans()
    a.degrade(0, 58, [1, 2, 3, 4, 5]).rect(0, 58, L, H, 5)
    bandes(a, 12, 46, 6, 12, 14)
    crete(b, onde(21, 42, 7, (1, 2)), 2, 3, 1)
    for x, h in ((24, 24), (38, 15), (52, 28), (150, 20), (228, 30), (242, 17)):  # colonnes brisées
        b.rect(x, SOL - h, 7, h, 7).rect(x, SOL - h, 2, h, 8).rect(x + 5, SOL - h, 2, h, 6)
        b.rect(x - 1, SOL - h, 9, 2, 8).rect(x + 3, SOL - h + 6, 1, h, 6).poly([(x + 3, SOL - h - 1), (x + 9, SOL - h - 1), (x + 9, SOL - h + 4)], 0)
    b.rect(22, SOL - 27, 40, 4, 7).rect(22, SOL - 27, 40, 1, 8).rect(22, SOL - 24, 40, 1, 6)
    crete(b, onde(25, 51, 5, (1, 2, 3)), 4, 5, 3)
    b.poly([(96, 53), (112, 33), (130, 53)], 7).poly([(112, 33), (130, 53), (117, 53)], 6)  # pyramide de pages
    for y in range(36, 53, 3):
        b.i[y, 113 - (y - 33) * 16 // 20 : 112 + (y - 33) // 4] = 8
    sol(b, [5, 4, 5, 4, 5], 24, 1)
    for k in range(13):  # rides du sable
        y = SOL + 4 + k * k * 0.36 + k
        w = y + 1.6 * np.sin(b.x * 0.09 + k * 1.7)
        b.ou((np.abs(b.y - w) < 0.6) & ((b.x + k * 37) % 97 < 70), 3)
    socles(b, 6, 7, 8, 9)
    r = alea(8)
    for k in range(15):  # cailloux et feuilles de papier
        x, y = r.randint(2, L - 8), r.randint(62, 112)
        b.rect(x, y, 3 + y // 40, 2, 10).rect(x, y, 2 + y // 40, 1, 11)
    ciel_nocturne(c, 70)
    rayons(c, 200, -16, (60, 74, 88, 102, 116, 130), 3.4, JOUR, 200)
    lueur(c, 200, 4, 30, JOUR)
    return (a, b, c), (
        pal('#58b0dc', '#80c4e2', '#a8d8e4', '#d0e6dc', '#f4eccc', '#fff8e8'),
        pal('#d09c60', '#dcac6c', '#ecc484', '#e8bc78', '#f8dc9c', '#a8845c', '#d8bc90', '#f8e8c4'),
        pal('#b48450', '#c89a5c', '#dcb272', '#ecc888', '#f8dca0', '#a87848', '#d0a262', '#f4d896', '#fff0bc', '#a08868', '#fffaf0'),
        pal(*ETOILES, '#000', '#000', '#000', '#000', *OR),
    )


def marsh():
    a, b, c = plans()
    a.degrade(0, 58, [1, 2, 3, 4]).rect(0, 58, L, H, 4)
    r = alea(11)
    for k in range(18):
        x, h = r.randint(0, L), r.randint(16, 44)
        a.i[SOL - h : 60, (np.arange(2 + k % 3) + x) % L] = 2
        for j in range(3):
            y = SOL - h + 4 + j * 6
            a.i[y, (np.arange(10) + x - (10 if j % 2 else 0)) % L] = 2
    for x, h, s in ((22, 50, 1), (232, 54, -1), (140, 34, 1)):  # arbres morts
        b.poly([(x - 4, SOL), (x - 2, SOL - h), (x + 2, SOL - h), (x + 5, SOL)], 1).rect(x - 2, SOL - h, 1, h, 2)
        for j, (dx, dy) in enumerate(((16, 12), (-15, 9), (12, 16), (-9, 13))):
            y = SOL - h + 6 + j * 8
            b.trait([(x, y), (x + dx * s * 0.6, y - dy * 0.4), (x + dx * s, y - dy)], 1.1, 1)
            b.trait([(x + dx * s * 0.6, y - dy * 0.4), (x + dx * s * 1.2, y - dy * 0.3)], 0.6, 1)
            b.trait([(x + dx * s, y - dy), (x + dx * s, y - dy + 7)], 0.5, 4)  # mousses pendantes
    for k in range(90):  # roseaux
        x, h = r.randint(0, L), r.randint(6, 17)
        b.trait([(x, SOL), (x + r.randint(-2, 3), SOL - h)], 0.5, 3 if k % 3 else 4)
        if k % 6 == 0:
            b.rect(x - 1, SOL - h - 2, 2, 5, 5)
    sol(b, [3, 2, 3, 4, 3], 31)
    for x, y, rx, ry in ((90, 64, 40, 4), (228, 88, 40, 7), (140, 98, 26, 6), (12, 78, 30, 5)):  # flaques
        b.ovale(x, y, rx, ry, 1).ovale(x, y + 0.6, rx - 2, ry - 1, 10)
        for j in range(3):
            b.rect(int(x - rx * 0.5 + j * 9), int(y - 1 + j % 2 * 2), 8, 1, 11)
        b.ovale(x + rx * 0.4, y, 5, 1.6, 12).ovale(x + rx * 0.4 - 1, y - 0.4, 2, 0.8, 5)
    herbes(b, 90, 2, 5, 32)
    socles(b, 6, 7, 8, 9, 'mou')
    for k in range(5):  # nappes de brume
        y = 40 + k * 14 + 4 * np.sin(2 * np.pi * (c.x * (1 + k % 3) / L + k * 0.27))
        e = 5 + 3 * np.sin(2 * np.pi * (c.x * (1 + k % 2) / L + k * 0.6))
        c.ou((np.abs(c.y - y) < e) & (np.abs(c.y - y) / 8.5 < c.t), FIXE + k % 4)
    for k in range(18):  # feux follets
        x, y = r.randint(4, L - 4), r.randint(36, 100)
        c.ovale(x, y, 1.6, 1.6, SOUFFLE + k % 3)
    return (a, b, c), (
        pal('#5c7a78', '#74928a', '#92aa98', '#b4c4a8'),
        pal('#2c3a3c', '#4c5e58', '#4a6a4c', '#6c8a58', '#7a5a40'),
        pal('#2a403c', '#3c5a48', '#4c6c50', '#5c7e58', '#80a468', '#4a4438', '#4a6a4a', '#7c9c64', '#9cb87c', '#46707c', '#78a0a0', '#5c9450'),
        pal('#000', '#000', '#000', '#000', '#2c342e', '#242c28', '#30382e', '#1e2622', '#000', '#000', '#000', '#000', '#6ca46c', '#508c78', '#84a050'),
    )


def lava():
    a, b, c = plans()
    a.degrade(0, 60, [1, 2, 3, 4, 5]).rect(0, 60, L, H, 5)
    r = alea(12)
    for k in range(18):  # fumées
        x, y = r.randint(0, L), r.randint(-2, 26)
        for t in (-L, 0, L):
            a.ovale(x + t, y, r.randint(14, 30), r.randint(4, 9), 1 + k % 3, 0.5)
    b.poly([(60, 56), (104, 14), (112, 17), (122, 13), (170, 56)], 2).poly([(118, 15), (122, 13), (170, 56), (132, 56)], 1)
    b.poly([(104, 14), (112, 17), (122, 13), (118, 19), (108, 20)], 6)
    for pts in ([(112, 18), (109, 27), (114, 36), (106, 56)], [(116, 18), (122, 30), (120, 40), (130, 56)], [(107, 19), (98, 32), (90, 56)]):
        b.trait(pts, 1.6, 5).trait(pts, 0.7, 6)
    for x, h, w, g in ((10, 24, 30, 21), (206, 28, 26, 22), (244, 18, 30, 23)):
        pic(b, x, h, w, 3, None, 1, SOL, g)
    b.degrade(52, SOL, [5, 6])
    sol(b, [3, 2, 3, 4, 3], 41)
    for k in range(17):  # fissures de lave
        x, y = r.randint(0, L), r.randint(60, 114)
        pts = [(x, y)]
        for _ in range(4):
            pts.append((pts[-1][0] + r.randint(5, 13), pts[-1][1] + r.randint(-3, 4)))
        b.trait(pts, 0.6 + (y - 56) / 60, 10).trait(pts, 0.3 + (y - 56) / 120, 11)
    socles(b, 6, 7, 8, 9, 'pierre')
    d = np.clip((c.y - 34) / 50, 0, 1) * (c.y < 70)
    c.ou((d > c.t + 0.05), SOUFFLE + 1)
    lueur(c, 113, 14, 34, FIXE, 26)
    for k in range(46):  # braises
        x, y = r.randint(1, L - 1), r.randint(4, 108)
        c.i[y, x] = SOUFFLE + k % 3
    return (a, b, c), (
        pal('#2c1826', '#40202c', '#5c2a30', '#843a30', '#b85434'),
        pal('#241822', '#382430', '#4a3038', '#5e4044', '#f07028', '#ffd060'),
        pal('#20161e', '#3a2a30', '#4e3a3e', '#5c4648', '#6e5654', '#2c1e26', '#4a383e', '#7c6462', '#988078', '#e05820', '#ffc850'),
        pal('#000', '#000', '#000', '#000', '#804018', '#5c2c10', '#401c0a', '#241006', '#000', '#000', '#000', '#000', '#a05020', '#481c0a', '#c07830'),
    )


def englouti():
    a, b, c = plans()
    a.degrade(0, 60, [5, 4, 3, 2, 1]).rect(0, 60, L, H, 1)
    r = alea(13)
    for k in range(9):  # ruines au loin, dans le bleu
        x, h = k * 29 + r.randint(0, 9), r.randint(18, 40)
        a.i[SOL - h : 60, (np.arange(8) + x) % L] = 2
        a.i[SOL - h : SOL - h + 3, (np.arange(12) + x - 2) % L] = 2
    for x, h in ((14, 48), (44, 36), (222, 50)):  # colonnes
        b.rect(x, SOL - h, 11, h, 2).rect(x, SOL - h, 3, h, 3).rect(x + 8, SOL - h, 3, h, 1).rect(x - 2, SOL - h, 15, 3, 3)
        for j in range(5, h, 9):
            b.rect(x + 1, SOL - h + j, 9, 1, 1)
    b.rect(8, SOL - 52, 52, 5, 2).rect(8, SOL - 52, 52, 1, 3)
    for x in (120, 128, 154, 196, 206, 246, 78, 86):  # algues
        h = 16 + x % 23
        for j in range(h):
            X = int(x + 2.4 * np.sin(j * 0.35 + x))
            b.rect(X, SOL - j, 3 if j < h - 5 else 2, 1, 5 if j % 4 else 6)
    for x, y, s in ((100, 20, 1), (108, 24, 1), (92, 26, 1), (176, 34, -1), (184, 30, -1)):  # poissons
        b.ovale(x, y, 3.4, 1.8, 7).poly([(x - 3 * s, y), (x - 6 * s, y - 2), (x - 6 * s, y + 3)], 7).rect(x + s * 2, y - 1, 1, 1, 8)
    sol(b, [3, 4, 3, 4, 5], 51)
    for k in range(10):
        x, y = r.randint(4, L - 8), r.randint(62, 112)
        b.ovale(x, y, 4, 2.5, 10).ovale(x - 1, y - 0.6, 2.5, 1.3, 11)
        b.rect(x + 9, y - 3, 1, 4, 12).rect(x + 7, y - 4, 1, 4, 12).rect(x + 11, y - 5, 1, 6, 12)  # corail
    socles(b, 6, 7, 8, 9, 'pierre')
    v = np.sin(c.x * 2 * np.pi * 6 / L + 1.6 * np.sin(c.y * 0.16)) + np.sin(c.x * 2 * np.pi * 9 / L - c.y * 0.23 + 1.3 * np.sin(c.y * 0.09))
    c.ou((np.abs(v) < 0.22 + (c.y - 50) / 300) & (c.y > 50), FIXE + 1)  # reflets de la surface sur le fond
    for k, x in enumerate((60, 110, 168, 216)):
        c.ou((np.abs(c.x - x - c.y * 0.3) < 6 + c.y * 0.12) & (0.75 - c.y / 90 > c.t) & (c.y < 58), FIXE + k)
    for k in range(26):  # bulles
        x, y = r.randint(3, L - 3), r.randint(6, 106)
        c.i[y - 1, x] = c.i[y + 1, x] = c.i[y, x - 1] = c.i[y, x + 1] = SOUFFLE + k % 3
    return (a, b, c), (
        pal('#123c58', '#1c4e6e', '#286684', '#3a84a0', '#5aa8bc'),
        pal('#1a4458', '#2e6478', '#5c98a4', '#1c4a5c', '#1f7a6c', '#46b08c', '#f0a04c', '#1a2438'),
        pal('#143c50', '#1f5068', '#2e687c', '#3c7c8c', '#5498a0', '#1c4458', '#2c6074', '#5c9ca4', '#88c4bc', '#24586c', '#4c8490', '#e07888'),
        pal('#000', '#000', '#000', '#000', '#16383e', '#1a3c42', '#143236', '#102c32', '#000', '#000', '#000', '#000', '#6ca8b0', '#508c98', '#88c0c4'),
    )


def bibli():
    a, b, c = plans()
    a.rect(0, 0, L, H, 1)
    r = alea(14)
    for y in range(-6, 60, 15):  # rayonnages du fond
        for x in range(0, L, 3):
            h = r.randint(8, 12)
            a.i[max(0, y + 12 - h) : max(0, y + 12), x : x + 2] = 3 + r.randint(0, 5)
        a.rect(0, y + 12, L, 2, 2)
    for x in (0, 64, 128, 192):
        a.rect(x, 0, 5, 60, 2)
    for x, w in ((0, 44), (208, 48)):  # deux grandes bibliothèques, tout près
        b.rect(x, 0, w, SOL, 1).rect(x + 2, 0, w - 4, SOL, 2)
        for y in range(0, SOL, 14):
            X = x + 4
            while X < x + w - 6:
                k = r.randint(2, 5)
                h = r.randint(8, 12)
                q = 5 + r.randint(0, 6)
                b.rect(X, y + 12 - h, k, h, q).rect(X, y + 12 - h + 2, k, 1, 11)
                X += k + (1 if r.rand() < 0.2 else 0)
            b.rect(x + 2, y + 12, w - 4, 2, 3).rect(x + 2, y + 12, w - 4, 1, 4)
        b.rect(x, 0, 3, SOL, 3).rect(x + w - 3, 0, 3, SOL, 3).rect(x + w - 3, 0, 1, SOL, 4)
    b.poly([(66, 2), (69, 2), (80, SOL), (77, SOL)], 4).poly([(84, 2), (87, 2), (98, SOL), (95, SOL)], 4)  # échelle
    for y in range(8, SOL, 8):
        b.rect(66 + y // 5, y, 18, 2, 3)
    b.rect(150, 40, 26, 3, 4).rect(152, 43, 2, 13, 3).rect(172, 43, 2, 13, 3)  # pupitre, bougie
    b.poly([(154, 39), (163, 36), (163, 40)], 12).poly([(172, 39), (163, 36), (163, 40)], 12).rect(170, 31, 3, 9, 12).rect(171, 28, 1, 3, 13)
    sol(b, [3, 4, 3, 4], 61, 0)
    perspective(b, 2, lignes=(1,))
    for k in range(30):
        x, y = r.randint(0, L), r.randint(60, 114)
        b.rect(x, y, 1, 4, 2)
    for x, y, rx, ry in SOCLES:  # deux tapis ronds
        b.ovale(x + 2, y + 2, rx * 1.03, ry * 1.05, 1).ovale(x, y, rx, ry, 6).ovale(x, y, rx * 0.9, ry * 0.88, 7).ovale(x, y, rx * 0.82, ry * 0.79, 8)
        b.ovale(x, y, rx * 0.5, ry * 0.5, 7).ovale(x, y, rx * 0.42, ry * 0.42, 9)
        for k in range(24):
            q = k * 2 * np.pi / 24
            b.ovale(x + np.cos(q) * rx * 0.67, y + np.sin(q) * ry * 0.65, 1.4, 0.8, 9)
    lueur(c, 171, 30, 40, SOUFFLE - 0)
    c.i[c.i > 15] = 0
    lueur(c, 60, 10, 30, FIXE)
    lueur(c, 236, 14, 34, FIXE)
    for k in range(30):  # poussière dorée
        c.i[r.randint(4, 106), r.randint(0, L)] = SOUFFLE + k % 3
    return (a, b, c), (
        pal('#2e2434', '#46343c', '#5a4250', '#4a4a60', '#6a5048', '#4c5a54', '#6c5a4c'),
        pal('#241a24', '#33242a', '#6a4636', '#96684a', '#a84c48', '#4c6c94', '#5c8464', '#c09a50', '#7a5480', '#c8b494', '#e8d4a0', '#fff4dc', '#ffc850'),
        pal('#4a3430', '#5e4438', '#7c5a44', '#8c6a4e', '#a88460', '#c8a058', '#8c3c44', '#b45450', '#e8c070'),
        pal('#000', '#000', '#000', '#000', '#382818', '#2a1e12', '#1c140c', '#100b06', '#000', '#000', '#000', '#000', '#70501c', '#4c3614', '#281c0a'),
    )


def blanc():
    a, b, c = plans()
    a.rect(0, 0, L, H, 1)
    for x in range(0, L, 16):  # un cahier vide
        a.rect(x, 0, 1, H, 2)
    for y in range(4, H, 16):
        a.rect(0, y, L, 1, 2)
    d = np.hypot(a.x - 128, (a.y - 60) * 1.6)
    a.ou((d < 90) & (1 - d / 90 > a.t), 3)
    # des croquis que personne n'a finis
    m = 5
    b.trait([(20, 56), (20, 34), (36, 20), (52, 34), (52, 48)], 0.6, m).trait([(20, 34), (44, 34)], 0.6, m).trait([(30, 56), (30, 44), (38, 44)], 0.6, m)
    for k in range(40, 54, 4):
        b.rect(52, k + 8, 1, 2, 4)
    for q in np.linspace(0, 5.2, 60):  # un arbre
        b.i[int(26 + 14 * np.sin(q)), int(140 + 16 * np.cos(q))] = m
    b.trait([(138, 40), (138, 56)], 0.6, m).trait([(143, 40), (143, 50)], 0.6, 4)
    b.trait([(196, 56), (210, 26), (216, 38), (224, 18), (232, 34)], 0.6, m)
    for k in range(8):
        b.rect(232 + k * 3, 36 + k * 2, 1, 1, 4)
    for x, y, w in ((74, 24, 30), (74, 30, 22), (170, 14, 18)):  # lignes d'écriture
        for k in range(0, w, 3):
            b.rect(x + k, y - (k * 7 % 3), 2, 1 + k % 2, 4)
    sol(b, [5, 4, 5], 71, 0)
    perspective(b, 3)
    b.ou((b.y >= SOL) & (b.i == 3) & ((b.x // 5 + b.y // 5) % 3 == 0), 5)
    for x, y, rx, ry in SOCLES:
        b.ovale(x + 2, y + 2, rx, ry, 2).ovale(x, y, rx, ry, 6).ovale(x, y, rx * 0.95, ry * 0.92, 5)
        b.ovale(x, y, rx * 0.72, ry * 0.7, 7).ovale(x, y, rx * 0.68, ry * 0.66, 5)
        k = np.arctan2((b.y - y) / ry, (b.x - x) / rx)
        b.ou((np.hypot((b.x - x) / rx, (b.y - y) / ry) <= 1) & (np.hypot((b.x - x) / rx, (b.y - y) / ry) > 0.95) & ((k * 12).astype(int) % 5 == 0), 5)
    r = alea(15)
    for k in range(24):
        c.ovale(r.randint(4, L - 4), r.randint(8, 104), 1.4, 1.4, SOUFFLE + k % 3)
    return (a, b, c), (
        pal('#e4e4f0', '#d6d8ea', '#f2f2fa'),
        pal('#b0b4d0', '#c0c4dc', '#c8cce0', '#a8acd0', '#8088b8'),
        pal('#b4b8d4', '#c4c8e0', '#d0d4e8', '#e8e8f4', '#f6f6fd', '#8890bc', '#b0b8e0'),
        pal('#000', '#000', '#000', '#000', '#000', '#000', '#000', '#000', '#000', '#000', '#000', '#000', '#404870', '#503c60', '#305060'),
    )


def int_():
    a, b, c = plans()
    a.rect(0, 0, L, H, 1)
    for x in range(0, L, 16):  # papier peint
        a.rect(x, 0, 8, H, 2)
        for y in range(4, 60, 14):
            a.rect(x + 3, y + x // 16 % 2 * 7, 2, 2, 3).rect(x + 2, y + 2 + x // 16 % 2 * 7, 4, 1, 3)
    b.rect(0, 40, L, SOL - 40, 3).rect(0, 40, L, 2, 4).rect(0, 38, L, 2, 2).rect(0, 53, L, 3, 2)  # boiseries
    for x in range(0, L, 22):
        b.rect(x + 4, 44, 14, 7, 2).rect(x + 5, 45, 12, 5, 4)
    b.rect(120, 4, 44, 32, 2).rect(122, 6, 40, 28, 6).degrade(6, 34, [6, 7])  # fenêtre
    b.i[6:34, :122] = 0
    b.i[6:34, 162:] = 0
    b.ovale(134, 33, 12, 7, 8).ovale(153, 34, 12, 9, 8).rect(120, 34, 44, 3, 4).rect(141, 6, 2, 28, 2).rect(122, 19, 40, 2, 2)
    b.poly([(112, 2), (126, 2), (118, 36), (112, 36)], 5).poly([(172, 2), (158, 2), (166, 36), (172, 36)], 5).rect(110, 0, 64, 3, 2)
    b.rect(202, 8, 22, 17, 2).rect(204, 10, 18, 13, 9).ovale(213, 20, 7, 4, 8).ovale(209, 13, 2, 2, 10)  # tableau
    b.rect(12, 24, 34, 32, 2).rect(14, 26, 30, 28, 3)  # buffet
    for y in (28, 41):
        b.rect(16, y, 12, 11, 4).rect(30, y, 12, 11, 4).rect(26, y + 5, 1, 2, 10).rect(31, y + 5, 1, 2, 10)
    b.rect(18, 16, 6, 8, 5).ovale(21, 13, 5, 5, 8).rect(34, 18, 7, 6, 10)
    sol(b, [3, 4, 3, 4], 81, 0)
    for k, y in enumerate((57, 60, 64, 69, 75, 82, 90, 99, 109)):  # parquet
        b.rect(0, y, L, 1, 2)
        for x in range((k * 47) % 60, L, 60 + k * 5):
            b.rect(x, y, 1, 4 + k, 2)
    for x, y, rx, ry in SOCLES:
        b.ovale(x + 2, y + 2, rx * 1.03, ry * 1.05, 1).ovale(x, y, rx, ry, 6).ovale(x, y, rx * 0.9, ry * 0.88, 7).ovale(x, y, rx * 0.8, ry * 0.77, 8)
        b.ovale(x, y, rx * 0.5, ry * 0.48, 9)
    for k in range(3):  # le jour entre par la fenêtre
        c.ou((np.abs(c.x - 142 + (c.y - 20) * 0.75) < 17 + c.y * 0.1) & (c.y > 34) & (c.y < 100) & (0.7 - c.y / 200 > c.t), JOUR + 1)
    lueur(c, 37, 20, 24, FIXE)
    return (a, b, c), (
        pal('#ecd8b4', '#f2e2c2', '#dcb890'),
        pal('#3a2430', '#74503c', '#a87650', '#c89468', '#c85a54', '#a8dcf4', '#dcf2fa', '#6cae68', '#f0e4b8', '#ffd870'),
        pal('#7a5038', '#a06c44', '#c48c58', '#d29c66', '#e4b880', '#8c4048', '#e8c078', '#c05c58', '#d8786c'),
        pal('#000', '#000', '#000', '#000', '#3c2c14', '#2c200f', '#1e160a', '#120d06', '#000', '#4c4428', '#000', '#000'),
    )


def cave():
    a, b, c = plans()
    a.rect(0, 0, L, H, 2)
    r = alea(16)
    for k in range(150):  # paroi
        x, y, w = r.randint(0, L), r.randint(0, 60), r.randint(5, 16)
        for t in (-L, 0, L):
            a.ovale(x + t, y + 1, w, w * 0.5, 1).ovale(x + t, y, w, w * 0.5, 2 + k % 2).ovale(x + t - 1, y - 1, w * 0.6, w * 0.2, 3 + (k % 4 == 0))
    for k in range(30):  # stalactites et colonnes
        x, h, w = k * 9 + r.randint(-3, 4), r.randint(8, 30), r.randint(3, 7)
        if 126 < x < 206:
            h //= 2
        b.poly([(x - w, 0), (x + w, 0), (x, h)], 2).poly([(x - w, 0), (x - w + 3, 0), (x, h)], 4).poly([(x + w - 3, 0), (x + w, 0), (x, h)], 1)
    for k in range(16):
        x, h, w = k * 17 + r.randint(-5, 6), r.randint(6, 20), r.randint(4, 8)
        b.poly([(x - w, SOL), (x + w, SOL), (x, SOL - h)], 2).poly([(x - w, SOL), (x - w + 3, SOL), (x, SOL - h)], 4)
        b.poly([(x + w - 3, SOL), (x + w, SOL), (x, SOL - h)], 1)
    cristaux = ((112, 54, 1), (136, 55, 0.7), (232, 54, 1.2), (26, 55, 0.8))
    for x, y, e in cristaux:
        for dx, h, w in ((-7, 14, 3), (0, 24, 4), (7, 17, 3), (12, 9, 2)):
            X, hh, ww = x + dx * e, h * e, w * e
            b.poly([(X - ww, y), (X - ww, y - hh * 0.7), (X, y - hh), (X + ww, y - hh * 0.7), (X + ww, y)], 6)
            b.poly([(X - ww, y), (X - ww, y - hh * 0.7), (X, y - hh), (X, y)], 7).trait([(X - ww + 1, y - hh * 0.6), (X - 1, y - hh * 0.9)], 0.5, 8)
    sol(b, [2, 3, 2, 3, 4], 91)
    for k in range(26):
        x, y = r.randint(2, L - 8), r.randint(60, 112)
        e = 2 + (y - 56) * 0.08
        b.ovale(x, y + 1, e * 1.3, e * 0.7, 1).ovale(x, y, e * 1.2, e * 0.65, 4).ovale(x - 1, y - 0.7, e * 0.7, e * 0.3, 5)
    socles(b, 6, 7, 8, 9, 'pierre')
    for x, y, e in cristaux:
        d = np.hypot(c.x - x - 2, (c.y - y + 10) * 1.1) / (30 * e) * 3 + (c.t - 0.5) * 0.9
        k = np.clip(d, 0, 9).astype(int)
        m = (k < 3) & (c.i == 0)
        c.i[m] = SOUFFLE + k[m]
    for k in range(26):
        c.i[r.randint(6, 106), r.randint(0, L)] = SOUFFLE
    return (a, b, c), (
        pal('#1e1a34', '#2a2444', '#362f54', '#463e68'),
        pal('#241f3c', '#443c62', '#4c446c', '#6c6490', '#8c84b0', '#2c8c9c', '#5cd0d0', '#d8fff8'),
        pal('#1c1830', '#322c4c', '#3e3860', '#4c4672', '#645c8c', '#2a2444', '#443e66', '#6c6696', '#8c86b4'),
        pal('#000', '#000', '#000', '#000', '#000', '#000', '#000', '#000', '#000', '#000', '#000', '#000', '#206068', '#144048', '#0a2428'),
    )


def tower():
    a, b, c = plans()
    a.degrade(0, 60, [1, 2, 3]).rect(0, 60, L, H, 3)
    etoiles(a, 58, 90, 5, 4, 6)
    a.ovale(76, 20, 11, 11, 5).ovale(80, 17, 10, 10, 1)  # croissant
    b.rect(0, 0, L, SOL, 2)
    for y in range(0, SOL, 8):  # pierres
        b.rect(0, y, L, 1, 1)
        for x in range((y // 8 % 2) * 10, L, 20):
            b.rect(x, y, 1, 8, 1).rect(x + 1, y + 1, 18, 1, 3)
    for x in (56, 120, 184, 248):  # hautes fenêtres : la nuit derrière
        m = ((b.x - x) ** 2 / 14**2 + (b.y - 20) ** 2 / 16**2 <= 1) | ((np.abs(b.x - x) <= 14) & (b.y > 20) & (b.y < 46))
        n = ((b.x - x) ** 2 / 11**2 + (b.y - 20) ** 2 / 13**2 <= 1) | ((np.abs(b.x - x) <= 11) & (b.y > 20) & (b.y < 44))
        b.ou(m, 4).ou(n, 0).rect(x, 8, 1, 36, 4).rect(x - 11, 26, 23, 1, 4)
    for x in (24, 88, 152, 216):  # colonnes et bannières
        b.rect(x - 7, 0, 14, SOL, 1).rect(x - 6, 0, 12, SOL, 3).rect(x - 5, 0, 3, SOL, 5).rect(x + 3, 0, 3, SOL, 2)
        b.rect(x - 9, SOL - 6, 18, 6, 4).rect(x - 9, SOL - 6, 18, 1, 5)
        b.poly([(x - 5, 6), (x + 5, 6), (x + 5, 34), (x, 29), (x - 5, 34)], 6).rect(x - 5, 6, 10, 1, 7).ovale(x, 17, 3.4, 2.6, 7).ovale(x, 17, 1.4, 1.4, 1)
    sol(b, [3, 4, 3], 101, 0)
    perspective(b, 2, pas=22)
    yy = np.digitize(b.y - SOL, (0, 2, 6, 12, 21, 34, 52))
    xx = np.floor(((b.x - 128) * (SOL - 30) / np.maximum(1, b.y - 30)) / 22).astype(int)
    b.ou((b.y >= SOL) & ((xx + yy) % 2 == 0) & (b.i != 2), 5)
    for x, y, rx, ry in SOCLES:  # deux cercles gravés
        b.ovale(x + 2, y + 3, rx, ry, 1).ovale(x, y + 2, rx, ry, 6).ovale(x, y, rx, ry, 7).ovale(x, y, rx * 0.93, ry * 0.9, 8)
        b.ovale(x, y, rx * 0.74, ry * 0.72, 10).ovale(x, y, rx * 0.7, ry * 0.67, 8).ovale(x, y, rx * 0.46, ry * 0.42, 9)
        for k in range(12):
            q = k * np.pi / 6
            b.ovale(x + np.cos(q) * rx * 0.83, y + np.sin(q) * ry * 0.81, 1.8, 1, 10)
    for x in (56, 120, 184, 248):
        m = (np.abs(c.x - x + (c.y - 26) * 0.5) < 11 + c.y * 0.05) & (c.y > 10) & (c.y < 104) & (0.62 - c.y / 210 > c.t)
        c.ou(m, FIXE + (x // 64) % 4)
    for x, y, rx, ry in SOCLES:
        d = np.hypot((c.x - x) / rx, (c.y - y) / ry)
        c.ou((d < 0.76) & (d > 0.66), SOUFFLE)
        c.ou((d < 1.15) & (d >= 0.76) & ((1.15 - d) * 1.6 > c.t), SOUFFLE + 2)
    return (a, b, c), (
        pal('#141030', '#221a4c', '#3a2a74', '#8c80d0', '#f0e8ff'),
        pal('#1e1838', '#30285a', '#403874', '#5a5094', '#7c72b8', '#8c3478', '#f0a0d8'),
        pal('#18132c', '#2c2450', '#3c3468', '#443c74', '#544a88', '#241c44', '#4c4484', '#5c5498', '#7068b0', '#d070d8'),
        pal('#000', '#000', '#000', '#000', '#24204c', '#1e1a40', '#28204c', '#1a1638', '#000', '#000', '#000', '#000', '#702c78', '#000', '#341440'),
    )


def phare():
    a, b, c = plans()
    a.degrade(0, 46, [1, 2, 3, 4])
    for x, y, e, g in ((30, 26, 16, 21), (130, 32, 20, 22), (210, 18, 14, 23)):
        cumulus(a, x, y, e, 6, 7, 8, g)
    a.i[46:] = 0
    a.degrade(46, 62, [9, 10]).rect(0, 62, L, H, 10)
    r = alea(17)
    for k in range(60):
        x, y = r.randint(0, L), r.randint(47, 60)
        a.i[y, np.arange(x, x + 4 + y % 5) % L] = 11
    for x in (0, 78, 156, 234):  # piliers de la galerie
        b.rect(x, 0, 15, SOL, 1).rect(x + 1, 0, 13, SOL, 3).rect(x + 2, 0, 3, SOL, 4).rect(x + 10, 0, 4, SOL, 2)
        b.rect(x - 3, 0, 21, 5, 3).rect(x - 3, 4, 21, 1, 1).rect(x - 2, SOL - 8, 19, 8, 3).rect(x - 2, SOL - 8, 19, 1, 4)
    b.rect(0, 40, L, 3, 3).rect(0, 40, L, 1, 4).rect(0, 43, L, 1, 1).rect(0, 53, L, 3, 3).rect(0, 53, L, 1, 4)  # balustrade
    for x in range(4, L, 8):
        b.rect(x, 44, 3, 9, 3).rect(x, 44, 1, 9, 4).rect(x + 2, 46, 1, 5, 2)
    b.rect(0, 0, L, 3, 3)
    sol(b, [3, 4, 3, 4], 111, 0)
    perspective(b, 2, pas=30)
    for k in range(40):
        x, y = r.randint(0, L), r.randint(60, 114)
        b.rect(x, y, 2 + y // 40, 1, 5 if k % 2 else 2)
    for x, y, rx, ry in SOCLES:  # rose des vents
        b.ovale(x + 2, y + 3, rx, ry, 1).ovale(x, y + 2, rx, ry, 6).ovale(x, y, rx, ry, 7).ovale(x, y, rx * 0.93, ry * 0.9, 8)
        b.ovale(x, y, rx * 0.76, ry * 0.74, 9).ovale(x, y, rx * 0.71, ry * 0.68, 8)
        for k in range(8):
            q, l = k * np.pi / 4, 0.62 if k % 2 == 0 else 0.4
            u = lambda d, s: (x + np.cos(q + d) * rx * s, y + np.sin(q + d) * ry * s)
            b.poly([u(0, l), u(0.4, 0.16), u(0, 0)], 9).poly([u(0, l), u(-0.4, 0.16), u(0, 0)], 10)
    ciel_nocturne(c, 50, 38)
    for k, x in enumerate((46, 124, 202)):
        c.ou((np.abs(c.x - x + (c.y - 20) * 0.7) < 24) & (c.y > 56) & (c.y < 110) & (0.95 - c.y / 150 > c.t), JOUR + k)
    return (a, b, c), (
        pal('#5a9cdc', '#80b8e8', '#a8d2f0', '#d4ecf8', '#fff', '#ffffff', '#ecf4fc', '#c4d8ec', '#4a88c4', '#3872b0', '#a4d0ec'),
        pal('#8a7258', '#b89c78', '#dcc8a0', '#f4e8c8'),
        pal('#94785c', '#b89a74', '#d4bc94', '#e0ccA4', '#f0e2c0', '#a4845c', '#c8a878', '#ecdcb4', '#c86c50', '#e8a070'),
        pal(*ETOILES, '#000', '#000', '#000', '#000', '#3c3418', '#3c3418', '#3c3418', '#000'),
    )


DECORS = dict(
    day=day, forest=forest, snow=snow, dusk=dusk, dawn=dawn, sand=sand, marsh=marsh, lava=lava, int=int_,
    cave=cave, tower=tower, phare=phare, englouti=englouti, bibli=bibli, blanc=blanc,
)  # fmt: skip
# dérive du plan 0 et du plan 2 : images par pixel, 0 immobile
DERIVE = dict(day=(10, 0), snow=(8, 6), dusk=(12, 0), dawn=(12, 0), sand=(16, 0), marsh=(0, 5), englouti=(0, 7), lava=(9, 0), phare=(9, 0), blanc=(20, 0), tower=(30, 0))  # fmt: skip


def fond_de_menu():
    """Derrière les menus : un dégradé, un semis de flammes et d'étoiles, deux nappes de lumière. 256x256, qui boucle."""
    a, b, c = Plan(256), Plan(256), Plan(256)
    a.degrade(0, 160, [1, 2, 3, 4]).degrade(160, 256, [4, 3, 2, 1])
    for j in range(8):
        for i in range(4):
            x, y = i * 64 + (j % 2) * 32 + 16, j * 32 + 16
            if (i + j) % 2:  # la flamme de la lanterne
                b.poly([(x, y - 9), (x + 5, y - 1), (x + 5, y + 4), (x + 2, y + 7), (x - 2, y + 7), (x - 5, y + 4), (x - 5, y - 1)], 1)
                b.poly([(x, y - 2), (x + 2, y + 2), (x, y + 6), (x - 2, y + 2)], 2)
            else:  # une étoile à quatre branches
                for d in range(6):
                    e = max(0, 2 - d // 2)
                    for u, v in ((0, d), (0, -d), (d, 0), (-d, 0)):
                        b.i[(y + v - (e if u else 0)) % 256 : (y + v + (e if u else 0)) % 256 + 1, x + u - (0 if u else e) : x + u + (0 if u else e) + 1] = 1
                b.i[y, x] = 2
            b.i[(y + 14) % 256, (x + 32) % L] = 2
    u = (c.x + c.y) % 256
    for x, e, k in ((40, 26, 1), (150, 44, 2), (196, 12, 1)):
        c.ou((np.abs(u - x) < e) & ((1 - np.abs(u - x) / e) * 1.3 > c.t), k)
    return (a, b, c), (pal('#1c2148', '#232850', '#2c2c58', '#382f60'), pal('#343a68', '#4c4c80'), pal('#000'), pal('#141430', '#1c1428'))


TUILE_MOTIFS = 840  # première tuile du motif en cours, après celles du décor


def motifs():
    """Formes de lumière des capacités : anneaux, rayons, carrés. Un quart de 128x128, centre en bas à droite.

    Couleurs 1 à 14, du centre au bord (ou de rayon en rayon) : le jeu les allume l'une après l'autre.
    """
    y, x = np.mgrid[0:128, 0:128]
    dx, dy = 127.5 - x, 127.5 - y
    r = np.hypot(dx, dy)
    a = np.arctan2(dy, dx) / (np.pi / 2)
    anneaux = np.where(r < 98, 1 + (r / 7).astype(int), 0)
    rayons = np.where((r > 10) & (r < 100) & ((a * 14) % 1 < 0.72 - r / 300), 1 + (a * 13.99).astype(int), 0)
    carres = np.where(np.maximum(dx, dy) < 98, 1 + (np.maximum(dx, dy) / 7).astype(int), 0)
    return [m.astype(np.uint8) for m in (anneaux, rayons, carres)]


def apercu(nom, nuit):
    (a, b, c), P = DECORS[nom]()
    T = (0.5, 0.58, 0.86) if nuit and nom in ('day', 'forest', 'snow', 'dusk', 'dawn', 'sand', 'marsh', 'lava') else (1, 1, 1)
    im = np.array(P[0], float)[a.i] * T
    for m, q in (((b.i > 0) & (b.y < SOL), P[1]), ((b.i > 0) & (b.y >= SOL), P[2])):
        im[m] = np.array(q, float)[b.i[m]] * T
    k = np.array([0] + [1.0 * nuit] * 4 + [1] * 4 + [1.0 * (not nuit)] * 4 + [1] * 3)
    im += np.array(P[3], float)[c.i] * k[c.i][..., None]
    return np.clip(im, 0, 255).astype(np.uint8)[:112, :240]


if __name__ == '__main__':
    noms = sys.argv[2].split(',') if len(sys.argv) > 2 else list(DECORS)
    I = [np.pad(apercu(n, k), ((0, 4), (0, 4), (0, 0)), constant_values=255) for n in noms for k in (0, 1)]
    png(sys.argv[1], np.concatenate([np.concatenate(I[i : i + 4], 1) for i in range(0, len(I) - len(I) % 4, 4)] + ([np.concatenate(I[-2:] * 2, 1)] if len(I) % 4 else [])), 1)
