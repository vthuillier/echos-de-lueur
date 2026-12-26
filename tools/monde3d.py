"""Les cartes du dehors en volume, bâties d'après les mêmes lettres que le dessin en tuiles.

Pour chaque carte : un sol peint (une image), un terrain qui descend sous l'eau, des morceaux de décor de 4 cases de
côté, et la liste des lumières de la nuit. Une case de la carte est un carré de côté 1 ; x va vers l'est, z vers le
sud. Le décor déborde de la carte : la caméra voit plus loin que ses bords.

Os du décor : 0 immobile, 1 herbes et fleurs, 2 feuillages (le vent les penche), 3 ailes du moulin.
"""

import os
import struct

import numpy as np
from scipy import ndimage

import maillage
import tiles as T
from ecrit3d import coins_du_regard, elague, octets, trie
from pix import hexc, mix, png

EST, NORD, SUD = 4, 6, 2  # cases ajoutées de chaque côté, au nord et au sud
MORCEAU = 4
SOL, DECOR, VITRES, EAU = range(4)
COTE = 1024  # de l'image du sol

BOIS, PIERRE, BLANC = hexc('#8a5a3c'), hexc('#98a0b4'), (255, 255, 255)
FER, LAITON = hexc('#4a5272'), hexc('#ffe27a')



class Volume(maillage.Volume):
    """Le décor se voit de loin et en grand nombre : des tubes à bouts plats, des boules à peu de faces."""

    par_couleur = {hexc(c): m for m, l in (
        ('bois', '#8a5a3c #7a4a34 #c08a54 #b07440 #d8a060 #7a6fc0 #a8a0e0 #4a3f80 #c98a5a'),
        ('metal', '#4a5272 #c9a25a #6a7090 #98a0b4'), ('blocs', '#3b2a5a'), ('papier', '#fffaf0'),
    ) for c in l.split()}  # fmt: skip

    def tube(s, pts, r0, r1, c, seg=8, **o):
        return super().tube(pts, r0, r1, c, min(seg, 12), (0.0,), **o)


def nu(v):
    """Un modèle sans ce que la caméra, qui glisse sans tourner, ne verra jamais."""
    a, b, c, d = coins_du_regard()
    return elague(v, [(a * (1 - i) + c * i) * (1 - j) + (b * (1 - i) + d * i) * j for i in (0, 0.25, 0.5, 0.75, 1) for j in (0, 0.5, 1)])


def alea(x, y, k=0):
    return T.h2(x + 50, y + 50, 31 + k) / 65535


# ---------------------------------------------------------------- arbres


def touffe(v, x, y, z, r, h, c, k, autres=()):
    """Une boule de feuillage bosselée : le contour ondule. Ce qui est enfoui dans les autres boules est retiré."""
    seg, tour = 10, 6
    P, N, F = [], [], []
    for j in range(tour + 1):
        a = np.pi * j / tour
        for i in range(seg):
            b = 2 * np.pi * (i + 0.5 * (j & 1)) / seg
            t = 1 + (0.1 * np.sin(i * 2.9 + j * 2.3 + k) if 0 < j < tour else 0)
            n = np.array([np.sin(a) * np.cos(b), np.cos(a), np.sin(a) * np.sin(b)])
            P.append((x + r * t * n[0], y + h * (n[1] if a < 1.7 else n[1] * 0.75) * t, z + r * 0.95 * t * n[2]))
            N.append(n)
    P, N = np.array(P), np.array(N)
    dedans = np.zeros(len(P), bool)
    for X, Y, Z, R, H in autres:
        dedans |= ((P - (X, Y, Z)) ** 2 / np.array([R, H, R * 0.95]) ** 2).sum(1) < 0.72
    for j in range(tour):
        for i in range(seg):
            i1 = (i + 1) % seg
            a, b, d, e = j * seg + i, j * seg + i1, (j + 1) * seg + i, (j + 1) * seg + i1
            t = [(a, b, d), (b, e, d)] if j & 1 == 0 else [(a, e, d), (a, b, e)]
            t = t[1:] if j == 0 and tour else t  # au pôle, un des deux est plat
            F += [q for q in t if not dedans[list(q)].all()]
    F = np.array(F)
    uv = np.stack([np.tile(np.arange(seg) / seg * 3, tour + 1) + 0.15 * np.repeat(np.arange(tour + 1) & 1, seg), np.repeat(np.arange(tour + 1) / tour, seg) * 2], 1)
    loin = (np.ptp(uv[F, 0], 1) > 1.5)[:, None] & (uv[F, 0] < 1.5)  # on recoud derrière
    n = len(P)
    F = np.where(loin, F + n, F)
    v.pose(np.r_[P, P], F, c, np.r_[N, N], os=2, ombre=0.4, mat='feuilles', uv=np.r_[uv, uv + (3, 0)])


def feuillage(pals, amb):
    """Quatre verts, du sombre au clair : ceux des tuiles, plus lumineux, car l'ombre du volume les assombrit déjà."""
    q = pals[1][3], pals[1][4], pals[1][5], pals[1][6]
    if amb in ('snow', 'lava'):
        return q
    return tuple(mix(c, hexc('#9ad66a'), t) for c, t in zip(q, (0.16, 0.2, 0.2, 0.16)))


def tronc_(v, pts, r0, r1, c, seg=8, racines=4, k=0):
    """Un tronc qui s'évase, avec ses racines."""
    x, _, z = pts[0]
    v.tube([(x, 0, z), (x, 0.16, z)], r0 * 1.45, r0 * 1.02, c, seg=seg, mat='ecorce').tube([(x, 0.16, z), *pts[1:]], r0 * 1.02, r1, c, seg=seg, mat='ecorce')
    for i in range(racines):
        a = k + 0.5 + i * 2 * np.pi / racines
        u, w = np.cos(a), np.sin(a)
        v.tube([(x + u * r0 * 0.9, 0.15, z + w * r0 * 0.9), (x + u * r0 * 2.3, 0.0, z + w * r0 * 2.3)], r0 * 0.42, 0.02, c, seg=5, mat='ecorce')


def arbre(ambiance, k, feuille):
    """Un arbre de deux cases, centré sur zéro. k : trois formes. feuille : quatre verts, du sombre au clair."""
    v = Volume()
    tronc = hexc('#7a4a34')
    f0, f1, f2, f3 = feuille
    o = dict(os=2)
    if ambiance == 'snow':
        tronc_(v, [(0, 0, 0), (0, 0.6, 0)], 0.15, 0.13, tronc, 7)
        for i, (y, r) in enumerate(((0.45, 0.95), (1.1, 0.76), (1.75, 0.54))):
            c = mix(hexc('#3f8f86'), (255, 255, 255), i * 0.08)
            etage(v, y, y + 0.85, r, 0.05, c, 11, k + i, mat='feuilles', ombre=0.3, **o)
            etage(v, y + 0.3, y + 0.89, r * 0.66, 0.04, hexc('#f4f9ff'), 11, k + i + 0.6, **o)
    elif ambiance == 'sand':  # un palmier
        pts = [(0, 0, 0), (0.08, 0.7, 0), (0.22, 1.4, 0), (0.3, 2.0, 0)]
        v.tube(pts, 0.17, 0.1, hexc('#a8794a'), seg=7, mat='ecorce')
        for i in range(5):  # les anneaux du tronc
            y = 0.2 + i * 0.37
            v.tube([(0.02 + 0.075 * i ** 1.25 * 0.6, y, 0), (0.03 + 0.075 * i ** 1.25 * 0.6, y + 0.07, 0)], 0.175 - i * 0.009, 0.15 - i * 0.009, hexc('#8a5f3c'), seg=7, fin=1)
        for i in range(7):
            a = i * 0.9 + k
            x, z = np.cos(a), np.sin(a)
            v.tube([(0.3, 2.05, 0), (0.3 + x * 0.5, 2.25, z * 0.5), (0.3 + x * 0.95, 1.95, z * 0.95), (0.3 + x * 1.15, 1.6, z * 1.15)],
                   0.13, 0.03, f2 if i & 1 else f1, seg=4, mat='feuilles', **o)  # fmt: skip
            for t in (0.45, 0.78):  # les folioles retombent de chaque côté de la palme
                X, Y, Z = 0.3 + x * 1.15 * t, 2.26 - 0.62 * t * t, z * 1.15 * t
                for s in (-1, 1):
                    d = 0.38 * (1.15 - t)
                    p = [(X - x * 0.1, Y + 0.03, Z - z * 0.1), (X + x * 0.22, Y, Z + z * 0.22), (X + x * 0.12 - s * z * d, Y - 0.26, Z + z * 0.12 + s * x * d)]
                    v.pose(p, [(0, 1, 2), (0, 2, 1)], f3 if s > 0 else f2, np.tile((0, 0.95, 0.3), (3, 1)), fin=1, **o)
        for i in range(3):
            v.sphere(0.3 + 0.14 * np.cos(i * 2.1), 1.93, 0.14 * np.sin(i * 2.1), 0.1, c=hexc('#7a4a34'), seg=5, tour=4, fin=1)
    elif ambiance == 'lava':  # un arbre brûlé
        n = hexc('#4a2f3a')
        tronc_(v, [(0, 0, 0), (0.05, 0.8, 0), (-0.05, 1.5, 0), (0.1, 2.2, 0)], 0.2, 0.04, n, 8)
        for a, y in ((0.9, 0.5), (1.9, 1.0), (1.4, 1.35)):  # la braise dans les fentes
            v.sphere(0.16 * np.cos(a), y, 0.15 * np.sin(a), 0.035, 0.13, 0.03, hexc('#ff7a2c'), lueur=1, seg=5, tour=4, fin=1)
        for a, y, l in ((0.4, 1.0, 0.8), (2.6, 1.3, 0.7), (4.4, 0.9, 0.6), (5.6, 1.6, 0.5)):
            x, z = np.cos(a + k) * l, np.sin(a + k) * l
            v.tube([(0, y, 0), (x * 0.6, y + 0.3, z * 0.6), (x, y + 0.75, z)], 0.09, 0.025, n, seg=6, mat='ecorce')
            v.sphere(x, y + 0.78, z, 0.05, c=hexc('#ff9a3c'), lueur=1, seg=5, tour=4)
    elif ambiance == 'marsh':  # un saule
        tronc_(v, [(0, 0, 0), (0.1, 0.8, 0), (0, 1.5, 0)], 0.2, 0.14, tronc, 7, 4)
        v.sphere(0, 1.85, 0, 0.85, 0.55, 0.8, f1, seg=11, tour=6, mat='feuilles', **o)
        for i in range(9):
            a = i * 0.7 + k * 0.3
            x, z = np.cos(a) * 0.75, np.sin(a) * 0.72
            v.tube([(x * 0.8, 1.9, z * 0.8), (x * 1.15, 1.4, z * 1.15), (x * 1.18, 0.75 + alea(i, k) * 0.3, z * 1.18)], 0.17, 0.05,
                   f2 if i & 1 else f0, seg=4, mat='feuilles', ombre=0.2, **o)  # fmt: skip
    else:
        tronc_(v, [(0, 0, 0), (0, 0.9, 0)], 0.17, 0.14, tronc, 8, 4, k)
        if k == 4:  # un peuplier, haut et mince
            v.sphere(0, 1.95, 0, 0.56, 1.3, 0.54, f1, seg=10, tour=8, ombre=0.4, mat='feuilles', **o)
            for i in range(5):
                a = i * 2.2
                v.sphere(0.36 * np.cos(a), 1.2 + i * 0.36, 0.2 + 0.16 * np.sin(a), 0.2, 0.3, 0.16, f3 if i & 1 else f2, seg=6, tour=4, fin=1, mat='feuilles', **o)
            return v
        boules = (
            ((0, 1.65, 0, 0.92, 0.82), (-0.45, 1.25, 0.25, 0.52, 0.45), (0.5, 1.3, 0.2, 0.5, 0.45), (0.1, 2.15, -0.05, 0.6, 0.5)),
            ((0, 1.45, 0, 0.9, 0.7), (0.05, 2.05, 0, 0.7, 0.6), (0, 2.55, 0, 0.42, 0.42)),
            ((-0.3, 1.5, 0.05, 0.72, 0.66), (0.38, 1.7, 0, 0.7, 0.68), (0, 1.25, 0.35, 0.55, 0.42), (-0.05, 2.15, -0.1, 0.52, 0.48)),
            ((-0.62, 1.3, 0.05, 0.6, 0.5), (0.62, 1.32, 0, 0.6, 0.5), (0, 1.3, 0.28, 0.62, 0.48), (0, 1.85, -0.05, 0.86, 0.62)),  # un chêne, large et bas
        )[k]
        for i, (x, y, z, r, h) in enumerate(boules):
            touffe(v, x, y, z, r, h, (f1, f0, f0, f2)[i] if k != 1 else (f0, f1, f2)[i], k * 7 + i, [b for b in boules if b[:3] != (x, y, z)])
        for i in range(3):  # des touffes claires
            a = i * 2.4 + k
            x, y, z, r, h = boules[i % len(boules)]
            q = (x + np.cos(a) * r * 0.55, y + h * 0.55, z + abs(np.sin(a)) * r * 0.6)
            v.sphere(*q, 0.26, 0.17, 0.2, f3, seg=6, tour=4, fin=1, mat='feuilles', **o)
        if k in (0, 3):  # une branche qui sort, et des fruits rouges ou des bourgeons
            v.tube([(0.06, 0.7, 0.1), (0.3, 1.0, 0.32)], 0.05, 0.03, tronc, seg=5, mat='ecorce')
    return v


