"""Fabrique des volumes : sphères, tubes, boîtes, formes gonflées. Une unité vaut une case de la carte.

x va vers l'est, y vers le haut, z vers le sud (vers nous). Un sommet porte une couleur, une « lueur » (1 : il éclaire
la nuit) et un os (la partie du corps qui le fait bouger). mat est le nom d'une matière (tools/matieres.py) ; uv, la
place de chaque sommet dans celle-ci, en bandes. Sans uv, elle est déduite de la forme.
"""

import numpy as np
from scipy import ndimage, sparse
from scipy.sparse.linalg import spsolve
from scipy.spatial import Delaunay, QhullError

from matieres import etendue, rang

FIL = {'bois', 'ecorce', 'cheveux', 'veines', 'liege'}  # leur fil court le long de u : dans le sens de la longueur


class Volume:
    par_couleur = {}  # la matière que prend une couleur quand on n'en donne pas

    def __init__(s):
        s.p, s.n, s.c, s.o, s.f, s.t = [], [], [], [], [], []
        s.fin = []  # pour chaque groupe de triangles : 1 s'il est posé sur une surface, donc sans contour ; 2 s'il ne fait que du contour
        s.nb = 0

    def pose(s, p, f, couleur, n=None, os=0, lueur=0, ombre=0.0, fin=0, mat=None, uv=None):
        """p : sommets, f : triangles (sens direct vu du dehors). Sans normales, elles sont lissées."""
        p, f = np.asarray(p, float), np.asarray(f, int).reshape(-1, 3)
        if n is None:
            n = normales(p, f)
        c = np.zeros((len(p), 4))
        c[:, :3] = couleur
        if ombre:  # plus sombre vers le bas : le volume se lit mieux
            h = p[:, 1]
            t = (h - h.min()) / max(1e-6, np.ptp(h))
            c[:, :3] *= (1 - ombre * (1 - t))[:, None]
        c[:, 3] = lueur * 255
        mat = s.matiere(mat, couleur, lueur)
        t = np.zeros((len(p), 2))
        t[:, 1] = 1024
        if mat != 'neutre':
            uv = p[:, :2] / etendue(mat) if uv is None else np.asarray(uv, float)
            t[:, 0], t[:, 1] = uv[:, 0] - np.floor(uv[:, 0].min()), rang(mat, uv[:, 1])
        s.t.append(t)
        s.p.append(p), s.n.append(n), s.c.append(c), s.o.append(np.full(len(p), os)), s.f.append(f + s.nb)
        s.fin.append(fin)
        s.nb += len(p)
        return s

    def matiere(s, mat, couleur, lueur=0):
        if mat or lueur:
            return mat or 'neutre'
        return s.par_couleur.get(tuple(map(int, couleur)), 'neutre') if len(np.shape(couleur)) == 1 else 'neutre'

    def autour(s, P, N, F, seg, u, v, c, mat, **o):
        """Pose une surface enroulée : seg sommets par anneau, u de 0 à un entier autour, v par anneau. On la recoud."""
        P, F = np.asarray(P, float), np.asarray(F, int)
        uv = np.stack([np.tile(np.arange(seg) / seg * u, len(v)), np.repeat(v, seg)], 1)
        if mat in FIL:  # u et v sont échangés, et v va et revient : pas de couture
            return s.pose(P, F, c, N, mat=mat, uv=uv[:, ::-1], **o)
        a = uv[F, 0]
        loin = (a.max(1) - a.min(1) > u / 2)[:, None] & (a < u / 2)
        if u and loin.any():
            if N is None:
                N = normales(P, F)
            i = np.unique(F[loin])
            place = np.arange(len(P))
            place[i] = len(P) + np.arange(len(i))
            F = np.where(loin, place[F], F)
            P, N, uv = np.concatenate([P, P[i]]), np.concatenate([N, N[i]]), np.concatenate([uv, uv[i] + (u, 0)])
        return s.pose(P, F, c, N, mat=mat, uv=uv, **o)

    def ajoute(s, v, dx=0, dy=0, dz=0, k=1.0):
        for p, n, c, o in zip(v.p, v.n, v.c, v.o):
            s.p.append(p * k + (dx, dy, dz)), s.n.append(n), s.c.append(c), s.o.append(o)
        s.f += [f + s.nb for f in v.f]
        s.t += v.t
        s.fin += v.fin
        s.nb += v.nb
        return s

    # ---- formes
    def sphere(s, x, y, z, rx, ry=None, rz=None, c=(255, 255, 255), rot=0, seg=12, tour=8, mat=None, **o):
        ry, rz = ry or rx, rz or rx
        P, F = [], []
        for j in range(tour + 1):
            a = np.pi * j / tour
            for i in range(seg):
                b = 2 * np.pi * i / seg
                P.append((np.sin(a) * np.cos(b), np.cos(a), np.sin(a) * np.sin(b)))
        for j in range(tour):
            for i in range(seg):
                a, b = j * seg + i, j * seg + (i + 1) % seg
                if j:
                    F.append((a, b, b + seg))
                if j < tour - 1:
                    F.append((a, b + seg, a + seg))
        P = np.array(P)
        N = P / (rx, ry, rz)
        N /= np.linalg.norm(N, axis=1)[:, None]
        R = tourne_z(rot)
        # deux anneaux de pôle confondus : sans conséquence
        mat = s.matiere(mat, c, o.get('lueur'))
        P = P * (rx, ry, rz) @ R.T + (x, y, z)
        if mat == 'neutre':
            return s.pose(P, F, c, N @ R.T, **o)
        u, v = tours(mat, np.pi * (rx + rz), seg), np.pi * ry / etendue(mat)[mat not in FIL]
        if mat not in FIL:  # la matière se retourne juste sur un anneau
            v = tour / max(1, round(tour / v))
        return s.autour(P, N @ R.T, F, seg, u, np.arange(tour + 1) / tour * v, c, mat, **o)

    def tube(s, pts, r0, r1, c, seg=8, bouts=(0.0, 0.5, 0.87), mat=None, **o):
        """Un tube arrondi aux deux bouts, qui suit des points et change d'épaisseur. bouts : (0,) pour des bouts plats."""
        pts = np.asarray(pts, float)
        n = len(pts) - 1
        axes, rayons = [], []
        d0 = pts[1] - pts[0]
        d0 /= np.linalg.norm(d0) + 1e-9
        d1 = pts[-1] - pts[-2]
        d1 /= np.linalg.norm(d1) + 1e-9
        rond = len(bouts) > 1
        for a in bouts:
            axes.append(pts[0] - d0 * r0 * np.sqrt(1 - a * a) * rond), rayons.append(max(1e-3, r0 * a))
        for i in range(n + 1):
            axes.append(pts[i]), rayons.append(r0 + (r1 - r0) * i / n)
        for a in bouts[::-1]:
            axes.append(pts[-1] + d1 * r1 * np.sqrt(1 - a * a) * rond), rayons.append(max(1e-3, r1 * a))
        axes = np.array(axes)
        P = []
        u = None
        for i, (q, r) in enumerate(zip(axes, rayons)):
            d = axes[min(i + 1, len(axes) - 1)] - axes[max(i - 1, 0)]
            d = d0 if i < len(bouts) else d1 if i >= len(axes) - len(bouts) else d / (np.linalg.norm(d) + 1e-9)
            if u is None:
                u = np.cross(d, (0, 0, 1.0) if abs(d[2]) < 0.9 else (1.0, 0, 0))
            u = u - d * np.dot(u, d)
            u /= np.linalg.norm(u) + 1e-9
            v = np.cross(d, u)
            for k in range(seg):
                t = 2 * np.pi * k / seg
                P.append(q + (u * np.cos(t) + v * np.sin(t)) * r)
        F = []
        for j in range(len(axes) - 1):
            for k in range(seg):
                a, b = j * seg + k, j * seg + (k + 1) % seg
                F += [(a, b, b + seg), (a, b + seg, a + seg)]
        mat = s.matiere(mat, c, o.get('lueur'))
        if mat == 'neutre':
            return s.pose(P, F, c, **o)
        pas = np.linalg.norm(np.diff(axes, axis=0), axis=1) + np.abs(np.diff(rayons)) * (not rond)
        v = [0.0]
        for d in pas / etendue(mat)[mat not in FIL]:
            w = v[-1] + (d if mat in FIL else min(d, 1))
            v.append(np.floor(w) if mat not in FIL and np.floor(w) > np.floor(v[-1]) else w)
        return s.autour(P, None, F, seg, tours(mat, 2 * np.pi * max(r0, r1), seg), v, c, mat, **o)

    def boite(s, x0, y0, z0, x1, y1, z1, c, **o):
        q = [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1), (x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)]
        for a in ((0, 1, 2, 3), (1, 5, 6, 2), (5, 4, 7, 6), (4, 0, 3, 7), (3, 2, 6, 7), (4, 5, 1, 0)):
            s.face([q[i] for i in a], c, **o)
        return s

    def face(s, pts, c, mat=None, uv=None, gros=1, **o):
        """Un polygone plat, sens direct vu du dehors. gros : une matière plus grande, donc moins de découpes."""
        pts = np.asarray(pts, float)
        n = np.cross(pts[1] - pts[0], pts[2] - pts[0])
        n = n / (np.linalg.norm(n) + 1e-9)
        eventail = lambda q: [(0, i, i + 1) for i in range(1, len(q) - 1)]
        mat = s.matiere(mat, c, o.get('lueur'))
        if mat == 'neutre' or uv is not None:
            return s.pose(pts, eventail(pts), c, np.tile(n, (len(pts), 1)), mat=mat, uv=uv, **o)
        if mat in FIL:  # le long du plus grand côté
            d = np.roll(pts, -1, 0) - pts
            u = d[np.linalg.norm(d, axis=1).argmax()]
        else:  # couchée, quelle que soit la pente
            u = np.array((n[2], 0, -n[0])) if abs(n[1]) < 0.95 else np.array((1.0, 0, 0))
        u = u / (np.linalg.norm(u) + 1e-9)
        uv = np.stack([pts @ u, pts @ np.cross(u, n)], 1) / etendue(mat) / gros
        for q, t in bandes(pts, uv):
            s.pose(q, eventail(q), c, np.tile(n, (len(q), 1)), mat=mat, uv=t, **o)
        return s

    def tableaux(s):
        """Sommets, normales, couleurs, os, matières, triangles, combien de ceux-ci, au début, ont un contour, et combien n'ont que lui."""
        g = [[x for x, d in zip(s.f, s.fin) if d == k] for k in (2, 0, 1)]
        seuls, deux = (sum(map(len, x)) for x in g[:2])
        f, epais = g[0] + g[1] + g[2], seuls + deux
        return (*(np.concatenate(x) for x in (s.p, s.n, s.c, s.o, s.t, f)), epais, seuls)


