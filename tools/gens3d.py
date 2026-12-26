"""Les personnages en figurines : grosse tête, petit corps, bras et jambes articulés.

Mêmes couleurs, coiffures et habits que tools/gens.py. Os : 0 buste, 1 tête, 2 bras gauche, 3 bras droit, 4 jambe
gauche, 5 jambe droite. Les articulations sont aux mêmes endroits dans src/plateforme/monde3d.c.
"""

import numpy as np

import maillage
from pix import hexc, mix


class Volume(maillage.Volume):
    """Une figurine se voit de loin : ses tubes ont un seul anneau à chaque bout arrondi."""

    par_couleur = {hexc(c): m for m, l in (
        ('bois', '#8a5a3c #a8693f #7a4a34 #9a6a42 #c08a54'), ('roche', '#98a0b4 #8d96b0 #4a5070 #a9b4cc #dfe6f2 #6a7294 #b4bccc #7a84a0'),
        ('cuir', '#925832 #a87848'), ('feuilles', '#5dbb62 #7cba7a #5c9a6a'), ('metal', '#c9a25a #969aaa'),
    ) for c in l.split()}  # fmt: skip

    def tube(s, pts, r0, r1, c, seg=8, bouts_plats=0, **o):
        return super().tube(pts, r0, r1, c, min(seg, 10), (0.0,) if bouts_plats else (0.0, 0.75), **o)

    def disque(s, y0, y1, r0, r1, c, x=0, z=0):
        """Une tranche ronde à bouts plats, debout."""
        return super().tube([(x, y0, z), (x, y1, z)], r0, r1, c, 14, (0.0,))


TETE_Y, TETE_R = 1.02, 0.34


def tete_z(x, y):
    """Avant de la tête en ce point : on y pose les yeux."""
    return 0.32 * np.sqrt(np.maximum(0.05, 1 - (x / 0.36) ** 2 - ((y - TETE_Y) / TETE_R) ** 2))


def pastille(v, x, y, rx, ry, c, leve=0.006, z=None, **o):
    m = 12 if rx > 0.045 else 7
    t = np.linspace(0, 2 * np.pi, m, endpoint=False)
    p = np.stack([np.r_[x, x + rx * np.cos(t)], np.r_[y, y + ry * np.sin(t)]], 1)
    zz = tete_z(p[:, 0], p[:, 1]) + leve if z is None else np.full(len(p), z)
    v.pose(np.c_[p, zz], [(0, i + 1, (i + 1) % m + 1) for i in range(m)], c, np.tile((0, 0.2, 0.98), (m + 1, 1)), os=1, fin=1, **o)


def calotte(v, c, bas, k=1.09, os=1, dz=-0.03, seg=12, plis=0.0, dy=0.0, mat=None):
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
    if mat in maillage.FIL:  # les mèches partent du sommet
        uv = np.stack([np.repeat(np.arange(n + 1), seg) * 0.13 / maillage.etendue(mat)[0], np.tile(np.arange(seg), n + 1) * maillage.tours(mat, 2.2, seg) / seg], 1)
    else:
        P_ = np.array(P[:m])
        uv = np.stack([np.arctan2(P_[:, 0], P_[:, 2] - dz) * 0.36, P_[:, 1]], 1) / maillage.etendue(mat or 'neutre')
    v.pose(P, F, c, os=os, ombre=0.12, mat=mat, uv=np.r_[uv, [uv.mean(0)]])


def devant(a):  # 1 devant, 0 derrière
    return 0.5 + 0.5 * np.cos(a)


def galbe(v, anneaux, c, seg=14, plis=0.0, combien=7, x=0.0, **o):
    """Une forme tournée : anneaux (hauteur, demi-largeur, demi-profondeur, avancée), du haut vers le bas.

    plis : le tissu ondule, de plus en plus vers le bas.
    """
    P, F, V, long = [], [], [], 0.0
    n = len(anneaux)
    mat = v.matiere(o.pop('mat', None), c, o.get('lueur'))
    for j, (y, rx, rz, dz) in enumerate(anneaux):
        if j:
            long += np.hypot(y - anneaux[j - 1][0], rx - anneaux[j - 1][1])
        V.append(long)
        for i in range(seg):
            a = 2 * np.pi * i / seg
            r = 1 + plis * j / (n - 1) * np.cos(a * combien)
            P.append((x + rx * r * np.sin(a), y, dz + rz * r * np.cos(a)))
    for j in range(n - 1):
        for i in range(seg):
            a, b = j * seg + i, j * seg + (i + 1) % seg
            F += [(a, a + seg, b + seg), (a, b + seg, b)]
    fil = mat in maillage.FIL
    u = maillage.tours(mat, 2 * np.pi * max(a[1] for a in anneaux), seg)
    return v.autour(P, None, F, seg, u, np.array(V) / maillage.etendue(mat)[not fil], c, mat, **o)


def ruban(v, y, rx, rz, l, c, dz=0.0, seg=14, **o):
    """Une bande qui fait le tour du corps : ceinture, ourlet, bord de manche."""
    return galbe(v, [(y + l, rx * 0.97, rz * 0.97, dz), (y + l * 0.7, rx * 1.03, rz * 1.03, dz), (y - l * 0.7, rx * 1.03, rz * 1.03, dz), (y - l, rx * 0.97, rz * 0.97, dz)], c, seg, **o)


def bouton(v, x, y, z, c, r=0.02, **o):
    v.sphere(x, y, z, r, r, r * 0.6, c, seg=7, tour=4, fin=1, **o)


