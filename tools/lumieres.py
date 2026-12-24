"""Halos des lampes et ombres des nuages : des images transparentes, posées par src/monde/lumieres.c."""

import numpy as np

BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 + 1 / 32


def halo(cote):
    """Un disque de lumière : la couleur 15 au centre, 0 au bord."""
    y, x = np.mgrid[0:cote, 0:cote] + 0.5
    r = np.hypot(x - cote / 2, y - cote / 2) / (cote / 2)
    v = np.clip(1 - r, 0, 1) ** 1.35 * 15
    return np.clip(v + np.tile(BAYER, (cote // 4, cote // 4)), 0, 15).astype(np.uint8)


def nuage():
    """La moitié gauche d'un nuage. Le jeu la retourne pour dessiner la moitié droite."""
    y, x = np.mgrid[0:64, 0:64]
    m = np.zeros((64, 64), bool)
    for cx, cy, rx, ry in ((60, 30, 34, 20), (38, 38, 26, 13), (52, 46, 40, 11), (20, 42, 15, 8), (62, 18, 18, 12)):
        m |= ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1
    return m.astype(np.uint8)


def halos():
    """Grand halo (64x64), petit halo (32x32), nuage (64x64), dans l'ordre de la mémoire des sprites."""
    return [halo(64), halo(32), nuage()]


def couleurs():
    """Seize dégradés d'une lumière de flamme, puis seize d'une lumière de cristal."""
    t = [k / 15 for k in range(16)]
    return [(int(255 * k), int(168 * k**1.15), int(72 * k**1.5)) for k in t] + [
        (int(60 * k**1.5), int(190 * k**1.1), int(230 * k)) for k in t
    ]
