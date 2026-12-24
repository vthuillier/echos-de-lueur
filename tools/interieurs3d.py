"""Les intérieurs, les grottes et les tours en volume, d'après les mêmes lettres que le dessin en tuiles.

On enlève le toit et les murs du sud : seuls montent les murs qui ne cachent rien. Un mur au nord d'une pièce est une
plaque fine, au ras de la pièce, pour qu'on voie encore qui passe derrière.
"""

import numpy as np

import monde3d as M
import tiles as T
from monde3d import BLANC, BOIS, COTE, DECOR, EST, MORCEAU, NORD, SOL, SUD, VITRES, Volume, alea, fenetre, flou
from pix import hexc, mix, png

HAUT = {'cave': 1.55, 'englouti': 1.55, 'blanc': 1.5}
LIVRES = [hexc(c) for c in ('#c8553d', '#4a80cc', '#e8b04a', '#5a9a6a', '#8a68b8', '#f0e4c8')]


# ---------------------------------------------------------------- murs


def mur_sud(v, x, z, h, pal, mood, k):
    """Un mètre de mur qui regarde vers nous. z : son pied."""
    f = dict(fin=1)
    r = lambda x0, y0, x1, y1, c, e=0.0: v.face([(x0, y0, z + e), (x1, y0, z + e), (x1, y1, z + e), (x0, y1, z + e)], c, **f)
    if mood in ('cave', 'englouti'):
        return paroi_rocheuse(v, lambda a, b, e: (x + a, b, z + e), x, z, h, pal, mood)
    v.boite(x, h - 0.02, z - 0.22, x + 1, h + 0.04, z + 0.05, pal[6] if mood != 'blanc' else pal[8])
    v.boite(x, 0, z - 0.22, x + 1, h, z, pal[7], **f)
    if mood == 'blanc':
        for a in (0.0, 0.5):
            r(x + a, 0.05, x + a + 0.03, h - 0.1, pal[6], 0.01)
        r(x, h * 0.5, x + 0.7, h * 0.5 + 0.03, pal[6], 0.01)
    elif mood in ('tower', 'phare'):
        n = 5
        for j in range(n):
            y0, y1 = h * j / n, h * (j + 1) / n
            for i in (0, 1):
                a = (i + 0.5 * (j & 1)) * 0.5 * 1.0
                x0, x1 = x + a, min(x + a + 0.5, x + 1.0)
                c = mix(pal[7], pal[8], alea(int(x * 2) + i, j, k)) if alea(int(x) + i, j, 3) > 0.35 else mix(pal[7], pal[6], 0.45)
                if x1 - x0 > 0.1:
                    r(x0 + 0.02, y0 + 0.02, x1 - 0.02, y1 - 0.02, c, 0.025)
            if j & 1:
                r(x, y0 + 0.02, x + 0.23, y1 - 0.02, mix(pal[7], pal[8], 0.4), 0.025)
        v.boite(x, 0, z, x + 1, 0.16, z + 0.06, pal[6])
    else:  # papier peint et boiseries
        for i in range(3):
            r(x + i / 3, 0.66, x + i / 3 + 1 / 6, h, pal[8], 0.008)
        v.boite(x, 0, z, x + 1, 0.62, z + 0.04, pal[4], **f)
        for i in range(2):
            r(x + 0.07 + i * 0.5, 0.18, x + 0.43 + i * 0.5, 0.54, mix(pal[4], pal[5], 0.55), 0.05)
        v.boite(x, 0.6, z, x + 1, 0.69, z + 0.075, pal[5])
        v.boite(x, 0, z, x + 1, 0.1, z + 0.07, pal[3])


