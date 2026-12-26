"""Les personnages en figurines : grosse tête, petit corps, bras et jambes articulés.

Mêmes couleurs, coiffures et habits que tools/gens.py. Os : 0 buste, 1 tête, 2 bras gauche, 3 bras droit, 4 jambe
gauche, 5 jambe droite. Les articulations sont aux mêmes endroits dans src/plateforme/monde3d.c.
"""

import numpy as np

import maillage
from pix import hexc, mix


class Volume(maillage.Volume):
    """Une figurine se voit de loin : ses tubes ont un seul anneau à chaque bout arrondi."""

    def tube(s, pts, r0, r1, c, seg=8, **o):
        return super().tube(pts, r0, r1, c, min(seg, 10), (0.0, 0.75), **o)

    def disque(s, y0, y1, r0, r1, c, x=0, z=0):
        """Une tranche ronde à bouts plats, debout."""
        return super().tube([(x, y0, z), (x, y1, z)], r0, r1, c, 14, (0.0,))


TETE_Y, TETE_R = 1.02, 0.34


def tete_z(x, y):
    """Avant de la tête en ce point : on y pose les yeux."""
    return 0.32 * np.sqrt(np.maximum(0.05, 1 - (x / 0.36) ** 2 - ((y - TETE_Y) / TETE_R) ** 2))


def pastille(v, x, y, rx, ry, c, leve=0.006, z=None, **o):
    t = np.linspace(0, 2 * np.pi, 12, endpoint=False)
    p = np.stack([np.r_[x, x + rx * np.cos(t)], np.r_[y, y + ry * np.sin(t)]], 1)
    zz = tete_z(p[:, 0], p[:, 1]) + leve if z is None else np.full(len(p), z)
    v.pose(np.c_[p, zz], [(0, i + 1, (i + 1) % 12 + 1) for i in range(12)], c, np.tile((0, 0.2, 0.98), (13, 1)), os=1, fin=1, **o)


def calotte(v, c, bas, k=1.09, os=1, dz=-0.03, seg=12, plis=0.0, dy=0.0):
    """Une coiffe qui suit la tête ; bas(angle) dit jusqu'où elle descend, 0 en haut, 1 au menton. Angle 0 : devant."""
    P, F, n = [], [], 6
    for j in range(n + 1):
        for i in range(seg):
            a = 2 * np.pi * i / seg
            t = np.pi * bas(a) * j / n
            r = k * (1 + (plis * np.cos(a * 5) if j > 2 else 0))
            P.append((0.36 * r * np.sin(t) * np.sin(a), TETE_Y + dy + TETE_R * r * np.cos(t), dz + 0.34 * r * np.sin(t) * np.cos(a)))
    for j in range(n):
        for i in range(seg):
            a, b = j * seg + i, j * seg + (i + 1) % seg
            F += [(a, a + seg, b + seg), (a, b + seg, b)]
    m = len(P)  # l'intérieur, pour ne pas voir au travers
    P += [(0, TETE_Y, 0)]
    F += [(m, n * seg + (i + 1) % seg, n * seg + i) for i in range(seg)]
    v.pose(P, F, c, os=os, ombre=0.12)


def devant(a):  # 1 devant, 0 derrière
    return 0.5 + 0.5 * np.cos(a)


