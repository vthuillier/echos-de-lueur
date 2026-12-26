"""Donne du volume aux Échos : chaque forme du dessin (ellipse, courbe, trait) est gonflée puis placée en profondeur.

Le dessin fait 64 pixels de côté, les pieds vers y = 61. On travaille en pixels, la profondeur allant vers nous.
Deux cartes de hauteur, devant et derrière, retiennent la surface déjà construite : les yeux, les ventres et les becs
(les formes « face ») s'y posent comme des autocollants.
"""

import numpy as np
from scipy import ndimage

from maillage import FIL, Gonfle, Volume, dedans, remplit
from matieres import etendue

# la trame du dessin en pixels, et sa matière en volume
MATIERES = dict(poil='poil', plume='plume', ecaille='ecaille', laine='laine', pierre='pierre', feuille='feuille', bois='veines',
                metal='acier', tissu='etoffe', papier='etoffe', ecorce='liege', eau='eau', cristal='cristal', lisse='peau')  # fmt: skip

H = 62.0  # le sol, en pixels du dessin
G = 128  # finesse des cartes de hauteur, pour 64 pixels
_y, _x = np.mgrid[0:G, 0:G]
GRILLE = np.stack([(_x.ravel() + 0.5) * 64 / G, (_y.ravel() + 0.5) * 64 / G], 1)


def contour(forme, fin=1.0):
    """Le contour d'une forme, en pixels. Un trait n'en a pas."""
    genre, d = forme[0], forme[1]
    if genre == 'e':
        x, y, rx, ry, r = d
        r = np.radians(r)
        n = max(8, min(int(30 * fin), int((rx + ry) * 2.2 * fin)))
        t = np.linspace(0, 2 * np.pi, n, endpoint=False)
        u, v = rx * np.cos(t), ry * np.sin(t)
        return np.stack([x + u * np.cos(r) - v * np.sin(r), y + u * np.sin(r) + v * np.cos(r)], 1)
    if genre == 'p':
        return np.asarray(d, float)
    pts, w0, w1 = d
    pts = np.asarray(pts, float)
    t = np.gradient(pts, axis=0)
    t /= np.linalg.norm(t, axis=1)[:, None] + 1e-9
    n = np.stack([-t[:, 1], t[:, 0]], 1)
    w = np.linspace(w0, w1, len(pts))[:, None]
    bout = [pts[-1] + t[-1] * w1 * 0.8]
    debut = [pts[0] - t[0] * w0 * 0.8]
    return np.concatenate([pts + n * w, bout, (pts - n * w)[::-1], debut])


class Relief:
    """La surface déjà construite, d'un côté."""

    def __init__(s):
        s.z = np.full((G, G), np.nan)

    def lit(s, q):
        plein = ~np.isnan(s.z)
        if not plein.any():
            return np.zeros(len(q))
        i = ndimage.distance_transform_edt(~plein, return_distances=False, return_indices=True)
        z = ndimage.gaussian_filter(s.z[tuple(i)], 1.0)
        return ndimage.map_coordinates(z, [q[:, 1] * G / 64 - 0.5, q[:, 0] * G / 64 - 0.5], order=1, mode='nearest')

    def normale(s, q):
        h = 1.2
        a, b = (s.lit(q + d) - s.lit(q - d) for d in (np.array([h, 0]), np.array([0, h])))
        n = np.stack([-a / (2 * h), -b / (2 * h), np.ones(len(q))], 1)
        return n / np.linalg.norm(n, axis=1)[:, None]

    def monte(s, masque, z):
        s.z.ravel()[masque] = np.fmax(s.z.ravel()[masque], z)


def creux(v, devant, derriere, nets):
    """Assombrit ce qui est au fond d'un creux : sous un menton, entre deux pattes, au pied d'une oreille."""
    voisinage = []
    for r in (devant, derriere):
        plein = ~np.isnan(r.z)
        a = np.where(plein, r.z, 0.0)
        k = ndimage.gaussian_filter(plein.astype(float), 4.5) + 1e-6
        voisinage.append(ndimage.gaussian_filter(a, 4.5) / k)
    for p, n, c, plat in zip(v.p, v.n, v.c, nets):
        if plat:
            continue
        x, y = p[:, 0] * 40 + 32, H - p[:, 1] * 40
        ou = [y * G / 64 - 0.5, x * G / 64 - 0.5]
        for r, s in zip(voisinage, (1, -1)):
            d = ndimage.map_coordinates(r, ou, order=1, mode='nearest') - p[:, 2] * 40 * s
            c[:, :3] *= (1 - np.clip((d - 0.4) / 9, 0, 0.36) * np.clip(n[:, 2] * s * 3 + 0.4, 0, 1))[:, None]