def etage(v, y0, y1, r0, r1, c, seg, k, **o):
    """Un étage de sapin : ses branches font des pointes qui retombent."""
    P, F = [], []
    m = seg * 2
    for i in range(m):
        a, d = 2 * np.pi * (i + k) / m, 1.0 if i & 1 else 0.8
        P.append((r0 * d * np.cos(a), y0 + (0.0 if i & 1 else 0.13), r0 * d * np.sin(a)))
    for i in range(m):
        a = 2 * np.pi * (i + k) / m
        P.append((r1 * np.cos(a), y1, r1 * np.sin(a)))
    for i in range(m):
        j = (i + 1) % m
        F += [(i, m + i, j), (j, m + i, m + j)]
    v.pose(P, F, c, uv=[(2.0 * i / m, 0 if h else 1.0) for h in (0, 1) for i in range(m)], **o)


def arbuste(feuille, fruits=None):
    v = Volume()
    for x, y, z, r, c in ((0, 0.42, 0, 0.42, 1), (-0.24, 0.3, 0.12, 0.28, 0), (0.25, 0.3, 0.1, 0.27, 2)):
        v.sphere(x, y, z, r, r * 0.9, r, feuille[c], seg=8, tour=5, ombre=0.3, os=2, mat='feuilles')
    for i in range(7 if fruits else 0):
        v.sphere(np.cos(i * 1.7) * 0.3, 0.38 + 0.09 * (i % 3), 0.3 + 0.06 * np.sin(i), 0.055, c=fruits, seg=6, tour=4, os=2, fin=i > 3)
    return v


# ---------------------------------------------------------------- bâtiments