def personnage(peau, cheveux, habit, bas, accent, styles):
    v = Volume()
    peau, cheveux, habit, bas, accent = map(hexc, (peau, cheveux, habit, bas, accent))
    fonce = lambda c, t=0.3: mix(c, (38, 16, 70), t)
    noir, blanc = hexc('#2a1d3c'), (255, 255, 255)
    long_ = 'robe' in styles or 'manteau' in styles
    # jambes et chaussures
    for s, os in ((-1, 4), (1, 5)):
        v.tube([(s * 0.1, 0.36, 0), (s * 0.1, 0.1, 0)], 0.085, 0.08, bas, os=os)
        v.sphere(s * 0.1, 0.065, 0.035, 0.095, 0.065, 0.13, hexc('#5a3440'), os=os, seg=10, tour=6)
    # buste
    v.tube([(0, 0.4, 0), (0, 0.62, 0)], 0.2, 0.155, habit, seg=12, ombre=0.15)
    if long_:
        bas_y = 0.13 if 'robe' in styles else 0.22
        v.tube([(0, 0.55, 0), (0, bas_y + 0.05, 0)], 0.17, 0.255, habit, seg=14, ombre=0.2)
        v.tube([(0, bas_y + 0.05, 0), (0, bas_y + 0.02, 0)], 0.26, 0.262, fonce(habit), seg=14)
    if 'manteau' in styles:
        for y in (0.36, 0.48):
            v.sphere(0, y, 0.235 - (y - 0.36) * 0.35, 0.022, c=accent, seg=6, tour=4)
    if 'rayures' in styles:
        for y, r in ((0.44, 0.205), (0.55, 0.183)):
            v.tube([(0, y - 0.018, 0), (0, y + 0.018, 0)], r, r, accent, seg=12)
    if 'bretelles' in styles:
        for s in (-1, 1):
            v.tube([(s * 0.09, 0.66, 0.1), (s * 0.1, 0.42, 0.18)], 0.024, 0.024, accent, seg=5)
            v.tube([(s * 0.09, 0.66, -0.1), (s * 0.05, 0.42, -0.18)], 0.024, 0.024, accent, seg=5)
    if 'tablier' in styles:
        v.boite(-0.13, 0.2, 0.17, 0.13, 0.58, 0.225, accent)
    # bras
    for s, os in ((-1, 2), (1, 3)):
        v.tube([(s * 0.19, 0.62, 0), (s * 0.27, 0.42, 0.02)], 0.068, 0.062, habit, os=os)
        v.sphere(s * 0.285, 0.37, 0.025, 0.066, c=peau, os=os, seg=8, tour=6)
    if 'echarpe' in styles:
        v.tube([(0, 0.69, 0), (0, 0.72, 0)], 0.19, 0.185, accent, seg=12)
        v.tube([(0.08, 0.68, 0.15), (0.11, 0.48, 0.21)], 0.05, 0.055, fonce(accent, 0.12), seg=6)
    if 'cape' in styles:
        x, y = np.meshgrid(np.linspace(-1, 1, 7), np.linspace(0, 1, 6))
        l = 0.19 + 0.15 * y
        P = np.stack([(x * l).ravel(), (0.7 - 0.55 * y).ravel(), (-0.17 - 0.12 * y + 0.13 * x**2).ravel()], 1)
        F = [f for j in range(5) for i in range(6) for f in ((j * 7 + i, j * 7 + i + 8, j * 7 + i + 7), (j * 7 + i, j * 7 + i + 1, j * 7 + i + 8))]
        F = np.array(F)
        v.pose(np.concatenate([P, P + (0, 0, 0.03)]), np.concatenate([F, F[:, ::-1] + len(P)]), accent, ombre=0.2)
    # tête
    v.sphere(0, TETE_Y, 0, 0.36, TETE_R, 0.32, peau, os=1, seg=12, tour=8)
    for s in (-1, 1):
        pastille(v, s * 0.135, 1.0, 0.05, 0.078, noir)
        pastille(v, s * 0.135 - 0.014, 1.03, 0.02, 0.028, blanc, 0.012)
        pastille(v, s * 0.215, 0.9, 0.045, 0.024, mix(peau, (240, 90, 90), 0.4))
        if 'capuche' not in styles and 'chauve' not in styles:
            v.sphere(s * 0.355, 0.98, -0.01, 0.05, 0.065, 0.04, peau, os=1, seg=7, tour=5)
    if 'barbe' not in styles and 'moustache' not in styles:
        pastille(v, 0, 0.885, 0.032, 0.012, fonce(peau, 0.55))
    # cheveux
    frange = lambda haut, nuque: lambda a: nuque + (haut - nuque) * devant(a) ** 0.8
    if 'chauve' in styles:
        calotte(v, cheveux, lambda a: 0.62 if devant(a) < 0.45 else 0.02, 1.04)
    elif 'capuche' in styles:
        calotte(v, habit, frange(0.3, 0.86), 1.2)
    else:
        calotte(v, cheveux, frange(0.31, 0.7), 1.1, plis=0 if styles & {'casquette', 'casque', 'turban'} else 0.03)
        coiffe = styles & {'casquette', 'casque', 'turban', 'chapeau', 'haut_de_forme'}
        for x, r in () if coiffe else ((-0.17, 0.1), (-0.02, 0.105), (0.14, 0.1)):  # mèches
            v.sphere(x, 1.2, 0.235 - abs(x) * 0.35, r, 0.075, 0.075, cheveux, os=1, rot=x * 90, seg=8, tour=6)
    if 'long' in styles:
        v.tube([(0, 1.1, -0.2), (0, 0.85, -0.24), (0, 0.55, -0.22)], 0.29, 0.17, cheveux, os=1, seg=10, ombre=0.15)
    if 'queue' in styles:
        v.tube([(0, 1.12, -0.33), (0, 1.02, -0.5), (0, 0.72, -0.5)], 0.1, 0.05, cheveux, os=1)
        v.sphere(0, 1.12, -0.36, 0.065, c=accent, os=1, seg=8, tour=5)
    if 'chignon' in styles:
        v.sphere(0, 1.34, -0.16, 0.15, c=cheveux, os=1, seg=10, tour=8)
    if 'tresses' in styles:
        for s in (-1, 1):
            v.tube([(s * 0.33, 1.0, -0.04), (s * 0.39, 0.82, 0), (s * 0.37, 0.62, 0.03)], 0.085, 0.055, cheveux, os=1)
            v.sphere(s * 0.37, 0.6, 0.03, 0.05, c=accent, os=1, seg=7, tour=5)
    if 'pointes' in styles:
        for a in np.linspace(0, 2 * np.pi, 9, endpoint=False):
            x, z = np.sin(a), np.cos(a)
            v.tube([(x * 0.22, 1.24, z * 0.2 - 0.03), (x * 0.36, 1.44, z * 0.3 - 0.06)], 0.1, 0.012, cheveux, os=1, seg=6)
        v.tube([(0, 1.3, 0), (0.03, 1.52, -0.04)], 0.12, 0.012, cheveux, os=1, seg=6)
    if 'frise' in styles:
        for i in range(16):
            a, h = i * 2.4, 0.2 + 0.05 * i
            r = np.sqrt(max(0, 1 - (h - 0.15) ** 2))
            z = np.cos(a) * r * 0.32 - 0.04
            if z < 0.12 or h > 0.72:
                v.sphere(np.sin(a) * r * 0.36, 1.0 + h * 0.36, z, 0.13, c=cheveux, os=1, seg=7, tour=5)
    # chapeaux
    if 'casquette' in styles:
        calotte(v, accent, lambda a: 0.4, 1.14)
        v.sphere(0, 1.16, 0.33, 0.24, 0.028, 0.19, fonce(accent, 0.15), os=1, seg=12, tour=6)
    if 'chapeau' in styles:
        calotte(v, accent, lambda a: 0.36, 1.13)
        v.sphere(0, 1.17, -0.02, 0.56, 0.035, 0.54, accent, os=1, seg=16, tour=6)
        v.tube([(0, 1.19, -0.02), (0, 1.22, -0.02)], 0.375, 0.37, habit, os=1, seg=14)
    if 'haut_de_forme' in styles:
        v.sphere(0, 1.2, -0.02, 0.47, 0.03, 0.45, habit, os=1, seg=16, tour=6)
        v.tube([(0, 1.27, -0.02), (0, 1.55, -0.02)], 0.27, 0.29, habit, os=1, seg=14)
        v.tube([(0, 1.26, -0.02), (0, 1.31, -0.02)], 0.285, 0.285, accent, os=1, seg=14)
    if 'casque' in styles:
        calotte(v, accent, lambda a: 0.42, 1.17)
        v.sphere(0, 1.11, -0.02, 0.44, 0.03, 0.43, fonce(accent, 0.15), os=1, seg=14, tour=6)
        v.sphere(0, 1.25, 0.34, 0.08, 0.08, 0.05, (255, 250, 210), os=1, lueur=1, seg=9, tour=6)
    if 'turban' in styles:
        calotte(v, accent, lambda a: 0.34, 1.14)
        for y, r in ((1.15, 0.37), (1.24, 0.34)):
            v.tube([(-0.02, y - 0.03, -0.02), (0.02, y + 0.03, -0.02)], r, r, fonce(accent, 0.1 if y < 1.2 else 0), os=1, seg=14)
        v.sphere(0, 1.24, 0.35, 0.05, c=habit, os=1, seg=8, tour=6)
    if 'bandana' in styles:
        v.tube([(0, 1.13, -0.02), (0, 1.17, -0.02)], 0.385, 0.38, accent, os=1, seg=14)
    if 'fleur' in styles:
        for a in range(5):
            v.sphere(0.27 + 0.055 * np.cos(a * 1.257), 1.2 + 0.055 * np.sin(a * 1.257), 0.23, 0.04, c=accent, os=1, seg=6, tour=4)
        v.sphere(0.27, 1.2, 0.26, 0.035, c=(255, 255, 255), os=1, seg=6, tour=4)
    if 'plume_oreille' in styles:
        v.tube([(0.33, 1.06, 0), (0.42, 1.3, -0.04), (0.4, 1.46, -0.1)], 0.05, 0.015, accent, os=1, seg=6)
    # visage
    if 'barbe' in styles:
        v.sphere(0, 0.83, 0.18, 0.25, 0.16, 0.16, cheveux, os=1, seg=12, tour=8)
    if 'moustache' in styles:
        for s in (-1, 1):
            v.sphere(s * 0.065, 0.89, 0.31, 0.08, 0.035, 0.035, cheveux, os=1, rot=s * -15, seg=8, tour=5)
    if 'lunettes' in styles:
        for s in (-1, 1):
            a = np.linspace(0, 2 * np.pi, 9)
            v.tube([(s * 0.135 + 0.095 * np.cos(t), 1.0 + 0.095 * np.sin(t), 0.33) for t in a], 0.014, 0.014, noir, os=1, seg=4)
        v.tube([(-0.045, 1.0, 0.34), (0.045, 1.0, 0.34)], 0.014, 0.014, noir, os=1, seg=4)
    if 'larme' in styles:
        for s in (-1, 1):
            pastille(v, s * 0.135, 0.89, 0.02, 0.035, accent)
    if 'masque' in styles:
        v.sphere(0.09, 0.98, 0.2, 0.2, 0.2, 0.15, blanc, os=1, seg=12, tour=8)
        v.sphere(0.13, 1.0, 0.335, 0.045, 0.06, 0.02, accent, os=1, seg=8, tour=5)
    return v