def visage(v, peau, cheveux, fonce, styles):
    noir, blanc = hexc('#2a1d3c'), (255, 255, 255)
    iris = mix(hexc('#3f6fae') if sum(cheveux) > 330 else hexc('#8a5a34'), (255, 255, 255), 0.12)
    sourcil = fonce(cheveux, 0.35 if sum(cheveux) > 200 else 0.0)
    for s in (-1, 1):
        x = s * 0.135
        pastille(v, x, 1.0, 0.056, 0.084, mix(blanc, peau, 0.25), 0.004)  # le blanc de l'oeil, à peine
        pastille(v, x, 1.0, 0.05, 0.078, noir, 0.007)
        pastille(v, x, 0.972, 0.034, 0.038, iris, 0.010)
        pastille(v, x, 0.985, 0.02, 0.03, noir, 0.013)
        pastille(v, x - 0.014, 1.032, 0.019, 0.026, blanc, 0.016)
        pastille(v, x + 0.02, 0.965, 0.009, 0.011, blanc, 0.016)
        q = [(x + s * d, 1.0 + h, tete_z(x + s * d, 1.0 + h) + 0.012) for d, h in ((-0.05, 0.055), (0.0, 0.085), (0.05, 0.062), (0.07, 0.04))]
        v.tube(q, 0.009, 0.005, noir, os=1, seg=4, fin=1, bouts_plats=1)  # les cils
        if 'bandana' not in styles and 'capuche' not in styles:
            q = [(x + s * d, 1.115 + h, tete_z(x + s * d, 1.115 + h) + 0.01) for d, h in ((-0.05, -0.006), (0.01, 0.012), (0.06, -0.008))]
            v.tube(q, 0.016, 0.008, sourcil, os=1, seg=5, fin=1, bouts_plats=1, mat='neutre')
        pastille(v, s * 0.215, 0.9, 0.05, 0.028, mix(peau, (240, 90, 90), 0.38))
        if 'capuche' not in styles:
            v.sphere(s * 0.355, 0.98, -0.01, 0.045, 0.07, 0.05, peau, os=1, seg=7, tour=5)
            v.sphere(s * 0.378, 0.98, 0.008, 0.022, 0.042, 0.03, fonce(peau, 0.22), os=1, seg=6, tour=4, fin=1)
    v.sphere(0, 0.945, 0.318, 0.03, 0.026, 0.03, mix(peau, (255, 120, 100), 0.12), os=1, seg=8, tour=5, fin=1)
    if 'barbe' not in styles and 'moustache' not in styles:
        q = [(d, 0.876 + 7 * d * d, tete_z(d, 0.876) + 0.008) for d in (-0.045, -0.02, 0.02, 0.045)]
        v.tube(q, 0.008, 0.008, fonce(peau, 0.6), os=1, seg=4, fin=1, bouts_plats=1)
        pastille(v, 0, 0.853, 0.02, 0.007, mix(peau, (230, 110, 110), 0.35))


