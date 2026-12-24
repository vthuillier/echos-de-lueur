"""Écrit des modèles dans le format que la console lit sans rien convertir."""

import struct

import numpy as np

ECHELLE = 256  # une case de la carte


def ecrit(chemin, volumes):
    tete, corps = [], b''
    debut = 4 + 20 * len(volumes)
    for v in volumes:
        p, n, c, o, f, epais = v.tableaux()
        assert len(p) < 65536, len(p)
        s = np.zeros(len(p), dtype=[('p', '<i2', 4), ('n', 'i1', 4), ('c', 'u1', 4)])
        s['p'][:, :3] = np.clip(np.round(p * ECHELLE), -32767, 32767)
        s['n'][:, :3] = np.round(n * 127)
        s['n'][:, 3] = o
        s['c'] = np.clip(c, 0, 255)
        i = f.astype('<u2').tobytes()
        i += b'\0' * (-len(i) % 4)
        tete.append(struct.pack('<5I', debut + len(corps), len(p), debut + len(corps) + s.nbytes, f.size, epais * 3))
        corps += s.tobytes() + i
    open(chemin, 'wb').write(struct.pack('<I', len(volumes)) + b''.join(tete) + corps)
    return debut + len(corps)