def paroi_rocheuse(v, place, x, z, h, pal, mood):
    """Une paroi irrégulière, à facettes. Deux mètres voisins partagent leurs points."""
    n, m = 3, 4

    def p(i, j):
        X, Z = int(round((x + i / n) * 3)), int(round(z * 3))
        e = 0.26 * alea(X, j, Z % 97) - 0.05 if j < m else -0.18
        return place(i / n, h * j / m * (0.92 + 0.16 * alea(X, j + 9, Z % 89)), e + (0.12 if j == 0 else 0))

    for j in range(m):
        for i in range(n):
            c = mix(pal[5], pal[7], 0.25 + 0.75 * alea(i + int(x) * 3, j, int(z * 7)))
            a, b, d, e = p(i, j), p(i + 1, j), p(i + 1, j + 1), p(i, j + 1)
            v.face([a, b, d], c, fin=1).face([a, d, e], mix(c, pal[8], 0.12), fin=1)
    a, b = p(0, m), p(1 * n, m)
    q = place(1, h, -0.5), place(0, h, -0.5)
    v.face([a, b, *q], mix(pal[8], pal[7], 0.4))
    if mood == 'englouti' and alea(int(x), int(z), 5) > 0.55:
        s = place(0.5, 0, 0.2)
        for d in (-0.15, 0.1):
            v.tube([(s[0] + d, 0, s[2]), (s[0] + d + 0.08, 0.5, s[2]), (s[0] + d - 0.05, 0.95, s[2])], 0.07, 0.02, hexc('#3fae8c'), seg=5, os=1)


def mur_cote(v, x, z, sens, h, pal, mood):
    """Un mètre de mur sur le côté d'une pièce. sens 1 : il regarde vers l'est."""
    if mood in ('cave', 'englouti'):
        place = (lambda a, b, e: (x + e, b, z + 1 - a)) if sens > 0 else (lambda a, b, e: (x - e, b, z + a))
        return paroi_rocheuse(v, place, z, x, h, pal, mood)
    a, b = (x - 0.16, x) if sens > 0 else (x, x + 0.16)
    v.boite(a, 0, z, b, h, z + 1, mix(pal[7], pal[6], 0.25), fin=1)
    v.boite(a - 0.02, h, z, b + 0.02, h + 0.05, z + 1, pal[6] if mood != 'blanc' else pal[8])
    if mood not in ('tower', 'phare', 'blanc'):
        c, d = (x, x + 0.04) if sens > 0 else (x - 0.04, x)
        v.boite(c, 0, z, d, 0.62, z + 1, pal[4], fin=1).boite(c, 0.6, z, d + 0.03 * (sens > 0), 0.69, z + 1, pal[5], fin=1)