def forme(v, art, x=0, y=0, z=0, k=1.0):
    """Un petit objet, gonflé comme les Échos."""
    from echos3d import echo

    return v.ajoute(echo(art), x, y, z, k)


def objets():
    """item, livre, statue, claude, fuite, lampion, souche, feuille : dans l'ordre de tools/gen.py."""
    h = hexc
    o = []
    v = Volume().boite(-0.28, 0, -0.28, 0.28, 0.36, 0.28, h('#e8604c')).boite(-0.32, 0.3, -0.32, 0.32, 0.46, 0.32, h('#f0705c'))
    v.boite(-0.07, 0, -0.33, 0.07, 0.475, 0.33, h('#ffd84a')).boite(-0.33, 0, -0.07, 0.33, 0.475, 0.07, h('#ffd84a'))
    for s in (-1, 1):
        v.sphere(s * 0.1, 0.54, 0, 0.11, 0.07, 0.06, h('#ffd84a'), rot=s * 25, seg=8, tour=6)
    o.append(v)
    v = Volume().tube([(0, 0.05, 0), (0, 0.5, 0)], 0.16, 0.1, h('#a8693f'), seg=8)
    for s in (-1, 1):
        v.face([(0, 0.62, 0.2), (0, 0.72, -0.2), (s * 0.4, 0.8, -0.2), (s * 0.4, 0.7, 0.2)][:: -s], h('#ffffff'))
        v.face([(0, 0.6, 0.23), (0, 0.7, -0.23), (s * 0.44, 0.78, -0.23), (s * 0.44, 0.68, 0.23)][:: s], h('#4f94e0'))
    o.append(v)
    v = Volume().boite(-0.42, 0, -0.35, 0.42, 0.22, 0.35, h('#5a6380'))
    v.sphere(0, 0.62, 0, 0.32, 0.5, 0.28, h('#a9b4cc'), seg=12).sphere(0, 1.2, 0, 0.25, 0.27, 0.23, h('#dfe6f2'), seg=12)
    for s in (-1, 1):
        v.sphere(s * 0.09, 1.2, 0.21, 0.035, 0.055, 0.03, h('#1d1430'), seg=6, tour=4)
    o.append(v)
    # Claude : une flamme dans sa lanterne, qui flotte. On la voit d'en haut : le couvercle est petit
    v = Volume()
    v.tube([(0, 0.5, 0), (0, 0.72, 0)], 0.27, 0.23, h('#ffb060'), seg=12, lueur=1)
    v.sphere(0, 0.56, 0.12, 0.19, 0.17, 0.17, h('#fff1d0'), seg=12, lueur=1)
    for s in (-1, 1):
        v.sphere(s * 0.08, 0.6, 0.275, 0.034, 0.055, 0.02, h('#1d1430'), seg=7, tour=5)
        v.sphere(s * 0.16, 0.52, 0.225, 0.035, 0.02, 0.02, h('#ff8a6a'), seg=6, tour=4, lueur=1)
    for a in range(4):
        x, z = 0.28 * np.cos(a * np.pi / 2 + 0.785), 0.28 * np.sin(a * np.pi / 2 + 0.785)
        v.tube([(x, 0.34, z), (x * 0.75, 0.88, z * 0.75)], 0.022, 0.022, h('#8a5a3c'), seg=4)
    v.tube([(0, 0.27, 0), (0, 0.32, 0)], 0.3, 0.32, h('#8a5a3c'), seg=12)
    v.tube([(0, 0.88, 0), (0, 1.0, 0)], 0.2, 0.05, h('#e2603f'), seg=10)
    v.tube([(0, 0.98, 0), (0.03, 1.12, 0), (-0.02, 1.22, 0)], 0.07, 0.015, h('#ffd84a'), seg=7, lueur=1)
    o.append(v)
    v = Volume().boite(-0.45, 0.1, -0.3, 0.45, 0.5, 0, h('#98a0b4')).sphere(0, 0.02, 0.2, 0.45, 0.03, 0.3, h('#5a95dc'), seg=14, tour=4)
    v.tube([(0, 0.35, 0.02), (0, 0.2, 0.12), (0, 0.04, 0.15)], 0.08, 0.12, h('#d9f3ff'), seg=8)
    o.append(v)
    v = Volume().tube([(0, 0, 0), (0, 0.75, 0)], 0.05, 0.045, h('#8a5a3c'), seg=6)
    v.sphere(0, 1.0, 0, 0.26, 0.28, 0.26, h('#c8553d'), seg=12, lueur=0.7).sphere(0, 0.98, 0.17, 0.12, 0.14, 0.11, h('#fff0c0'), seg=8, lueur=1)
    o.append(v)
    v = Volume().tube([(0, 0.1, 0), (0, 0.42, 0)], 0.38, 0.32, h('#9a6a42'), seg=10)
    v.sphere(0, 0.5, 0, 0.3, 0.1, 0.3, h('#e2bf7e'), seg=12, tour=6).sphere(-0.3, 0.1, 0.25, 0.16, 0.1, 0.12, h('#5dbb62'), seg=8, tour=5)
    o.append(v)
    v = Volume().boite(-0.28, 0.02, -0.2, 0.28, 0.06, 0.2, h('#f4efe0')).sphere(-0.12, 0.12, 0.06, 0.13, 0.1, 0.11, h('#98a0b4'), seg=8, tour=6)
    o.append(v)
    return o + sanctuaires()


