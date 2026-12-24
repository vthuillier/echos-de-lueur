"""Écrit des modèles dans le format que la console lit sans rien convertir.

Un sommet tient en 16 octets : position (3 entiers de 16 bits, en 256es de case, puis zéro), normale (3 octets signés)
et os, couleur (3 octets) et lueur.
"""

import struct

import numpy as np

ECHELLE = 256  # une case de la carte


def octets(v):
    """Sommets, triangles, nombre de sommets, nombre de triangles qui ont un contour (les premiers)."""
    p, n, c, o, f, epais = v.tableaux()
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