def accroche(v, vit, lum, x, z, h, mood, style, g):
    """Ce qui pend au mur : mêmes choix que decor_mural() dans tiles.py. Rend vrai pour une fenêtre."""
    X = x + 0.5
    if mood == 'blanc':
        return False
    if style == 'cave':
        if g % 3 == 0:
            for d, a, l in ((-0.15, -0.2, 0.3), (0.03, 0.0, 0.42), (0.2, 0.25, 0.26)):
                v.tube([(X + d, 0.75, z + 0.1), (X + d + a * 0.5, 0.75 + l, z + 0.28)], 0.075, 0.01, hexc('#8af0e4'), seg=5, lueur=1)
            lum.append((X, 0.9, z + 0.3, 3))
        return False
    if style == 'tower':
        if g % 2:
            v.boite(X - 0.36, 1.5, z, X + 0.36, 1.56, z + 0.08, hexc('#d8d0f0'))
            v.face([(X - 0.28, 0.65, z + 0.05), (X, 0.5, z + 0.05), (X + 0.28, 0.65, z + 0.05), (X + 0.28, 1.5, z + 0.05), (X - 0.28, 1.5, z + 0.05)], hexc('#d0559c'))
            v.sphere(X, 1.08, z + 0.06, 0.12, 0.12, 0.03, hexc('#fff0fa'), seg=8, tour=5, fin=1)
        else:
            v.boite(X - 0.17, 0.6, z, X + 0.17, 1.5, z + 0.04, hexc('#33284f'))
            v.boite(X - 0.11, 0.68, z + 0.02, X + 0.11, 1.42, z + 0.06, hexc('#a5f0ff'), lueur=0.8)
        return False
    if style == 'phare':
        t = np.linspace(0, 2 * np.pi, 13)
        v.tube([(X + 0.36 * np.cos(a), 1.08 + 0.36 * np.sin(a), z + 0.05) for a in t], 0.06, 0.06, hexc('#e8b04a'), seg=5)
        vit.pose([(X, 1.08, z + 0.05)] + [(X + 0.34 * np.cos(a), 1.08 + 0.34 * np.sin(a), z + 0.05) for a in t[:12]], [(0, i + 1, (i + 1) % 12 + 1) for i in range(12)], BLANC, np.tile((0, 0, 1), (13, 1)))
        return False
    q = g % 6
    if q < 2 and mood != 'bibli':
        fenetre(v, vit, X, 0.88, z, 0.6, 0.72, hexc('#fff4e0'))
        for s in (-1, 1):  # des rideaux
            v.tube([(X + s * 0.36, 0.78, z + 0.08), (X + s * 0.33, 1.25, z + 0.08), (X + s * 0.28, 1.66, z + 0.08)], 0.09, 0.07, hexc('#d9574c'), seg=6)
        v.boite(X - 0.5, 1.64, z, X + 0.5, 1.72, z + 0.14, BOIS)
        return True
    if q == 2:
        v.boite(X - 0.2, 0.75, z, X + 0.2, 1.65, z + 0.14, BOIS)
        v.sphere(X, 1.42, z + 0.14, 0.16, 0.16, 0.03, hexc('#fff8e0'), seg=10, tour=4)
        v.boite(X - 0.012, 1.42, z + 0.165, X + 0.012, 1.54, z + 0.18, (40, 25, 50), fin=1).boite(X, 1.41, z + 0.165, X + 0.08, 1.434, z + 0.18, (40, 25, 50), fin=1)
        v.sphere(X, 0.98, z + 0.13, 0.08, 0.08, 0.03, hexc('#ffd84a'), seg=8, tour=4)
    elif q == 3 or mood == 'bibli' and q == 0:
        v.boite(X - 0.42, 0.88, z, X + 0.42, 1.5, z + 0.05, hexc('#e8b04a'))
        v.boite(X - 0.35, 0.95, z + 0.03, X + 0.35, 1.43, z + 0.06, hexc('#9adfff'), fin=1)
        v.face([(X - 0.35, 0.95, z + 0.07), (X + 0.35, 0.95, z + 0.07), (X + 0.35, 1.08, z + 0.07), (X + 0.05, 1.24, z + 0.07), (X - 0.35, 1.1, z + 0.07)], hexc('#66b954'), fin=1)
    elif q == 4:
        v.boite(X - 0.44, 1.02, z, X + 0.44, 1.08, z + 0.24, BOIS)
        for d, c, l in ((-0.27, '#6fa8dc', 0.24), (0.0, '#d9574c', 0.32), (0.27, '#ffe27a', 0.2)):
            v.tube([(X + d, 1.09, z + 0.12), (X + d, 1.09 + l, z + 0.12)], 0.09, 0.07, hexc(c), seg=7)
    elif mood == 'bibli':
        v.boite(X - 0.04, 1.0, z, X + 0.04, 1.2, z + 0.12, hexc('#c9a25a')).sphere(X, 1.33, z + 0.14, 0.1, 0.14, 0.1, hexc('#ffe9a0'), lueur=1, seg=7, tour=5)
        lum.append((X, 1.33, z + 0.25, 0))
    return False


# ---------------------------------------------------------------- meubles


def livres(v, x0, x1, y, z, k, h=0.34):
    x, i = x0, 0
    while x < x1 - 0.06:
        l, t = 0.07 + 0.06 * alea(k, i, 1), h * (0.72 + 0.28 * alea(k, i, 2))
        v.boite(x, y, z - 0.2, min(x + l, x1), y + t, z, LIVRES[int(alea(k, i, 3) * 5.99)], fin=1)
        x += l + 0.012
        i += 1