def sanctuaires():
    """Ce qui annonce les six Premiers Mots : stele, table, toupie, berceau, masque, foyer, conque, arche."""
    h, o = hexc, []
    v = Volume().boite(-0.48, 0, -0.26, 0.48, 0.18, 0.26, h('#4a5070'))
    v.tube([(0, 0.1, 0), (0, 1.0, 0), (0, 1.5, 0)], 0.42, 0.26, h('#8d96b0'), seg=6)
    for i in range(6):  # six lignes gravées
        y = 0.38 + i * 0.16
        v.boite(-0.2 + 0.012 * i, y, 0.2, 0.2 - 0.012 * i, y + 0.055, 0.44 - 0.022 * i, h('#8ff4ff'), lueur=1, fin=1)
    o.append(v)
    v = Volume().disque(0, 0.12, 0.5, 0.5, h('#5a6380')).disque(0.12, 0.24, 0.44, 0.42, h('#7a84a0'))
    for i in range(5):
        a = i * 2 * np.pi / 5 - np.pi / 2
        x, z, t = 0.29 * np.cos(a), 0.29 * np.sin(a), 0.75 + 0.18 * (np.sin(a) < 0)
        v.disque(0.24, t, 0.07, 0.06, h('#e8dcc0'), x, z).disque(t, t + 0.06, 0.1, 0.1, h('#c9a25a'), x, z)
        v.sphere(x, t + 0.14, z, 0.1, c=h('#ffe27a'), lueur=0.8, seg=8, tour=6)
    o.append(v)
    v = Volume().disque(0, 0.32, 0.02, 0.27, h('#d8487a')).disque(0.32, 0.5, 0.27, 0.42, h('#fff0d0'))
    v.disque(0.5, 0.68, 0.46, 0.46, h('#3fb0a8')).disque(0.68, 0.86, 0.42, 0.14, h('#d8487a')).disque(0.86, 1.18, 0.06, 0.06, h('#fff0d0'))
    o.append(v.sphere(0, 1.24, 0, 0.1, c=h('#ffe94a'), lueur=0.6, seg=8, tour=6))
    v = Volume().sphere(0, 0.12, 0, 0.5, 0.2, 0.42, h('#5c9a6a'), seg=14, tour=6).sphere(0, 0.25, 0.02, 0.35, 0.1, 0.28, h('#6c5ab8'), seg=12, tour=6)
    for i in range(9):
        a = i * 0.7
        v.sphere(0.45 * np.cos(a), 0.22, 0.37 * np.sin(a), 0.1, 0.08, 0.1, h('#7cba7a'), seg=6, tour=4)
    t = np.linspace(-1.9, 1.9, 9)  # le croissant, de plus en plus fin vers ses pointes
    for a, b in zip(t[:-1], t[1:]):
        q = [(0.24 * np.cos(k) - 0.05, 1.05 + 0.26 * np.sin(k), 0) for k in (a, b)]
        v.tube(q, 0.09 * np.cos(a / 2.3) ** 1.5 + 0.012, 0.09 * np.cos(b / 2.3) ** 1.5 + 0.012, h('#fbe4a8'), seg=6, lueur=0.9)
    o.append(v)
    v = Volume().sphere(0, 0.62, -0.12, 0.5, 0.8, 0.26, h('#2a2350'), seg=10, tour=8)
    v.sphere(0, 0.7, 0.02, 0.33, 0.54, 0.24, h('#86849a'), seg=12, tour=8).tube([(0, 0.84, 0.23), (0, 0.62, 0.32)], 0.035, 0.06, h('#9a98ae'), seg=6)
    for s in (-1, 1):
        v.tube([(s * 0.21, 0.88, 0.19), (s * 0.13, 0.85, 0.235), (s * 0.07, 0.87, 0.245)], 0.018, 0.018, h('#1d1430'), seg=5, fin=1)
    v.tube([(-0.15, 0.46, 0.225), (0.15, 0.46, 0.225)], 0.018, 0.018, h('#1d1430'), seg=5, fin=1)
    for x in (-0.1, 0, 0.1):  # trois fils
        v.tube([(x, 0.39, 0.235), (x, 0.53, 0.255)], 0.02, 0.02, h('#8ffff0'), seg=5, lueur=1, fin=1)
    o.append(v)
    v = Volume().sphere(0, 0.03, 0, 0.36, 0.05, 0.32, h('#3a3340'), seg=12, tour=4)
    for i in range(9):
        a = i * 2 * np.pi / 9
        v.sphere(0.41 * np.cos(a), 0.1, 0.36 * np.sin(a), 0.13, 0.12, 0.12, h('#98a0b4' if i & 1 else '#b4bccc'), seg=7, tour=5)
    v.tube([(-0.26, 0.1, 0.14), (0.24, 0.24, -0.12)], 0.07, 0.07, h('#8a5a3c'), seg=6).tube([(0.26, 0.1, 0.12), (-0.24, 0.26, -0.1)], 0.07, 0.07, h('#7a4a34'), seg=6)
    o.append(v.sphere(0.02, 0.13, 0.12, 0.04, c=h('#ff7a1e'), lueur=1, seg=6, tour=4))
    v = Volume().sphere(0, 0.12, 0, 0.5, 0.24, 0.38, h('#6a7294'), seg=9, tour=6)
    for x, y, r, c in ((-0.12, 0.52, 0.33, '#f08a9c'), (0.13, 0.66, 0.25, '#f5a2ae'), (0.3, 0.8, 0.17, '#f08a9c'), (0.41, 0.92, 0.1, '#f8b8be')):
        v.sphere(x, y, 0, r, r * 0.95, r * 0.85, h(c), seg=11, tour=7)
    v.tube([(0.42, 0.93, 0), (0.54, 1.1, 0)], 0.07, 0.01, h('#fff0d8'), seg=6)
    v.sphere(-0.2, 0.47, 0.2, 0.2, 0.24, 0.1, h('#fff0d8'), rot=-25, seg=10, tour=6).sphere(-0.2, 0.46, 0.29, 0.09, 0.13, 0.04, h('#ffd35a'), rot=-25, lueur=0.7, seg=8, tour=5, fin=1)
    o.append(v)
    v, t = Volume(), np.linspace(0, np.pi, 9)
    q = [(0.42, 0, 0), *((0.42 * np.cos(a), 0.95 + 0.5 * np.sin(a), 0) for a in t), (-0.42, 0, 0)]
    for a, b in zip(q[:-1], q[1:]):
        v.tube([a, b], 0.12, 0.12, h('#98a0b4'), seg=6)
    m = [(0.33, 0.02, 0), *((0.33 * np.cos(a), 0.95 + 0.4 * np.sin(a), 0) for a in t), (-0.33, 0.02, 0)]
    for k, c, z in ((1.0, '#fff6c0', 0.0), (0.7, '#8fe8ff', 0.02), (0.35, '#ffffff', 0.04)):
        p = [(x * k, y * (0.8 + 0.2 * k), z) for x, y, _ in m]
        v.pose(p, [(0, i, i + 1) for i in range(1, len(p) - 1)], h(c), np.tile((0, 0, 1), (len(p), 1)), lueur=1, fin=1)
    o.append(v)
    return o