def fenetre(v, vit, x, y, z, w, h, cadre, bac=None, volets=None):
    v.boite(x - w / 2 - 0.05, y - 0.05, z, x + w / 2 + 0.05, y + h + 0.05, z + 0.05, cadre)
    vit.face([(x - w / 2, y, z + 0.06), (x + w / 2, y, z + 0.06), (x + w / 2, y + h, z + 0.06), (x - w / 2, y + h, z + 0.06)], BLANC)
    v.boite(x - 0.02, y, z + 0.05, x + 0.02, y + h, z + 0.075, cadre, fin=1)
    v.boite(x - w / 2, y + h * 0.5 - 0.02, z + 0.05, x + w / 2, y + h * 0.5 + 0.02, z + 0.075, cadre, fin=1)
    v.boite(x - w / 2 - 0.09, y - 0.075, z, x + w / 2 + 0.09, y - 0.03, z + 0.1, mix(cadre, BLANC, 0.3), fin=1)  # l'appui
    for s in (-1, 1) if volets else ():  # deux volets à lames, ouverts contre le mur
        a, b = x + s * (w / 2 + 0.06), x + s * (w / 2 + 0.06 + w * 0.36)
        a, b = min(a, b), max(a, b)
        v.boite(a, y - 0.03, z, b, y + h + 0.03, z + 0.035, mix(volets, (30, 15, 50), 0.12), mat='planches')
        for i in range(4):
            v.boite(a + 0.03, y + 0.03 + i * h / 4, z + 0.03, b - 0.03, y + 0.03 + (i + 0.62) * h / 4, z + 0.05, mix(volets, BLANC, 0.18), fin=1)
    if bac:
        v.boite(x - w / 2 - 0.08, y - 0.17, z, x + w / 2 + 0.08, y - 0.04, z + 0.2, hexc('#7a4a34'))
        for i in range(9):
            v.sphere(x - w / 2 + i * w / 8, y + (0.03 if i & 1 else -0.01), z + (0.1 if i & 1 else 0.15), 0.062, c=hexc('#66b954') if i & 1 == 0 else (bac, BLANC, LAITON)[i // 2 % 3], seg=5, tour=3, fin=1, mat='feuilles' if i & 1 == 0 else 'neutre')


def porte(v, x, z, h=0.95, c=BOIS):
    v.boite(x - 0.42, 0, z, x + 0.42, h + 0.1, z + 0.05, mix(c, (30, 15, 50), 0.45))
    n = 4
    for i in range(n):  # des planches debout, un peu inégales
        a, b = x - 0.34 + 0.68 * i / n, x - 0.34 + 0.68 * (i + 1) / n
        v.boite(a + 0.006, 0, z + 0.03, b - 0.006, h, z + 0.085 + 0.008 * (i & 1), mix(c, BLANC, 0.07 * (i % 3)), mat='bois')
    for y in (0.17, h - 0.22):  # deux ferrures
        v.boite(x - 0.35, y, z + 0.08, x + 0.2, y + 0.055, z + 0.108, FER, fin=1)
        for d in (-0.27, -0.09, 0.09):
            v.sphere(x + d, y + 0.028, z + 0.11, 0.017, c=mix(FER, BLANC, 0.4), seg=5, tour=3, fin=1)
    v.sphere(x + 0.24, 0.45, z + 0.12, 0.045, c=LAITON, seg=7, tour=5, fin=1)
    v.boite(x + 0.215, 0.38, z + 0.08, x + 0.265, 0.52, z + 0.1, mix(LAITON, BOIS, 0.35), fin=1)
    v.boite(x - 0.48, 0, z, x + 0.48, 0.045, z + 0.2, PIERRE, mat='blocs')  # le seuil


def maison(v, vit, lum, X, Z, genre, forme, pal, neige, matiere=0):
    """Cinq cases sur quatre. La porte est au milieu de la troisième.

    matiere : 0 crépi et tuiles, 1 colombages et chaume, 2 briques et ardoises, 3 planches et tuiles.
    """
    toit, toit_f, mur, socle = pal[5], pal[3], pal[9], pal[8]
    a = Volume()
    w = Volume()
    x0, x1, z0, z1, H = 0.3, 4.7, 0.55, 3.15, 1.5
    pan = ('crepi', 'crepi', 'briques', 'planches')[matiere]
    couvre = ('tuiles', 'chaume', 'ardoise', 'tuiles')[matiere]
    a.boite(x0, 0, z0, x1, H + 0.1, z1, mur, mat=pan).boite(x0 - 0.05, 0, z0 - 0.05, x1 + 0.05, 0.22, z1 + 0.05, socle, mat='blocs')
    zm, haut = (z0 + z1) / 2, 2.85
    for x, s in ((x0, -1), (x1, 1)):  # pignons
        q = [(x, H, z1), (x, H, z0), (x, haut - 0.12, zm)]
        a.face(q[::s], mur, mat=pan)
    if matiere == 1:
        poutre = lambda p, q: a.tube([p, q], 0.065, 0.065, pal[12], seg=4, fin=1, mat='bois')
        for x in (x0 + 0.05, 1.72, 3.28, x1 - 0.05):
            poutre((x, 0.2, z1), (x, H, z1))
        for y in (0.5, 1.36):
            poutre((x0, y, z1), (1.95, y, z1)), poutre((3.05, y, z1), (x1, y, z1))
        for s in (-1, 1):
            poutre((2.5 + s * 2.1, 0.55, z1), (2.5 + s * 1.75, 1.34, z1))
    else:  # une chaîne d'angle en pierres
        for x, s in ((x0, 1), (x1, -1)):
            for j in range(6):
                l, y = 0.3 if j & 1 else 0.19, 0.24 + j * 0.21
                q = sorted((x - s * 0.02, x + s * l))
                a.boite(q[0], y, z1 - 0.1, q[1], y + 0.19, z1 + 0.03, mix(socle, BLANC, 0.12 * (j % 3)), fin=1, mat='crepi')
    n = (4, 2, 6, 4)[matiere]  # rangées de tuiles, en marches ; le chaume est épais, l'ardoise fine
    for s in (-1, 1):
        for i in range(n):
            t0, t1 = i / n, (i + 1) / n
            zb, zh = zm + s * (z1 + 0.32 - zm) * (1 - t0), zm + s * (z1 + 0.32 - zm) * (1 - t1)
            yb, yh = H - 0.12 + (haut - H + 0.12) * t0, H - 0.12 + (haut - H + 0.12) * t1
            c = mix(toit, (255, 255, 255), 0.12) if i & 1 else toit
            m = couvre
            if neige and i > 1:
                c, m = hexc('#f4f9ff'), 'neutre'
            e, l = (0.1, 0.22, 0.06, 0.1)[matiere], 0.3
            q = [(x0 - l, yb + e, zb), (x1 + l, yb + e, zb), (x1 + l, yh + 0.02, zh), (x0 - l, yh + 0.02, zh)]
            u = (x1 - x0 + 2 * l) / maillage.etendue(couvre)[0]
            a.face(q[::s], c, mat=m, uv=[(0, 1), (u, 1), (u, 0), (0, 0)][::s])
            q = [(x0 - l, yb - 0.04, zb), (x1 + l, yb - 0.04, zb), (x1 + l, yb + e, zb), (x0 - l, yb + e, zb)]
            a.face(q[::s], toit_f, mat='chaume' if matiere == 1 else 'neutre')
            for x, d in ((x0 - l, -1), (x1 + l, 1)):
                q = [(x, yb - 0.04, zb), (x, yb + e, zb), (x, yh + 0.02, zh), (x, yh - 0.12, zh)]
                a.face(q[:: d * s * -1], toit_f)
        q = [(x0 - 0.3, H - 0.16, zm + s * (z1 + 0.32 - zm)), (x1 + 0.3, H - 0.16, zm + s * (z1 + 0.32 - zm)), (x1 + 0.3, haut - 0.16, zm), (x0 - 0.3, haut - 0.16, zm)]
        a.face(q[::-s], toit_f, fin=1)
    a.tube([(x0 - 0.3, haut + 0.02, zm), (x1 + 0.3, haut + 0.02, zm)], 0.17 if matiere == 1 else 0.1, 0.17 if matiere == 1 else 0.1, hexc('#f4f9ff') if neige else toit_f, seg=6)
    for i in range(11 if matiere != 1 else 5):  # les faîtières, une à une ; ou les liens du chaume
        x = x0 - 0.25 + i * (x1 - x0 + 0.5) / (10 if matiere != 1 else 4)
        a.tube([(x - 0.045, haut + 0.02, zm), (x + 0.045, haut + 0.02, zm)], 0.125 if matiere != 1 else 0.19, 0.125 if matiere != 1 else 0.19, hexc('#ffffff') if neige else mix(toit_f, BLANC, 0.14), seg=6, fin=1)
    if matiere != 1:  # la gouttière et sa descente
        z, y = z1 + 0.35, H - 0.13
        a.tube([(x0 - 0.3, y, z), (x1 + 0.3, y, z)], 0.045, 0.045, FER, seg=5)
        a.tube([(x1 + 0.02, y, z), (x1 + 0.02, y - 0.14, z1 + 0.06), (x1 + 0.02, 0.05, z1 + 0.06)], 0.035, 0.035, FER, seg=5)
    porte(a, 2.5, z1)
    a.boite(2.0, 0, z1, 3.0, 0.05, z1 + 0.45, toit, fin=1, mat='tissu').boite(2.06, 0.05, z1 + 0.06, 2.94, 0.056, z1 + 0.39, mix(toit, BLANC, 0.3), fin=1, mat='tricot')
    a.tube([(3.1, 1.12, z1), (3.1, 1.16, z1 + 0.16)], 0.02, 0.02, FER, seg=4)  # la lanterne de l'entrée
    a.sphere(3.1, 1.03, z1 + 0.16, 0.06, 0.08, 0.06, hexc('#ffe9a0'), lueur=0.8, seg=6, tour=4).tube([(3.1, 1.1, z1 + 0.16), (3.1, 1.15, z1 + 0.16)], 0.08, 0.02, FER, seg=6)
    if forme == 0 and not neige:  # un lierre grimpe au coin
        for i in range(8):
            y = 0.12 + i * 0.17
            a.sphere(x0 + 0.1 + 0.13 * np.sin(i * 1.9), y, z1 + 0.05, 0.17 - 0.008 * i, 0.14, 0.07, hexc(('#4c9a54', '#66b45c')[i & 1]), seg=6, tour=4, mat='feuilles')
    if forme == 1:  # des bûches le long du mur
        for i, (x, y) in enumerate(((3.45, 0.09), (3.63, 0.09), (3.81, 0.09), (3.54, 0.24), (3.72, 0.24), (3.63, 0.39))):
            a.tube([(x, y, z1 + 0.03), (x, y, z1 + 0.32)], 0.088, 0.088, BOIS, seg=7, mat='ecorce').tube([(x, y, z1 + 0.32), (x, y, z1 + 0.33)], 0.07, 0.07, hexc('#e2bf7e'), seg=7, fin=1)
    if forme == 2:  # un tonneau d'eau de pluie
        a.tube([(4.35, 0, z1 + 0.3), (4.35, 0.25, z1 + 0.3), (4.35, 0.5, z1 + 0.3)], 0.19, 0.19, BOIS, seg=9, mat='bois')
        for y in (0.1, 0.38):
            a.tube([(4.35, y, z1 + 0.3), (4.35, y + 0.045, z1 + 0.3)], 0.2, 0.2, FER, seg=9, fin=1)
        a.tube([(4.35, 0.5, z1 + 0.3), (4.35, 0.505, z1 + 0.3)], 0.155, 0.155, hexc('#7fc0e8'), seg=9, fin=1)
    for x in (1.15, 3.85):
        fenetre(a, w, x, 0.62, z1, 0.72, 0.58, hexc('#5a3440'), toit, None if genre == 'M' else toit_f if matiere != 1 else hexc('#4f8a8a'))
        lum.append((X + x, 0.9, Z + z1 + 0.3, 0))
    if genre == 'h' and forme == 2 or genre == 'H' and forme == 2:  # lucarne
        a.boite(1.9, 1.7, 2.0, 3.1, 2.4, z1 - 0.12, mur, mat=pan)
        for s in (-1, 1):
            q = [(2.5, 2.95, z1 + 0.05), (2.5 + s * 0.8, 2.3, z1 + 0.05), (2.5 + s * 0.8, 2.3, 1.7), (2.5, 2.95, 1.7)]
            a.face(q[::s], toit, mat=couvre)
        a.face([(1.9, 2.38, z1 - 0.1), (3.1, 2.38, z1 - 0.1), (2.5, 2.88, z1 - 0.1)], mur, mat=pan)
        fenetre(a, w, 2.5, 1.85, z1 - 0.12, 0.5, 0.45, hexc('#5a3440'))
    if genre == 'A' or forme == 1 and genre in 'Hh':  # cheminée
        a.boite(3.7, 1.9, 1.0, 4.15, 3.25, 1.45, hexc('#a86a5a'), mat='briques').boite(3.65, 3.2, 0.95, 4.2, 3.35, 1.5, hexc('#7a4a48')).tube([(3.92, 3.35, 1.22), (3.92, 3.52, 1.22)], 0.13, 0.11, hexc('#c8744a'), seg=8)
        lum.append((X + 3.92, 3.5, Z + 1.22, 2))
    if genre in 'CMANB':  # l'enseigne : une planche dressée sur le toit
        a.boite(1.85, 1.75, z1 - 0.05, 3.15, 2.75, z1 + 0.05, BLANC, mat='planches')
        for p, q in (((1.85, 1.75), (3.15, 1.75)), ((1.85, 2.75), (3.15, 2.75)), ((1.85, 1.75), (1.85, 2.75)), ((3.15, 1.75), (3.15, 2.75))):  # son cadre
            a.tube([(*p, z1 + 0.05), (*q, z1 + 0.05)], 0.05, 0.05, BOIS, seg=5)
        z, y = z1 + 0.09, 2.25
        if genre == 'C':
            for s in (-1, 1):
                a.sphere(2.5 + s * 0.15, y + 0.12, z, 0.2, 0.2, 0.06, hexc('#f25a96'), seg=9, tour=6)
            a.face([(2.19, y + 0.05, z + 0.04), (2.5, y - 0.35, z + 0.04), (2.81, y + 0.05, z + 0.04)], hexc('#f25a96'))
        elif genre == 'M':
            a.boite(2.2, y - 0.3, z - 0.05, 2.8, y + 0.12, z + 0.08, toit)
            a.tube([(2.36, y + 0.12, z), (2.4, y + 0.3, z), (2.6, y + 0.3, z), (2.64, y + 0.12, z)], 0.035, 0.035, toit_f, seg=5)
        elif genre == 'A':
            for s in (-1, 1):
                q = [(2.5, y - 0.3, z), (2.5 + s * 0.45, y - 0.22, z + 0.05), (2.5 + s * 0.45, y + 0.3, z + 0.05), (2.5, y + 0.22, z)]
                a.face(q[::s], hexc('#9adfff'))
        elif genre == 'N':
            for s in (-1, 1):
                a.sphere(2.5 + s * 0.27, y, z, 0.2, 0.25, 0.08, hexc('#e0604c') if s < 0 else hexc('#4a80cc'), seg=9, tour=6)
        else:
            t = np.linspace(0, 2 * np.pi, 13)
            a.tube([(2.5 + 0.27 * np.cos(q), y + 0.27 * np.sin(q), z) for q in t], 0.09, 0.09, hexc('#e0604c'), seg=6)
    if genre == 'M':  # un store rayé
        for i in range(8):
            x = 0.5 + i * 0.5
            a.face([(x, 1.2, z1 + 0.55), (x + 0.5, 1.2, z1 + 0.55), (x + 0.5, 1.48, z1), (x, 1.48, z1)], BLANC if i & 1 else toit, mat='tissu')
            a.face([(x, 1.08, z1 + 0.555), (x + 0.25, 1.03, z1 + 0.56), (x + 0.5, 1.08, z1 + 0.555), (x + 0.5, 1.2, z1 + 0.55), (x, 1.2, z1 + 0.55)], BLANC if i & 1 else toit, fin=1, mat='tissu')
        for x, s in ((0.45, 0), (3.95, 2)):  # deux caisses devant la vitrine
            a.boite(x, 0, z1 + 0.12, x + 0.62, 0.32, z1 + 0.52, hexc('#b07440'))
            for i in range(6):
                a.sphere(x + 0.12 + i % 3 * 0.19, 0.35, z1 + 0.22 + i // 3 * 0.19, 0.095, c=hexc(('#e0604c', '#7ac04a', '#ffd04a', '#f2924c')[(i + s) % 4]), seg=5, tour=4)
    if genre == 'C':  # un banc et deux drapeaux
        a.boite(0.55, 0.24, z1 + 0.15, 1.5, 0.31, z1 + 0.45, BOIS).boite(0.62, 0, z1 + 0.2, 0.7, 0.24, z1 + 0.4, BOIS).boite(1.35, 0, z1 + 0.2, 1.43, 0.24, z1 + 0.4, BOIS)
        for x in (0.7, 4.3):
            a.tube([(x, 2.3, zm), (x, 3.7, zm)], 0.04, 0.03, BOIS, seg=5)
            for s in (1, -1):
                a.face([(x, 3.25, zm), (x + 0.55, 3.35, zm), (x, 3.65, zm)][::s], hexc('#f25a96'), fin=1)
    v.ajoute(nu(a), X, 0, Z)
    vit.ajoute(w, X, 0, Z)


def phare(v, vit, lum, X, Z, pal):
    a, w = Volume(), Volume()
    x, z = 2, 5.4
    a.tube([(x, 0, z), (x, 0.3, z)], 1.6, 1.55, pal[8], seg=16, mat='blocs')
    r = lambda y: 1.35 - 0.1 * y
    for i in range(5):
        a.tube([(x, 0.3 + i, z), (x, 1.3 + i, z)], r(i), r(i + 1), pal[9] if i & 1 else pal[5], seg=16, mat='blocs')
        a.tube([(x, 1.26 + i, z), (x, 1.33 + i, z)], r(i + 1) + 0.035, r(i + 1) + 0.03, mix(pal[8], BLANC, 0.2), seg=16, fin=1)
    a.tube([(x, 5.35, z), (x, 5.5, z)], 1.2, 1.2, BOIS, seg=16)
    w.tube([(x, 5.6, z), (x, 6.4, z)], 0.62, 0.62, BLANC, seg=12)
    for i in range(8):
        t = i * np.pi / 4
        a.tube([(x + 0.68 * np.cos(t), 5.5, z + 0.68 * np.sin(t)), (x + 0.68 * np.cos(t), 6.5, z + 0.68 * np.sin(t))], 0.05, 0.05, BOIS, seg=4)
    a.tube([(x, 6.6, z), (x, 7.3, z)], 0.95, 0.08, pal[5], seg=14, mat='ardoise')
    for y in (5.72, 5.95):  # la rambarde de la galerie
        t = np.linspace(0, 2 * np.pi, 17)
        a.tube([(x + 1.13 * np.cos(q), y, z + 1.13 * np.sin(q)) for q in t], 0.025, 0.025, FER, seg=4, fin=1)
    for i in range(12):
        q = i * np.pi / 6
        a.tube([(x + 1.13 * np.cos(q), 5.5, z + 1.13 * np.sin(q)), (x + 1.13 * np.cos(q), 5.97, z + 1.13 * np.sin(q))], 0.025, 0.025, FER, seg=4)
        if i & 1:  # les consoles qui portent la galerie
            a.tube([(x + 0.88 * np.cos(q), 5.0, z + 0.88 * np.sin(q)), (x + 1.12 * np.cos(q), 5.36, z + 1.12 * np.sin(q))], 0.05, 0.05, BOIS, seg=4)
    a.sphere(x, 7.38, z, 0.11, c=LAITON, seg=8, tour=6).tube([(x, 7.4, z), (x, 7.85, z)], 0.025, 0.01, FER, seg=4)
    a.tube([(x, 5.55, z), (x, 5.62, z)], 0.75, 0.75, FER, seg=12).tube([(x, 6.4, z), (x, 6.6, z)], 0.72, 0.8, FER, seg=12)
    porte(a, 1.5, 6.68)
    fenetre(a, w, 2.0, 2.6, 6.5, 0.5, 0.6, hexc('#5a3440'))
    lum += [(X + x, 6.0, Z + z, 1), (X + x, 2.9, Z + 6.8, 0)]
    v.ajoute(nu(a), X, 0, Z), vit.ajoute(w, X, 0, Z)


def moulin(v, vit, lum, X, Z, pal):
    a, w = Volume(), Volume()
    x, z = 2, 3.0
    a.tube([(x, 0, z), (x, 0.3, z)], 1.45, 1.4, pal[8], seg=14, mat='blocs')
    a.tube([(x, 0.3, z), (x, 3.3, z)], 1.25, 0.85, pal[9], seg=14, mat='crepi')
    a.tube([(x, 3.35, z), (x, 4.2, z)], 1.0, 0.08, pal[5], seg=14, mat='tuiles')
    a.tube([(x, 3.28, z), (x, 3.38, z)], 0.95, 1.02, BOIS, seg=14).sphere(x, 4.24, z, 0.09, c=LAITON, seg=7, tour=5)
    for i in range(6):  # des pierres apparentes sous l'enduit
        q = 0.6 + i * 0.42
        d = 1.27 - 0.133 * (0.5 + 0.35 * (i % 4))
        a.sphere(x + d * np.cos(q), 0.8 + 0.35 * (i % 4), z + d * np.sin(q), 0.13, 0.08, 0.06, mix(pal[8], PIERRE, 0.3), seg=6, tour=4, fin=1)
    for i in range(3):  # deux sacs de farine
        a.sphere(3.05 + 0.26 * (i & 1) - 0.1 * (i // 2), 0.17 + 0.24 * (i // 2), 4.3 + 0.06 * i, 0.18, 0.2, 0.15, hexc('#e8dcc0'), seg=8, tour=5, mat='tissu')
    porte(a, 1.5, 4.18)
    fenetre(a, w, 2.0, 1.7, 4.0, 0.5, 0.5, hexc('#5a3440'))
    lum.append((X + x, 2.0, Z + 4.3, 0))
    v.ajoute(nu(a), X, 0, Z), vit.ajoute(w, X, 0, Z)
    b = Volume()  # les ailes, autour de leur axe : le jeu les fait tourner
    b.tube([(0, 0, -0.5), (0, 0, 0.15)], 0.12, 0.14, BOIS, seg=7, os=3).sphere(0, 0, 0.17, 0.13, 0.13, 0.08, LAITON, seg=8, tour=5, os=3)
    for i in range(4):
        t = i * np.pi / 2
        c, s = np.cos(t), np.sin(t)
        m = lambda u, h, e=0.0: (u * c - h * s, u * s + h * c, e)
        b.tube([m(0, 0), m(2.1, 0)], 0.05, 0.04, BOIS, seg=5, os=3)
        for e, o in ((0.02, 1), (-0.02, -1)):
            b.face([m(0.45, 0.05, e), m(2.05, 0.05, e), m(2.05, 0.55, e), m(0.45, 0.55, e)][::o], hexc('#f4efe0'), os=3, mat='tissu')
        for u in (0.45, 0.77, 1.09, 1.41, 1.73, 2.05):  # le lattis
            b.tube([m(u, -0.02, 0.03), m(u, 0.58, 0.03)], 0.018, 0.018, BOIS, seg=3, os=3, fin=1)
        for h in (0.3, 0.56):
            b.tube([m(0.45, h, 0.03), m(2.05, h, 0.03)], 0.018, 0.018, BOIS, seg=3, os=3, fin=1)
    return b, (X + x, 3.45, Z + z + 1.35)


def tente(v, vit, lum, X, Z, pal):
    x, z, seg = X + 2.5, Z + 2.2, 16
    for i in range(seg):
        a0, a1 = (2 * np.pi * (i + d) / seg for d in (0, 1))
        c = hexc('#fff4d6') if i & 1 else hexc('#e0604c')
        p = [(x + r * np.cos(a), y, z + r * 0.72 * np.sin(a)) for y, r in ((0, 2.3), (1.2, 1.75), (3.0, 0.1)) for a in (a0, a1)]
        for k in (0, 2):
            q = [p[k + 1], p[k], p[k + 2], p[k + 3]]
            v.face(q, c, mat='tissu', gros=4, fin=1).face(q, c, fin=2)  # le contour n'a pas besoin du découpage de la toile
        if i & 1:  # le feston au bord du toit
            q = [(x + r * np.cos(a), y, z + r * 0.72 * np.sin(a)) for y, r, a in ((1.2, 1.79, a1), (1.2, 1.79, a0), (1.0, 1.9, (a0 + a1) / 2))]
            v.face(q, hexc('#ffd84a'), fin=1)
    v.tube([(x, 2.9, z), (x, 3.7, z)], 0.05, 0.05, BOIS, seg=5).sphere(x, 3.72, z, 0.08, c=LAITON, seg=6, tour=4, fin=1)
    for i in range(6):  # les cordes et leurs piquets
        a = 0.15 + i * (np.pi - 0.3) / 5
        if abs(a - np.pi / 2) > 0.35:
            p, q = (x + 1.75 * np.cos(a), 1.2, z + 1.26 * np.sin(a)), (x + 2.75 * np.cos(a), 0.05, z + 1.98 * np.sin(a))
            v.tube([p, q], 0.016, 0.016, hexc('#e8d8b0'), seg=3, fin=1).tube([(q[0], 0, q[2]), (q[0], 0.16, q[2])], 0.035, 0.03, BOIS, seg=5, fin=1)
    for s in (-1, 1):  # les pans de l'entrée, retroussés
        v.tube([(x + s * 0.05, 1.33, z + 1.3), (x + s * 0.42, 0.75, z + 1.52), (x + s * 0.5, 0.05, z + 1.76)], 0.07, 0.1, hexc('#ffd84a'), seg=6, mat='tissu')
    for o in (1, -1):
        v.face([(x, 3.7, z), (x, 3.35, z), (x + 0.6, 3.5, z)][::o], hexc('#e0604c'))
    v.face([(x - 0.5, 0.02, z + 1.72), (x + 0.5, 0.02, z + 1.72), (x, 1.35, z + 1.27)], hexc('#5a3440'), fin=1)
    lum.append((x, 0.9, z + 1.7, 1))


def mine(v, vit, lum, X, Z, pal):
    r0, r1 = hexc('#a07c5e'), hexc('#8a644c')
    for x, y, z, r, h, c in ((2.5, 0.6, 1.7, 2.2, 2.2, r0), (1.0, 0.3, 2.3, 1.1, 1.2, r1), (4.0, 0.3, 2.3, 1.1, 1.3, r1), (2.2, 1.6, 1.3, 1.2, 1.5, r1)):
        v.sphere(X + x, y, Z + z, r, h, r * 0.62, c, seg=13, tour=8, ombre=0.3, mat='roche')
    for i in range(9):  # des éboulis, un peu d'herbe et du minerai
        a = 0.15 + i * 0.36
        q, r = (X + 2.5 + 2.35 * np.cos(a), 0.08, Z + 2.55 + 1.0 * np.sin(a)), 0.13 + 0.09 * alea(i, 3)
        if abs(q[0] - X - 2.5) > 0.95:
            v.sphere(*q, r, r * 0.8, r, r1, seg=6, tour=4, mat='roche')
    for x, y, z in ((1.05, 1.35, 2.75), (3.9, 1.2, 2.85), (3.3, 2.1, 2.4), (1.75, 2.25, 2.35)):
        v.tube([(X + x, y - 0.1, Z + z), (X + x + 0.05, y + 0.22, Z + z + 0.12)], 0.09, 0.01, hexc('#8ae8e0'), seg=5, lueur=0.7)
    v.boite(X + 1.75, 0, Z + 2.6, X + 3.25, 1.35, Z + 3.3, hexc('#241733'))
    for x in (1.65, 3.15):
        v.boite(X + x, 0, Z + 2.7, X + x + 0.2, 1.4, Z + 3.45, BOIS)
    v.boite(X + 1.55, 1.35, Z + 2.7, X + 3.45, 1.6, Z + 3.5, BOIS)
    for s in (-1, 1):  # les rails, leurs traverses et un wagonnet
        v.boite(X + 2.5 + s * 0.24 - 0.02, 0.03, Z + 3.0, X + 2.5 + s * 0.24 + 0.02, 0.075, Z + 4.0, FER, fin=1)
        v.tube([(X + 2.5 + s * 0.55, 1.36, Z + 3.4), (X + 2.5 + s * 0.8, 1.05, Z + 3.4)], 0.05, 0.05, BOIS, seg=4)
    for i in range(4):
        v.boite(X + 2.15, 0, Z + 3.35 + i * 0.17, X + 2.85, 0.035, Z + 3.42 + i * 0.17, BOIS, fin=1)
    v.sphere(X + 2.5, 1.2, Z + 3.5, 0.1, c=hexc('#ffe27a'), lueur=1, seg=7, tour=5)
    lum.append((X + 2.5, 1.2, Z + 3.6, 1))


def tour(v, vit, lum, X, Z, pal):
    x, z = X + 3, Z + 5.6
    a = hexc('#7a68a8')
    v.tube([(x, 0, z), (x, 0.35, z)], 2.6, 2.5, hexc('#3b2a5a'), seg=8, mat='blocs')
    for i in range(4):
        v.tube([(x, 0.4 + i * 1.6, z), (x, 2.0 + i * 1.6, z)], 2.1 - 0.25 * i, 1.85 - 0.25 * i, mix(a, BLANC, 0.1 * (i & 1)), seg=8, mat='blocs')
        v.tube([(x, 1.93 + i * 1.6, z), (x, 2.05 + i * 1.6, z)], 1.95 - 0.25 * i, 1.92 - 0.25 * i, hexc('#c8a8e8'), seg=8)
    v.tube([(x, 6.8, z), (x, 8.2, z)], 1.4, 0.06, hexc('#5a4a8a'), seg=8, mat='ardoise')
    v.sphere(x, 8.3, z, 0.16, c=hexc('#ff7ad0'), lueur=1, seg=8, tour=6)
    for i in range(8):  # huit aiguilles autour du toit
        q = (i + 0.5) * np.pi / 4
        v.tube([(x + 1.25 * np.cos(q), 6.7, z + 1.25 * np.sin(q)), (x + 1.25 * np.cos(q), 7.35, z + 1.25 * np.sin(q))], 0.11, 0.01, hexc('#c8a8e8'), seg=5)
    v.boite(x - 0.4, 3.2, z + 1.4, x + 0.4, 4.4, z + 1.7, hexc('#241733')).boite(x - 0.28, 3.3, z + 1.5, x + 0.28, 4.3, z + 1.74, hexc('#ff7ad0'), lueur=1)
    zp = Z + 7.55
    v.boite(X + 1.95, 0, zp - 0.3, X + 3.05, 1.35, zp, hexc('#241733')).boite(X + 2.45, 0, zp - 0.2, X + 2.55, 1.2, zp + 0.02, hexc('#ff7ad0'), lueur=1)
    lum += [(x, 3.8, z + 1.9, 1), (X + 2.5, 0.8, zp + 0.2, 1)]


# ---------------------------------------------------------------- petites choses


def panneau(v, x, z):
    v.tube([(x, 0, z), (x, 0.5, z)], 0.06, 0.06, BOIS, seg=6)
    for i, (y, d) in enumerate(((0.4, 0.0), (0.575, 0.02), (0.75, -0.015))):  # trois planches clouées
        v.boite(x - 0.4 + d, y, z - 0.02, x + 0.4 + d, y + 0.165, z + 0.075, mix(hexc('#c08a54'), BLANC, 0.07 * i), mat='bois')
        for s in (-0.34, 0.34):
            v.sphere(x + s + d, y + 0.085, z + 0.08, 0.018, c=FER, seg=5, tour=3, fin=1)
    for y in (0.52, 0.65, 0.78):
        v.boite(x - 0.26, y, z + 0.075, x + 0.26 - (y < 0.6) * 0.18, y + 0.04, z + 0.09, hexc('#7a4a34'), fin=1)
    v.sphere(x, 0.03, z, 0.13, 0.06, 0.12, PIERRE, seg=6, tour=4, mat='roche').boite(x - 0.44, 0.915, z - 0.05, x + 0.44, 0.96, z + 0.12, BOIS)


def lampadaire(v, x, z):
    f = hexc('#4a5272')
    v.tube([(x, 0, z), (x, 0.12, z)], 0.17, 0.13, f, seg=8).tube([(x, 0.1, z), (x, 1.5, z)], 0.055, 0.045, f, seg=6)
    for y in (0.3, 1.42):  # deux bagues
        v.tube([(x, y, z), (x, y + 0.06, z)], 0.085, 0.085, f, seg=7, fin=1)
    v.sphere(x, 1.68, z, 0.15, 0.18, 0.15, hexc('#ffe9a0'), lueur=1, seg=9, tour=6)
    for i in range(4):  # la cage
        a = i * np.pi / 2 + 0.785
        u, w = np.cos(a), np.sin(a)
        v.tube([(x + 0.1 * u, 1.5, z + 0.1 * w), (x + 0.19 * u, 1.86, z + 0.19 * w)], 0.018, 0.018, f, seg=4)
    v.tube([(x, 1.86, z), (x, 1.96, z)], 0.17, 0.04, f, seg=8).sphere(x, 2.02, z, 0.045, c=LAITON, seg=6, tour=4)


def cloture(v, x, z, g, d):
    c = hexc('#f0dfc0')
    for i in range(2):
        v.tube([(x + 0.25 + i * 0.5, 0, z), (x + 0.25 + i * 0.5, 0.58, z)], 0.075, 0.07, c, seg=6, mat='bois').tube([(x + 0.25 + i * 0.5, 0.58, z), (x + 0.25 + i * 0.5, 0.67, z)], 0.07, 0.008, c, seg=6)
        for y in (0.265, 0.475):
            v.sphere(x + 0.25 + i * 0.5, y, z + 0.075, 0.016, c=FER, seg=4, tour=3, fin=1)
    for y in (0.22, 0.43):
        v.boite(x if g else x + 0.1, y, z - 0.03, x + 1 if d else x + 0.9, y + 0.09, z + 0.03, c, mat='bois')


def rocher(v, x, z, k, c):
    r = 0.36 + 0.08 * alea(k, 1)
    v.sphere(x, 0.24, z, r, 0.36, r * 0.85, c, seg=8, tour=5, ombre=0.3, rot=k * 20 % 40, mat='roche')
    v.sphere(x + 0.26, 0.12, z + 0.2, 0.17, 0.17, 0.15, mix(c, (30, 20, 60), 0.15), seg=6, tour=4, mat='roche')
    v.sphere(x - 0.27, 0.06, z + 0.24, 0.1, 0.09, 0.09, mix(c, BLANC, 0.1), seg=5, tour=3, mat='roche')


def fleurs(v, x, z, k, cs):
    for i in range(5):
        a, b = x + 0.12 + 0.76 * alea(k, i, 1), z + 0.12 + 0.76 * alea(k, i, 2)
        h = 0.2 + 0.12 * alea(k, i, 3)
        c = cs[(k + i) % 3]
        brin(v, a, b, h, 0.03, hexc('#4a9a4c'))
        t = np.arange(5) * 1.2566
        P = [(a, h + 0.03, b)] + [(a + 0.095 * np.cos(q), h + 0.045, b + 0.095 * np.sin(q)) for q in t]
        v.pose(P, [(0, (j + 1) % 5 + 1, j + 1) for j in range(5)], c, np.tile((0, 1, 0), (6, 1)), os=1, fin=1)
        P = [(a, h + 0.075, b)] + [(a + 0.035 * np.cos(q), h + 0.05, b + 0.035 * np.sin(q)) for q in t[:4] * 1.25]
        v.pose(P, [(0, (j + 1) % 4 + 1, j + 1) for j in range(4)], hexc('#fff0a0'), np.tile((0, 1, 0), (5, 1)), os=1, fin=1)


def brin(v, x, z, h, l, c, a=0.0, **o):
    """Un brin d'herbe : une seule feuille, vue des deux côtés."""
    dx, dz = l * np.cos(a), l * np.sin(a)
    p = [(x - dx, 0, z - dz), (x + dx, 0, z + dz), (x + dx * 0.4 + h * 0.18 * np.sin(a * 3), h, z)]
    v.pose(p, [(0, 1, 2), (0, 2, 1)], c, np.tile((0, 0.9, 0.44), (3, 1)), os=1, fin=1, ombre=0.35)


def hautes_herbes(v, x, z, k, feuille):
    for i in range(14):
        a, b = x + 0.06 + 0.88 * ((i % 4 + alea(k, i)) / 4), z + 0.06 + 0.88 * ((i // 4 + alea(k, i, 5)) / 4)
        brin(v, a, b, 0.45 + 0.28 * alea(k, i, 6), 0.1, feuille[1 + (i * 7 + k) % 3], (alea(k, i, 7) - 0.5) * 1.4)


def broutille(v, x, z, ambiance, n, pal):
    """Une petite chose au sol, au même endroit que sur les tuiles (broutille() dans tiles.py). Rend faux si rien."""
    k = n % 6
    pose = lambda a, b, r, h, c, y=0.0, **o: v.sphere(x + a, y, z + b, r, h, r, c, seg=6, tour=4, **o)
    if k == 0:
        for a, b, r in ((-0.22, 0.06, 0.1), (0.1, -0.08, 0.13), (0.08, 0.2, 0.08)):
            pose(a, b, r, r * 0.8, mix(pal[5], PIERRE, 0.7))
    elif k == 3 and ambiance in ('forest', 'marsh', 'day'):
        for a, b, t in ((-0.12, 0.0, 1.0), (0.14, 0.12, 0.7)):
            v.tube([(x + a, 0, z + b), (x + a, 0.2 * t, z + b)], 0.045 * t, 0.035 * t, hexc('#fff4e0'), seg=5)
            pose(a, b, 0.14 * t, 0.1 * t, hexc('#e0604c'), 0.2 * t)
            pose(a + 0.03, b + 0.09 * t, 0.03, 0.02, BLANC, 0.27 * t, fin=1)
    elif k == 4 and ambiance in ('forest', 'marsh', 'dawn', 'day'):
        for i in range(6):
            a = i * 1.05
            brin(v, x + 0.16 * np.cos(a), z + 0.12 * np.sin(a), 0.32, 0.12, pal[2] if i & 1 else pal[4], a)
    elif ambiance == 'snow' and k == 1:
        pose(0, 0.05, 0.24, 0.12, hexc('#f4f9ff'))
    elif ambiance == 'sand' and k == 1:  # un os
        v.tube([(x - 0.2, 0.05, z), (x + 0.2, 0.05, z + 0.08)], 0.04, 0.04, hexc('#f4ecd8'), seg=5)
        pose(-0.21, -0.03, 0.06, 0.06, hexc('#f4ecd8'), 0.05), pose(0.22, 0.11, 0.06, 0.06, hexc('#f4ecd8'), 0.05)
    elif k in (1, 2) and ambiance not in ('sand', 'lava'):
        for i in range(4):
            brin(v, x + 0.1 * (i - 1.5), z + 0.06 * (i & 1), 0.28 + 0.06 * (i & 1), 0.08, pal[2] if i & 1 else pal[4], i * 0.4 - 0.6)
    else:
        return False
    return True


def nenuphar(v, x, z, ambiance, k):
    if ambiance == 'snow':
        v.tube([(x, -0.12, z), (x, -0.02, z)], 0.36, 0.33, hexc('#eefaff'), seg=6)
    elif ambiance not in ('lava', 'sand'):
        t = np.linspace(0.3, 2 * np.pi - 0.1, 10)
        v.pose([(x, -0.06, z)] + [(x + 0.34 * np.cos(a), -0.06, z + 0.34 * np.sin(a)) for a in t], [(0, i + 2, i + 1) for i in range(9)],
               hexc('#5fae5a'), np.tile((0, 1, 0), (11, 1)))  # fmt: skip
        if k & 1:
            v.sphere(x + 0.05, 0.02, z, 0.12, 0.09, 0.12, hexc('#ffb0d0'), seg=7, tour=5)


# ---------------------------------------------------------------- le sol


def flou(m, r):
    return ndimage.gaussian_filter(m.astype(np.float32), r, mode='nearest')


def peint_le_sol(rows, W, H, pal, ambiance, ombres):
    """L'image du sol, et la part d'eau de chaque point."""
    LW, LH = W + 2 * EST, H + NORD + SUD
    g = np.array([list(r) for r in rows])
    px = (np.arange(COTE) + 0.5) / COTE
    cx, cy = px * LW, px * LH
    ix, iy = np.clip(cx.astype(int), 0, LW - 1), np.clip(cy.astype(int), 0, LH - 1)
    lettre = g[iy][:, ix]
    e = COTE / LW, COTE / LH  # pixels par case
    adoucit = lambda m, r: flou(m, (r * e[1], r * e[0]))
    bruit = np.random.default_rng(3).random((COTE, COTE)).astype(np.float32)
    grain = lambda r: (lambda b: (b - b.mean()) / b.std())(adoucit(bruit, r))
    b1, b2 = grain(0.55), grain(0.12)
    im = np.empty((COTE, COTE, 3), np.float32)
    im[:] = pal[3]
    im[b1 > 0.75] = mix(pal[3], pal[4], 0.45)
    im[b1 < -0.9] = mix(pal[3], pal[2], 0.6)
    im[(b2 > 1.9) & (b1 > -0.5)] = mix(pal[3], pal[4], 0.8)
    im[b2 < -2.1] = mix(pal[3], pal[2], 0.9)
    chemin = adoucit((lettre == ':') | (lettre == '_'), 0.2) + b2 * 0.012
    im[chemin > 0.36] = mix(pal[2], pal[1], 0.4)
    im[chemin > 0.42] = pal[5]
    dedans = chemin > 0.5
    im[dedans] = pal[6]
    im[dedans & (b1 > 0.5)] = mix(pal[6], pal[7], 0.6)
    im[dedans & (b2 > 1.7)] = pal[7]
    im[dedans & (b2 < -1.9)] = mix(pal[6], pal[5], 0.7)
    place = (adoucit(lettre == '_', 0.05) > 0.5) & dedans
    X, Y = np.meshgrid(cx, cy)
    rang = np.floor(Y * 2)
    u, w = (X * 1.0 + (rang % 2) * 0.5) % 1, (Y * 2) % 1
    teinte = ((np.floor(X + (rang % 2) * 0.5) * 7 + rang * 13) % 5) / 5
    im[place] = (np.array(pal[6]) * (1 - teinte[..., None] * 0.5) + np.array(pal[7]) * teinte[..., None] * 0.5)[place]
    im[place & ((u < 0.05) | (w < 0.1))] = pal[5]
    im[place & ((u > 0.05) & (u < 0.09) | (w > 0.1) & (w < 0.18))] = pal[7]
    eau = adoucit(lettre == '~', 0.22) + b2 * 0.006
    im[eau > 0.26] = mix(pal[5], pal[6], 0.4)
    im[eau > 0.33] = pal[7]
    im[eau > 0.52] = mix(pal[7], pal[9], 0.35)
    im[eau > 0.7] = mix(pal[8], pal[9], 0.3)
    # l'ombre des arbres et des murs, vers le bas à droite
    o = np.zeros((COTE, COTE), np.float32)
    for x0, z0, x1, z1, rond in ombres:
        x0, x1, z0, z1 = x0 + EST, x1 + EST, z0 + NORD, z1 + NORD
        s = np.s_[max(0, int(z0 * e[1])) : int(z1 * e[1]) + 1, max(0, int(x0 * e[0])) : int(x1 * e[0]) + 1]
        if rond:
            a = ((X[s] - (x0 + x1) / 2) / ((x1 - x0) / 2)) ** 2 + ((Y[s] - (z0 + z1) / 2) / ((z1 - z0) / 2)) ** 2 < 1
            o[s] = np.maximum(o[s], a)
        else:
            o[s] = 1
    o = adoucit(o, 0.05)[..., None] * (eau < 0.6)[..., None]
    im = im * (1 - o * (1 - np.array((0.62, 0.66, 0.8))))
    return np.clip(im, 0, 255).astype(np.uint8), eau


def terrain(eau, LW, LH):
    """Le sol est plat, et descend sous l'eau."""
    n = 2
    x, z = np.arange(LW * n + 1) / n, np.arange(LH * n + 1) / n
    j = np.clip((z / LH * COTE).astype(int), 0, COTE - 1)
    i = np.clip((x / LW * COTE).astype(int), 0, COTE - 1)
    y = -0.6 * np.clip((flou(eau, 6)[j][:, i] - 0.38) / 0.3, 0, 1)
    X, Z = np.meshgrid(x - EST, z - NORD)
    return X, y, Z, n


def dalle(X, y, Z, n, x0, z0, x1, z1):
    """Un morceau du sol. Les carrés plats qui se touchent ne font qu'un rectangle par rangée."""
    v = Volume()
    P, F, num = [], [], {}
    if not y[int((z0 + NORD) * n) : int((z1 + NORD) * n) + 1, int((x0 + EST) * n) : int((x1 + EST) * n) + 1].any():
        return v.face([(x0, 0, z1), (x1, 0, z1), (x1, 0, z0), (x0, 0, z0)], BLANC, fin=1)

    def s(j, i):
        if (j, i) not in num:
            num[j, i] = len(P)
            P.append((X[j, i], y[j, i], Z[j, i]))
        return num[j, i]

    for j in range(int((z0 + NORD) * n), int((z1 + NORD) * n)):
        for i in range(int((x0 + EST) * n), int((x1 + EST) * n)):
            a, b, c, d = s(j, i), s(j, i + 1), s(j + 1, i + 1), s(j + 1, i)
            F += [(a, d, c), (a, c, b)]
    return v.pose(P, F, BLANC, np.tile((0, 1, 0), (len(P), 1)), fin=1)


# ---------------------------------------------------------------- une carte entière


def batit(m, dossier, no):
    r = m['volume']
    W, H, foot, trees, mi = r['W'], r['H'], r['foot'], r['trees'], r['rang']
    pals = T.moods()[m['mood']]
    amb = m['mood']
    pal = pals[0]
    feuille = feuillage(pals, amb)
    if amb == 'dawn':
        feuille = hexc('#5f9a50'), hexc('#8fae58'), hexc('#f2a0b4'), hexc('#ffd0d8')
    LW, LH = W + 2 * EST, H + NORD + SUD
    # la carte et ses abords : le bord se prolonge, sans portes ni personnages
    sol = [[c if c in ':_~,' else '.' for c in ligne] for ligne in r['kind']]
    clip = lambda x, y: (min(max(x, 0), W - 1), min(max(y, 0), H - 1))
    grand = [[sol[clip(x - EST, y - NORD)[1]][clip(x - EST, y - NORD)[0]] for x in range(LW)] for y in range(LH)]
    morceaux, vitres, lum, ombres, ailes = {}, Volume(), [], [], None

    def ou(x, z):
        return morceaux.setdefault((int((x + EST) // MORCEAU), int((z + NORD) // MORCEAU)), Volume())

    modeles = [nu(arbre(amb, k, feuille)) for k in range(3 if amb in ('snow', 'sand', 'lava', 'marsh') else 5)]

    buisson, baies = nu(arbuste(feuille)), nu(arbuste(feuille, hexc('#f0675a')))

    def plante(x, z, k, t=1.0):
        n = k % 12  # chênes et peupliers aux mêmes endroits que sur les tuiles
        forme = 3 if n in (5, 6) and amb != 'forest' else 4 if n == 7 else k % 3
        ou(x, z).ajoute(modeles[forme if forme < len(modeles) else k % 3], x, 0, z, t)
        ombres.append((x - 0.75 * t, z - 0.45 * t, x + 1.15 * t, z + 0.75 * t, 1))

    faits = set()
    for y in range(H):
        for x in range(W):
            if (x, y) in trees and (x, y) not in faits:
                q = [(x + i, y + j) for i in (0, 1) for j in (0, 1)]
                k = T.h2(x, y, mi)
                if all(z in trees and z not in faits for z in q):
                    faits |= set(q)
                    plante(x + 1 + (alea(x, y) - 0.5) * 0.25, y + 1.05, k, 0.95 + 0.15 * alea(x, y, 1))
                else:
                    faits.add((x, y))
                    ou(x, y).ajoute(buisson, x + 0.5, 0, y + 0.55)
                    ombres.append((x, y + 0.2, x + 1.15, y + 1.1, 1))
    for y in range(-NORD, H + SUD, 2):  # la forêt autour, là où le bord de la carte est boisé
        for x in range(-EST, W + EST, 2):
            if -1 < x < W and -1 < y < H:
                continue
            a, b = clip(x, y), clip(x + 1, y + 1)
            if a in trees or b in trees:
                plante(x + 1 + (alea(x, y) - 0.5) * 0.6, y + 1.05 + (alea(x, y, 2) - 0.5) * 0.5, T.h2(x, y, mi), 0.95 + 0.25 * alea(x, y, 1))
    for x, y, c, forme, dx in r['stamps']:
        v = ou(x + 2, y + 2)
        x += dx  # la porte tombe juste au-dessus de la case où l'on entre
        p = pals[{'H': 2, 'h': 3, 'C': 4, 'M': 5, 'A': 3, 'N': 2, 'B': 3}.get(c, 2)]
        if c in 'HhCMANB':
            maison(v, vitres, lum, x, y, c, forme % 3, p, amb == 'snow', forme // 3)
            ombres.append((x + 0.3, y + 0.8, x + 5.25, y + 3.6, 0))
        elif c == 'V':
            ailes = moulin(v, vitres, lum, x, y, p)
        else:
            {'L': phare, 'Z': tour, 'Y': tente, 'G': mine}[c](v, vitres, lum, x, y, p)
        if c in 'LVZYG':
            l = {'L': 4, 'V': 4, 'Z': 6, 'Y': 5, 'G': 5}[c]
            h = {'L': 7, 'V': 5, 'Z': 8, 'Y': 4, 'G': 4}[c]
            ombres.append((x + 0.2, y + h - 3, x + l + 0.8, y + h + 0.1, 1))
    pierre = mix(pal[5], PIERRE, 0.6)
    petits = {}
    for c, f in (('S', panneau), ('!', lampadaire)):
        a = Volume()
        f(a, 0, 0)
        petits[c] = nu(a)
    rows = r['rows']
    eau = lambda x, y: 0 <= x < W and 0 <= y < H and sol[y][x] == '~'
    for y in range(H):
        for x in range(W):
            if (x, y) in foot:
                continue
            c, v, k = rows[y][x], ou(x, y), T.h2(x, y, mi)
            X, Z = x + 0.5, y + 0.5
            if c == 'S':
                v.ajoute(petits['S'], X, 0, Z)
            elif c == '!':
                v.ajoute(petits['!'], X, 0, Z)
                lum.append((X, 1.68, Z, 1))
            elif c == '=':
                cloture(v, x, Z, x > 0 and rows[y][x - 1] == '=', x < W - 1 and rows[y][x + 1] == '=')
            elif c == '#':
                rocher(v, X, Z, k, pierre)
            elif c == 't':
                v.ajoute(baies, X, 0, Z)
            elif c == '"':
                hautes_herbes(v, x, y, k, [pal[1], pal[1], pal[2], pal[4]] if amb != 'snow' else feuille)
            elif c == ',':
                fleurs(v, x, y, k, (pal[13], pal[14], pal[15]))
            elif eau(x, y) and all(eau(x + i, y + j) for i in (-1, 0, 1) for j in (-1, 0, 1)) and k % 13 == 0:
                nenuphar(v, X, Z, amb, k // 13)
            elif c == '.' and (h := T.h2(x, y, 31 + mi)) % 7 == 0 and broutille(v, X, Z, amb, h // 7, pal):
                pass
            elif c == '.' and k % 9 == 0:
                for i in range(3):
                    brin(v, X + 0.13 * (i - 1), Z + 0.05 * (i & 1), 0.3 + 0.08 * (i & 1), 0.085, pal[2] if i & 1 else pal[4], i * 0.5 - 0.5)
            if c in 'S=#t!':
                ombres.append((x + 0.1, y + 0.35, x + 1.1, y + 0.85, 1))
    im, e = peint_le_sol(grand, W, H, pal, amb, ombres)
    png(f'{dossier}/sol{no}.png', im)
    parts = []
    X, Y, Z, n = terrain(e, LW, LH)
    for z in range(-NORD, H + SUD, MORCEAU):
        for x in range(-EST, W + EST, MORCEAU):
            parts.append((SOL, dalle(X, Y, Z, n, x, z, min(x + MORCEAU, W + EST), min(z + MORCEAU, H + SUD))))
    parts += [(DECOR, v) for v in morceaux.values() if v.nb]
    if vitres.nb:
        parts.append((VITRES, vitres))
    if any('~' in ''.join(l) for l in sol):
        zs = [y for y in range(LH) if '~' in grand[y]]
        xs = [x for x in range(LW) if any(l[x] == '~' for l in grand)]
        x0, x1, z0, z1 = xs[0] - EST - 1, xs[-1] - EST + 2, zs[0] - NORD - 1, zs[-1] - NORD + 2
        t = 0.12
        v = Volume().face([(x0, -t, z1), (x1, -t, z1), (x1, -t, z0), (x0, -t, z0)], BLANC, fin=1)
        parts.append((EAU, v))
    axe = (0, 0, 0)
    if ailes:
        parts.append((DECOR, ailes[0]))
        axe = ailes[1]
    nb = ecrit_carte(f'{dossier}/carte{no}.bin', parts, lum, axe, (EST, NORD, LW, LH), pal, len(parts) - 1 if ailes else 65535, amb == 'lava')
    return sum(v.nb for _, v in parts), nb


def ecrit_carte(chemin, parts, lum, axe, cadre, pal, ailes, brille=0, fixe=True):
    """En-tête de 48 octets, morceaux de 40 octets, lumières de 8 octets, puis sommets et triangles.

    fixe : la caméra ne tourne pas, on retire donc ce qu'elle ne verra jamais.
    """
    q = lambda v: int(round(v * 256))
    eau = [int(c) for c in pal[9]] + [255] + [int(c) for c in pal[11]] + [255]
    tete = struct.pack('<4H3h', len(parts), len(lum), ailes, 0, *map(q, axe)) + struct.pack('<4H', *cadre) + bytes(eau) + bytes([brille])
    tete = tete.ljust(48, b'\0')
    lumieres = b''.join(struct.pack('<4h', q(x), q(y), q(z), k) for x, y, z, k in lum)
    debut = len(tete) + 40 * len(parts) + len(lumieres)
    fiches, corps = b'', b''
    total = 0
    for i, (genre, v) in enumerate(parts):
        p, peints = np.concatenate(v.p), 0
        nb = sum(map(len, v.f))
        if fixe and genre == DECOR and i != ailes:
            t = trie(v, coins_du_regard())
            s, f, n, epais, peints = octets(v, t)
            nb = len(t[5])
        else:
            s, f, n, epais, peints = octets(v)
        total += nb
        a, b = p.min(0), p.max(0)
        fiches += struct.pack('<6I6hI', debut + len(corps), n, debut + len(corps) + len(s), nb * 3, epais * 3, peints * 3, *(q(k) for k in (*a, *b)), genre)
        corps += s + f
    open(chemin, 'wb').write(tete + fiches + lumieres + corps)
    return total



# ---------------------------------------------------------------- les terrains de combat

# ambiance : sol, sol clair, bord, ciel, ce qui se dresse autour
TERRAINS = {
    'int': ('#c08a5c', '#d8a878', '#a8744a', '#6a4a5a', 'murs'),
    'cave': ('#5a5674', '#726e90', '#46425e', '#241f3a', 'pierres'),
    'tower': ('#5b4d86', '#7a68a8', '#46386c', '#251a44', 'colonnes'),
    'phare': ('#a87a50', '#c89a68', '#8a6040', '#2f4a78', 'murs'),
    'englouti': ('#3f7a8c', '#5aa0a8', '#2f5f78', '#16385a', 'algues'),
    'bibli': ('#8a5a48', '#b07a58', '#6a4238', '#3a2438', 'livres'),
    'halte': ('#f2dcda', '#fdf2ee', '#e0b8bc', '#c8708c', 'murs'),
    'marche': ('#8fb89c', '#b2d2b6', '#6f9a84', '#a87038', 'murs'),
    'logis2': ('#a4704a', '#bc8a60', '#8a5a3c', '#4f7a5c', 'murs'),
    'logis3': ('#b4947a', '#ccb096', '#9a7a64', '#a86a40', 'murs'),
    'blanc': ('#e6e6f0', '#ffffff', '#cfcfe0', '#f4f4fc', ''),
}
SOLS = dict(murs='planches', pierres='roche', colonnes='blocs', algues='roche', livres='planches')
SOLS[''] = 'neutre'
CIELS = dict(day='#a8dcf4', forest='#4a7a80', snow='#d4e6f6', dusk='#e8a0a0', dawn='#ffd8c4', sand='#f8dca0', marsh='#7a9a90', lava='#5a2a34')


def voile(v, c, t):
    """Le même volume, pris dans la brume du lointain."""
    w = Volume().ajoute(v)
    w.c = [np.c_[q[:, :3] * (1 - t) + np.array(c) * t, q[:, 3:]] for q in w.c]
    return w


def terrain_de_combat(amb, dossier, no):
    """La caméra est à l'origine, à 2,2 de haut, et regarde vers le nord. Les Échos sont vers z = -5 et z = -9."""
    dehors = amb in T.OUT
    v, loin, lum = Volume(), Volume(), []
    pals = T.moods()[amb]
    pal = pals[0]
    if dehors:
        sol, clair, bord, ciel, autour = pal[3], pal[4], pal[2], hexc(CIELS[amb]), 'arbres'
    else:
        *cs, autour = TERRAINS[amb]
        sol, clair, bord, ciel = map(hexc, cs)
    # le sol : des anneaux de plus en plus sombres
    seg = 28
    cz = -7.5

    def disque(x, z, r, c, y, ry=1.0, mat=None):
        t = np.arange(seg) * 2 * np.pi / seg
        if mat:  # bien rond, pour que la matière s'y découpe
            return v.face([(x + r * np.cos(a), y, z + r * ry * np.sin(a)) for a in -t], c, mat=mat, fin=1)
        p = [(x, y, z)] + [(x + r * np.cos(a) * (1 + 0.03 * np.sin(a * 5)), y, z + r * ry * np.sin(a) * (1 + 0.03 * np.sin(a * 5))) for a in t]
        v.pose(p, [(0, (i + 1) % seg + 1, i + 1) for i in range(seg)], c, np.tile((0, 1, 0), (seg + 1, 1)), fin=1, mat='neutre')

    dalles = 'crepi' if dehors else SOLS[autour]
    disque(0, cz, 60, bord, -0.02)
    disque(0, cz, 11, sol, 0.0, mat=dalles)
    chemin = pal[6] if dehors else clair
    for x, z, r in ((2.3, -8.75, 1.9), (-1.35, -5.25, 1.25)):  # la place de chaque Écho
        disque(x, z, r * 1.08, mix(chemin, (60, 30, 60), 0.18) if dehors else bord, 0.012, 0.8)
        disque(x, z, r, chemin, 0.02, 0.8, mat=dalles)
    if dehors:
        feuille = feuillage(pals, amb)
        if amb == 'dawn':
            feuille = hexc('#5f9a50'), hexc('#8fae58'), hexc('#f2a0b4'), hexc('#ffd0d8')
        for i in range(9):  # la terre n'est pas d'une seule couleur
            a, d = -0.9 + 1.8 * alea(i, no, 5), 4 + 9 * alea(i, no, 6)
            disque(np.sin(a) * d, -np.cos(a) * d - 1, 0.7 + 1.3 * alea(i, no, 7), mix(sol, clair if i & 1 else bord, 0.45), 0.004 + i * 0.0006, 0.6)
        m = [arbre(amb, k, feuille) for k in range(3)]
        if amb not in ('sand', 'lava'):  # la forêt derrière, dans la brume
            for i in range(14):
                a = -1.2 + 2.4 * i / 13
                r = 2.6 + 0.9 * alea(i, no, 8)
                loin.sphere(np.sin(a) * 23, 1.0, -np.cos(a) * 23, r, r * 0.95, r * 0.6, mix(feuille[i % 2], ciel, 0.38), seg=9, tour=6, os=2)
        for i in range(17):  # deux rangs d'arbres
            a = -1.25 + 2.5 * i / 16
            d = 15.5 + 3 * (i & 1) + alea(i, no)
            loin.ajoute(voile(m[i % 3], ciel, 0.2), np.sin(a) * d * 1.05, 0, -np.cos(a) * d - 0.5, 1.15 + 0.4 * alea(i, no, 1))
        for i in range(26):
            a, d = -1.2 + 2.4 * alea(i, no, 2), 3.5 + 10 * alea(i, no, 3)
            x, z = np.sin(a) * d, -np.cos(a) * d - 1
            if min((x - 2.3) ** 2 + (z + 8.75) ** 2 - 4.2, (x + 1.35) ** 2 + (z + 5.25) ** 2 - 2) < 0:
                continue
            if i % 4 == 0:
                fleurs(v, x, z, i, (pal[13], pal[14], pal[15]))
            else:
                for k in range(4):
                    brin(v, x + 0.13 * k, z, 0.28 + 0.1 * (k & 1), 0.06, pal[2] if k & 1 else pal[4], k * 0.6 - 0.9)
        for x, z, k in ((5.4, -11.5, 3), (-5.5, -10.5, 5)):
            (rocher if amb in ('snow', 'sand', 'lava', 'marsh') else lambda v, x, z, k, c: v.ajoute(arbuste(feuille), x, 0, z, 1.4))(v, x, z, k, PIERRE)
    else:
        for i in range(13):
            a = -1.2 + 2.4 * i / 12
            d = 14.5
            x, z = np.sin(a) * d, -np.cos(a) * d
            h = 1.6 + 2.2 * alea(i, no, 4)
            if autour == 'pierres':
                loin.tube([(x, 0, z), (x + 0.2, h, z)], 1.3, 0.12, mix(sol, bord, alea(i, no)), seg=9, mat='roche')
                if i % 4 == 1:
                    loin.tube([(x * 0.7, 0, z * 0.75), (x * 0.7 + 0.1, 0.9, z * 0.75)], 0.2, 0.03, hexc('#8ae8e0'), seg=5, lueur=1)
            elif autour == 'colonnes':
                loin.tube([(x, 0, z), (x, 0.4, z)], 0.8, 0.8, clair, seg=10, mat='blocs').tube([(x, 0.4 + j * 1.2, z) for j in range(6)], 0.55, 0.55, sol, seg=10, mat='blocs')
                loin.sphere(x, 2.0, z + 0.55, 0.16, c=hexc('#ff7ad0'), lueur=1, seg=6, tour=4)
            elif autour == 'algues':
                for k in range(3):
                    q = [(x + k * 0.5, 0, z), (x + k * 0.5 + 0.2, h * 0.5, z), (x + k * 0.5 - 0.15, h, z)]
                    loin.tube(q, 0.16, 0.03, hexc(('#3fae8c', '#e07a9a', '#58c0a0')[k]), seg=5, os=2)
            elif autour == 'livres':
                loin.boite(x - 1.3, 0, z - 0.4, x + 1.3, 4.5, z, hexc('#5a3428'))
                for y in (0.3, 1.3, 2.3, 3.3):
                    for k in range(8):
                        c = hexc(('#c8553d', '#4a80cc', '#e8b04a', '#5a9a6a', '#8a68b8')[(k * 3 + i + int(y)) % 5])
                        loin.boite(x - 1.15 + k * 0.29, y, z, x - 0.92 + k * 0.29, y + 0.62 + 0.15 * alea(k, i), z + 0.12, c, fin=1)
            elif autour == 'murs':
                loin.boite(x - 2, 0, z - 0.3, x + 2, 7, z, mix(ciel, BLANC, 0.35 if i & 1 else 0.28), fin=1, mat='crepi')
                loin.boite(x - 2, 0, z, x + 2, 1.1, z + 0.1, mix(bord, BLANC, 0.15), fin=1, mat='planches').boite(x - 2, 1.1, z, x + 2, 1.2, z + 0.2, bord, fin=1, mat='bois').boite(x - 2, 0, z, x + 2, 0.2, z + 0.18, bord, fin=1, mat='bois')
    ecrit_carte(f'{dossier}/carte{no}.bin', [(DECOR, v), (DECOR, loin)] if loin.nb else [(DECOR, v)], lum, (0, 0, 0), (0, 0, 0, 0), [ciel] * 16, 65535, not dehors, fixe=False)