def meuble(v, lum, c, x, y, k, voisin, pal, pals, mood):
    O, E, N, S = voisin(-1, 0), voisin(1, 0), voisin(0, -1), voisin(0, 1)
    X, Z = x + 0.5, y + 0.5
    bois, clair, fonce = hexc('#b07440'), hexc('#d8a060'), hexc('#7a4a34')
    if mood == 'tower':
        bois, clair, fonce = hexc('#7a6fc0'), hexc('#a8a0e0'), hexc('#4a3f80')
    if c == 'b':
        z = y + 0.62
        x0, x1 = x + 0.05 * (not O), x + 1 - 0.05 * (not E)
        v.boite(x0, 0, y + 0.02, x1, 1.62, z - 0.3, fonce)
        for d, on in ((x0, not O), (x1 - 0.06, not E)):
            if on:
                v.boite(d, 0, y + 0.05, d + 0.06, 1.62, z, bois)
        for j, h in enumerate((0.05, 0.55, 1.05, 1.56)):
            v.boite(x0, h, y + 0.05, x1, h + 0.07, z, clair if j == 3 else bois)
            if j < 3:
                livres(v, x0 + 0.08 * (not O), x1 - 0.08 * (not E), h + 0.07, z - 0.04, k + j * 31)
        if k % 5 == 0:
            v.sphere(X, 1.82, y + 0.35, 0.18, c=hexc('#6fa8dc'), seg=9, tour=6).tube([(X, 1.62, y + 0.35), (X, 1.66, y + 0.35)], 0.12, 0.05, hexc('#e8b04a'), seg=7)
    elif c == 't':
        x0, x1, z0, z1 = x + 0.04 * (not O), x + 1 - 0.04 * (not E), y + 0.12 * (not N), y + 1 - 0.14 * (not S)
        v.boite(x0, 0.5, z0, x1, 0.6, z1, clair)
        v.boite(x0 + 0.05 * (not O), 0.4, z0 + 0.05, x1 - 0.05 * (not E), 0.5, z1 - 0.04 * (not S), bois, fin=1)
        for a, on in ((x0 + 0.1, not O), (x1 - 0.1, not E)):
            for b, n in ((z0 + 0.1, not N), (z1 - 0.1, not S)):
                if on and n:
                    v.tube([(a, 0, b), (a, 0.45, b)], 0.05, 0.06, fonce, seg=6)
        q = k % 6
        if q == 0:
            v.tube([(X, 0.61, Z), (X, 0.76, Z)], 0.09, 0.11, hexc('#fff4e0'), seg=9).sphere(X, 0.76, Z, 0.09, 0.012, 0.09, fonce, seg=8, tour=4, fin=1)
        elif q == 1:
            for s in (-1, 1):
                p = [(X, 0.62, Z + 0.16), (X, 0.62, Z - 0.16), (X + s * 0.26, 0.66, Z - 0.16), (X + s * 0.26, 0.66, Z + 0.16)]
                v.face(p[::-s], hexc('#fffaf0'))
        elif q == 2:
            v.tube([(X, 0.6, Z), (X, 0.8, Z)], 0.055, 0.05, hexc('#fff4e0'), seg=7).tube([(X, 0.82, Z), (X, 0.92, Z)], 0.035, 0.005, hexc('#ffc04a'), seg=6, lueur=1)
        elif q == 3:
            v.tube([(X, 0.61, Z), (X, 0.7, Z)], 0.1, 0.19, hexc('#6fa8dc'), seg=10)
            for a, r in ((0, '#e0604c'), (2.1, '#ffd04a'), (4.2, '#7ac04a')):
                v.sphere(X + 0.08 * np.cos(a), 0.76, Z + 0.08 * np.sin(a), 0.075, c=hexc(r), seg=7, tour=5)
    elif c == 'd':
        v.boite(x + 0.06, 0, y + 0.1, x + 0.94, 0.75, y + 0.2, bois).boite(x + 0.08, 0.1, y + 0.2, x + 0.92, 0.32, y + 1.92, bois)
        v.boite(x + 0.06, 0, y + 1.86, x + 0.94, 0.45, y + 1.96, bois)
        v.sphere(X, 0.4, y + 1.1, 0.42, 0.13, 0.82, hexc('#fff8f0'), seg=12, tour=6)
        v.sphere(X, 0.44, y + 1.32, 0.44, 0.15, 0.62, hexc('#d9574c'), seg=12, tour=6)
        v.sphere(X, 0.54, y + 0.44, 0.3, 0.1, 0.17, BLANC, seg=10, tour=6)
    elif c == 'c':
        v.boite(x, 0, y + 0.2, x + 1, 0.62, y + 0.85, bois).boite(x - 0.02 * (not O), 0.6, y + 0.12, x + 1 + 0.02 * (not E), 0.7, y + 0.93, clair)
        v.boite(x + 0.14, 0.12, y + 0.85, x + 0.86, 0.5, y + 0.88, clair, fin=1).boite(x + 0.2, 0.17, y + 0.87, x + 0.8, 0.45, y + 0.9, bois, fin=1)
        if k % 3 == 0:
            v.sphere(X, 0.72, Z, 0.13, 0.13, 0.13, hexc('#ffd84a'), seg=9, tour=6).sphere(X, 0.86, Z, 0.03, c=hexc('#c98a2a'), seg=5, tour=4)
        elif k % 3 == 1:
            v.boite(x + 0.25, 0.7, y + 0.35, x + 0.6, 0.72, y + 0.65, hexc('#fffaf0'))
    elif c == 'p':
        pot, vert = hexc('#c8744a'), [hexc(h) for h in ('#2f8a4e', '#4cae5c', '#7ccb6e')]
        if mood in ('tower', 'blanc', 'englouti'):
            pot, vert = pals[2][9], [pals[2][4], pals[2][5], pals[2][6]]
        v.tube([(X, 0, Z), (X, 0.36, Z)], 0.17, 0.25, pot, seg=9).tube([(X, 0.34, Z), (X, 0.42, Z)], 0.28, 0.28, mix(pot, BLANC, 0.15), seg=9)
        for i in range(9):
            a, h = i * 2.4 + k, 0.5 + 0.55 * alea(k, i)
            l = 0.42 - 0.2 * (h - 0.5)
            u, w = np.cos(a), np.sin(a)
            v.tube([(X, 0.4, Z), (X + u * l * 0.55, 0.42 + h * 0.85, Z + w * l * 0.55), (X + u * l * 1.15, 0.36 + h * 0.75, Z + w * l * 1.15)], 0.045, 0.085, vert[i % 3], seg=5, os=2)
        if k % 3 == 0:
            for i in range(3):
                v.sphere(X + 0.22 * np.cos(i * 2.1), 0.98, Z + 0.22 * np.sin(i * 2.1), 0.075, c=hexc('#ff8fa8'), seg=6, tour=4, os=2)
    elif c == 'm':  # une armoire à calcul, et son écran
        v.boite(x + 0.06, 0, y + 0.08, x + 0.94, 1.5, y + 0.66, hexc('#4a80cc')).boite(x + 0.03, 1.48, y + 0.05, x + 0.97, 1.57, y + 0.7, hexc('#8ab8ec'))
        v.boite(x + 0.16, 0.78, y + 0.64, x + 0.84, 1.38, y + 0.69, hexc('#1d2a50')).boite(x + 0.2, 0.82, y + 0.67, x + 0.8, 1.34, y + 0.7, hexc('#2c6a9a'), lueur=0.5, fin=1)
        for i, l in enumerate((0.42, 0.25, 0.48, 0.32)):
            v.boite(x + 0.25, 1.22 - i * 0.11, y + 0.69, x + 0.25 + l, 1.26 - i * 0.11, y + 0.712, hexc('#ffe27a' if i & 1 else '#a8f0ff'), lueur=1, fin=1)
        for i, q in enumerate(('#f0675a', '#ffe27a', '#8ae88a')):
            v.sphere(x + 0.28 + i * 0.16, 0.64, y + 0.67, 0.045, c=hexc(q), lueur=1, seg=6, tour=4, fin=1)
        for i in range(3):
            v.boite(x + 0.2, 0.18 + i * 0.12, y + 0.65, x + 0.8, 0.23 + i * 0.12, y + 0.675, hexc('#2f5a9a'), fin=1)
    elif c == 'k':
        cr = [hexc(h) for h in ('#6fe0dc', '#4ab0c8', '#d0fff8')]
        for i, (a, l, h, r) in enumerate(((0, 0.0, 1.15, 0.2), (0.6, 0.26, 0.7, 0.14), (2.6, 0.28, 0.8, 0.15), (4.4, 0.25, 0.55, 0.13))):
            u, w = np.cos(a), np.sin(a)
            p = [(X + u * l, 0, Z + w * l), (X + u * l * 1.35, h * 0.72, Z + w * l * 1.35), (X + u * l * 1.55, h, Z + w * l * 1.55)]
            v.tube(p[:2], r * 0.8, r, cr[i % 3], seg=6, lueur=0.7).tube(p[1:], r, 0.01, cr[2], seg=6, lueur=0.8)
        lum.append((X, 0.6, Z, 3))
    elif c == 's':  # un socle et sa gemme
        a = hexc('#a8a0d8') if mood == 'tower' else pal[8]
        v.boite(x + 0.12, 0, y + 0.12, x + 0.88, 0.2, y + 0.88, a).boite(x + 0.22, 0.2, y + 0.22, x + 0.78, 0.95, y + 0.78, mix(a, (60, 40, 110), 0.25)).boite(x + 0.12, 0.93, y + 0.12, x + 0.88, 1.08, y + 0.88, a)
        for s in (0, 1):
            v.tube([(X, 1.42, Z), (X, 1.75 if s else 1.14, Z)], 0.17, 0.01, hexc('#ff7ad0') if s else hexc('#ff9ae0'), seg=6, lueur=0.9)
        lum.append((X, 1.4, Z, 1))
    elif c == '#':
        if mood == 'blanc':
            M.rocher(v, X, Z, k % 7, hexc('#f0f0fa'))
        else:
            M.rocher(v, X, Z, k % 7, pal[7])
            if k % 4 == 0:
                v.tube([(X - 0.25, 0, Z + 0.2), (X - 0.22, 0.5, Z + 0.2)], 0.14, 0.02, pal[8], seg=6)
    elif c == '!':
        M.lampadaire(v, X, Z)
        lum.append((X, 1.68, Z, 1))
    elif c == '>':
        for i in range(5):
            v.boite(x + 0.04, 0, y + 0.8 - i * 0.18, x + 0.96, 0.16 * (i + 1), y + 0.98 - i * 0.18, mix(bois, clair, i / 5) if mood != 'blanc' else pal[7])
    elif c == '<':
        v.boite(x + 0.02, 0, y + 0.02, x + 0.1, 0.12, y + 0.98, clair).boite(x + 0.9, 0, y + 0.02, x + 0.98, 0.12, y + 0.98, clair).boite(x + 0.1, 0, y + 0.02, x + 0.9, 0.12, y + 0.1, clair)
        for i in range(5):
            v.boite(x + 0.1, 0.005, y + 0.1 + i * 0.176, x + 0.9, 0.015 + i * 0.004, y + 0.276 + i * 0.176, mix((25, 15, 45), bois, i / 5), fin=1)
    elif c == 'D':
        v.boite(x + 0.08, 0, y + 0.2, x + 0.92, 0.05, y + 0.95, hexc('#c04a48')).boite(x + 0.18, 0.04, y + 0.3, x + 0.82, 0.06, y + 0.85, hexc('#e8786a'), fin=1)