def echo(art, garde=None, matiere='peau', fin=1.0):
    """Un Écho en volume, haut d'environ une unité et demie, posé en y = 0. garde : les seules formes à rendre.

    matiere : celle des grandes formes qui n'en ont pas dans le dessin. fin : finesse du maillage.
    """
    v = Volume()
    devant, derriere = Relief(), Relief()
    couleur = lambda c: art.pal[c] if isinstance(c, int) else art.pal[5 + 4 * 'ABC'.index(c)]
    monde = lambda q, z: np.stack([(q[:, 0] - 32) / 40, (H - q[:, 1]) / 40, np.asarray(z) / 40], 1)
    aires = [np.ptp(contour(f)[:, 0]) * np.ptp(contour(f)[:, 1]) for f in art.shapes]
    tout = v
    matiere = MATIERES.get(art.tex, matiere)
    # quand le dos est un dessin à part, ce sont les formes de face, celles qui ont un contour, qui font le corps
    double = all(o.get('face') or o.get('back') for *_, o in art.shapes)
    nets = []  # pour chaque groupe de triangles : 1 si son encre reste pure
    for rang, (f, aire) in enumerate(zip(art.shapes, aires)):
        v = tout if garde is None or rang in garde else Volume()  # les autres ne servent que d'appui
        genre, d, c, o = f
        poly = contour(f, fin)
        encre = isinstance(c, int) and c < 3  # contour ou blanc : les yeux, les reflets
        mat = MATIERES.get(o.get('tex')) or ('neutre' if encre or aire < 40 or o.get('flat') and aire < 160 else matiere)
        trame = lambda q: (q[:, ::-1] if mat in FIL else q) / 40 / etendue(mat)
        avant = len(tout.f)
        m = np.nonzero(dedans(poly, GRILLE))[0]
        rgb = couleur(c)
        petit = min(np.ptp(poly[:, 0]), np.ptp(poly[:, 1]))
        pas = np.clip(petit / 4.4, 1.25, 4.4) / fin
        corps = double and o.get('face') and not o.get('noline') and not o.get('flat')
        if (o.get('face') or o.get('back')) and not corps:
            # posé sur la surface, un peu bombé s'il n'est pas « plat »
            r, sens = (devant, 1) if o.get('face') else (derriere, -1)
            q, t, _ = remplit(poly, max(1.15 / fin, min(pas, 2.7 / fin)))
            if double and len(t):  # le dos est un autre dessin : rien ne doit dépasser du corps
                i = np.clip((q[t] * G / 64).astype(int), 0, G - 1)
                t = t[~np.isnan(r.z[i[..., 1], i[..., 0]]).any(1)]
            if not len(t):
                continue
            plat = o.get('flat') or isinstance(c, int) or aire > 260
            g = None if plat else Gonfle(poly, 0.8 if genre == 'p' else 0.5, 24)
            relief = lambda q: g.hauteur(q) if g else 0.0
            n = r.normale(q)
            z = r.lit(q) + 0.3 / np.maximum(0.35, n[:, 2]) + relief(q)
            if g:
                n = n + g.normale(q, g.hauteur(q) + 0.3) * (1, 1, 0)
                n /= np.linalg.norm(n, axis=1)[:, None]
            v.pose(monde(q, z * sens), t[:, ::-1] if sens > 0 else t, rgb, n * (1, -1, sens), fin=1, mat=mat, uv=trame(q))
            nets += [encre or petit < 4] * (len(tout.f) - avant)
            if double:
                m = m[~np.isnan(r.z.ravel()[m])]
            if len(m):
                r.monte(m, r.lit(GRILLE[m]) + 0.3 + relief(GRILLE[m]))
            continue
        # un vrai volume : le même gonflement devant et derrière
        rond = genre == 'e' and max(d[2], d[3]) < 1.7 * min(d[2], d[3])
        gros = aire > 500
        ep = 0.92 if rond else 0.82 if gros else 0.6 if genre != 'l' else 0.8
        g = Gonfle(poly, ep)
        b = g.hauteur(GRILLE[m]) if len(m) else np.zeros(0)
        centre = 0.0
        if len(m):
            dessous = devant.z.ravel()[m]
            pris = ~np.isnan(dessous)
            if pris.mean() > 0.3:  # dessiné par-dessus : il doit dépasser devant
                centre = max(0.0, float(np.median((dessous - b)[pris])) + 0.8)
                centre = min(centre, float(np.nanmax(dessous)))
            elif rang < len(aires) - 1 and max(aires[rang + 1 :], default=0) > aire * 1.8:
                centre = -min(3.0, b.max() * 0.4) if len(b) else 0.0  # caché en partie plus tard : un peu en arrière
        if genre == 'l':
            pts, w0, w1 = d
            q = np.asarray(pts, float)
            v.tube(monde(q, np.full(len(q), centre)), max(w0, 0.7) / 40, max(w1, 0.5) / 40, rgb, seg=max(6, min(10, int((6 + max(w0, w1)) * fin))), ombre=0.1, mat=mat)
        else:
            q, t, n = remplit(poly, pas)
            if not len(t):
                continue
            z = g.hauteur(q)
            z[:n] = 0
            nn = g.normale(q, z)
            k = len(q)
            miroir = np.where(np.arange(k) < n, np.arange(k), np.arange(k) + k)
            p = np.concatenate([monde(q, centre + z), monde(q, centre - z)])
            nn = np.concatenate([nn * (1, -1, 1), nn * (1, -1, -1)])
            v.pose(p, np.concatenate([t[:, ::-1], miroir[t]]), rgb, nn, ombre=0.16, mat=mat, uv=trame(np.concatenate([q, q])))
        nets += [encre] * (len(tout.f) - avant)
        if len(m):
            devant.monte(m, centre + b)
            derriere.monte(m, b - centre)
    creux(tout, devant, derriere, nets)
    return tout
