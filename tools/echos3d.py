"""Donne du volume aux Échos : chaque forme du dessin (ellipse, courbe, trait) est gonflée puis placée en profondeur.

Le dessin fait 64 pixels de côté, les pieds vers y = 61. On travaille en pixels, la profondeur allant vers nous.
Deux cartes de hauteur, devant et derrière, retiennent la surface déjà construite : les yeux, les ventres et les becs
(les formes « face ») s'y posent comme des autocollants.
"""

import numpy as np
from scipy import ndimage

from maillage import Gonfle, Volume, dedans, remplit

G = 128  # finesse des cartes de hauteur, pour 64 pixels
_y, _x = np.mgrid[0:G, 0:G]
GRILLE = np.stack([(_x.ravel() + 0.5) * 64 / G, (_y.ravel() + 0.5) * 64 / G], 1)


def contour(forme):
    """Le contour d'une forme, en pixels. Un trait n'en a pas."""
    genre, d = forme[0], forme[1]
    if genre == 'e':
        x, y, rx, ry, r = d
        r = np.radians(r)
        n = max(8, min(20, int((rx + ry) * 1.6)))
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


def echo(art, garde=None):
    """Un Écho en volume, haut d'environ une unité et demie, posé en y = 0. garde : les seules formes à rendre."""
    v = Volume()
    devant, derriere = Relief(), Relief()
    couleur = lambda c: art.pal[c] if isinstance(c, int) else art.pal[5 + 4 * 'ABC'.index(c)]
    H = 62.0
    monde = lambda q, z: np.stack([(q[:, 0] - 32) / 40, (H - q[:, 1]) / 40, np.asarray(z) / 40], 1)
    aires = [np.ptp(contour(f)[:, 0]) * np.ptp(contour(f)[:, 1]) for f in art.shapes]
    tout = v
    for rang, (f, aire) in enumerate(zip(art.shapes, aires)):
        v = tout if garde is None or rang in garde else Volume()  # les autres ne servent que d'appui
        genre, d, c, o = f
        poly = contour(f)
        m = np.nonzero(dedans(poly, GRILLE))[0]
        rgb = couleur(c)
        petit = min(np.ptp(poly[:, 0]), np.ptp(poly[:, 1]))
        pas = np.clip(petit / 3.2, 1.6, 5.5)
        if o.get('face') or o.get('back'):
            # posé sur la surface, un peu bombé s'il n'est pas « plat »
            r, sens = (devant, 1) if o.get('face') else (derriere, -1)
            q, t, _ = remplit(poly, max(1.3, min(pas, 3.2)))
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
            v.pose(monde(q, z * sens), t[:, ::-1] if sens > 0 else t, rgb, n * (1, -1, sens), fin=1)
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
            v.tube(monde(q, np.full(len(q), centre)), max(w0, 0.7) / 40, max(w1, 0.5) / 40, rgb, seg=7, ombre=0.1)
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
            v.pose(p, np.concatenate([t[:, ::-1], miroir[t]]), rgb, nn, ombre=0.16)
        if len(m):
            devant.monte(m, centre + b)
            derriere.monte(m, b - centre)
    return tout