# ---------------------------------------------------------------- sol


def peint(rows, W, H, pal, mood, style, ombres, soleils):
    LW, LH = W + 2 * EST, H + NORD + SUD
    px = (np.arange(COTE) + 0.5) / COTE
    X, Y = np.meshgrid(px * LW - EST, px * LH - NORD)
    e = COTE / LW, COTE / LH
    g = np.full((LH, LW), 'w')
    g[NORD : NORD + H, EST : EST + W] = np.array([list(r) for r in rows])
    lettre = g[(px * LH).astype(int)][:, (px * LW).astype(int)]
    adoucit = lambda m, r: flou(m, (r * e[1], r * e[0]))
    bruit = np.random.default_rng(5).random((COTE, COTE)).astype(np.float32)
    grain = lambda r: (lambda b: (b - b.mean()) / b.std())(adoucit(bruit, r))
    b1, b2 = grain(0.6), grain(0.1)
    im = np.empty((COTE, COTE, 3), np.float32)
    im[:] = pal[4]
    p3, p4, p5 = (np.array(pal[i], np.float32) for i in (3, 4, 5))
    hasard = lambda a, b: ((np.sin(a * 12.9898 + b * 78.233) * 43758.5453) % 1)
    if mood == 'blanc':
        im[(X % 1 < 0.02) | (Y % 1 < 0.02)] = pal[3]
        im[(np.abs(b1) < 0.02) & (b2 > 0)] = pal[6]
    elif style == 'cave':
        im[b1 > 0.7] = mix(pal[4], pal[5], 0.6)
        im[b1 < -0.8] = mix(pal[4], pal[3], 0.7)
        im[b2 > 2.0] = mix(pal[5], pal[8], 0.3)
        im[b2 < -2.2] = pal[3]
    elif style in ('tower', 'phare'):
        t = hasard(np.floor(X), np.floor(Y))[..., None]
        damier = ((np.floor(X) + np.floor(Y)) % 2)[..., None]
        im[:] = p4 * (1 - 0.35 * t) + p5 * 0.35 * t if style == 'tower' else p4 * (1 - damier) + p5 * damier
        u, w = X % 1, Y % 1
        im[(u > 0.965) | (w > 0.965)] = mix(pal[3], pal[4], 0.15)
        im[((u < 0.03) | (w < 0.03)) & (u < 0.965) & (w < 0.965)] = mix(pal[5], BLANC, 0.2)
        if style == 'tower':  # des runes usées
            d = np.abs(u - 0.5) + np.abs(w - 0.5)
            im[(np.abs(d - 0.26) < 0.025) & (hasard(np.floor(X) + 3, np.floor(Y)) > 0.86)] = pal[6]
    else:
        if mood == 'bibli':  # parquet à chevrons
            s = X % 1
            v = Y * 2 + np.abs(s - 0.5) * 2
            rang, joint = np.floor(v) * 2 + (s > 0.5), (v % 1 < 0.06) | (np.abs(s - 0.5) < 0.015) | (s < 0.015)
            fil = v * 8
        else:  # des lames
            r = np.floor(Y * 2.5)
            u = X / 2.6 + hasard(r, r * 0.3)
            rang, joint = np.floor(u) * 7 + r * 3, (Y * 2.5 % 1 < 0.06) | (u % 1 < 0.012)
            fil = Y * 26 + np.sin(X * 2.2 + r) * 0.8
        t = hasard(rang, rang * 0.7)[..., None]
        im[:] = p4 + (p5 - p4) * 0.55 * t + (p3 - p4) * 0.3 * (1 - t) * (t < 0.4)
        im += ((np.sin(fil) > 0.82) * -7.0 * (b1 > -0.4))[..., None]
        im[joint] = mix(pal[3], pal[4], 0.2)
    # les tapis : bordure et losanges
    for x0, y0, x1, y1 in tapis(rows, W, H):
        d = np.minimum(np.minimum(X - x0, x1 - X), np.minimum(Y - y0, y1 - Y)) - 0.06
        s = d > 0
        im[(d > -0.05) & (d <= 0)] = np.array(pal[9]) * 0.7
        im[s] = pal[10]
        im[s & (d < 0.24)] = pal[9]
        im[s & (d > 0.09) & (d < 0.14)] = pal[11]
        m = np.abs(X % 1 - 0.5) + np.abs(Y % 1 - 0.5)
        im[s & (d > 0.24) & ((m < 0.1) | (np.abs(m - 0.33) < 0.035))] = pal[11]
    lum = np.zeros((COTE, COTE), np.float32)
    for x, z in soleils:  # le soleil par la fenêtre
        q = X - x - (Y - z) * 0.35
        lum[(np.abs(q) < 0.36) & (np.abs(q) > 0.03) & (Y > z + 0.5) & (Y < z + 2.0) & (np.abs(Y - z - 1.25) > 0.03)] = 1
    im += adoucit(lum, 0.035)[..., None] * np.array((44, 36, 14))
    o = np.zeros((COTE, COTE), np.float32)
    for x0, z0, x1, z1, rond in ombres:
        if rond:
            o[((X - (x0 + x1) / 2) / ((x1 - x0) / 2)) ** 2 + ((Y - (z0 + z1) / 2) / ((z1 - z0) / 2)) ** 2 < 1] = 1
        else:
            o[(X > x0) & (X < x1) & (Y > z0) & (Y < z1)] = 1
    mur = lettre == 'w'
    o = np.maximum(adoucit(o, 0.09), np.clip(adoucit(mur, 0.28) * 1.1, 0, 0.62)) * (0.4 if mood != 'blanc' else 0.16)
    im *= 1 - o[..., None] * (1 - np.array((0.45, 0.45, 0.75)))
    im[mur] = pal[14]
    bord = mur & (adoucit(mur, 0.05) < 0.985)
    im[bord] = pal[13]
    return np.clip(im, 0, 255).astype(np.uint8)