def personnage(peau, cheveux, habit, bas, accent, styles):
    v = Volume()
    v.par_couleur = {}  # une peau brune n'est pas du bois
    peau, cheveux, habit, bas, accent = map(hexc, (peau, cheveux, habit, bas, accent))
    fonce = lambda c, t=0.3: mix(c, (38, 16, 70), t)
    clair = lambda c, t=0.25: mix(c, (255, 250, 230), t)
    noir, blanc, or_, cuir = hexc('#2a1d3c'), (255, 255, 255), hexc('#e8c060'), hexc('#5a3440')
    robe, manteau = 'robe' in styles, 'manteau' in styles
    # jambes, revers et chaussures
    for s, os in ((-1, 4), (1, 5)):
        x = s * 0.1
        v.tube([(x, 0.37, 0), (x, 0.1, 0)], 0.09, 0.08, bas, os=os, mat='tissu')
        o = dict(os=os, mat='cuir')
        v.sphere(x, 0.068, 0.035, 0.092, 0.062, 0.13, cuir, seg=11, tour=6, **o)
        if not robe:
            galbe(v, [(0.15, 0.084, 0.084, 0), (0.155, 0.1, 0.1, 0), (0.115, 0.1, 0.1, 0), (0.11, 0.08, 0.08, 0)], fonce(bas, 0.22), 10, x=x, os=os, fin=1, mat='tissu')
            for i in range(2):  # les lacets
                z = 0.095 + i * 0.03
                v.boite(x - 0.03, 0.112 - i * 0.013, z - 0.007, x + 0.03, 0.124 - i * 0.013, z + 0.007, hexc('#f0e4d0'), os=os, fin=1)
        galbe(v, [(0.028, 0.08, 0.118, 0.035), (0.028, 0.099, 0.138, 0.035), (0.0, 0.099, 0.138, 0.035)], hexc('#3a2430'), 11, x=x, os=os, fin=1)
    # buste
    tricot = 'tricot' if styles & {'court', 'echarpe', 'rayures'} and not (robe or manteau) else 'tissu'
    if robe or manteau:
        y0 = 0.13 if robe else 0.21
        k = (y0 - 0.44) / -0.31
        q = [(0.7, 0.05, 0.05, 0), (0.675, 0.12, 0.1, 0), (0.62, 0.165, 0.14, 0), (0.54, 0.168, 0.148, 0), (0.46, 0.172, 0.155, 0)]
        q += [(0.4, 0.195, 0.18, 0), (0.44 - 0.17 * k, 0.225, 0.21, 0), (y0, 0.262, 0.25, 0), (y0 + 0.02, 0.19, 0.18, 0)]
        galbe(v, q, habit, 14 if robe else 16, 0.045 if robe else 0.0, 7, ombre=0.2, mat='tissu')
        ruban(v, y0 + 0.022, 0.272 if robe else 0.262, 0.26 if robe else 0.25, 0.02, accent if robe else fonce(habit), seg=14 if robe else 16, fin=1)
        ruban(v, 0.455, 0.178, 0.16, 0.022, fonce(habit, 0.35) if manteau else accent, fin=1, mat='cuir')
        if manteau:
            v.boite(-0.032, 0.43, 0.158, 0.032, 0.48, 0.178, or_, fin=1, mat='metal')
            v.boite(-0.015, 0.443, 0.17, 0.015, 0.467, 0.183, fonce(habit, 0.5), fin=1)
            for i, y in enumerate((0.27, 0.34, 0.4)):  # le pan qui se croise, ses boutons et ses poches
                z = 0.247 - (y - 0.21) * 0.32
                bouton(v, 0.03, y, z, accent)
            v.tube([(-0.012, 0.44, 0.17), (-0.012, 0.33, 0.215), (-0.012, y0 + 0.01, 0.256)], 0.006, 0.006, fonce(habit, 0.45), seg=4, fin=1, bouts_plats=1)
            for s in (-1, 1):
                p = np.array([(s * 0.1, 0.345, 0.196), (s * 0.165, 0.345, 0.142), (s * 0.18, 0.285, 0.156), (s * 0.108, 0.285, 0.212)])
                v.face((p + (0, 0, 0.012))[:: -s], fonce(habit, 0.16), fin=1, mat='tissu')
                p = np.array([(s * 0.098, 0.352, 0.208), (s * 0.172, 0.352, 0.15), (s * 0.176, 0.33, 0.158), (s * 0.1, 0.33, 0.216)])
                v.face((p + (0, 0, 0.012))[:: -s], fonce(habit, 0.38), fin=1, mat='tissu')
                p = [(s * 0.01, 0.51, 0.158), (s * 0.05, 0.685, 0.128), (s * 0.115, 0.67, 0.115), (s * 0.095, 0.585, 0.15)]  # revers
                v.face(p[:: -s], clair(habit, 0.16), fin=1, mat='tissu')
            v.face([(-0.045, 0.68, 0.118), (0, 0.53, 0.152), (0.045, 0.68, 0.118)], clair(accent, 0.4), fin=1, mat='tissu')
        else:
            v.sphere(0.05, 0.455, 0.165, 0.035, 0.026, 0.02, accent, seg=7, tour=4, fin=1)  # le noeud de la ceinture
            for d in (0.02, 0.075):
                v.tube([(0.05, 0.45, 0.172), (d + 0.012, 0.36, 0.2)], 0.012, 0.02, fonce(accent, 0.12), seg=5, fin=1)
            for s in (-1, 1):  # un petit col rond
                v.sphere(s * 0.055, 0.672, 0.095, 0.062, 0.02, 0.045, clair(habit, 0.45), rot=s * -18, seg=9, tour=4, fin=1)
    else:
        q = [(0.7, 0.05, 0.05, 0), (0.675, 0.12, 0.1, 0), (0.62, 0.165, 0.14, 0), (0.54, 0.182, 0.158, 0), (0.45, 0.196, 0.17, 0), (0.395, 0.192, 0.168, 0), (0.36, 0.12, 0.11, 0)]
        galbe(v, q, habit, 14, ombre=0.15, mat=tricot)
        ruban(v, 0.4, 0.198, 0.174, 0.018, fonce(habit, 0.2), fin=1, mat='tricot')
        galbe(v, [(0.39, 0.185, 0.16, 0), (0.33, 0.175, 0.13, 0), (0.29, 0.1, 0.09, 0)], bas, 12, mat='tissu')
        if 'echarpe' not in styles:
            ruban(v, 0.688, 0.098, 0.088, 0.018, clair(habit, 0.2), seg=12, fin=1, mat='tricot')
        if not styles & {'tablier', 'bretelles', 'rayures'}:
            v.boite(0.05, 0.53, 0.14, 0.12, 0.6, 0.158, fonce(habit, 0.15), fin=1, mat='tissu')  # la poche
            v.boite(0.045, 0.588, 0.14, 0.125, 0.604, 0.162, fonce(habit, 0.32), fin=1)
    if 'rayures' in styles:
        for y, r in ((0.45, 0.2), (0.52, 0.19), (0.59, 0.178)):
            ruban(v, y, r, r * 0.87, 0.016, accent, fin=1, mat='tricot')
    if 'bretelles' in styles:
        for s in (-1, 1):
            v.tube([(s * 0.085, 0.67, 0.1), (s * 0.095, 0.55, 0.155), (s * 0.095, 0.4, 0.172)], 0.02, 0.02, accent, seg=5, fin=1, mat='cuir')
            v.tube([(s * 0.085, 0.67, -0.1), (s * 0.07, 0.55, -0.15), (s * 0.05, 0.4, -0.172)], 0.02, 0.02, accent, seg=5, fin=1, mat='cuir')
            v.boite(s * 0.095 - 0.022, 0.5, 0.165, s * 0.095 + 0.022, 0.535, 0.185, or_, fin=1, mat='metal')
    if 'tablier' in styles:
        for a, b, l, L, z0, z1 in ((0.45, 0.62, 0.11, 0.09, 0.178, 0.15), (0.2, 0.45, 0.16, 0.125, 0.215, 0.182)):
            v.face([(-l, a, z0), (l, a, z0), (L, b, z1), (-L, b, z1)], accent, mat='tissu').face([(-L, b, z1 - 0.02), (L, b, z1 - 0.02), (l, a, z0 - 0.02), (-l, a, z0 - 0.02)], accent)
        ruban(v, 0.45, 0.2, 0.176, 0.014, fonce(accent, 0.2), fin=1)
        v.boite(-0.08, 0.28, 0.2, 0.08, 0.38, 0.222, fonce(accent, 0.12), fin=1, mat='tissu').boite(-0.004, 0.28, 0.22, 0.004, 0.38, 0.226, fonce(accent, 0.4), fin=1)
        v.tube([(0.045, 0.33, 0.212), (0.05, 0.43, 0.212)], 0.011, 0.011, hexc('#c08a54'), seg=5, fin=1, mat='bois')  # un outil qui dépasse
        v.sphere(0.05, 0.445, 0.212, 0.022, 0.03, 0.01, hexc('#b8c0d0'), seg=6, tour=4, fin=1)
    # bras, poignets et mains
    for s, os in ((-1, 2), (1, 3)):
        a, b = np.array((s * 0.185, 0.625, 0)), np.array((s * 0.268, 0.43, 0.02))
        v.tube([a, (a + b) / 2 + (s * 0.008, 0, -0.004), b], 0.07, 0.062, habit, os=os, mat='tissu' if robe or manteau else tricot)
        d = (b - a) / np.linalg.norm(b - a)
        v.tube([b + d * 0.018, b + d * 0.05], 0.068, 0.066, accent if robe else fonce(habit, 0.24) if tricot == 'tissu' else clair(habit, 0.25), os=os, fin=1, mat='tricot')
        if 'rayures' in styles:
            for t in (0.3, 0.72):
                v.tube([a + (b - a) * (t - 0.05), a + (b - a) * (t + 0.05)], 0.073, 0.072, accent, os=os, fin=1, mat='tricot')
        m = np.array((s * 0.288, 0.352, 0.028))
        v.sphere(*m, 0.05, 0.056, 0.058, peau, os=os, seg=8, tour=5)
        for i in range(3):  # les doigts, repliés
            v.sphere(m[0] + s * 0.006, m[1] - 0.045, m[2] + 0.032 - i * 0.032, 0.024, 0.028, 0.018, peau, os=os, seg=5, tour=3, fin=1)
        v.tube([m + (-s * 0.025, 0.02, 0.035), m + (-s * 0.038, -0.012, 0.06)], 0.02, 0.016, peau, os=os, seg=6, fin=1)
    if 'echarpe' in styles:
        galbe(v, [(0.765, 0.12, 0.11, 0.0), (0.76, 0.17, 0.155, 0.005), (0.725, 0.196, 0.18, 0.008), (0.69, 0.18, 0.165, 0.005), (0.67, 0.12, 0.11, 0)], accent, 14, mat='tricot')
        v.sphere(0.085, 0.7, 0.165, 0.05, 0.045, 0.04, fonce(accent, 0.08), seg=8, tour=5, mat='tricot')
        p = [(0.085, 0.69, 0.18), (0.1, 0.59, 0.2), (0.115, 0.49, 0.215)]
        v.tube(p, 0.042, 0.052, fonce(accent, 0.1), seg=7, mat='tricot')
        for i in range(4):  # les franges
            x = 0.078 + i * 0.024
            v.tube([(x, 0.455, 0.218), (x + 0.002, 0.4, 0.222)], 0.011, 0.007, clair(accent, 0.3), seg=4, fin=1, bouts_plats=1)
        v.tube([(0.105, 0.52, 0.212), (0.108, 0.5, 0.215)], 0.054, 0.055, clair(accent, 0.4), seg=7, fin=1, mat='tricot')
    if 'cape' in styles:
        x, y = np.meshgrid(np.linspace(-1, 1, 11), np.linspace(0, 1, 6))
        l = 0.19 + 0.17 * y
        onde = 0.028 * y * np.cos(x * 9.4)
        P = np.stack([(x * l).ravel(), (0.7 - 0.56 * y).ravel(), (-0.17 - 0.12 * y + 0.13 * x**2 + onde).ravel()], 1)
        F = np.array([f for j in range(5) for i in range(10) for f in ((j * 11 + i, j * 11 + i + 12, j * 11 + i + 11), (j * 11 + i, j * 11 + i + 1, j * 11 + i + 12))])
        v.pose(P, F, fonce(accent, 0.3), ombre=0.2, mat='tissu').pose(P - (0, 0, 0.012), F[:, ::-1], accent, ombre=0.2, mat='tissu')
        v.tube(P[-11:], 0.013, 0.013, or_, seg=5, fin=1)  # l'ourlet doré
        galbe(v, [(0.735, 0.13, 0.12, -0.01), (0.72, 0.18, 0.165, -0.01), (0.67, 0.2, 0.18, -0.01), (0.655, 0.15, 0.14, -0.01)], accent, 14, mat='tissu')
        bouton(v, 0, 0.69, 0.175, or_, 0.03, mat='metal')
    # tête
    v.sphere(0, TETE_Y, 0, 0.36, TETE_R, 0.32, peau, os=1, seg=14, tour=9)
    visage(v, peau, cheveux, fonce, styles)
    # cheveux
    frange = lambda haut, nuque: lambda a: nuque + (haut - nuque) * devant(a) ** 0.8
    if 'chauve' in styles:
        calotte(v, cheveux, lambda a: 0.62 if devant(a) < 0.45 else 0.02, 1.04, mat='cheveux')
        for s in (-1, 1):  # deux touffes au-dessus des oreilles
            for i in range(3):
                v.sphere(s * (0.345 - i * 0.012), 1.06 - i * 0.05, -0.05 - i * 0.05, 0.05, 0.05, 0.06, cheveux, os=1, seg=7, tour=5, mat='cheveux')
    elif 'capuche' in styles:
        calotte(v, habit, frange(0.3, 0.86), 1.2, mat='tissu', seg=16)
        a = np.linspace(-2.35, 2.35, 13)  # le bord de la capuche
        b = [np.pi * frange(0.3, 0.86)(t) for t in a]
        v.tube([(0.43 * np.sin(q) * np.sin(t), TETE_Y + 0.41 * np.cos(q), -0.03 + 0.41 * np.sin(q) * np.cos(t)) for t, q in zip(a, b)], 0.024, 0.024, accent, os=1, seg=5, fin=1, mat='tricot')
    else:
        coiffe = styles & {'casquette', 'casque', 'turban', 'chapeau', 'haut_de_forme'}
        calotte(v, cheveux, frange(0.31, 0.7), 1.1, plis=0 if coiffe else 0.03, mat='cheveux', seg=16)
        if not coiffe:
            for x, r, h in ((-0.2, 0.075, -0.012), (-0.1, 0.08, 0.012), (0.0, 0.085, 0.004), (0.1, 0.08, 0.014), (0.195, 0.075, -0.01)):  # la frange, mèche par mèche
                z = 0.33 - abs(x) * 0.42
                v.tube([(x * 0.75, 1.3 + h, z - 0.12), (x * 1.0, 1.215 + h, z - 0.015), (x * 1.12 + 0.012, 1.14 + h, z - 0.008)], r, 0.018, cheveux, os=1, seg=6, mat='cheveux')
        for s in (-1, 1):  # les pattes
            v.tube([(s * 0.33, 1.06, 0.09), (s * 0.345, 0.965, 0.085)], 0.04, 0.012, cheveux, os=1, seg=5, fin=1, mat='cheveux')
    if 'long' in styles:
        for x, l in ((-0.19, 0.56), (-0.07, 0.5), (0.07, 0.52), (0.19, 0.57)):  # de longues mèches
            v.tube([(x * 1.1, 1.12, -0.2 + abs(x) * 0.3), (x * 1.25, 0.85, -0.25 + abs(x) * 0.25), (x * 1.05, l, -0.235 + abs(x) * 0.1)], 0.145, 0.075, cheveux, os=1, seg=8, ombre=0.12, mat='cheveux')
        for s in (-1, 1):
            v.tube([(s * 0.33, 1.06, 0.06), (s * 0.355, 0.88, 0.075), (s * 0.31, 0.72, 0.09)], 0.05, 0.016, cheveux, os=1, seg=6, mat='cheveux')
    if 'queue' in styles:
        v.tube([(0, 1.12, -0.33), (0, 1.06, -0.48), (0.02, 0.88, -0.53), (0, 0.68, -0.47)], 0.1, 0.022, cheveux, os=1, seg=9, mat='cheveux')
        v.tube([(0.05, 1.08, -0.42), (0.08, 0.95, -0.52), (0.09, 0.8, -0.5)], 0.055, 0.012, cheveux, os=1, seg=6, mat='cheveux')
        v.sphere(0, 1.12, -0.36, 0.07, 0.07, 0.045, accent, os=1, seg=9, tour=5, mat='tissu')
        for s in (-1, 1):  # un ruban noué
            v.sphere(s * 0.075, 1.15, -0.385, 0.06, 0.036, 0.022, accent, os=1, rot=s * 28, seg=7, tour=4)
    if 'chignon' in styles:
        v.sphere(0, 1.36, -0.16, 0.14, 0.13, 0.14, cheveux, os=1, seg=12, tour=8, mat='cheveux')
        t = np.linspace(0, 4 * np.pi, 15)
        v.tube([(0.142 * np.cos(q) * (1 - i / 26), 1.32 + i * 0.011, -0.16 + 0.142 * np.sin(q) * (1 - i / 26)) for i, q in enumerate(t)], 0.024, 0.02, fonce(cheveux, 0.12), os=1, seg=5, fin=1, bouts_plats=1, mat='cheveux')
        v.tube([(-0.2, 1.42, -0.1), (0.2, 1.31, -0.2)], 0.012, 0.012, accent, os=1, seg=5).sphere(-0.21, 1.425, -0.1, 0.028, c=accent, os=1, seg=7, tour=4)
    if 'tresses' in styles:
        for s in (-1, 1):
            for i in range(6):  # chaque tresse est un chapelet de boucles
                t = i / 5
                v.sphere(s * (0.335 + 0.05 * np.sin(t * 2.2)), 1.0 - 0.36 * t, -0.03 + 0.05 * t, 0.076 - 0.022 * t, 0.055, 0.07 - 0.02 * t, cheveux, os=1, rot=(28 if i & 1 else -28), seg=8, tour=5, mat='cheveux')
            v.sphere(s * 0.373, 0.605, 0.025, 0.045, 0.032, 0.045, accent, os=1, seg=8, tour=5)
            v.tube([(s * 0.373, 0.59, 0.025), (s * 0.378, 0.53, 0.03)], 0.034, 0.008, cheveux, os=1, seg=6, mat='cheveux')
    if 'pointes' in styles:
        for n, h, r0, dec in ((9, 1.24, 0.22, 0.0), (6, 1.33, 0.1, 0.4)):
            for a in np.linspace(0, 2 * np.pi, n, endpoint=False) + dec:
                x, z = np.sin(a), np.cos(a)
                v.tube([(x * r0, h, z * r0 * 0.9 - 0.03), (x * r0 * 1.45, h + 0.12, z * r0 * 1.25 - 0.045), (x * r0 * 1.7, h + 0.2, z * r0 * 1.4 - 0.07)], 0.1, 0.008, cheveux, os=1, seg=6, mat='cheveux')
    if 'frise' in styles:
        for i in range(22):
            a, h = i * 2.4, 0.18 + 0.038 * i
            r = np.sqrt(max(0, 1 - (h - 0.15) ** 2))
            z = np.cos(a) * r * 0.32 - 0.04
            if z < 0.12 or h > 0.72:
                v.sphere(np.sin(a) * r * 0.36, 1.0 + h * 0.36, z, 0.115 + 0.015 * (i % 3), c=cheveux, os=1, seg=7, tour=5, mat='cheveux')
    # chapeaux
    if 'casquette' in styles:
        calotte(v, accent, lambda a: 0.4, 1.14, mat='tissu', seg=16)
        v.sphere(0, 1.155, 0.33, 0.25, 0.026, 0.2, fonce(accent, 0.18), os=1, seg=14, tour=6, mat='cuir')
        v.tube([(0.41 * np.sin(a), 1.145, -0.03 + 0.385 * np.cos(a)) for a in np.linspace(-1.5, 1.5, 9)], 0.024, 0.024, fonce(accent, 0.35), os=1, seg=5, fin=1, mat='tricot')
        bouton(v, 0, 1.41, -0.03, fonce(accent, 0.2), 0.035, os=1)
        v.sphere(0, 1.25, 0.335, 0.055, 0.055, 0.02, or_, os=1, seg=9, tour=5, fin=1, mat='metal')
        for i in range(6):  # les coutures
            a = i * np.pi / 3 + 0.5
            q = [(0.36 * 1.15 * np.sin(t) * np.sin(a), TETE_Y + TETE_R * 1.15 * np.cos(t), -0.03 + 0.34 * 1.15 * np.sin(t) * np.cos(a)) for t in np.linspace(0.05, 1.2, 5)]
            v.tube(q, 0.006, 0.006, fonce(accent, 0.3), os=1, seg=3, fin=1, bouts_plats=1)
    if 'chapeau' in styles:
        calotte(v, accent, lambda a: 0.36, 1.13, mat='tricot', seg=16)
        galbe(v, [(1.2, 0.36, 0.34, -0.02), (1.185, 0.46, 0.44, -0.02), (1.165, 0.57, 0.55, -0.02), (1.15, 0.565, 0.545, -0.02), (1.165, 0.36, 0.34, -0.02)], accent, 20, os=1, mat='tricot')
        ruban(v, 1.215, 0.385, 0.365, 0.028, habit, dz=-0.02, seg=16, os=1, fin=1, mat='tissu')
        v.tube([(0.37, 1.21, 0.1), (0.42, 1.32, 0.06), (0.4, 1.42, 0.0)], 0.028, 0.006, clair(habit, 0.4), os=1, seg=5, mat='cheveux')  # une plume au ruban
    if 'haut_de_forme' in styles:
        galbe(v, [(1.215, 0.3, 0.29, -0.02), (1.2, 0.42, 0.4, -0.02), (1.215, 0.48, 0.46, -0.02), (1.195, 0.49, 0.47, -0.02), (1.175, 0.4, 0.38, -0.02), (1.18, 0.28, 0.27, -0.02)], habit, 20, os=1, mat='tissu')
        galbe(v, [(1.56, 0.0, 0.0, -0.02), (1.56, 0.285, 0.275, -0.02), (1.545, 0.3, 0.29, -0.02), (1.4, 0.272, 0.262, -0.02), (1.2, 0.285, 0.275, -0.02)], habit, 18, os=1, mat='tissu')
        ruban(v, 1.26, 0.287, 0.277, 0.034, accent, dz=-0.02, seg=18, os=1, fin=1, mat='tissu')
        v.boite(0.06, 1.225, 0.26, 0.14, 1.295, 0.28, or_, os=1, fin=1, mat='metal')
    if 'casque' in styles:
        calotte(v, accent, lambda a: 0.42, 1.17, mat='metal', seg=16)
        galbe(v, [(1.14, 0.38, 0.37, -0.02), (1.125, 0.455, 0.445, -0.01), (1.1, 0.45, 0.44, -0.01), (1.1, 0.36, 0.35, -0.02)], fonce(accent, 0.18), 18, os=1, mat='metal')
        q = [(0, TETE_Y + 0.41 * np.cos(t), -0.03 + 0.41 * np.sin(t)) for t in np.linspace(-1.1, 1.1, 8)]
        v.tube(q, 0.035, 0.035, clair(accent, 0.25), os=1, seg=5, fin=1)  # l'arête
        v.tube([(0, 1.25, 0.3), (0, 1.25, 0.37)], 0.085, 0.09, hexc('#5a6380'), os=1, seg=10, bouts_plats=1, mat='metal')
        v.sphere(0, 1.25, 0.385, 0.07, 0.07, 0.035, (255, 250, 210), os=1, lueur=1, seg=10, tour=6)
        for s in (-1, 1):  # la sangle
            v.tube([(s * 0.37, 1.1, 0.02), (s * 0.33, 0.86, 0.1), (s * 0.16, 0.73, 0.19)], 0.014, 0.014, cuir, os=1, seg=4, fin=1, bouts_plats=1)
    if 'turban' in styles:
        calotte(v, accent, lambda a: 0.34, 1.14, mat='tissu', seg=16)
        for i, y in enumerate((1.14, 1.2, 1.265, 1.33)):  # des tours d'étoffe qui se croisent
            r = 0.4 * np.sqrt(max(0.1, 1 - ((y - 1.04) / 0.44) ** 2))
            t = np.linspace(0, 2 * np.pi, 17)
            pente = 0.05 * (1 if i & 1 else -1)
            v.tube([(r * np.cos(q), y + pente * np.cos(q), -0.03 + r * 0.95 * np.sin(q)) for q in t], 0.052, 0.052, fonce(accent, 0.12) if i & 1 else accent, os=1, seg=6, bouts_plats=1, mat='tissu')
        v.sphere(0, 1.25, 0.36, 0.05, 0.062, 0.03, habit, os=1, seg=9, tour=6)
        v.tube([(0, 1.3, 0.35), (0.02, 1.42, 0.33), (0.05, 1.5, 0.27)], 0.026, 0.005, clair(accent, 0.5), os=1, seg=5, mat='cheveux')
    if 'bandana' in styles:
        galbe(v, [(1.185, 0.36, 0.34, -0.02), (1.18, 0.39, 0.365, -0.02), (1.12, 0.4, 0.375, -0.02), (1.115, 0.37, 0.35, -0.02)], accent, 18, os=1, mat='tissu')
        v.sphere(0, 1.15, -0.4, 0.05, 0.045, 0.04, accent, os=1, seg=8, tour=5)
        for s in (-1, 1):  # le noeud, derrière
            v.tube([(s * 0.02, 1.14, -0.42), (s * 0.1, 1.06, -0.47), (s * 0.13, 0.95, -0.45)], 0.03, 0.045, fonce(accent, 0.1), os=1, seg=5, mat='tissu')
        for a in np.linspace(-1.2, 1.2, 7):  # de petits pois
            v.sphere(0.4 * np.sin(a), 1.15, -0.02 + 0.377 * np.cos(a), 0.016, 0.016, 0.016, blanc, os=1, seg=5, tour=3, fin=1)
    if 'fleur' in styles:
        for a in range(6):
            q = a * np.pi / 3
            v.sphere(0.27 + 0.06 * np.cos(q), 1.2 + 0.06 * np.sin(q), 0.225, 0.043, 0.03, 0.02, accent, os=1, rot=np.degrees(q), seg=7, tour=4)
        v.sphere(0.27, 1.2, 0.245, 0.032, c=or_, os=1, seg=7, tour=4, fin=1)
        for a, b in ((0.36, 1.13), (0.19, 1.27)):
            v.sphere(a, b, 0.19, 0.05, 0.022, 0.012, hexc('#5aa860'), os=1, rot=-45, seg=6, tour=4, fin=1)
    if 'plume_oreille' in styles:
        q = [(0.34, 1.04, 0), (0.42, 1.2, -0.02), (0.44, 1.35, -0.06), (0.4, 1.48, -0.11)]
        v.tube(q, 0.045, 0.008, accent, os=1, seg=6, mat='cheveux').tube([(x, y, z + 0.04) for x, y, z in q[:3]], 0.008, 0.004, clair(accent, 0.6), os=1, seg=4, fin=1)
    # visage
    if 'barbe' in styles:
        v.sphere(0, 0.83, 0.17, 0.25, 0.14, 0.15, cheveux, os=1, seg=14, tour=8, mat='cheveux')
        for x, l in ((-0.19, 0.76), (-0.1, 0.69), (0, 0.65), (0.1, 0.69), (0.19, 0.76)):  # elle finit en mèches
            v.tube([(x, 0.85, 0.27 - abs(x) * 0.6), (x * 0.95, 0.77, 0.27 - abs(x) * 0.55), (x * 0.8, l, 0.235 - abs(x) * 0.45)], 0.068, 0.012, cheveux, os=1, seg=7, mat='cheveux')
        v.sphere(0, 0.868, 0.325, 0.036, 0.013, 0.012, hexc('#8a3f48'), os=1, seg=8, tour=4, fin=1)
        for s in (-1, 1):
            v.tube([(0, 0.91, 0.325), (s * 0.06, 0.9, 0.325), (s * 0.12, 0.865, 0.295)], 0.026, 0.008, clair(cheveux, 0.12), os=1, seg=6, fin=1, mat='cheveux')
    if 'moustache' in styles:
        for s in (-1, 1):
            v.tube([(0, 0.905, 0.33), (s * 0.055, 0.888, 0.335), (s * 0.115, 0.88, 0.305), (s * 0.155, 0.915, 0.275)], 0.036, 0.008, cheveux, os=1, seg=7, mat='cheveux')
    if 'lunettes' in styles:
        for s in (-1, 1):
            a = np.linspace(0, 2 * np.pi, 13)
            v.tube([(s * 0.135 + 0.092 * np.cos(t), 1.0 + 0.095 * np.sin(t), 0.335) for t in a], 0.012, 0.012, or_, os=1, seg=4, bouts_plats=1)
            v.tube([(s * 0.228, 1.02, 0.3), (s * 0.325, 1.03, 0.17), (s * 0.372, 1.02, 0.02)], 0.009, 0.009, or_, os=1, seg=4, bouts_plats=1)
            for d in (0.0, 0.022):  # deux reflets sur le verre
                q = [(s * 0.135 - 0.055 + d, 1.0, 0.342), (s * 0.135 - 0.047 + d, 1.0, 0.342), (s * 0.135 - 0.017 + d, 1.065, 0.342), (s * 0.135 - 0.025 + d, 1.065, 0.342)]
                v.face(q, blanc, os=1, fin=1)
        v.tube([(-0.045, 1.01, 0.34), (0, 1.025, 0.348), (0.045, 1.01, 0.34)], 0.011, 0.011, or_, os=1, seg=4, bouts_plats=1)
    if 'larme' in styles:
        for s in (-1, 1):
            v.sphere(s * 0.15, 0.885, 0.262, 0.02, 0.03, 0.014, accent, os=1, seg=7, tour=5, fin=1)
            pastille(v, s * 0.15 - 0.006, 0.893, 0.006, 0.009, blanc, 0.022)
    if 'masque' in styles:
        v.sphere(0.09, 0.98, 0.2, 0.2, 0.2, 0.15, blanc, os=1, seg=14, tour=9)
        t = np.linspace(0, 2 * np.pi, 13)
        v.tube([(0.13 + 0.058 * np.cos(q), 1.0 + 0.074 * np.sin(q), 0.343 - 0.012 * np.cos(q)) for q in t], 0.01, 0.01, noir, os=1, seg=4, fin=1, bouts_plats=1)
        v.sphere(0.13, 1.0, 0.332, 0.045, 0.06, 0.02, accent, os=1, seg=9, tour=6, lueur=0.6)
        v.tube([(0.02, 1.13, 0.3), (0.05, 1.06, 0.335), (0.03, 1.02, 0.345)], 0.006, 0.004, fonce(blanc, 0.5), os=1, seg=3, fin=1, bouts_plats=1)  # une fêlure
        v.tube([(0.19, 0.9, 0.305), (0.17, 0.85, 0.3), (0.2, 0.82, 0.27)], 0.006, 0.004, accent, os=1, seg=3, fin=1, bouts_plats=1)
    return v


