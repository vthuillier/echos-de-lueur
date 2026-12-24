"""Écrit des modèles dans le format que la console lit sans rien convertir.

Un sommet tient en 16 octets : position (3 entiers de 16 bits, en 256es de case, puis zéro), normale (3 octets signés)
et os, couleur (3 octets) et lueur.
"""

import struct

import numpy as np

ECHELLE = 256  # une case de la carte


def coins_du_regard(pente=49, haut=0.31, large=0.52):
    """Les quatre directions extrêmes vers l'oeil, pour une caméra qui glisse sans jamais tourner."""
    a = np.radians(pente)
    avant, droite, dessus = np.array([0, -np.sin(a), -np.cos(a)]), np.array([1.0, 0, 0]), np.array([0, np.cos(a), -np.sin(a)])
    return np.array([-(avant + i * large * droite + j * haut * dessus) for i in (-1, 1) for j in (-1, 1)])


def trie(v, regard):
    """Range les triangles d'un décor : ceux qui ne servent qu'au contour, les deux à la fois, puis ceux qu'on peint.

    Une face toujours de dos ne se peint pas ; une face toujours devant ne fait pas de contour. Rend aussi le rang du
    premier triangle à peindre.
    """
    p, n, c, o, f, epais = v.tableaux()
    k = np.cross(p[f[:, 1]] - p[f[:, 0]], p[f[:, 2]] - p[f[:, 0]]) @ regard.T
    k /= np.abs(k).max(1)[:, None] + 1e-12
    dos, face = (k < -0.02).all(1), (k > 0.02).all(1)
    trait = np.arange(len(f)) < epais
    a, b, d = f[trait & dos], f[trait & ~dos & ~face], f[~dos & (face | ~trait)]
    f = np.concatenate([a, b, d])
    if not len(f):
        return p[:0], n[:0], c[:0], o[:0], f, 0, 0
    garde, f = np.unique(f, return_inverse=True)
    return p[garde], n[garde], c[garde], o[garde], f.reshape(-1, 3), len(a) + len(b), len(a)


def octets(v, tableaux=None):
    """Sommets, triangles, nombre de sommets, nombre de triangles qui ont un contour (les premiers)."""
    p, n, c, o, f, epais = tableaux or v.tableaux()
    assert len(p) < 65536, len(p)
    s = np.zeros(len(p), dtype=[('p', '<i2', 4), ('n', 'i1', 4), ('c', 'u1', 4)])
    s['p'][:, :3] = np.clip(np.round(p * ECHELLE), -32767, 32767)
    s['n'][:, :3] = np.round(n * 127)
    s['n'][:, 3] = o
    s['c'] = np.clip(c, 0, 255)
    i = f.astype('<u2').tobytes()
    return s.tobytes(), i + b'\0' * (-len(i) % 4), len(p), epais


def ecrit(chemin, volumes):
    tete, corps = [], b''
    debut = 4 + 20 * len(volumes)
    for v in volumes:
        s, f, n, epais = octets(v)
        tete.append(struct.pack('<5I', debut + len(corps), n, debut + len(corps) + len(s), sum(map(len, v.f)) * 3, epais * 3))
        corps += s + f
    open(chemin, 'wb').write(struct.pack('<I', len(volumes)) + b''.join(tete) + corps)
    return debut + len(corps)