def tapis(rows, W, H):
    """Les rectangles de tapis. Un personnage debout dessus ne le troue pas."""
    r = {(x, y) for y in range(H) for x in range(W) if rows[y][x] == 'r'}
    r |= {(x, y) for y in range(H) for x in range(1, W - 1) if rows[y][x].isdigit() and (x - 1, y) in r and (x + 1, y) in r}
    r |= {(x, y) for y in range(1, H - 1) for x in range(W) if rows[y][x].isdigit() and (x, y - 1) in r and (x, y + 1) in r}
    faits, sortie = set(), []
    for x, y in sorted(r, key=lambda q: (q[1], q[0])):
        if (x, y) in faits:
            continue
        x1 = x
        while (x1 + 1, y) in r and (x1 + 1, y) not in faits:
            x1 += 1
        y1 = y
        while all((i, y1 + 1) in r and (i, y1 + 1) not in faits for i in range(x, x1 + 1)):
            y1 += 1
        faits |= {(i, j) for i in range(x, x1 + 1) for j in range(y, y1 + 1)}
        sortie.append((x, y, x1 + 1, y1 + 1))
    return sortie


def batit(m, dossier, no):
    r = m['volume']
    W, H, rows, mi, mood = r['W'], r['H'], r['rows'], r['rang'], m['mood']
    T.lieu, style = mood, m['style']
    pals = T.moods()[mood]
    pal = pals[0]
    h = HAUT.get(mood, 1.85)
    mur = lambda x, y: not (0 <= x < W and 0 <= y < H) or rows[y][x] == 'w'
    morceaux, vit, lum, ombres, soleils = {}, Volume(), [], [], []
    ou = lambda x, z: morceaux.setdefault((int((x + EST) // MORCEAU), int((z + NORD) // MORCEAU)), Volume())
    faits = set()
    for y in range(H):
        for x in range(W):
            c, v, k = rows[y][x], ou(x, y), T.h2(x, y, mi)
            if c == 'w':
                if not mur(x, y + 1):
                    mur_sud(v, x, y + 1, h, pal, mood, mi)
                    if 0 < y < H - 1 and rows[y][x - 1 : x + 2] == 'www' and rows[y - 1][x] == 'w' and rows[y + 1][x] in '_.or123456789' and (x + T.h2(y, mi)) % 3 == 0:
                        if accroche(v, vit, lum, x, y + 1, h, mood, style, T.h2(x, y, mi + 3)):
                            soleils.append((x + 0.5, y + 1))
                    ombres.append((x, y + 1, x + 1.05, y + 1.22, 0))
                for s in (1, -1):
                    if not mur(x + s, y):
                        mur_cote(v, x + (s > 0), y, s, h, pal, mood)
                if not mur(x, y - 1) and mood not in ('cave', 'englouti'):  # au sud, une simple plinthe
                    v.boite(x, 0, y, x + 1, 0.12, y + 0.1, pal[6])
            elif c in 'btdcpmks#!><D' and (x, y) not in faits:
                if c == 'd':
                    faits.add((x, y + 1))
                meuble(v, lum, c, x, y, k, lambda dx, dy, x=x, y=y, c=c: not mur(x + dx, y + dy) and rows[y + dy][x + dx] == c, pal, pals, mood)
                if c not in 'D<>':
                    ombres.append((x + 0.05, y + 0.25, x + 1.16, y + 1.02 + (c == 'd'), c in 'pks#!'))
    png(f'{dossier}/sol{no}.png', peint(rows, W, H, pal, mood, style, ombres, soleils))
    parts = [(SOL, Volume().face([(-EST, 0, H + SUD), (W + EST, 0, H + SUD), (W + EST, 0, -NORD), (-EST, 0, -NORD)], BLANC, fin=1))]
    parts += [(DECOR, v) for v in morceaux.values() if v.nb]
    if vit.nb:
        parts.append((VITRES, vit))
    fond = [pal[14]] * 16
    nb = M.ecrit_carte(f'{dossier}/carte{no}.bin', parts, lum, (0, 0, 0), (EST, NORD, W + 2 * EST, H + NORD + SUD), fond, 65535)
    return sum(v.nb for _, v in parts), nb