# La canne part de la main, vers l'avant (z). Le bout de chacune est aussi dans CANNES3 (src/plateforme/scene3d.c).
CANNES = (
    ((0.16, 0.56, 0.22), (0.2, 1.15, 0.05), (0.24, 1.55, -0.75)),  # armée pour le lancer
    ((0.16, 0.56, 0.3), (0.17, 1.0, 0.72), (0.16, 1.3, 1.25)),  # tenue
    ((0.16, 0.56, 0.3), (0.16, 1.3, 0.8), (0.16, 0.82, 1.42)),  # pliée par ce qui tire
)


def peche():
    """Trois cannes, le bouchon, une goutte, un rond dans l'eau, puis une botte, une algue et une bouteille."""
    h, o = hexc, []
    for a, b, c in CANNES:
        a, b, c = map(np.array, (a, b, c))
        t = np.linspace(0, 1, 8)[:, None]
        p = (1 - t) ** 2 * a + 2 * t * (1 - t) * b + t * t * c
        v = Volume().tube(p, 0.04, 0.016, h('#e8b25c'), seg=6)
        v.tube([a - (p[1] - a) * 0.9, a + (p[1] - a) * 0.5], 0.052, 0.05, h('#925832'), seg=6)
        o.append(v.sphere(*(a + (p[1] - a) * 0.8 - (0, 0.06, 0)), 0.07, c=h('#969aaa'), seg=7, tour=5))
    v = Volume().sphere(0, 0.02, 0, 0.11, 0.1, 0.11, BLANC, seg=9, tour=6).sphere(0, 0.07, 0, 0.115, 0.08, 0.115, h('#ec5042'), seg=9, tour=6)
    o.append(v.tube([(0, 0.12, 0), (0, 0.26, 0)], 0.022, 0.018, h('#96303c'), seg=5))
    o.append(Volume().sphere(0, 0, 0, 0.05, 0.065, 0.05, h('#d8f0ff'), seg=6, tour=4, lueur=0.6, fin=1))
    t = np.linspace(0, 2 * np.pi, 20, endpoint=False)
    p = [(r * np.cos(a), 0, r * np.sin(a)) for r in (0.86, 1.0) for a in t]
    f = [q for i in range(20) for q in ((i, (i + 1) % 20, 20 + i), ((i + 1) % 20, 20 + (i + 1) % 20, 20 + i))]
    o.append(Volume().pose(p, f, BLANC, np.tile((0, 1, 0), (40, 1)), lueur=1, fin=1))
    v = Volume().tube([(0, 0.02, -0.08), (0, 0.42, -0.08)], 0.12, 0.13, h('#925832'), seg=8).sphere(0, 0.07, 0.09, 0.11, 0.08, 0.2, h('#925832'), seg=9, tour=6)
    o.append(v.tube([(0, 0.4, -0.08), (0, 0.46, -0.08)], 0.15, 0.15, h('#e8b25c'), seg=8))
    v = Volume()
    for a in (-0.12, 0, 0.12):
        v.tube([(a, 0, 0), (a * 1.6 + 0.05, 0.2, 0), (a * 1.5 - 0.05, 0.4, 0.03), (a * 2, 0.58, 0)], 0.06, 0.012, h('#5a965a' if a else '#78b46a'), seg=5)
    o.append(v)
    v = Volume().tube([(0, 0, 0), (0, 0.32, 0)], 0.13, 0.13, h('#8fd0c0'), seg=9).tube([(0, 0.32, 0), (0, 0.42, 0)], 0.13, 0.05, h('#8fd0c0'), seg=9)
    v.tube([(0, 0.42, 0), (0, 0.52, 0)], 0.05, 0.05, h('#8fd0c0'), seg=7).tube([(0, 0.52, 0), (0, 0.58, 0)], 0.045, 0.045, h('#a87848'), seg=7)
    o.append(v.boite(-0.09, 0.1, 0.09, 0.09, 0.26, 0.145, h('#fff4dc'), fin=1))
    return o


BLANC = (255, 255, 255)


def tous():
    import gens

    return [personnage(*t) for t in gens.TENUES] + objets() + peche()