def tours(mat, perimetre, seg):
    """Combien de fois une matière fait le tour : un entier, ou un nombre pair d'allers et retours pour un fil."""
    if mat not in FIL:
        return max(1, round(perimetre / etendue(mat)[0]))
    k = perimetre / etendue(mat)[1]
    return min((n for n in range(2, max(3, seg // 2 + 1), 2)), key=lambda n: abs(n - k) + 0.6 * (seg % n > 0))


def bandes(p, uv):
    """Coupe un polygone convexe là où sa matière se retourne."""
    uv = uv - (np.floor(uv[:, 0].min()), 0)
    q = np.c_[p, uv]
    for k in range(int(np.floor(uv[:, 1].min() + 1e-6)), int(np.ceil(uv[:, 1].max() - 1e-6))):
        r = q
        for bas, s in ((k, 1), (k + 1, -1)):
            t = []
            for a, b in zip(r, np.roll(r, -1, 0)):
                da, db = (a[4] - bas) * s, (b[4] - bas) * s
                if da >= 0:
                    t.append(a)
                if da * db < 0:
                    t.append(a + (b - a) * da / (da - db))
            r = np.array(t).reshape(-1, 5)
        if len(r) > 2:
            yield r[:, :3], r[:, 3:]


def tourne_z(degres):
    a = np.radians(degres)
    return np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1.0]])


def normales(p, f):
    """Normales lissées ; les sommets au même endroit partagent la leur."""
    fn = np.cross(p[f[:, 1]] - p[f[:, 0]], p[f[:, 2]] - p[f[:, 0]])
    _, g = np.unique(np.round(p, 5), axis=0, return_inverse=True)
    g = g.reshape(-1)
    n = np.zeros((g.max() + 1, 3))
    for k in range(3):
        np.add.at(n, g[f[:, k]], fn)
    n = n[g]
    return n / (np.linalg.norm(n, axis=1)[:, None] + 1e-12)


def dedans(poly, q):
    m = np.zeros(len(q), bool)
    n = len(poly)
    for j in range(n):
        (x1, y1), (x2, y2) = poly[j], poly[(j + 1) % n]
        if y1 != y2:
            m ^= ((y1 > q[:, 1]) != (y2 > q[:, 1])) & (q[:, 0] < (x2 - x1) * (q[:, 1] - y1) / (y2 - y1) + x1)
    return m


class Gonfle:
    """Une forme gonflée comme un ballon. Un disque donne une sphère exacte ; le reste est aussi lisse.

    On résout l'équation d'une membrane tendue sur le contour et poussée par-dessous : la hauteur est la racine de
    la solution, et la normale s'en déduit sans facettes, même au bord.
    """

    def __init__(s, poly, epaisseur=1.0, fin=44):
        poly = np.asarray(poly, float)
        s.ep = epaisseur
        s.o = poly.min(0)
        s.h = max(np.ptp(poly[:, 0]), np.ptp(poly[:, 1])) / fin
        s.o = s.o - 2 * s.h
        nx, ny = (int(v) + 5 for v in np.ptp(poly, axis=0) / s.h)
        gy, gx = np.mgrid[0:ny, 0:nx]
        q = s.o + np.stack([gx.ravel(), gy.ravel()], 1) * s.h
        m = dedans(poly, q)
        rang = np.full(len(q), -1)
        rang[m] = np.arange(m.sum())
        s.u = np.zeros((ny, nx))
        if m.sum():
            i = np.nonzero(m)[0]
            L, C = [np.arange(len(i))], [np.arange(len(i))]
            V = [np.full(len(i), 4.0)]
            for d in (1, -1, nx, -nx):
                k = rang[i + d]
                bon = k >= 0
                L.append(np.nonzero(bon)[0]), C.append(k[bon]), V.append(np.full(bon.sum(), -1.0))
            A = sparse.csc_matrix((np.concatenate(V), (np.concatenate(L), np.concatenate(C))), (len(i),) * 2)
            s.u.ravel()[i] = spsolve(A, np.full(len(i), 4 * s.h**2))
        s.gy, s.gx = np.gradient(s.u, s.h)

    def _lit(s, a, q):
        c = (q - s.o) / s.h
        return ndimage.map_coordinates(a, [c[:, 1], c[:, 0]], order=1, mode='nearest')

    def hauteur(s, q):
        return s.ep * np.sqrt(np.maximum(0, s._lit(s.u, q)))

    def normale(s, q, z):
        n = np.stack([-s._lit(s.gx, q) * s.ep**2, -s._lit(s.gy, q) * s.ep**2, 2 * z], 1)
        return n / (np.linalg.norm(n, axis=1)[:, None] + 1e-9)


def au_bord(poly, q):
    """Distance de chaque point au contour."""
    d = np.full(len(q), 1e9)
    n = len(poly)
    for j in range(n):
        a, b = np.array(poly[j]), np.array(poly[(j + 1) % n])
        ab = b - a
        t = np.clip(((q - a) @ ab) / (ab @ ab + 1e-12), 0, 1)
        d = np.minimum(d, np.linalg.norm(q - a - t[:, None] * ab, axis=1))
    return d


def remplit(poly, pas):
    """Découpe un polygone en triangles réguliers. Rend points, triangles, et nombre de points du contour."""
    poly = np.asarray(poly, float)
    bord = []
    n = len(poly)
    for j in range(n):
        a, b = poly[j], poly[(j + 1) % n]
        k = max(1, int(round(np.linalg.norm(b - a) / pas)))
        bord += [a + (b - a) * i / k for i in range(k)]
    garde = [bord[0]]
    for q in bord[1:]:  # les courbes ont trop de points
        if np.linalg.norm(q - garde[-1]) > pas * 0.55:
            garde.append(q)
    bord = np.array(garde if len(garde) > 2 else bord)
    x0, y0 = bord.min(0)
    x1, y1 = bord.max(0)
    g = [
        (x + (pas / 2 if j % 2 else 0), y)
        for j, y in enumerate(np.arange(y0 + pas / 2, y1, pas * 0.87))
        for x in np.arange(x0 + pas / 4, x1, pas)
    ]
    g = np.array(g).reshape(-1, 2)
    t = np.roll(bord, -1, 0) - np.roll(bord, 1, 0)
    t /= np.linalg.norm(t, axis=1)[:, None] + 1e-9
    sens = 1 if np.sum(bord[:, 0] * np.roll(bord[:, 1], -1) - np.roll(bord[:, 0], -1) * bord[:, 1]) > 0 else -1
    anneau = bord + np.stack([-t[:, 1], t[:, 0]], 1) * sens * pas * 0.28  # la forme s'arrondit près du bord
    anneau = anneau[dedans(bord, anneau)]
    anneau = anneau[au_bord(bord, anneau) > pas * 0.2] if len(anneau) else anneau
    if len(g):
        g = g[dedans(bord, g)]
    if len(g):
        g = g[au_bord(bord, g) > pas * 0.75]
    q = np.concatenate([bord, anneau, g])
    if len(q) < 3:
        return q, np.zeros((0, 3), int), len(bord)
    try:  # un léger tremblement évite les points alignés
        t = Delaunay(q + np.random.default_rng(1).normal(0, 1e-4, q.shape)).simplices
    except QhullError:  # forme trop fine pour avoir une surface
        return q, np.zeros((0, 3), int), len(bord)
    t = t[dedans(bord, q[t].mean(1))]
    u, v = q[t[:, 1]] - q[t[:, 0]], q[t[:, 2]] - q[t[:, 0]]
    aire = u[:, 0] * v[:, 1] - u[:, 1] * v[:, 0]
    t[aire < 0] = t[aire < 0][:, ::-1]
    return q, t[np.abs(aire) > 1e-6], len(bord)