def forme(v, art, x=0, y=0, z=0, k=1.0):
    """Un petit objet, gonflé comme les Échos."""
    from echos3d import echo

    return v.ajoute(echo(art), x, y, z, k)


def objets():
    """item, livre, statue, claude, fuite, lampion, souche, feuille : dans l'ordre de tools/gen.py."""
    h = hexc
    o = []
    v = Volume().boite(-0.28, 0, -0.28, 0.28, 0.36, 0.28, h('#e8604c'), mat='papier').boite(-0.32, 0.3, -0.32, 0.32, 0.46, 0.32, h('#f0705c'), mat='papier')
    v.boite(-0.07, 0, -0.33, 0.07, 0.475, 0.33, h('#ffd84a')).boite(-0.33, 0, -0.07, 0.33, 0.475, 0.07, h('#ffd84a'))
    for s in (-1, 1):
        t = np.linspace(0, 2 * np.pi, 9)  # le noeud : deux boucles et deux pans
        v.tube([(s * (0.11 - 0.1 * np.cos(q)), 0.53 + 0.07 * np.sin(q) + s * 0.0 + 0.04 * (1 - np.cos(q)), 0) for q in t], 0.034, 0.034, h('#ffd84a'), seg=6, bouts_plats=1, mat='tissu')
        v.tube([(s * 0.03, 0.5, 0.05), (s * 0.13, 0.485, 0.17), (s * 0.17, 0.475, 0.3)], 0.032, 0.045, h('#f0bf3a'), seg=5, mat='tissu')
        for i in range(3):  # des pois sur le papier
            for f in (0, 1):
                a, b = s * (0.13 + 0.09 * (i & 1)), 0.07 + 0.09 * i
                v.sphere(*((a, b, 0.281) if f else (0.281, b, a)), *((0.022, 0.022, 0.006) if f else (0.006, 0.022, 0.022)), h('#ffb09a'), seg=7, tour=4, fin=1)
    v.sphere(0, 0.53, 0, 0.05, 0.045, 0.05, h('#f0bf3a'), seg=8, tour=5)
    o.append(v)
    v = Volume().tube([(0, 0.05, 0), (0, 0.5, 0)], 0.16, 0.1, h('#a8693f'), seg=8).disque(0, 0.06, 0.24, 0.2, h('#7a4a34'))
    v.sphere(0, 0.3, 0, 0.155, 0.04, 0.155, h('#7a4a34'), seg=10, tour=4)
    for s in (-1, 1):
        for i in range(6):  # les lignes d'écriture
            y, z = 0.722 - 0.1 * (i / 6) + 0.012, -0.13 + 0.055 * i
            v.face([(s * 0.06, y + 0.01, z + 0.012), (s * 0.06, y + 0.013, z), (s * (0.34 - 0.06 * (i % 3)), y + 0.075, z), (s * (0.34 - 0.06 * (i % 3)), y + 0.072, z + 0.012)][:: -s], h('#8a86a0'), fin=1)
        v.face([(0, 0.605, 0.215), (0, 0.705, -0.215), (s * 0.42, 0.785, -0.215), (s * 0.42, 0.685, 0.215)][:: -s], h('#e4dcc8'))
        v.face([(0, 0.62, 0.2), (0, 0.72, -0.2), (s * 0.4, 0.8, -0.2), (s * 0.4, 0.7, 0.2)][:: -s], h('#ffffff'))
        v.face([(0, 0.6, 0.23), (0, 0.7, -0.23), (s * 0.44, 0.78, -0.23), (s * 0.44, 0.68, 0.23)][:: s], h('#4f94e0'))
    o.append(v)
    v = Volume().boite(-0.42, 0, -0.35, 0.42, 0.22, 0.35, h('#5a6380'))
    v.sphere(0, 0.62, 0, 0.32, 0.5, 0.28, h('#a9b4cc'), seg=12).sphere(0, 1.2, 0, 0.25, 0.27, 0.23, h('#dfe6f2'), seg=12)
    v.boite(-0.36, 0.22, -0.3, 0.36, 0.28, 0.3, h('#98a0b4')).boite(-0.2, 0.06, 0.35, 0.2, 0.17, 0.365, h('#c9a25a'), fin=1)
    for s in (-1, 1):
        v.sphere(s * 0.09, 1.2, 0.21, 0.035, 0.055, 0.03, h('#1d1430'), seg=6, tour=4)
        v.tube([(s * 0.3, 0.85, 0), (s * 0.33, 0.6, 0.12), (s * 0.1, 0.55, 0.27)], 0.075, 0.06, h('#a9b4cc'), seg=8)
        v.tube([(s * 0.14, 1.38, -0.02), (s * 0.22, 1.56, -0.04)], 0.075, 0.015, h('#dfe6f2'), seg=6)  # deux oreilles
        v.sphere(s * 0.26, 0.29, 0.2, 0.11, 0.05, 0.08, h('#5c9a6a'), seg=7, tour=4)  # de la mousse
    v.sphere(0, 0.62, 0.29, 0.09, 0.09, 0.05, h('#8ff4ff'), seg=10, tour=6, lueur=0.7)
    for i in range(3):
        v.tube([(-0.16 + 0.03 * i, 0.44 - 0.07 * i, 0.262 - 0.02 * i), (0, 0.4 - 0.07 * i, 0.285 - 0.02 * i), (0.16 - 0.03 * i, 0.44 - 0.07 * i, 0.262 - 0.02 * i)], 0.01, 0.01, h('#4a5070'), seg=4, fin=1)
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
    v.sphere(0, 0.32, 0, 0.29, 0.1, 0.29, h('#8a5a3c'), seg=12, tour=6)
    v.tube([(0, 0.88, 0), (0, 1.0, 0)], 0.2, 0.05, h('#e2603f'), seg=10)
    galbe(v, [(0.91, 0.18, 0.18, 0), (0.885, 0.25, 0.25, 0), (0.86, 0.235, 0.235, 0), (0.87, 0.1, 0.1, 0)], h('#b84a30'), 12, mat='metal')
    ruban(v, 0.36, 0.275, 0.275, 0.015, h('#c9a25a'), seg=12, fin=1)
    for a in range(4):  # quatre pieds et quatre clous dorés
        x, z = 0.27 * np.cos(a * np.pi / 2 + 0.785), 0.27 * np.sin(a * np.pi / 2 + 0.785)
        v.sphere(x, 0.235, z, 0.04, 0.045, 0.04, h('#7a4a34'), seg=6, tour=4).sphere(x * 1.06, 0.35, z * 1.06, 0.03, c=h('#ffd84a'), seg=6, tour=4, fin=1)
    v.tube([(-0.05, 0.515, 0.283), (0, 0.5, 0.29), (0.05, 0.515, 0.283)], 0.011, 0.011, h('#8a3a30'), seg=4, fin=1, bouts_plats=1)
    v.tube([(0, 0.98, 0), (0.03, 1.12, 0), (-0.02, 1.22, 0)], 0.07, 0.015, h('#ffd84a'), seg=7, lueur=1)
    o.append(v)
    v = Volume().boite(-0.45, 0.1, -0.3, 0.45, 0.5, 0, h('#98a0b4'), mat='blocs').disque(0, 0.001, 0.01, 0.01, h('#98a0b4')).sphere(0, 0.02, 0.2, 0.45, 0.03, 0.3, h('#5a95dc'), seg=14, tour=4)
    v.tube([(0, 0.35, 0.02), (0, 0.2, 0.12), (0, 0.04, 0.15)], 0.08, 0.12, h('#d9f3ff'), seg=8)
    o.append(v)
    v = Volume().tube([(0, 0, 0), (0, 0.75, 0)], 0.05, 0.045, h('#8a5a3c'), seg=6)
    for i in range(5):  # les cerceaux du papier
        y = 0.82 + i * 0.09
        r = 0.265 * np.sqrt(max(0.1, 1 - ((y - 1.0) / 0.29) ** 2))
        ruban(v, y, r, r, 0.008, h('#8a3a30'), seg=12, fin=1, lueur=0.4)
    v.disque(1.26, 1.32, 0.12, 0.1, h('#7a4a34')).disque(0.7, 0.75, 0.1, 0.12, h('#7a4a34'))
    v.tube([(0, 0.7, 0.13), (0, 0.55, 0.15)], 0.025, 0.035, h('#ffd84a'), seg=6, mat='cheveux')
    v.sphere(0, 1.0, 0, 0.26, 0.28, 0.26, h('#c8553d'), seg=12, lueur=0.7).sphere(0, 0.98, 0.17, 0.12, 0.14, 0.11, h('#fff0c0'), seg=8, lueur=1)
    o.append(v)
    v = galbe(Volume(), [(0.5, 0.3, 0.3, 0), (0.44, 0.33, 0.33, 0), (0.2, 0.35, 0.35, 0), (0.0, 0.42, 0.42, 0)], h('#9a6a42'), 12, mat='ecorce')
    for r, c in ((0.3, '#e2bf7e'), (0.24, '#c99a5c'), (0.21, '#e2bf7e'), (0.14, '#c99a5c'), (0.11, '#e2bf7e'), (0.04, '#b8864c')):
        v.disque(0.5 + (0.3 - r) * 0.04, 0.505 + (0.3 - r) * 0.04, r, r, h(c))  # les cernes
    for a in (0.5, 2.0, 3.4, 5.1):  # les racines
        v.tube([(0.3 * np.cos(a), 0.16, 0.3 * np.sin(a)), (0.46 * np.cos(a), 0.05, 0.46 * np.sin(a)), (0.6 * np.cos(a), 0.0, 0.6 * np.sin(a))], 0.12, 0.03, h('#9a6a42'), seg=6, mat='ecorce')
    v.tube([(0.31, 0.3, 0.12), (0.42, 0.33, 0.16)], 0.02, 0.02, h('#fff4e0'), seg=5).sphere(0.42, 0.35, 0.16, 0.09, 0.05, 0.08, h('#e0604c'), seg=8, tour=5)
    v.sphere(-0.3, 0.1, 0.25, 0.16, 0.1, 0.12, h('#5dbb62'), seg=8, tour=5)
    o.append(v)
    v = Volume().boite(-0.28, 0.02, -0.2, 0.28, 0.06, 0.2, h('#f4efe0'), mat='papier').sphere(-0.12, 0.12, 0.06, 0.13, 0.1, 0.11, h('#98a0b4'), seg=8, tour=6)
    o.append(v)
    return o + sanctuaires()


def sanctuaires():
    """Ce qui annonce les six Premiers Mots : stele, table, toupie, berceau, masque, foyer, conque, arche."""
    h, o = hexc, []
    v = Volume().boite(-0.48, 0, -0.26, 0.48, 0.18, 0.26, h('#4a5070'))
    v.tube([(0, 0.1, 0), (0, 1.0, 0), (0, 1.5, 0)], 0.42, 0.26, h('#8d96b0'), seg=6)
    for a in range(7):  # la mousse au pied
        v.sphere(0.42 * np.cos(a * 0.9), 0.19, 0.24 * np.sin(a * 0.9), 0.09, 0.05, 0.07, h('#5dbb62'), seg=6, tour=4)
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
